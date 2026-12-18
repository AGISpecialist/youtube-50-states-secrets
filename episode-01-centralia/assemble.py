#!/usr/bin/env python3
import os, re, subprocess, json, glob
BASE=os.path.expanduser('~/workspace/youtube-50-states-secrets/episode-01-centralia')
os.chdir(BASE)
TEMPO=1.05; PAUSE=0.35; OUTRO=1.5

def dur(p):
    r=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True)
    return float(r.stdout.strip())

text=open('script.md').read()
scenes=[s.strip() for s in re.findall(r'\*\*\[SCENE.*?\]\*\*\n(.*?)(?=\n\*\*\[SCENE|\Z)',text,re.S)]
durs=[dur(f'assets/narration/scene-{i+1:02d}.mp3') for i in range(12)]
print('scene durations', [round(d,2) for d in durs], 'total', sum(durs))

# timeline (pre-tempo): scene + pause; final times divide by TEMPO
starts=[]; t=0
for i,d in enumerate(durs):
    starts.append(t); t+=d+(PAUSE if i<11 else OUTRO)
total_pre=t; total=total_pre/TEMPO
print('final duration approx', total)

# ---- captions (ASS + SRT) ----
def chunks(sentence):
    words=sentence.split(); out=[]; cur=[]
    for w in words:
        cur.append(w)
        if len(cur)>=8 or len(' '.join(cur))>44:
            out.append(' '.join(cur)); cur=[]
    if cur: out.append(' '.join(cur))
    return out
caps=[]  # (start,end,text) final timeline
for i,s in enumerate(scenes):
    sents=re.split(r'(?<=[.!?…])\s+', s.replace('\n',' '))
    pieces=[]
    for sent in sents: pieces+=chunks(sent)
    total_words=sum(len(p.split()) for p in pieces)
    cur=starts[i]
    for p in pieces:
        span=durs[i]*len(p.split())/total_words
        caps.append((cur/TEMPO,(cur+span)/TEMPO,p)); cur+=span

def ass_time(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f'{h}:{m:02d}:{s:05.2f}'
def srt_time(x):
    h=int(x//3600); m=int(x%3600//60); s=int(x%60); ms=int((x%1)*1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
with open('captions.ass','w') as f:
    f.write("""[Script Info]
Title: Centralia captions
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,Noto Sans,52,&H00FFFFFF,&H000000FF,&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,3,3,0,2,240,240,56,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
    for a,b,p in caps:
        f.write(f'Dialogue: 0,{ass_time(a)},{ass_time(b)},Default,,0,0,0,,{p}\n')
with open('captions.srt','w') as f:
    for i,(a,b,p) in enumerate(caps,1):
        f.write(f'{i}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n')
print('caption chunks',len(caps))

# ---- shots ----
def img(pat): return sorted(glob.glob('assets/*'+pat+'*.jpg'))[0]
HERO=img('hero-street'); DUMP=img('dump-pit'); CUT=img('cutaway'); HWY=img('highway')
G=lambda n:f'graphics/{n}'
shots=[
 [HERO,G('g_title.png')],
 [G('g_map.png'),G('g_stat_peak.png')],
 [DUMP,G('g_date1962.png')],
 [CUT,G('g_origin.png')],
 [G('g_attempts.png'),CUT],
 [G('g_danger.png'),HERO],
 [G('g_sinkhole.png'),HERO],
 [G('g_choice.png'),G('g_timeline.png')],
 [G('g_population.png'),G('g_holdout.png')],
 [HWY,G('g_route61.png')],
 [HERO,G('g_250.png')],
 [CUT,G('g_end.png')],
]
os.makedirs('segments',exist_ok=True)
seg_files=[]
for i in range(12):
    scene_len=(durs[i]+(PAUSE if i<11 else OUTRO))/TEMPO
    for j,src in enumerate(shots[i]):
        frac=0.55 if j==0 else 0.45
        d=scene_len*frac
        out=f'segments/seg-{i+1:02d}{"ab"[j]}.mp4'
        seg_files.append(out)
        if os.path.exists(out) and dur(out)>d-0.2:
            print(out,'exists'); continue
        zoom_in=((i+j)%2==0)
        z0,z1=(1.0,1.09) if zoom_in else (1.09,1.0)
        frames=max(1,int(d*24))
        vf=(f"scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,"
            f"zoompan=z='{z0}+({z1}-{z0})*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=24,"
            f"format=yuv420p")
        cmd=['ffmpeg','-y','-v','error','-loop','1','-framerate','24','-t',f'{d:.3f}','-i',src,
             '-vf',vf,'-c:v','libx264','-preset','veryfast','-crf','21','-r','24',out]
        print('render',out,round(d,2),'s',src)
        subprocess.run(cmd,check=True)

with open('segments/list.txt','w') as f:
    for s in seg_files: f.write(f"file '{os.path.basename(s)}'\n")
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','segments/list.txt','-c','copy','video-only.mp4'],check=True)

# ---- narration wav with pauses ----
parts=[]
for i in range(12):
    wav=f'assets/narration/scene-{i+1:02d}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'assets/narration/scene-{i+1:02d}.mp3','-ar','48000','-ac','2',wav],check=True)
    parts.append(wav)
    if i<11:
        sil=f'assets/narration/pause.wav'
        subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(PAUSE),sil],check=True)
        parts.append(sil)
sil=f'assets/narration/outro.wav'
subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(OUTRO),sil],check=True)
parts.append(sil)
with open('assets/narration/list.txt','w') as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
subprocess.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i','assets/narration/list.txt','-c','copy','narration-full.wav'],check=True)
print('narration-full',dur('narration-full.wav'))

# ---- final mux: captions burned, tempo, ambient pad, loudnorm ----
fc=(
 "[0:v]ass=captions.ass[v];"
 f"[1:a]atempo={TEMPO}[voice];"
 "[2:a][3:a][4:a][5:a]amix=inputs=4:normalize=0,lowpass=f=420,tremolo=f=0.12:d=0.35,volume=0.016,afade=t=in:st=0:d=3,afade=t=out:st={:.1f}:d=4[pad];"
 "[voice][pad]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[a]"
).format(max(0,total-4))
cmd=['ffmpeg','-y','-v','error','-i','video-only.mp4','-i','narration-full.wav',
     '-f','lavfi','-t',f'{total:.2f}','-i','sine=frequency=55:sample_rate=48000',
     '-f','lavfi','-t',f'{total:.2f}','-i','sine=frequency=82.41:sample_rate=48000',
     '-f','lavfi','-t',f'{total:.2f}','-i','sine=frequency=110:sample_rate=48000',
     '-f','lavfi','-t',f'{total:.2f}','-i','sine=frequency=164.81:sample_rate=48000',
     '-filter_complex',fc,'-map','[v]','-map','[a]',
     '-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','24',
     '-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart','-shortest',
     'centralia-episode-01.mp4']
print('final encode...')
subprocess.run(cmd,check=True)
print('DONE',dur('centralia-episode-01.mp4'))
