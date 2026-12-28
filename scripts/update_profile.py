"""Generate bilingual red/graphite profile assets from public GitHub data.

Run: python scripts/update_profile.py
Optional: set GITHUB_TOKEN (read-only public repository access) to avoid the
unauthenticated API limit. No credentials or private contribution data are saved.
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import re
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path

import profile_design as design

ACCOUNT = "DarkSwordman999"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "profile"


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
    projects = []
    for r in repos:
        if not r["fork"]:
            metrics = fetch(r["languages_url"], as_json=True)
            langs.update(metrics)
            projects.append({"name":r["name"],"topics":r.get("topics",[]),
                             "languages":list(metrics),"pushed_at":r["pushed_at"],
                             "archived":r["archived"]})
    return {"followers":user["followers"], "public_repos":len(repos), "stars":stars,
            "language_bytes":dict(langs.most_common()),"projects":projects}


def render(data):
    OUT.mkdir(exist_ok=True)
    (OUT/"banner-centered.svg").write_text(design.banner(),encoding="utf-8")
    (OUT/"typing.svg").write_text(design.typing(),encoding="utf-8")
    for ru,locale in ((True,"ru"),(False,"en")):
        (OUT/f"stats-{locale}.svg").write_text(design.stats(data,ru),encoding="utf-8")
        (OUT/f"languages-{locale}.svg").write_text(design.languages(data,ru),encoding="utf-8")
        (OUT/f"languages-all-{locale}.svg").write_text(design.languages(data,ru,True),encoding="utf-8")
        (OUT/f"snake-{locale}.svg").write_text(design.snake(data,ru),encoding="utf-8")
        (OUT/f"skills-{locale}.svg").write_text(design.graph(ru),encoding="utf-8")
        (OUT/f"stack-{locale}.svg").write_text(design.tech_stack(ru,OUT/"icons"),encoding="utf-8")
        (OUT/f"network-{locale}.svg").write_text(design.network(data,ru),encoding="utf-8")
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
    print("Public statistics",data["as_of"],sum(x["count"] for x in data["days"].values()),design.streaks(data["days"]),data["public_repos"])


if __name__=="__main__":
    main()
