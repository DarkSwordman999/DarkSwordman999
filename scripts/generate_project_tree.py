"""Build the bilingual terminal-style project index from the profile README tables."""
from __future__ import annotations

import html
import re
from collections import OrderedDict
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r'^\|\s*(?:\d+\s*\|\s*)?\[([^\]]+)\]\(https://github\.com/DarkSwordman999/([^/\s)]+)\)', re.I)
SUMMARY = re.compile(r'<summary>(.*?)</summary>')
CSS = """
.frame{fill:#07080a;stroke:#25262b;stroke-width:1.2}
.bar{fill:#101114;stroke:#25262b;stroke-width:1}
.panel{fill:#0c0d0f;stroke:#24252a;stroke-width:1}
.root{fill:#111216;stroke:#313238;stroke-width:1}
.red{fill:#ff414e}.muted{fill:#a1a1aa}.white{fill:#f4f4f5}
.title{font-family:Segoe UI,Arial,sans-serif;font-size:19px;font-weight:700}
.dir{font-family:Segoe UI,Arial,sans-serif;font-size:17px;font-weight:650;fill:#d8d9dc}
.leaf{font-family:Consolas,'Courier New',monospace;font-size:17px;fill:#f1f1f3}
.mono{font-family:Consolas,'Courier New',monospace;font-size:17px}
.small{font-family:Segoe UI,Arial,sans-serif;font-size:15px;fill:#a1a1aa}
.count{font-family:Consolas,monospace;font-size:14px;font-weight:700;fill:#ff5b64}
.branch{stroke:#52525b;stroke-width:1.3;stroke-linecap:round;stroke-linejoin:round;fill:none}
.folder{stroke:#ff414e;stroke-width:1.4;stroke-linecap:round;stroke-linejoin:round;fill:none}
"""
SHORT = {
    "Основа ВКР: системы поддержки принятия решений на машинном обучении": "ВКР · СППР на ML",
    "Анализ данных и прикладной ML": "Анализ данных и прикладной ML",
    "Enterprise ML & Application Architecture": "Enterprise ML & Architecture",
    "Курс Python от практика из Сбера — 8 лабораторных": "Курс Python · лабораторные 6–8",
    "ML-based decision support · thesis projects": "Thesis projects · decision support",
    "Python course taught by an industry practitioner": "Python course · labs 6–8",
    "Enterprise ML and application architecture": "Enterprise ML & Architecture",
}
NAMES = {"Кредитный скоринг": "CreditDSS · Кредитный скоринг", "ФлораПлан": "FloraPlan · ФлораПлан"}


def parse_readme(text):
    """Use actual nested details and level-3 groups; no hardcoded project list."""
    roots = OrderedDict()
    stack = []
    heading = ""
    seen = set()
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "<details>":
            stack.append("")
            if len(stack) == 1: heading = ""
            continue
        if stripped == "</details>":
            if stack: stack.pop()
            if not stack: heading = ""
            continue
        summary = SUMMARY.search(stripped)
        if summary and stack:
            stack[-1] = html.unescape(re.sub(r"<[^>]*>", "", summary.group(1))).strip()
            continue
        if stripped.startswith("### ") and stack:
            heading = html.unescape(re.sub(r"<[^>]*>", "", stripped[4:])).strip()
        match = ROW.match(stripped)
        if not match or not stack or not stack[0]:
            continue
        label,repo = match.groups()
        if repo in seen:
            continue
        seen.add(repo)
        group = stack[1] if len(stack)>1 and stack[1] else heading
        group = SHORT.get(group, group)
        roots.setdefault(stack[0], OrderedDict()).setdefault(group, []).append((NAMES.get(label,label),repo))
    return roots


def txt(x,y,text,cls="leaf",**kw):
    other=" ".join(f'{k.replace("_","-")}="{escape(str(v))}"' for k,v in kw.items())
    return f'<text x="{x}" y="{y}" class="{cls}" {other}>{escape(text)}</text>'


def folder(x,y):
    return f'<path class="folder" d="M{x} {y+1}v-10a2 2 0 0 1 2-2h6l3 3h7a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2h-16a2 2 0 0 1-2-2z"/>'


def fit_label(s, limit=38):
    return s if len(s)<=limit else s[:limit-1]+"…"


def section_height(groups):
    return 32 + sum((24 if group else 0)+23*len(rows) for group,rows in groups.items())+14


def render(roots, lang):
    ru=lang=="ru"
    # Preserve real navigation grouping while balancing the tree into two terminal columns.
    left=[];right=[]
    for name,groups in roots.items():
        name_cf=name.casefold()
        if "backend" in name_cf:
            right.append((name,groups))
        elif "data science" in name_cf or "enterprise" in name_cf or "desktop" in name_cf or "десктоп" in name_cf:
            left.append((name,groups))
        else:
            (left if sum(section_height(g) for _,g in left)<=sum(section_height(g) for _,g in right) else right).append((name,groups))
    if not right and len(left)>1: right.append(left.pop())
    h=max(sum(section_height(g) for _,g in left),sum(section_height(g) for _,g in right))+82
    total=sum(len(rows) for groups in roots.values() for rows in groups.values())
    title="Карта проектов" if ru else "Project directory"
    desc="; ".join(name+": "+", ".join(label for rows in groups.values() for label,_ in rows) for name,groups in roots.items())
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img" aria-labelledby="title description">',
         f'<title id="title">{escape(title)}</title><desc id="description">{escape(desc)}</desc>',
         f'<style>{CSS}</style><rect class="frame" x="1" y="1" width="958" height="{h-2}" rx="14"/>',
         '<rect class="bar" x="1" y="1" width="958" height="46" rx="14"/><path d="M1 47h958" stroke="#25262b"/>',
         '<circle cx="23" cy="24" r="4.3" fill="#ff303d"/><circle cx="39" cy="24" r="4.3" fill="#783039"/><circle cx="55" cy="24" r="4.3" fill="#383940"/>',
         txt(78,30,"$ tree -L 3 ./portfolio","mono white"),
         txt(936,30,f"{total} "+("проектов" if ru else "projects"),"small",text_anchor="end"),
         '<path d="M20 61h26" stroke="#ff303d" stroke-width="2.4" stroke-linecap="round"/>',
         txt(58,68,title,"title white")]
    for col,sections in enumerate((left,right)):
        x=24+col*464
        y=82
        for name,groups in sections:
            count=sum(len(r) for r in groups.values())
            out.append(f'<rect class="root" x="{x}" y="{y}" width="448" height="32" rx="6"/>')
            out.append(f'<rect x="{x+1}" y="{y+1}" width="3" height="30" rx="1.5" fill="#ff303d"/>')
            out.append(folder(x+14,y+19))
            out.append(txt(x+45,y+22,fit_label(SHORT.get(name,name),34),"title white"))
            out.append(txt(x+434,y+21,f"{count:02d}","count",text_anchor="end"))
            root_y=y+32;group_y=root_y+15
            endpoints=[]
            for group,rows in groups.items():
                if group:
                    endpoints.append(group_y-5)
                    out.append(f'<path class="branch" d="M{x+25} {group_y-5}h16"/>')
                    out.append(folder(x+45,group_y-2))
                    out.append(txt(x+72,group_y+1,fit_label(group,37),"dir"))
                    group_y+=24
                    leaf_start=x+58
                else:
                    leaf_start=x+25
                ys=[]
                for label,_ in rows:
                    cy=group_y-5;ys.append(cy)
                    out.append(f'<path class="branch" d="M{leaf_start} {cy}h16"/>')
                    out.append(f'<circle cx="{leaf_start+21}" cy="{cy}" r="2.2" fill="#ff414e"/>')
                    out.append(txt(leaf_start+31,group_y+1,fit_label(label,38),"leaf"))
                    group_y+=23
                if ys:
                    out.append(f'<path class="branch" d="M{leaf_start} {ys[0]-13}V{ys[-1]}"/>')
                    if not group:endpoints.extend(ys)
            if endpoints:
                out.append(f'<path class="branch" d="M{x+25} {root_y}V{endpoints[-1]}"/>')
            y+=section_height(groups)
    out.append(f'<path d="M24 {h-12}h912" stroke="#24252a"/>')
    out.append('</svg>\n')
    return "\n".join(out)


def main():
    for lang,filename in (("ru","README.md"),("en","README.en.md")):
        roots=parse_readme((ROOT/filename).read_text(encoding="utf-8"))
        if not roots: raise ValueError(f"No project tables in {filename}")
        (ROOT/"profile"/f"project-tree-{lang}.svg").write_text(render(roots,lang),encoding="utf-8")
        print(lang,sum(len(rows) for groups in roots.values() for rows in groups.values()),"projects")


if __name__=="__main__":
    main()
