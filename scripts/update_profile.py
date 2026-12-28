"""Generate bilingual red/graphite profile assets from public GitHub data.

Run: python scripts/update_profile.py
Optional: set GITHUB_TOKEN (read-only public repository access) to avoid the
unauthenticated API limit. No credentials or private contribution data are saved.
"""
from __future__ import annotations

import argparse
import collections
import html
import json
import os
import re
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

ACCOUNT = "DarkSwordman999"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "profile"
BG = "#0d1117"
PANEL = "#15191f"
BORDER = "#30363d"
TEXT = "#f0f3f6"
MUTED = "#9ca7b6"
ACCENT = "#f07575"
LEVELS = ["#20252c", "#552126", "#823038", "#b5434b", "#f07575"]
LANG_COLORS = ["#f26f70", "#ac3540", "#ffac91", "#7e272e", "#d2b1aa", "#747981", "#46161b"]


def fetch(url, *, as_json=False):
    headers = {"User-Agent": "DarkSwordman999-profile-stats", "Accept-Language": "en-US,en;q=0.8"}
    if as_json:
        headers["Accept"] = "application/vnd.github+json"
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        content = response.read()
        return json.loads(content) if as_json else content.decode("utf-8")


class PublicCalendar(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cells = {}
        self.tips = {}
        self._tip = None
        self._parts = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in values.get("class", ""):
            if "data-date" in values and "id" in values:
                self.cells[values["id"]] = (values["data-date"], int(values.get("data-level", "0")))
        if tag == "tool-tip" and values.get("for", "").startswith("contribution-day-component"):
            self._tip = values["for"]
            self._parts = []

    def handle_data(self, data):
        if self._tip:
            self._parts.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self._tip:
            s = " ".join("".join(self._parts).split())
            m = re.match(r"(No|[0-9,]+) contributions? on ", s)
            if not m:
                raise ValueError(f"Unrecognized public calendar tooltip: {s[:100]}")
            self.tips[self._tip] = 0 if m[1] == "No" else int(m[1].replace(",", ""))
            self._tip = None


def calendar_from_html(text, first, last):
    parser = PublicCalendar()
    parser.feed(text)
    result = {}
    for key, (day, level) in parser.cells.items():
        if key not in parser.tips:
            raise ValueError("Incomplete public contribution tooltip data")
        if day in result:
            raise ValueError("Duplicate contribution day")
        if first.isoformat() <= day <= last.isoformat():
            result[day] = {"count": parser.tips[key], "level": level}
    return dict(sorted(result.items()))


def collect_days(first, last):
    # GitHub's yearly contribution fragment can include future dates and
    # returns the selected calendar year, not always the exact from/to slice.
    # Split by year, filter, then verify every day in the trailing 365 days.
    days = {}
    for year in range(first.year, last.year+1):
        params = urllib.parse.urlencode({"from": f"{year}-01-01", "to": f"{year}-12-31"})
        days.update(calendar_from_html(fetch(f"https://github.com/users/{ACCOUNT}/contributions?{params}"),first,last))
    expected = {(first + timedelta(days=n)).isoformat() for n in range((last-first).days+1)}
    if set(days) != expected:
        raise ValueError("Calendar does not cover the exact requested interval")
    return dict(sorted(days.items()))


def public_metrics():
    # The unauthenticated public API returns public data only. Even with a
    # read-only token, use this public user repository endpoint, never /user/repos.
    url = f"https://api.github.com/users/{ACCOUNT}"
    user = fetch(url, as_json=True)
    repos = []
    for page in range(1, 21):
        chunk = fetch(url+f"/repos?type=owner&per_page=100&page={page}", as_json=True)
        if not isinstance(chunk, list):
            raise ValueError("Invalid public repo response")
        repos.extend(r for r in chunk if not r["private"])
        if len(chunk) < 100:
            break
    if len(repos) != user["public_repos"]:
        raise ValueError("Public repo count changed during refresh; retry later")
    stars = sum(r["stargazers_count"] for r in repos)
    langs = collections.Counter()
    for r in repos:
        if not r["fork"]:
            metrics = fetch(r["languages_url"], as_json=True)
            langs.update(metrics)
    return {"followers":user["followers"], "public_repos":len(repos), "stars":stars,
            "language_bytes":dict(langs.most_common())}


def streaks(days):
    longest = current = 0
    run = 0
    for v in days.values():
        run = run + 1 if v["count"] else 0
        longest = max(longest, run)
    values = list(days.values())
    # A still-open current day with zero does not break yesterday's streak.
    if values and values[-1]["count"] == 0:
        values.pop()
    for v in reversed(values):
        if not v["count"]:
            break
        current += 1
    return current, longest


def text(x, y, value, *, size=13, fill=TEXT, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-family="system-ui,Segoe UI,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{html.escape(str(value))}</text>'


def rect(x,y,w,h,fill=PANEL,stroke=BORDER,rx=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'


def svg(w,h,body, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{html.escape(title)}</title>{body}</svg>\n'


def stats_svg(data, ru):
    d=data["days"]; current,longest=streaks(d); total=sum(v["count"] for v in d.values())
    pairs=[("Публичные репозитории" if ru else "Public repositories",data["public_repos"]),
           ("Вклады за 365 дней" if ru else "Contributions · 365 days",total),
           ("Подписчики" if ru else "Followers",data["followers"]),
           ("Звёзды репозиториев" if ru else "Repository stars",data["stars"]),
           ("Текущая серия · дни" if ru else "Current streak · days",current),
           ("Рекордная серия · дни" if ru else "Longest streak · days",longest)]
    parts=[rect(0.5,0.5,447,222,BG),text(20,30,"Статистика GitHub" if ru else "GitHub statistics",size=19,weight=700),
           '<rect x="20" y="40" width="70" height="3" rx="1.5" fill="#f07575"/>']
    for i,(label,v) in enumerate(pairs):
        x=22+(i%2)*213; y=66+(i//2)*50
        parts.extend([text(x,y,label,size=12,fill=MUTED),text(x,y+25,f"{v:,}".replace(","," ") if ru else f"{v:,}",size=24,fill=ACCENT,weight=700)])
    parts.append(text(428,209,("Снимок " if ru else "Snapshot ")+data["as_of"],size=10,fill=MUTED,anchor="end"))
    return svg(448,224,"".join(parts),"GitHub statistics")


def languages_svg(data, ru):
    langs=sorted(data["language_bytes"].items(),key=lambda x:-x[1])
    total=sum(v for _,v in langs)
    shown=langs[:5]
    if len(langs)>5:
        shown.append(("Другие" if ru else "Other",sum(v for _,v in langs[5:])))
    parts=[rect(0.5,0.5,447,222,BG),
           text(20,30,"Языки репозиториев" if ru else "Top languages",size=19,weight=700),
           '<rect x="20" y="40" width="70" height="3" rx="1.5" fill="#f07575"/>']
    # Segment bar uses source code bytes, not a count of the repositories.
    x=20; width=407
    for i,(lang,n) in enumerate(shown):
        w=width*n/total if total else 0
        parts.append(f'<rect x="{x:.3f}" y="57" width="{w:.3f}" height="12" fill="{LANG_COLORS[i]}"/>')
        x+=w
    for i,(lang,n) in enumerate(shown):
        x=22+(i%2)*211; y=91+(i//2)*32
        parts.append(f'<circle cx="{x+5}" cy="{y-4}" r="5" fill="{LANG_COLORS[i]}"/>')
        parts.append(text(x+16,y,f"{lang} · {n/total*100:.1f}%" if total else lang,size=13))
    parts.append(text(20,207,"Доля байтов кода · публичные non-fork" if ru else "Code bytes · public non-fork repositories",size=11,fill=MUTED))
    return svg(448,224,"".join(parts),"Top languages")


def positions(days):
    start=date.fromisoformat(next(iter(days)))
    start-=timedelta(days=(start.weekday()+1)%7)
    return {day:((date.fromisoformat(day)-start).days//7,(date.fromisoformat(day)-start).days%7) for day in days}


def activity_svg(data,ru):
    days=data["days"];pos=positions(days);total=sum(v["count"] for v in days.values())
    parts=[rect(0.5,0.5,907,187,BG),
           text(20,30,"Календарь вкладов" if ru else "Contribution activity",size=19,weight=700),
           text(887,30,f"{total} "+("вкладов за 365 дней" if ru else "contributions in 365 days"),size=12,fill=MUTED,anchor="end"),
           '<rect x="20" y="40" width="70" height="3" rx="1.5" fill="#f07575"/>']
    # Use the exact public GitHub calendar level for each day, not invented intensities.
    for day,(col,row) in pos.items():
        v=days[day]; x=34+16*col;y=52+15*row
        parts.append(f'<rect x="{x}" y="{y}" width="12" height="12" rx="2" fill="{LEVELS[v["level"]]}"><title>{day}: {v["count"]}</title></rect>')
    parts.append(text(20,174,("Период: " if ru else "Period: ")+next(iter(days))+" – "+next(reversed(days)),size=10,fill=MUTED))
    parts.append(text(752,174,"Меньше" if ru else "Less",size=10,fill=MUTED,anchor="end"))
    for i,c in enumerate(LEVELS):
        parts.append(f'<rect x="{760+12*i}" y="164" width="9" height="9" rx="2" fill="{c}"/>')
    parts.append(text(887,174,"Больше" if ru else "More",size=10,fill=MUTED,anchor="end"))
    return svg(908,188,"".join(parts),"Contribution activity")


def render(data):
    OUT.mkdir(exist_ok=True)
    for ru,locale in ((True,"ru"),(False,"en")):
        (OUT/f"stats-{locale}.svg").write_text(stats_svg(data,ru),encoding="utf-8")
        (OUT/f"languages-{locale}.svg").write_text(languages_svg(data,ru),encoding="utf-8")
        (OUT/f"activity-{locale}.svg").write_text(activity_svg(data,ru),encoding="utf-8")
    (OUT/"snapshot.json").write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of",type=date.fromisoformat,default=datetime.now(timezone.utc).date())
    parser.add_argument("--snapshot",type=Path,help="Render a previously verified snapshot rather than fetching")
    parser.add_argument("--metadata",type=Path,help="Optional verified public metadata JSON from GitHub GraphQL")
    args=parser.parse_args()
    if args.snapshot:
        data=json.loads(args.snapshot.read_text(encoding="utf-8"))
    else:
        last=args.as_of;first=last-timedelta(days=364)
        days=collect_days(first,last)
        metrics=json.loads(args.metadata.read_text(encoding="utf-8")) if args.metadata else public_metrics()
        data={"account":ACCOUNT,"as_of":last.isoformat(),"days":days,**metrics}
    if data["account"]!=ACCOUNT or len(data["days"])!=365 or not data["language_bytes"]:
        raise ValueError("Incomplete or wrong profile data; refusing to publish")
    if any(v["level"] not in range(5) or v["count"]<0 for v in data["days"].values()):
        raise ValueError("Invalid contribution levels")
    render(data)
    print("Public statistics",data["as_of"],sum(x["count"] for x in data["days"].values()),streaks(data["days"]),data["public_repos"])


if __name__=="__main__":
    main()
