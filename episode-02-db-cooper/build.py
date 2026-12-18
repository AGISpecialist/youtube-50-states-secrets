#!/usr/bin/env python3
import os, glob
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
BASE=os.path.expanduser('~/workspace/youtube-50-states-secrets/episode-02-db-cooper')
G=os.path.join(BASE,'graphics'); A=os.path.join(BASE,'assets'); os.makedirs(G,exist_ok=True)
W,H=1920,1080
BG=(10,14,24); CREAM=(246,239,226); GOLD=(232,176,75); AMBER=(255,190,90); GREY=(172,182,198); RED=(196,62,48); NAVY=(28,40,62)
BOLD='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'; REG='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'; SERIFB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def font(p,s): return ImageFont.truetype(p,s)
def canvas():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im,'RGBA')
    for i in range(140):
        x=(i*397)%W; y=(i*613)%H; r=1+(i%3)
        d.ellipse([x,y,x+r,y+r],fill=(255,210,130,80))
    d.rectangle([0,H-14,W,H],fill=GOLD); d.rectangle([0,0,W,10],fill=RED)
    return im,d
def center(d,t,y,f,fill=CREAM): d.text((W/2,y),t,font=f,fill=fill,anchor='ma')
def kicker(d,t,y=120):
    center(d,t,y,font(BOLD,42),GOLD); d.rectangle([W/2-80,y+70,W/2+80,y+76],fill=RED)
def save(im,n): im.save(os.path.join(G,n)); print(n)
def stat(name,kick,big,sub,size=220):
    im,d=canvas(); kicker(d,kick,145); center(d,big,325,font(BOLD,size),CREAM)
    y=325+size+65
    for line in sub.split('\n'): center(d,line,y,font(REG,54),GREY); y+=72
    save(im,name)

# Map WA/OR stylized
im,d=canvas(); kicker(d,'FLIGHT 305  ·  NOVEMBER 24, 1971',80)
# landmass polygon stylized PNW
pts=[(430,300),(560,240),(760,260),(980,230),(1250,260),(1480,300),(1500,520),(1420,760),(1180,830),(820,850),(520,800),(420,600)]
d.polygon(pts,fill=NAVY,outline=(130,150,180),width=5)
# Columbia river
d.line([(430,650),(700,620),(980,645),(1250,610),(1500,640)],fill=(90,150,210),width=10)
d.text((900,665),'COLUMBIA RIVER',font=font(BOLD,34),fill=(150,190,230),anchor='ma')
def city(x,y,name,sub,col=GOLD,dx=28,dy=-18):
    d.ellipse([x-15,y-15,x+15,y+15],fill=col,outline=CREAM,width=4)
    d.text((x+dx,y+dy),name,font=font(BOLD,52),fill=CREAM,anchor='la')
    if sub: d.text((x+dx,y+dy+62),sub,font=font(REG,36),fill=GREY,anchor='la')
sea=(760,360); jump=(700,560); por=(690,690); tena=(760,630)
# flight path
d.line([por,sea],fill=AMBER,width=6)
for t in [0.25,0.5,0.75]:
    x=por[0]+(sea[0]-por[0])*t; y=por[1]+(sea[1]-por[1])*t
    d.ellipse([x-8,y-8,x+8,y+8],fill=AMBER)
d.line([sea,(660,520),(700,560),(760,900)],fill=RED,width=6)
city(*sea,'SEATTLE','passengers released')
city(*por,'PORTLAND','ticket bought in cash',dx=-360)
for r,a in [(78,45),(52,75),(28,115)]:
    d.ellipse([jump[0]-r,jump[1]-r,jump[0]+r,jump[1]+r],fill=(196,62,48,a))
d.text((jump[0]+95,jump[1]-85),'THE JUMP',font=font(BOLD,56),fill=RED,anchor='la')
d.text((jump[0]+98,jump[1]-17),'SW Washington · after 8 PM',font=font(REG,36),fill=GREY,anchor='la')
city(*tena,'TENA BAR','1980 money find',col=(120,200,255),dx=300,dy=18)
d.text((760,925),'then south toward Reno — plane landed safely, Cooper gone',font=font(REG,42),fill=GREY,anchor='ma')
save(im,'g_map.png')

stat('g_date.png','THE DAY BEFORE THANKSGIVING','NOV 24, 1971','Northwest Orient Flight 305\nPortland to Seattle',175)
stat('g_ticket.png','ONE-WAY TICKET · CASH','“DAN COOPER”','the name he gave\nnot D.B. Cooper',185)
stat('g_demands.png','THE DEMANDS','$200,000','in twenty-dollar bills\nplus four parachutes',230)
stat('g_passengers.png','SEATTLE EXCHANGE','36','passengers released\ncrew kept aboard',300)
stat('g_jump.png','A LITTLE AFTER 8:00 PM','HE JUMPED','rear stairs open · cold rain\nsouthwestern Washington',205)
stat('g_norjak.png','FBI CASE NAME','NORJAK','Northwest hijacking\n800+ suspects considered by 1976',240)
stat('g_survive.png','DID HE SURVIVE?','UNKNOWN','unsteerable parachute · suit and dress shoes\nwooded country at night',205)
stat('g_tenabar.png','FEBRUARY 10, 1980','$5,800','rotting ransom bills found at Tena Bar\nserial numbers matched',230)
stat('g_missing.png','STILL MISSING','~$194,000','never found\nnever spent — as far as anyone can prove',215)
stat('g_name.png','THE NAME','NOT D.B.','he called himself Dan Cooper\n“D.B.” came from the press',230)
stat('g_2016.png','JULY 2016','45 YEARS','FBI redirected resources\nidentity still unproven',230)
stat('g_only.png','AMERICAN HISTORY','ONLY ONE','the only unsolved airline hijacking\nin U.S. history',245)

# timeline
im,d=canvas(); kicker(d,'D.B. COOPER TIMELINE',100)
ev=[('1971','Hijacking\nand jump'),('1976','800+ suspects\nconsidered'),('1980','$5,800 found\nat Tena Bar'),('2016','Active FBI\ninvestigation\nredirected'),('TODAY','Identity\nunproven')]
y=540; d.line([220,y,1700,y],fill=(130,150,180),width=6)
for i,(yr,lab) in enumerate(ev):
    x=330+i*320
    d.ellipse([x-18,y-18,x+18,y+18],fill=RED if i==0 else GOLD,outline=CREAM,width=4)
    d.text((x,y-135),yr,font=font(BOLD,62),fill=CREAM,anchor='ma')
    d.text((x,y+55),lab,font=font(REG,40),fill=GREY,anchor='ma',align='center')
save(im,'g_timeline.png')

# money bars
im,d=canvas(); kicker(d,'THE RANSOM',90)
d.rectangle([360,360,1560,470],fill=NAVY,outline=GREY,width=3)
d.rectangle([360,360,360+int(1200*5800/200000),470],fill=GOLD)
center(d,'$200,000 taken',500,font(BOLD,64),CREAM)
center(d,'only $5,800 ever recovered — 2.9%',610,font(BOLD,58),GOLD)
center(d,'10,000 twenty-dollar bills · serial numbers recorded',740,font(REG,46),GREY)
save(im,'g_money.png')

# title/end
im,d=canvas(); center(d,'50 STATES, 50 SECRETS',165,font(BOLD,46),GOLD)
center(d,'D.B. COOPER',320,font(SERIFB,185),CREAM)
center(d,'WASHINGTON',555,font(BOLD,86),AMBER)
center(d,'He jumped with $200,000 — and vanished',725,font(REG,58),GREY)
save(im,'g_title.png')
im,d=canvas(); center(d,'DID HE SURVIVE…',295,font(BOLD,118),CREAM)
center(d,'OR NOT?',445,font(BOLD,118),RED)
center(d,'Tell us your theory — and name the next state.',655,font(REG,54),GREY)
center(d,'50 STATES, 50 SECRETS',800,font(BOLD,48),GOLD)
save(im,'g_end.png')

# thumbnail from hero
hero=sorted(glob.glob(A+'/*hero-jump*.jpg'))[0]
im=Image.open(hero).convert('RGB')
im=im.resize((1280,int(1280*im.height/im.width)))
top=max(0,im.height//2-360); im=im.crop((0,top,1280,top+720))
im=ImageEnhance.Contrast(im).enhance(1.14); im=ImageEnhance.Color(im).enhance(1.12)
ov=Image.new('RGBA',(1280,720),(0,0,0,0)); od=ImageDraw.Draw(ov)
for yy in range(720):
    a=int(215*max(0,(yy-280)/440)); od.line([(0,yy),(1280,yy)],fill=(4,6,12,a))
    a2=int(120*max(0,(300-yy)/300)); od.line([(0,yy),(1280,yy)],fill=(4,6,12,a2))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
d=ImageDraw.Draw(im)
d.rounded_rectangle([44,40,520,116],radius=18,fill=RED)
d.text((72,54),'D.B. COOPER',font=font(BOLD,50),fill=CREAM)
for txt,yy,col in [('VANISHED',392,CREAM),('WITH $200K',504,GOLD)]:
    d.text((48,yy),txt,font=font(BOLD,116),fill=col,stroke_width=7,stroke_fill=(0,0,0))
im.save(os.path.join(BASE,'thumbnail.jpg'),quality=93); print('thumbnail.jpg')
