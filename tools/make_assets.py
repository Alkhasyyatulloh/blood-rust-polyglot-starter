#!/usr/bin/env python3
"""Generate original dark-panel visuals for the README (Pillow only)."""
import math, os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, "assets"); os.makedirs(ASSETS, exist_ok=True)
BG=(10,14,24); PANEL=(17,24,39); PANEL2=(23,32,51); LINE=(51,65,85)
TXT=(226,232,240); MUT=(148,163,184); RED=(248,113,113); ORANGE=(251,146,60)
TEAL=(45,212,191); BLUE=(96,165,250); GREEN=(74,222,128); AMBER=(251,191,36)

def font(sz, bold=False):
    names=["DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf","LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf"]
    for n in names:
        for d in ["/usr/share/fonts/truetype/dejavu/","/usr/share/fonts/truetype/liberation/"]:
            p=d+n
            if os.path.exists(p): return ImageFont.truetype(p,sz)
    return ImageFont.load_default()
def mono(sz,bold=False):
    for n in ["DejaVuSansMono-Bold.ttf" if bold else "DejaVuSansMono.ttf"]:
        p="/usr/share/fonts/truetype/dejavu/"+n
        if os.path.exists(p): return ImageFont.truetype(p,sz)
    return font(sz,bold)
def rr(d,box,r,fill=None,outline=None,w=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=w)
def grad(w,h,c1=BG,c2=(18,10,28)):
    im=Image.new("RGB",(w,h))
    for y in range(h):
        t=y/max(h-1,1); im.paste(tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)),(0,y,w,y+1))
    d=ImageDraw.Draw(im,"RGBA")
    for i in range(90):  # soft dots grid
        x=(i*173)%w; y=(i*97)%h; d.ellipse([x,y,x+3,y+3],fill=(96,165,250,28))
    return im
def chip(d,x,y,text,color):
    f=font(24,True); tw=d.textlength(text,font=f)
    rr(d,[x,y,x+tw+36,y+44],22,fill=(color[0],color[1],color[2],28),outline=color,w=2)
    d.text((x+18,y+8),text,font=f,fill=color); return x+tw+52
def window(d,box,title):
    rr(d,box,22,fill=PANEL,outline=LINE,w=2)
    x0,y0,x1,y1=box
    d.line([x0,y0+58,x1,y0+58],fill=LINE,width=2)
    for i,c in enumerate([RED,AMBER,GREEN]): d.ellipse([x0+24+i*34,y0+20,x0+42+i*34,y0+38],fill=c)
    d.text((x0+140,y0+15),title,font=mono(24),fill=MUT)

# ---------- banner ----------
im=grad(1600,640); d=ImageDraw.Draw(im,"RGBA")
rr(d,[56,56,1544,584],32,fill=(13,20,36,235),outline=LINE,w=2)
d.text((110,110),"BLOOD  +  RUST",font=font(96,True),fill=TXT)
d.text((112,226),"Polyglot Starter",font=font(64,True),fill=TEAL)
d.text((112,316),"One spec. Two languages.",font=font(34),fill=MUT)
d.text((112,356),"Identical output, cross-checked.",font=font(34),fill=MUT)
x=112
for t,c in [("Blood 0.0.29",RED),("Rust 1.101",ORANGE),("Tests 3+3",GREEN)]: x=chip(d,x,430,t,c)
window(d,[1050,120,1470,500],"terminal")
lines=[("$ blood run",MUT),("blood-pulse pages=22",TEAL),("score=849",TEAL),("$ cargo run",MUT),("blood-pulse pages=22",ORANGE),("score=849",ORANGE),("cross-check: MATCH",GREEN)]
y=205
for t,c in lines: d.text((1090,y),t,font=mono(27,True),fill=c); y+=42
im.save(os.path.join(ASSETS,"banner.png"))

# ---------- architecture ----------
im=grad(1600,900); d=ImageDraw.Draw(im,"RGBA")
d.text((80,56),"Architecture — one spec, two implementations",font=font(52,True),fill=TXT)
d.text((80,126),"page_count()  +  pulse_score()  →  identical report, diffed by script",font=font(30),fill=MUT)
boxes=[(90,300,470,620,"SHARED SPEC","page_count()\npulse_score()\ncap 1000",BLUE),
(615,210,985,470,"BLOOD","blood/main.blood\ncheck · lint · test · run\n3 inline tests",RED),
(615,530,985,790,"RUST","rust/src/main.rs\ncargo test · cargo run\n3 unit tests · std-only",ORANGE),
(1130,300,1510,620,"CROSS-CHECK","cross-check.sh\nrun both, diff\nMATCH or fail",GREEN)]
for x0,y0,x1,y1,t,body,c in boxes:
    rr(d,[x0,y0,x1,y1],26,fill=PANEL,outline=c,w=3)
    d.text((x0+36,y0+30),t,font=font(38,True),fill=c)
    yy=y0+100
    for ln in body.split("\n"): d.text((x0+36,yy),ln,font=mono(26),fill=TXT); yy+=46
for (x0,y0,x1,y1) in [(470,430,615,340),(470,490,615,660),(985,340,1130,430),(985,660,1130,490)]:
    d.line([x0,y0,x1,y1],fill=TEAL,width=5)
    d.polygon([(x1,y1),(x1-22,y1-10),(x1-22,y1+14)],fill=TEAL)
rr(d,[430,806,1170,868],31,fill=(45,212,191,30),outline=TEAL,w=2)
d.text((520,820),"blood-pulse pages=22 score=849",font=mono(32,True),fill=TEAL)
im.save(os.path.join(ASSETS,"architecture.png"))

# ---------- guide ----------
steps=[("1 · Install Blood","download install.sh\ninspect, then run it\nadd ~/.blood/bin\nblood --version",RED),
("2 · Install Rust","rustup.rs  (minimal profile)\ncargo --version   # 1.101.0\n\nstd-only twin,\nzero dependencies",ORANGE),
("3 · Run + cross-check","blood test + run\ncargo test + run\ncross-check.sh\n-> MATCH",GREEN)]
im=grad(1600,900); d=ImageDraw.Draw(im,"RGBA")
d.text((80,56),"Visual guide — from zero to MATCH in 3 steps",font=font(52,True),fill=TXT)
d.text((80,126),"Original panels (not screenshots). Inspect any installer before running it.",font=font(30),fill=MUT)
for i,(t,body,c) in enumerate(steps):
    x0=80+i*500; window(d,[x0,220,x0+460,760],t)
    d.text((x0+30,300),t,font=font(34,True),fill=c)
    yy=380
    for ln in body.split("\n"):
        d.text((x0+30,yy),ln,font=mono(24),fill=TXT if ln else MUT); yy+=48
rr(d,[330,796,1270,862],33,fill=(74,222,128,28),outline=GREEN,w=2)
d.text((430,810),"blood-pulse pages=22 score=849",font=mono(32,True),fill=GREEN)
im.save(os.path.join(ASSETS,"guide.png"))

# ---------- comparison visual ----------
im=grad(1600,760); d=ImageDraw.Draw(im,"RGBA")
d.text((80,50),"Blood vs Rust — at a glance",font=font(52,True),fill=TXT)
rows=[("Status","pre-alpha 0.0.29","stable 1.101"),("Ownership","checked, no lifetimes","borrow checker + lifetimes"),
("Effects","needs in signature","convention / types"),("Tests here","3 inline tests","3 unit tests"),("Output","pages=22 score=849","pages=22 score=849")]
rr(d,[80,150,1520,690],24,fill=PANEL,outline=LINE,w=2)
for j,(h,c) in enumerate([("",MUT),("BLOOD",RED),("RUST",ORANGE)]):
    d.text((120+j*470,178),h,font=font(34,True),fill=c)
y=250
for a,b,c in rows:
    d.line([100,y-18,1500,y-18],fill=LINE,width=1)
    d.text((120,y),a,font=font(30,True),fill=TXT); d.text((590,y),b,font=font(30),fill=MUT); d.text((1060,y),c,font=font(30),fill=MUT); y+=84
im.save(os.path.join(ASSETS,"comparison.png"))

# ---------- animated demo.gif 1000x525 ----------
frames=[]
seq=[("$ blood check",MUT),("ok · lint 0 findings",GREEN),("$ blood test",MUT),("3 passed / 0 failed",GREEN),
("$ blood run",MUT),("blood-pulse pages=22 score=849",RED),("$ cargo test",MUT),("3 passed / 0 failed",GREEN),
("$ cargo run",MUT),("blood-pulse pages=22 score=849",ORANGE),("$ ./scripts/cross-check.sh",MUT),("cross-check: MATCH",TEAL)]
for fi in range(48):
    im=grad(1000,525); d=ImageDraw.Draw(im,"RGBA")
    d.text((44,30),"BLOOD + RUST",font=font(44,True),fill=TXT)
    d.text((46,88),"one spec · two languages · identical output",font=font(24),fill=MUT)
    window(d,[44,140,956,478],"polyglot terminal")
    shown=min(len(seq), 1+fi//4)
    y=222
    for t,c in seq[max(0,shown-6):shown]:
        d.text((84,y),t,font=mono(27,True),fill=c); y+=40
    if fi%8<4: d.rectangle([84,y,100,y+30],fill=TEAL)
    # progress bar
    rr(d,[44,492,956,508],8,fill=PANEL2)
    rr(d,[44,492,44+int(912*fi/47),508],8,fill=TEAL)
    frames.append(im.convert("P",palette=Image.ADAPTIVE,colors=128))
frames[0].save(os.path.join(ROOT,"demo.gif"),save_all=True,append_images=frames[1:],duration=110,loop=0,optimize=True)
print("assets:",sorted(os.listdir(ASSETS)),"demo.gif",os.path.getsize(os.path.join(ROOT,"demo.gif")))
