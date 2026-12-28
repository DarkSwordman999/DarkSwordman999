"""Original, dependency-free SVG design for the public GitHub profile."""
from __future__ import annotations

import html
import math
from datetime import date, timedelta

BG = "#090909"
PANEL = "#101010"
BORDER = "#292929"
TEXT = "#f4f4f4"
MUTED = "#a8a8a8"
ACCENT = "#ff2929"
LEVELS = ["#202020", "#481010", "#8d1515", "#ce1a1a", "#ff2929"]
LANG_COLORS = ["#ff2525", "#bc1b1b", "#f25c37", "#8a2525", "#b4b4b4", "#939393", "#4c4c4c"]
MONO = "'JetBrains Mono',Consolas,'Courier New',monospace"


def esc(s):
    return html.escape(str(s), quote=True)


def txt(x, y, value, size=14, color=TEXT, weight=500, anchor="start", mono=False):
    family = MONO if mono else "system-ui,Segoe UI,Arial,sans-serif"
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" fill="{color}" font-weight="{weight}">{esc(value)}</text>'


def box(x, y, w, h, radius=12, fill=PANEL, stroke=BORDER):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


def svg(w, h, body, title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{esc(title)}</title>{body}</svg>\n'


def banner():
    body = [box(.5,.5,907,159,16,BG,BORDER),
            '<defs><linearGradient id="redline"><stop stop-color="#ff2929"/><stop offset="1" stop-color="#ff2929" stop-opacity="0"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#1b1b1b" stroke-width="1"/></pattern></defs>',
            '<rect x="1" y="1" width="906" height="158" rx="15" fill="url(#grid)" opacity=".55"/>',
            '<path d="M 28 30 H 124 M 28 30 V 65 M 880 130 H 784 M 880 130 V 95" stroke="#a51e1e" fill="none" stroke-width="2"/>',
            '<path d="M28 148 H880" stroke="url(#redline)" stroke-width="2"/>',
            '<g transform="translate(95 61)" fill="none" stroke="#ff2929" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M0 22 L24 0 42 17 18 42Z"/><path d="M8 26L26 8M25 35L34 26"/><circle cx="21" cy="21" r="31" opacity=".22"/></g>',
            txt(163,48,"SOFTWARE ENGINEERING  /  PORTFOLIO",11,MUTED,600,mono=True),
            txt(160,94,"DarkSwordman999",43,TEXT,750),
            txt(163,122,"BACKEND  ·  DATABASES  ·  APPLIED ML",14,ACCENT,600,mono=True),
            '<circle cx="856" cy="32" r="4" fill="#ff2929"/>']
    return svg(908,160,"".join(body),"DarkSwordman999 — software engineering portfolio")


def typing():
    lines = ["Build systems that make data useful.",
             "Design databases that hold up under load.",
             "Turn models into practical decisions.",
             "Measure. Test. Improve."]
    period=18
    defs=[]; body=[]; css=[]
    for i,line in enumerate(lines):
        n=len(line); width=n*12
        x=(908-width)/2
        # Each line occupies one quarter; the text is revealed in typographic steps.
        a=i*25; b=a+10; c=a+20; d=a+24
        css.append(f'@keyframes t{i}{{0%,{a}%{{width:0;opacity:0}}{a+.01}%{{width:0;opacity:1}}{b}%{{width:{width}px;opacity:1}}{c}%{{width:{width}px;opacity:1}}{d}%{{width:0;opacity:1}}{d+.01}%,100%{{width:0;opacity:0}}}}')
        css.append(f'@keyframes v{i}{{0%,{a}%{{opacity:0}}{a+.01}%,{d}%{{opacity:1}}{d+.01}%,100%{{opacity:0}}}}')
        defs.append(f'<clipPath id="clip{i}"><rect x="{x}" y="0" width="{width if i==0 else 0}" height="45" class="clip{i}"/></clipPath>')
        css.append(f'.clip{i}{{animation:t{i} {period}s steps({n},end) infinite}}.line{i}{{opacity:{1 if i==0 else 0};animation:v{i} {period}s linear infinite}}')
        body.append(f'<g class="line{i}" clip-path="url(#clip{i})">{txt(x,29,line,20,ACCENT,600,mono=True)}</g>')
    return svg(908,48,'<style>'+''.join(css)+'@media(prefers-reduced-motion:reduce){.clip0{animation:none;width:650px}.line0{animation:none;opacity:1}.line1,.line2,.line3{display:none}}</style><defs>'+''.join(defs)+'</defs>'+''.join(body),"Build systems that make data useful. Design databases that hold up under load. Turn models into practical decisions. Measure. Test. Improve.")


def streaks(days):
    longest=current=run=0
    for v in days.values():
        run=run+1 if v["count"] else 0
        longest=max(longest,run)
    values=list(days.values())
    if values and values[-1]["count"]==0: values.pop()
    for v in reversed(values):
        if not v["count"]: break
        current+=1
    return current,longest


def stats(data, ru):
    d=data["days"]; current,longest=streaks(d); total=sum(v["count"] for v in d.values())
    labels = ["Вкладов за год","Текущая серия","Рекордная серия","Репозитории","Звёзды","Подписчики"] if ru else ["Contributions · 365 days","Current streak","Longest streak","Repositories","Stars","Followers"]
    body=[box(.5,.5,907,196,14,BG), txt(24,33,"GitHub  /  "+"Активность" if ru else "GitHub  /  Activity",17,TEXT,700),
          txt(884,33,data["as_of"],11,MUTED,500,"end",True),
          '<path d="M24 50H884M315 66V126M593 66V126M24 142H884" stroke="#303030" fill="none"/>']
    for i,(v,x) in enumerate(zip((total,current,longest),(168,454,740))):
        if i==1:
            body.extend([f'<circle cx="{x}" cy="90" r="34" fill="none" stroke="#391010" stroke-width="3"/>',
                         f'<circle cx="{x}" cy="90" r="34" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-linecap="round" stroke-dasharray="{213.6*min(current/max(longest,1),1):.2f} 213.6" transform="rotate(-90 {x} 90)"/>'])
        body.extend([txt(x,101,f"{v:,}",32,ACCENT,750,"middle",True),txt(x,132,labels[i],13,MUTED,600,"middle")])
    for j,(v,x) in enumerate(zip((data["public_repos"],data["stars"],data["followers"]),(168,454,740))):
        body.extend([txt(x-24,172,v,20,TEXT,700,"end",True),txt(x-13,172,labels[j+3],13,MUTED,500)])
    return svg(908,197,"".join(body),"GitHub statistics")


def languages(data,ru,all_languages=False):
    langs=sorted(data["language_bytes"].items(),key=lambda z:-z[1])
    total=sum(n for _,n in langs)
    shown=langs if all_languages else langs[:5]+([("Другие" if ru else "Other",sum(n for _,n in langs[5:]))] if len(langs)>5 else [])
    rows=math.ceil(len(shown)/3); h=98+rows*36
    body=[box(.5,.5,907,h-1,13,BG),
          txt(24,33,("Все языки" if ru else "All repository languages") if all_languages else ("Языки репозиториев" if ru else "Repository languages"),17,TEXT,700),
          txt(884,33,"доля байтов кода" if ru else "share of code bytes",11,MUTED,500,"end")]
    x=24
    for i,(name,n) in enumerate(shown):
        w=860*n/total
        body.append(f'<rect x="{x:.4f}" y="50" width="{w:.4f}" height="12" fill="{LANG_COLORS[i%len(LANG_COLORS)]}"/>')
        x+=w
    for i,(name,n) in enumerate(shown):
        col=i%3; row=i//3; x=24+col*290; y=88+row*36
        body.append(f'<rect x="{x}" y="{y-11}" width="9" height="9" rx="2" fill="{LANG_COLORS[i%len(LANG_COLORS)]}"/>')
        body.append(txt(x+17,y,name,14,TEXT,600))
        body.append(txt(x+249,y,f"{100*n/total:.2f}%",13,MUTED,500,"end",True))
    return svg(908,h,"".join(body),"Repository languages")


def snake(data,ru):
    days=data["days"]; start=date.fromisoformat(next(iter(days)))
    start-=timedelta(days=(start.weekday()+1)%7)
    positions={d:((date.fromisoformat(d)-start).days//7,(date.fromisoformat(d)-start).days%7) for d in days}
    # A continuous adjacent-cell path goes down alternate weeks and traverses the actual interval.
    x0=37;y0=59;dx=15.8;dy=15
    cells=sorted(positions.items(),key=lambda p:(p[1][0],p[1][1] if p[1][0]%2==0 else -p[1][1]))
    coords=[(x0+c*dx+5.5,y0+r*dy+5.5) for _,(c,r) in cells]
    path="M"+" L".join(f"{x:.2f} {y:.2f}" for x,y in coords)
    total=sum(v["count"] for v in days.values())
    body=[box(.5,.5,907,188,13,BG),txt(24,32,"GitHub / 365 дней" if ru else "GitHub / 365 days",17,TEXT,700),
          txt(884,32,f"{total:,} "+("вкладов / 365 дней" if ru else "contributions / 365 days"),12,MUTED,500,"end",True)]
    rules=['@keyframes crawl{0%{stroke-dashoffset:24}100%{stroke-dashoffset:-1000}}',
           '.snake{animation:crawl 24s linear infinite}',
           '@media(prefers-reduced-motion:reduce){.snake{animation:none;stroke-dashoffset:-450}.cell{animation:none!important}}']
    # Cells with contributions dim when the snake reaches them, then restore for the next round.
    distance=[0.0]
    for (x1,y1),(x2,y2) in zip(coords,coords[1:]):
        distance.append(distance[-1]+math.hypot(x2-x1,y2-y1))
    progress={day:distance[i]/max(distance[-1],1)*94 for i,(day,_) in enumerate(cells)}
    for i,(d,(c,r)) in enumerate(positions.items()):
        v=days[d];x=x0+c*dx;y=y0+r*dy
        cls=''
        if v["level"]:
            step=max(.01,progress[d])
            rules.append("@keyframes eat%d{0%%,%.3f%%{fill:%s}%.3f%%,96%%{fill:#202020}100%%{fill:%s}}" % (i,step,LEVELS[v["level"]],step+.4,LEVELS[v["level"]]))
            rules.append(f'.eat{i}{{animation:eat{i} 24s linear infinite}}')
            cls=f' class="cell eat{i}"'
        body.append(f'<rect{cls} x="{x:.2f}" y="{y}" width="11" height="11" rx="2" fill="{LEVELS[v["level"]]}"><title>{d}: {v["count"]}</title></rect>')
    body.insert(1,'<style>'+''.join(rules)+'</style>')
    body.extend([f'<path d="{path}" pathLength="1000" class="snake" fill="none" stroke="#ff2929" stroke-width="7" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="23 1000" stroke-dashoffset="24"/>',
                 txt(25,175,next(iter(days))+" — "+next(reversed(days)),10,MUTED,500,mono=True),
                 txt(748,175,"меньше" if ru else "less",10,MUTED,500,"end")])
    for i,color in enumerate(LEVELS):body.append(f'<rect x="{756+i*13}" y="166" width="10" height="10" rx="2" fill="{color}"/>')
    body.append(txt(884,175,"больше" if ru else "more",10,MUTED,500,"end"))
    return svg(908,189,"".join(body),"Animated contribution calendar")


def graph(ru):
    labels=[("Backend","Python · FastAPI · Django","API · React · TypeScript"),
            ("Data engineering","PostgreSQL · SQL Server","ETL · SQL · SQLite"),
            ("Applied ML","Risk · Forecasting · LoRA","pandas · scikit-learn"),
            ("Desktop","C++17 · WinAPI","Native Windows apps"),
            ("Enterprise","1C:Enterprise · BSL","ERP · Business rules"),
            ("Delivery","Docker · GitHub Actions","Tests · CI/CD")]
    if ru:
        labels=[("Backend","Python · FastAPI · Django","API · React · TypeScript"),
                ("Data Engineering","PostgreSQL · SQL Server","ETL · SQL · SQLite"),
                ("Прикладной ML","Скоринг · прогноз · LoRA","pandas · scikit-learn"),
                ("Desktop","C++17 · WinAPI","Нативные приложения"),
                ("Enterprise","1С:Предприятие · BSL","ERP · бизнес-логика"),
                ("Инфраструктура","Docker · GitHub Actions","Тесты · CI/CD")]
    body=[box(.5,.5,907,303,14,BG),txt(24,33,"Инженерный стек" if ru else "Engineering map",17,TEXT,700)]
    # Three consistently aligned domains per side, connected to a single center.
    for i in range(6):
        x=24 if i<3 else 608;y=51+(i%3)*78
        left=i<3
        a=x+252 if left else x;b=374 if left else 534
        body.append(f'<path d="M{a} {y+30} C{(a+b)/2} {y+30} {(a+b)/2} 162 {b} 162" fill="none" stroke="#782222" stroke-width="1.8"/>')
    body.extend([box(374,123,160,79,16,"#1b0c0c","#ff2929"),txt(454,154,"SOFTWARE",17,TEXT,750,"middle",True),txt(454,178,"ENGINEERING",15,ACCENT,650,"middle",True)])
    for i,(title,l1,l2) in enumerate(labels):
        x=24 if i<3 else 608;y=51+(i%3)*78
        body.extend([box(x,y,276,66,9,"#141414","#363636"),
                     f'<rect x="{x+1}" y="{y+10}" width="3" height="46" rx="1.5" fill="#ff2929"/>',
                     txt(x+15,y+20,title,15,TEXT,700),txt(x+15,y+38,l1,12,MUTED,500),txt(x+15,y+55,l2,12,MUTED,500)])
    return svg(908,304,"".join(body),"Engineering map")


def tech_stack(ru, icon_dir):
    from xml.etree import ElementTree as ET
    entries=[("python","Python"),("fastapi","FastAPI"),("django","Django"),("postgresql","PostgreSQL"),
             ("react","React"),("typescript","TypeScript"),("scikitlearn","scikit-learn"),("cplusplus","C++ / WinAPI"),
             ("sqlite","SQLite"),("1c","1C:Enterprise"),("docker","Docker"),("githubactions","GitHub Actions"),
             ("git","Git")]
    body=[box(.5,.5,907,256,14,BG),txt(24,33,"Основной стек" if ru else "Core technologies",17,TEXT,700)]
    for i,(slug,label) in enumerate(entries):
        x=24+(i%5)*174; y=48+(i//5)*65
        body.append(box(x,y,164,54,10,"#141414","#2e2e2e"))
        if slug == "1c":
            body.append(txt(x+13,y+33,"1C",17,ACCENT,750,mono=True))
        else:
            icon=ET.parse(icon_dir/(slug+".svg")).getroot()
            paths=[node.attrib["d"] for node in icon.iter() if node.tag.endswith("path") and "d" in node.attrib]
            for d in paths:
                body.append(f'<path d="{esc(d)}" transform="translate({x+13} {y+15}) scale(1)" fill="{ACCENT}"/>')
        body.append(txt(x+48,y+33,label,13,TEXT,600))
    return svg(908,257,"".join(body),"Core technologies")
