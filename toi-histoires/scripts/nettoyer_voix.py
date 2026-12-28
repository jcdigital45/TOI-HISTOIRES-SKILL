#!/usr/bin/env python3
"""histoire.py nettoyer <entree> <sortie.mp3|.wav> [--script script.txt | --mots N] [--rythme 200] [--vitesse 1.1] [--seuil dB] [--pause 0.18] [--garde 0.12] [--lufs -16]
Rend une voix off rapide : coupe les silences, puis accélère si elle reste lente (sans changer le timbre), et règle le volume.
Avec --script ou --mots, la vitesse est calculée pour atteindre --rythme mots par minute, entre 1.0 et 1.25. --vitesse la fixe à la main.
Sans --seuil, le seuil de silence est mesuré dans l'enregistrement."""
import argparse,os,re,sys,subprocess as sp,tempfile,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine.sound import ff
FF=ff()
a=argparse.ArgumentParser(); a.add_argument('entree'); a.add_argument('sortie'); a.add_argument('--seuil',type=float); a.add_argument('--pause',type=float,default=.18); a.add_argument('--garde',type=float,default=.12); a.add_argument('--script'); a.add_argument('--mots',type=int); a.add_argument('--rythme',type=float,default=200); a.add_argument('--vitesse',type=float); a.add_argument('--lufs',type=float,default=-16); a=a.parse_args()
SR=44100; raw=sp.run([FF,'-v','error','-i',a.entree,'-vn','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
x=np.frombuffer(raw,dtype=np.float32).reshape(-1,2).copy(); w=int(SR*.01); n=len(x)//w
if n<20: raise SystemExit('fichier audio vide ou trop court')
db=20*np.log10(np.sqrt((x[:n*w].mean(1).reshape(n,w)**2).mean(1))+1e-9)
fond,voix=np.percentile(np.maximum(db,-90),5),np.percentile(db,80); th=a.seuil if a.seuil is not None else float(np.clip(fond+.45*(voix-fond),voix-32,voix-16))
print(f'fond {fond:.0f} dB, voix {voix:.0f} dB, seuil {th:.0f} dB')
q=db<th; runs=[]; i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        runs.append((i,j)); i=j
    else: i+=1
P=[]; pos=0; cnt=0
for s0,e0 in runs:
    s,e=s0*w,e0*w; bord=s0==0 or e0==n; k=.15 if bord else a.garde; d=(e-s)/SR
    if (not bord and d<a.pause) or d<=k: continue
    if s0==0: cs,ce=0,e-int(SR*k)
    elif e0==n: cs,ce=s+int(SR*k),len(x)
    else: cs,ce=s+int(SR*k/2),e-int(SR*k/2)
    P.append((pos,cs)); pos=ce; cnt+=1
P.append((pos,len(x))); P=[p for p in P if p[1]>p[0]]; f0=int(SR*.015); out=[]
for k,(s,e) in enumerate(P):
    g=x[s:e].copy(); f=min(f0,len(g)//2)
    if f: r=np.linspace(0,1,f,dtype=np.float32)[:,None]; g[:f]*=r if s>0 else 1; g[-f:]*=r[::-1] if e<len(x) else 1
    out.append(g)
y=np.concatenate(out); print(f'{cnt} pauses raccourcies : {len(x)/SR:.1f} s -> {len(y)/SR:.1f} s')
mots=a.mots or (sum(any(q.isalnum() for q in m) for m in open(a.script,encoding='utf8').read().split()) if a.script else 0); V=a.vitesse or 1.0
if mots:
    mpm=mots/(len(y)/SR/60)
    if a.vitesse is None: V=float(np.clip(a.rythme/mpm,1,1.25))
    print(f'{mots} mots : {mpm:.0f} mots/min après la coupe, vitesse x{V:.2f} -> {mpm*V:.0f} mots/min')
else: print(f'vitesse x{V:.2f}')
def mesure(f):
    t=sp.run([FF,'-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',t)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS',t)[-1])
with tempfile.TemporaryDirectory() as d:
    t=os.path.join(d,'v.wav'); u=os.path.join(d,'u.wav')
    sp.run([FF,'-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'atempo={V:.4f}','-c:a','pcm_f32le',t],input=y.tobytes(),check=True)
    g=a.lufs-mesure(t)[0]+.2
    for _ in range(3):
        sp.run([FF,'-y','-v','error','-i',t,'-af',f'highpass=f=70,volume={g:.2f}dB,alimiter=limit=0.79:attack=5:release=50:level=disabled','-ar',str(SR),'-c:a','pcm_f32le',u],check=True)
        I=mesure(u)[0]
        if abs(I-a.lufs)<.3: break
        g+=a.lufs-I
    c=['-c:a','pcm_s16le'] if a.sortie.lower().endswith('.wav') else ['-c:a','libmp3lame','-q:a','2']
    sp.run([FF,'-y','-v','error','-i',u,*c,a.sortie],check=True)
I,pk=mesure(a.sortie); print(f'durée finale {len(y)/SR/V:.1f} s, gain {g:+.1f} dB, résultat {I:.1f} LUFS, crête {pk:.1f} dBFS')
