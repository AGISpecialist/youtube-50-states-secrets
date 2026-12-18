#!/usr/bin/env python3
import os, re, subprocess, json, math, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

BASE = os.path.expanduser('~/workspace/youtube-50-states-secrets/episode-01-centralia')
G = os.path.join(BASE, 'graphics'); A = os.path.join(BASE, 'assets')
os.makedirs(G, exist_ok=True)
W,H = 1920,1080
BG=(13,16,22); CREAM=(245,238,226); ORANGE=(255,106,0); AMBER=(255,176,66); GREY=(170,178,190); RED=(220,60,40)
BOLD='/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf'
REG='/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf'
SERIFB='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def font(p,s): return ImageFont.truetype(p,s)
def canvas():
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im,'RGBA')
    # subtle vignette bands + ember dots
    for i in range(90):
        x=(i*373)%W; y=(i*619)%H; r=1+(i%3)
        d.ellipse([x,y,x+r,y+r],fill=(255,120,30,70))
    d.rectangle([0,H-14,W,H],fill=ORANGE)
    return im,d
def center(d,text,y,f,fill=CREAM,spacing=0):
    d.text((W/2,y),text,font=f,fill=fill,anchor='ma')
def kicker(d,text,y=120):
    center(d,text,y,font(BOLD,40),ORANGE)
    d.rectangle([W/2-70,y+66,W/2+70,y+72],fill=ORANGE)
def save(im,name): im.save(os.path.join(G,name)); print(name)
def stat_card(name,kick,big,sub,bigsize=230):
    im,d=canvas(); kicker(d,kick,150)
    center(d,big,330,font(BOLD,bigsize),CREAM)
    y=330+bigsize+70
    for line in sub.split('\n'):
        center(d,line,y,font(REG,54),GREY); y+=72
    save(im,name)

# --- Map card: stylized Pennsylvania outline ---
im,d=canvas(); kicker(d,'PENNSYLVANIA, USA',90)
# PA polygon (stylized, approx proportions; Lake Erie notch NW, Delaware river E)
pts=[(0.06,0.30),(0.10,0.16),(0.20,0.13),(0.30,0.15),(0.86,0.15),(0.90,0.22),(0.94,0.38),(0.93,0.55),(0.97,0.72),(0.94,0.86),(0.86,0.90),(0.55,0.88),(0.30,0.88),(0.06,0.88)]
box=(260,250,1660,900)
poly=[(box[0]+x*(box[2]-box[0]), box[1]+y*(box[3]-box[1])) for x,y in pts]
d.polygon(poly,fill=(34,42,56),outline=(120,135,160),width=5)
# coal region shading east-central
d.ellipse([1050,430,1450,720],fill=(255,106,0,55))
cx,cy=1245,575
for r,a in [(70,40),(45,70),(24,110)]:
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(255,106,0,a))
d.ellipse([cx-13,cy-13,cx+13,cy+13],fill=ORANGE,outline=CREAM,width=4)
d.line([cx,cy,cx+150,cy-170],fill=CREAM,width=4)
d.text((cx+165,cy-225),'CENTRALIA',font=font(BOLD,62),fill=CREAM,anchor='la')
d.text((cx+168,cy-145),'Columbia County',font=font(REG,40),fill=GREY,anchor='la')
center(d,'Anthracite coal region',930,font(REG,46),GREY)
save(im,'g_map.png')

stat_card('g_stat_peak.png','A COAL TOWN','2,761','people at its peak in 1890\nabout 1,100 remained by 1962')
stat_card('g_date1962.png','FIRST REPORTED','MAY 27, 1962','just before Memorial Day\nin an abandoned strip-mine pit',170)
stat_card('g_origin.png','HOW DID IT START?','STILL DEBATED','Most accepted account: a trash fire reached\nthe coal workings below the pit',165)
stat_card('g_attempts.png','1962 – 1978','$3.3 MILLION','spent trying to control the fire\nwith limited results',190)
stat_card('g_danger.png','THE DANGER REACHES HOMES','CO GAS','carbon monoxide seeping into houses\nground subsiding beneath the town',210)
stat_card('g_sinkhole.png','FEBRUARY 14, 1981','150 FEET','the depth of the sinkhole that\nopened beneath a 12-year-old boy',210)
stat_card('g_holdout.png','2020 CENSUS','5 PEOPLE','the least-populated municipality\nin Pennsylvania',230)
stat_card('g_route61.png','PENNSYLVANIA ROUTE 61','CLOSED','the abandoned “Graffiti Highway” stretch\nwas buried under dirt in April 2020',215)
stat_card('g_250.png','HOW LONG COULD IT BURN?','~250 YEARS','an estimate — not a certainty\nthe fire is still monitored today',200)

# choice card $663M vs $42M
im,d=canvas(); kicker(d,'THE IMPOSSIBLE CHOICE',110)
d.text((480,330),'$663M',font=font(BOLD,190),fill=RED,anchor='ma')
d.text((480,560),'estimated cost\nto extinguish the fire',font=font(REG,50),fill=GREY,anchor='ma',align='center')
d.text((W/2,400),'VS',font=font(BOLD,90),fill=ORANGE,anchor='ma')
d.text((1440,330),'$42M',font=font(BOLD,190),fill=AMBER,anchor='ma')
d.text((1440,560),'Congress appropriated\nto relocate residents',font=font(REG,50),fill=GREY,anchor='ma',align='center')
center(d,'545 homes and businesses acquired, 1985–1991',830,font(BOLD,52),CREAM)
save(im,'g_choice.png')

# population chart
im,d=canvas(); kicker(d,'A TOWN EMPTIED',90)
data=[('1890',2761),('1962',1100),('1980',1017),('1990',63),('2020',5)]
base_y=880; maxh=560; x0=330; bw=190; gap=90
for i,(yr,val) in enumerate(data):
    x=x0+i*(bw+gap); h=max(8,int(maxh*val/2761))
    col=ORANGE if i==len(data)-1 else (90,110,140)
    d.rectangle([x,base_y-h,x+bw,base_y],fill=col)
    d.text((x+bw/2,base_y-h-70),f'{val:,}',font=font(BOLD,54),fill=CREAM,anchor='ma')
    d.text((x+bw/2,base_y+25),yr,font=font(BOLD,48),fill=GREY,anchor='ma')
d.line([240,base_y,1720,base_y],fill=GREY,width=4)
center(d,'Centralia population',950,font(REG,44),GREY)
save(im,'g_population.png')

# timeline
im,d=canvas(); kicker(d,'CENTRALIA TIMELINE',100)
events=[('1962','Fire first\nreported'),('1981','Sinkhole\nnearly kills\n12-year-old'),('1984','Buyout\napproved'),('1992','Condemnation\nbegins'),('2002','ZIP code\nwithdrawn'),('2013','May stay\nfor life'),('2020','5 residents\ncounted')]
y=540; d.line([180,y,1740,y],fill=(120,135,160),width=6)
for i,(yr,lab) in enumerate(events):
    x=240+i*240
    d.ellipse([x-17,y-17,x+17,y+17],fill=ORANGE,outline=CREAM,width=4)
    d.text((x,y-130),yr,font=font(BOLD,58),fill=CREAM,anchor='ma')
    d.text((x,y+55),lab,font=font(REG,38),fill=GREY,anchor='ma',align='center')
save(im,'g_timeline.png')

# title + end cards over dark bg
im,d=canvas()
center(d,'50 STATES, 50 SECRETS',170,font(BOLD,46),ORANGE)
center(d,'CENTRALIA',330,font(SERIFB,190),CREAM)
center(d,'PENNSYLVANIA',560,font(BOLD,84),AMBER)
center(d,'Burning underground since 1962',720,font(REG,58),GREY)
save(im,'g_title.png')

im,d=canvas()
center(d,'WOULD YOU STAY…',300,font(BOLD,120),CREAM)
center(d,'OR LEAVE?',450,font(BOLD,120),ORANGE)
center(d,'Tell us in the comments — and name the next state.',660,font(REG,54),GREY)
center(d,'50 STATES, 50 SECRETS',800,font(BOLD,48),AMBER)
save(im,'g_end.png')

# --- Thumbnail 1280x720 from hero image ---
hero=[f for f in os.listdir(A) if 'hero-street' in f and f.endswith('.jpg')][0]
im=Image.open(os.path.join(A,hero)).convert('RGB')
im=im.resize((1280,int(1280*im.height/im.width)))
im=im.crop((0,im.height//2-360,1280,im.height//2+360))
im=ImageEnhance.Contrast(im).enhance(1.12); im=ImageEnhance.Color(im).enhance(1.15)
ov=Image.new('RGBA',(1280,720),(0,0,0,0)); od=ImageDraw.Draw(ov)
for yy in range(720):
    a=int(200*max(0,(yy-300)/420))
    od.line([(0,yy),(1280,yy)],fill=(5,5,10,a))
im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
d=ImageDraw.Draw(im)
d.rounded_rectangle([48,44,470,118],radius=18,fill=ORANGE)
d.text((76,58),'CENTRALIA, PA',font=font(BOLD,46),fill=(15,10,5))
for txt,yy,col in [('BURNING',400,CREAM),('SINCE 1962',512,AMBER)]:
    d.text((52,yy),txt,font=font(BOLD,118),fill=col,stroke_width=6,stroke_fill=(0,0,0))
im.save(os.path.join(BASE,'thumbnail.jpg'),quality=92)
print('thumbnail.jpg')
