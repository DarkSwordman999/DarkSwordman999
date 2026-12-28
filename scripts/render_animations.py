"""Render original profile animations from the saved public calendar (Pillow)."""
from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from update_profile import BG, BORDER, LEVELS, OUT, positions

RED = "#f07575"
BRIGHT = "#ffb3aa"
WHITE = "#f0f3f6"
GRAY = "#a3a9b5"


def font(name,size):
    candidates = [Path("/usr/share/fonts/truetype/dejavu")/name,
                  Path("C:/Windows/Fonts")/("consola.ttf" if "Mono" in name else "arial.ttf")]
    for p in candidates:
        if p.exists():
            return ImageFont.truetype(str(p),size)
    return ImageFont.truetype(name,size)


def typing(ru):
    phrases = (
        ["От данных к работающим системам","Backend · Data Engineering · Applied ML","Надёжность проверяется тестами"]
        if ru else
        ["From data to working systems","Backend · Data Engineering · Applied ML","Reliability is proven by tests"]
    )
    w,h=908,100
    mono=font("DejaVuSansMono.ttf",25)
    small=font("DejaVuSans.ttf",12)
    frames=[];durations=[]
    def frame(s, phrase, cursor=True):
        im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im)
        d.rounded_rectangle((1,1,w-2,h-2),radius=13,fill=BG,outline=BORDER,width=1)
        d.rounded_rectangle((20,20,25,80),radius=3,fill=RED)
        d.text((43,25),"DARKSWORDMAN999  /  ENGINEERING",font=small,fill=GRAY)
        d.text((43,48),">",font=mono,fill=RED)
        d.text((70,48),s,font=mono,fill=BRIGHT)
        if cursor:
            x=70+int(d.textlength(s,font=mono))+4
            d.rectangle((x,51,x+2,76),fill=RED)
        # 3 understated progress indicators, not a decorative count.
        for j in range(len(phrases)):
            x=w-68+j*15
            d.rounded_rectangle((x,34,x+8,42),radius=2,fill=RED if j==phrase else "#3a2326")
        return im
    for i,phrase in enumerate(phrases):
        for j in range(1,len(phrase)+1):
            frames.append(frame(phrase[:j],i))
            durations.append(48)
        frames.extend([frame(phrase,i,False),frame(phrase,i,True),frame(phrase,i,False)])
        durations.extend([450,450,700])
        for j in range(len(phrase)-2,-1,-3):
            frames.append(frame(phrase[:j],i))
            durations.append(34)
    dest=OUT/f"typing-{'ru' if ru else 'en'}.gif"
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=2)
    print(dest.name, len(frames),sum(durations))


def snake(data):
    days=data["days"]; pos=positions(days); values={xy:days[day]["level"] for day,xy in pos.items()}
    active={xy for xy,v in values.items() if v}
    max_col=max(c for c,r in pos.values())
    path=[]
    # Original continuous path following all 7 rows across the 53-week calendar.
    for r in range(7):
        cols=range(max_col+1) if r%2==0 else range(max_col,-1,-1)
        path.extend((c,r) for c in cols)
    w,h=908,174
    label=font("DejaVuSans.ttf",16);small=font("DejaVuSans.ttf",11)
    frames=[]; durations=[]
    def draw(index):
        im=Image.new("RGB",(w,h),BG);d=ImageDraw.Draw(im)
        d.rounded_rectangle((1,1,w-2,h-2),radius=12,fill=BG,outline=BORDER)
        d.text((20,13),"GitHub · Contribution snake",font=label,fill=WHITE)
        d.text((w-177,17),data["as_of"]+" · 365 days",font=small,fill=GRAY)
        visited=set(path[:index+1])
        for c,r in values:
            x=34+16*c;y=43+15*r
            color=LEVELS[values[(c,r)]] if (c,r) not in visited else "#20252c"
            d.rounded_rectangle((x,y,x+12,y+12),radius=2,fill=color)
        if index>=0:
            body=path[max(0,index-8):index+1]
            for j,(c,r) in enumerate(body):
                x=34+16*c;y=43+15*r
                shade=["#4b1b20","#70242b","#962f39","#ba404a","#dc535c",RED][min(5,j)]
                d.rounded_rectangle((x-1,y-1,x+13,y+13),radius=4,fill=shade)
            c,r=body[-1];x=34+16*c;y=43+15*r
            d.rounded_rectangle((x-1,y-1,x+13,y+13),radius=4,fill=BRIGHT)
            d.ellipse((x+3,y+3,x+5,y+5),fill=BG);d.ellipse((x+8,y+3,x+10,y+5),fill=BG)
        d.rounded_rectangle((34,154,874,160),radius=3,fill="#302025")
        fill=round(840*len(visited & active)/max(1,len(active)))
        if fill:
            d.rounded_rectangle((34,154,34+fill,160),radius=3,fill=RED)
        return im
    frames.append(draw(-1));durations.append(700)
    for i in range(0,len(path),2):
        frames.append(draw(i));durations.append(55)
    frames.append(draw(len(path)-1));durations.append(900)
    dest=OUT/"contribution-snake.gif"
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=durations,loop=0,optimize=True,disposal=2)
    print(dest.name,len(frames),sum(durations))


if __name__=="__main__":
    typing(True)
    typing(False)
    snake(json.loads((OUT/"snapshot.json").read_text(encoding="utf-8")))
