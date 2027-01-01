#!/usr/bin/env python3
"""TOI Histoires. Usage : python3 histoire.py COMMANDE [dossier] [options]
 installer             première préparation (contrôles et petits téléchargements)   [--sans-voix]
 arc SCENARIO.json     vérifie les décisions, les indices et leur retour
 bilan DOSSIER [...]   vérifie les plans, la fin de voix et les raccords entre parties
 nouveau DOSSIER       crée un projet [--modele menteur|pas-touche|patron|choc]
 nettoyer IN OUT       rend une voix rapide : coupe les silences, règle le volume    [--mots N --rythme 200 --vitesse 1 --proteger 2.4:3.2]
 voix DOSSIER          fabrique ou lit la voix, donne le temps de chaque phrase     [--mots : chaque mot]
 textes DOSSIER        un texte par personnage à coller dans un générateur de voix  [--emotions] -> textes/
 suite ANCIEN NOUVEAU  crée la partie suivante d'une longue vidéo : mêmes personnages, mêmes lieux
 assembler SORTIE.mp4 PARTIE1 PARTIE2 ...   colle les parties finies en une seule vidéo
 dialogue DOSSIER      script en boîtes, à plusieurs voix, pour Text to Dialogue d'ElevenLabs   [--emotions]
 casting DOSSIER       planche de tous les personnages                               -> casting.jpg
 image DOSSIER 3.2 7.5 images fixes à ces secondes                                    -> image.jpg
 bande DOSSIER s4      un plan en 8 images, pour juger le mouvement                   -> bande.jpg
 planche DOSSIER       deux images de chaque plan                                     -> planche.jpg
 son DOSSIER           musique, bruitages et mixage                                   -> mix.wav
 rendu DOSSIER [--size 1920x1080|3840x2160] [--budget 540] [--refaire s3,12.5 : plans ou secondes]   dessine ; relancer jusqu'à « VIDEO TERMINEE »
 controle DOSSIER      vérifie l'image, le son et la durée de la vidéo finie
 miniature DOSSIER 5.2 ["TEXTE COURT"] [mot en jaune] [gauche|droite]                 -> miniature.jpg (1280x720)"""
import sys,os,re,time,json,importlib.util,subprocess,math,glob,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
NEED=dict(numpy='numpy',scipy='scipy',cv2='opencv-python-headless',xatlas='xatlas',onnxruntime='onnxruntime',piper='piper-tts<2',num2words='num2words',imageio_ffmpeg='imageio-ffmpeg')
def setup():
    miss=[p for m,p in NEED.items() if importlib.util.find_spec(m) is None]
    if not any(importlib.util.find_spec(k) for k in ('cairo','cairocffi')):
        from ctypes.util import find_library
        miss.append('cairocffi' if find_library('cairo') else 'pycairo')
    if '--sans-voix' in sys.argv:
        miss = [p for p in miss if not p.startswith('piper-tts')]
    if shutil.which('ffmpeg') or shutil.which('ffmpeg.exe'):
        miss = [p for p in miss if p != 'imageio-ffmpeg']
    if miss:
        if sys.prefix == sys.base_prefix:
            print("Dépendances manquantes dans cet environnement.", ', '.join(miss))
            print("Utiliser un environnement virtuel du projet et y relancer installer.")
            return 1
        print("Installation dans l’environnement du projet.", ', '.join(miss))
        if subprocess.run([sys.executable,'-m','pip','install',*miss]).returncode:
            return 1
        importlib.invalidate_caches()
    from engine import native
    if not native.compilers():
        print("Prévoir un compilateur C dans l’environnement du projet (gcc, clang ou ziglang).")
        return 1
    native.build();from engine import sound;sound.ff();print('Moteur prêt.')
    if '--sans-voix' not in sys.argv:
        from engine import voice
        try:voice.kokoro();print('Voix prête.')
        except Exception as e:print('Voix non téléchargée (',str(e)[:80],"). La vidéo reste possible avec le MP3 de l'utilisateur.")
    print('INSTALLATION TERMINEE.')
def load(d):
    d=os.path.abspath(d);sys.path.insert(0,d);os.chdir(d);sp=importlib.util.spec_from_file_location('histoire_film',os.path.join(d,'film.py'));m=importlib.util.module_from_spec(sp);sys.modules['histoire_film']=m;sp.loader.exec_module(m);m.Histoire.dir=d;return m
def opt(n,df=None):return sys.argv[sys.argv.index(n)+1] if n in sys.argv else df
def voix(d):
    m=load(d);from engine import voice;mp3=getattr(m,'MP3',None);T=voice.lay(m.LINES,'voix',mp3,'.',getattr(m,'DEBUT',.15));j=json.load(open('voix.json'));print(f"Voix : {j['end']} secondes. Temps de chaque phrase :")
    for i,t,*_ in m.LINES:print(f'  {i:5s} {T[i][0]:7.2f} - {T[i][1]:7.2f}  {t}')
    if '--mots' in sys.argv:print('  '.join(f'{w}@{a:.2f}' for _,w,a,b in j['words']))
    e=m.Histoire.cuts[-1][1] if m.Histoire.cuts else 0
    if e and e<j['end']-.4:print(f'ATTENTION : la vidéo finit à {e} s mais la voix dure {j["end"]} s.')
def textes(d):
    m=load(d);from engine.voice import qui;os.makedirs('textes',exist_ok=True);P={};E='--emotions' in sys.argv
    for i,t,*o in m.LINES:e=(o[0] if o else {}).get('emotion');P.setdefault(qui(o),[]).append((f'[{e}] ' if E and e else '')+t)
    for k,L in P.items():f='textes/'+re.sub(r'\W+','_',k)+('_emotions' if E else '')+'.txt';open(f,'w',encoding='utf8').write('\n\n'.join(L)+'\n');print(f'\n=== {k} ({len(L)} phrases) -> {f}\n'+'\n\n'.join(L))
def dialogue(d,maxi=1900):
    """le script en boites, une par prise de parole, dans l'ordre de l'histoire : pour Text to Dialogue d'ElevenLabs"""
    m=load(d);from engine.voice import qui;B=[];E='--emotions' in sys.argv
    for i,t,*o in m.LINES:
        k=qui(o);e=(o[0] if o else {}).get('emotion');t=(f'[{e}] ' if E and e else '')+t
        if B and B[-1][0]==k and len(B[-1][1])+len(t)<maxi*.6:B[-1][1]+=' '+t
        else:B.append([k,t])
    parts=[[]];n=0
    for b in B:
        if parts[-1] and n+len(b[1])>maxi:parts.append([]);n=0
        parts[-1].append(b);n+=len(b[1])
    i=0
    for j,p in enumerate(parts):
        print(f'\n##### PARTIE {j+1} / {len(parts)} ({sum(len(b[1]) for b in p)} caracteres)')
        for k,t in p:i+=1;print(f'\n{i}. {k.upper()}\n{t}')
    print('\nVoix :',', '.join(sorted({b[0] for b in B})))
def suite(a,b):
    if os.path.exists(os.path.join(b,'film.py')):print('Ce dossier existe déjà :',b);return 1
    shutil.copytree(a,b,dirs_exist_ok=True,ignore=lambda r,n:[x for x in n if re.match(r'(voix.*|frames\d+|textes|__pycache__|mix\.wav|stems\.json|.*\.(mp4|mp3|wav|m4a|jpg))$',x)]);f=os.path.join(b,'film.py');s=open(f,encoding='utf8').read();s=re.sub(r"^NOM\s*=[^;\n]*",lambda _: f'NOM={os.path.basename(os.path.abspath(b))!r}',s,count=1,flags=re.M);open(f,'w',encoding='utf8').write(s);print('->',os.path.abspath(f),"\nGarde `people`, STYLE et les lieux. Mettre à jour LINES, MP3, cuts, END, TENUES, les raccords, les plans, music et sound.")
def assembler(o,ds):
    import numpy as np,tempfile;from engine import sound as S;V=[]
    for d in ds:
        v=[d] if d.endswith('.mp4') else sorted(glob.glob(d+'/*-4k.mp4')+glob.glob(d+'/*-1080p.mp4'),key=os.path.getmtime)
        if not v:print('Pas de vidéo finie dans',d);return 1
        V.append(os.path.abspath(v[-1]))
    I=[];import cv2
    for v in V:q=cv2.VideoCapture(v);I.append((int(q.get(7)),f'{int(q.get(3))}x{int(q.get(4))}'));print(' ',os.path.basename(v),I[-1][1],f'{I[-1][0]/30:.1f} s')
    if len({x[1] for x in I})>1:print('Les parties n\'ont pas la même taille : refais le rendu avec le même --size.');return 1
    with tempfile.TemporaryDirectory() as t:
        A=[]
        for v,(n,_) in zip(V,I):
            x=np.frombuffer(subprocess.run([S.ff(),'-v','error','-i',v,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2);k=n*1600;y=np.zeros((k,2),'f4');y[:min(k,len(x))]=x[:k];q=480;y[:q]*=np.linspace(0,1,q)[:,None];y[-q:]*=np.linspace(1,0,q)[:,None];A.append(y)
        open(t+'/l.txt','w',encoding='utf8').write(''.join("file '"+v.replace("'","'\\''")+"'\n" for v in V))
        r=subprocess.run([S.ff(),'-y','-v','error','-f','concat','-safe','0','-i',t+'/l.txt','-f','f32le','-ar','48000','-ac','2','-i','-','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',o],input=np.concatenate(A).tobytes())
    print('VIDEO ASSEMBLEE ->' if r.returncode==0 else 'assemblage échoué',os.path.abspath(o),f'{sum(x[0] for x in I)/30:.1f} s');return r.returncode
def grid(ims,n):
    import numpy as np;h,w=ims[0].shape[:2];ims=ims+[np.zeros_like(ims[0])]*(-len(ims)%n);return np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)])
def save(f,im):import cv2;cv2.imwrite(f,im[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,90]);print('->',os.path.abspath(f))
def label(im,t):import cv2;cv2.putText(im,t,(8,24),0,.7,(0,0,0),4);cv2.putText(im,t,(8,24),0,.7,(255,255,255),2);return im
def casting(d):
    m=load(d);import numpy as np;from engine.toon import Pen,face;from engine.render import cam;from engine import moves as M;F=m.Histoire();n=len(F.T);W,H=max(900,260*n),560;out=[]
    for row in range(2):
        C=cam((0,-4.6 if row==0 else -2.2,1.0 if row==0 else 1.35),(0,0,.86 if row==0 else 1.33),2*math.degrees(math.atan(W/H*.215 if row==0 else W/H*.19)),W,H);im=np.full((H,W,3),(126,200,110) if row==0 else (150,205,240),np.uint8);st=(.94 if row==0 else .40*0+.86)
        for i,(k,c) in enumerate(F.T.items()):
            if row:
                w=W//n;C2=cam((0,-1.75,1.36*c.size),(0,0,1.22*c.size),29,w,H);p=Pen(w,H,3);c.draw(p,C2,M.debout(.3),face(('rire','fier','colere','surpris','triste')[i%5]),(0,0),math.pi-.35);x=i*w
            else:w=W;x=0;p=Pen(W,H,3);c.draw(p,C,M.debout(.4*i),face('content'),((i-(n-1)/2)*st,0),math.pi+(.35 if i%2 else -.35))
            a=p.array().astype('f4');k_=a[...,3:]/255;im[:,x:x+w]=np.clip(im[:,x:x+w]*(1-k_)+a[...,2::-1],0,255).astype(np.uint8)
        out.append(im)
    save('casting.jpg',np.vstack(out))
def image(d,ts,W=960,H=540,name='image.jpg',n=None):
    m=load(d);F=m.Histoire();o=[]
    for t in ts:o.append(label(F.frame(int(round(t*30)),W,H).copy(),f'{t:.2f}s'));print(f'  {t:.2f}s',flush=True)
    save(name,grid(o,n or (1 if len(o)==1 else 2)))
def bande(d,s):
    m=load(d);F=m.Histoire();a,b=[(x,y) for n,x,y in F.shots if n==s][0];o=[]
    for i in range(8):t=a+(b-a)*(i+.5)/8;o.append(label(F.frame(int(t*30),640,360).copy(),f'{s} {t:.2f}'))
    save('bande.jpg',grid(o,2))
def planche(d):
    m=load(d);F=m.Histoire();o=[];D=[]
    for n,a,b in F.shots:
        for q in(.2,.8):
            t=a+(b-a)*q;F.tetes=[];im=F.frame(int(t*30),480,270);o.append(label(im.copy(),f'{n} {t:.1f}'))
            if F.tetes:D+=[f'{n} à {t:.1f} s : {x}' for x in F.defauts()]
        print(' ',n,flush=True)
    save('planche.jpg',grid(o,4))
    print('À REGARDER DE PRÈS :\n  '+'\n  '.join(D) if D else 'Contrôle automatique : aucune tête coupée ni cachée.')
def son(d):
    m=load(d);import numpy as np;from engine import sound as S;F_=m.Histoire;end=getattr(F_,'END',0) or F_.cuts[-1][1];v=np.load('voix.npy').astype(float) if os.path.exists('voix.npy') else np.zeros(int(end*S.R));A=S.Effects(end);m.sound(A);k=getattr(m,'MUSIC',{});M=S.Music(end,**k);m.music(M);r=S.mix(v,M.render(),A.B.out(.4,.35),A.hushes,end,'mix.wav',**getattr(m,'MIX',{}));print('mix.wav prêt |',r)
def worker(a):
    d,k,n,W,H,out,dead=a
    import resource;m=load(d);F=m.Histoire();F.threads=1;end=getattr(F,'END',0) or F.shots[-1][2];T=int(round(end*30));import cv2;c=0
    for i in range(T):
        if (i//3)%n!=k:continue
        f=f'{out}/{i:06d}.jpg'
        if os.path.exists(f):continue
        if time.time()>dead or resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>2.6e6:return c,1
        im=F.frame(i,W,H);cv2.imwrite(f[:-4]+'_.tmp.jpg',im[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,96]);os.replace(f[:-4]+'_.tmp.jpg',f);c+=1
    return c,0
def rendu(d):
    W,H=map(int,opt('--size','1920x1080').split('x'));bud=float(opt('--budget','540'));m=load(d);F=m.Histoire;end=getattr(F,'END',0) or F.cuts[-1][1];T=int(round(end*30));out=os.path.abspath(f'frames{H}');os.makedirs(out,exist_ok=True)
    from engine import native,studio;n=int(opt('--workers',max(1,min(native.threads(),6))));src=os.path.getmtime('film.py');[os.remove(p) for p in glob.glob(out+'/*_.tmp.jpg')]
    if '--refaire' in sys.argv:      # redraw only some shots after a change:  --refaire s3,s7
        q=opt('--refaire').split(',');a=0.
        for nm,b in F.cuts:
            if nm in q or any(re.fullmatch(r'[\d.]+',z) and a<=float(z)<b for z in q):print('à refaire :',nm);[os.path.exists(p) and os.remove(p) for p in(f'{out}/{i:06d}.jpg' for i in range(int(a*30),math.ceil(b*30)+1))]
            a=b
    dead=time.time()+bud;t0=time.time();n0=len(glob.glob(out+'/*.jpg'))
    while time.time()<dead and len(glob.glob(out+'/*.jpg'))<T:
        ps=[subprocess.Popen([sys.executable,os.path.abspath(__file__),'_w',os.getcwd(),str(k),str(n),str(W),str(H),out,str(dead)],env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}) for k in range(n)];rc=[p.wait() for p in ps]
        if any(r==1 for r in rc):print('Rendu arrêté : voir le message ci-dessus.');return 1
    c=len(glob.glob(out+'/*.jpg'));sp=(time.time()-t0)/max(1,c-n0)
    if c<T:print(f'{c}/{T} images ({100*c//T} %). Encore environ {math.ceil((T-c)*sp/60)} min. RELANCE LA MEME COMMANDE'+(' SANS --refaire.' if '--refaire' in sys.argv else '.'));return 0
    from engine import sound as S;nm=getattr(m,'NOM','video');f=f'{nm}-{ {2160:"4k",1080:"1080p"}.get(H,str(H)+"p")}.mp4';au=['-i','mix.wav'] if os.path.exists('mix.wav') else []
    r=subprocess.run([S.ff(),'-y','-v','error','-framerate','30','-i',out+'/%06d.jpg',*au,'-t',f'{T/30:.4f}','-c:v','libx264','-preset','medium' if H<=1080 else 'fast','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv',*(['-c:a','aac','-b:a','256k'] if au else []),'-movflags','+faststart',f]);print('VIDEO TERMINEE ->' if r.returncode==0 else 'encodage échoué',os.path.abspath(f))
def controle(d):
    import re,numpy as np,cv2;sp=load(d);from engine import sound as S;v=sorted(glob.glob('*-4k.mp4')+glob.glob('*-1080p.mp4')+glob.glob('*p.mp4'),key=os.path.getmtime)[-1];x=subprocess.run([S.ff(),'-hide_banner','-i',v,'-af','ebur128=peak=true','-vf','blackdetect=d=0.4,freezedetect=n=0.0008:d=1.6','-f','null','-'],capture_output=True,text=True).stderr;I=re.findall(r'I:\s+(-?[\d.]+) LUFS',x)[-1];P=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',x);print('fichier :',v);print('volume :',I,'LUFS (bon : -16 à -14) | crête :',P[-1] if P else '?','dBFS (bon : sous -1)')
    print('durée :',re.search(r'Duration: ([\d:.]+)',x).group(1),'|',re.search(r'Video: .*',x).group(0)[:90]);[print('partie noire :',q) for q in re.findall(r'black_start:.*',x)];[print('partie figée :',q) for q in re.findall(r'freeze_(?:start|duration): [\d.]+',x)];c=[0]+[b for _,b in sp.Histoire.cuts];L=np.diff(c);print(f'plans : {len(L)} | plan médian {np.median(L):.2f} s | plus long {L.max():.2f} s')
    try:      # rythme mesure sur l'image, compare au format
        cap=cv2.VideoCapture(v);diffs=[];precedente=None
        while 1:
            ok,im=cap.read()
            if not ok:break
            courante=cv2.resize(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY),(160,90),interpolation=cv2.INTER_AREA).astype('f4')
            if precedente is not None:
                diffs.append(float(np.abs(courante-precedente).mean()))
            precedente=courante
        fps=cap.get(5) or 30;cap.release();D=np.array(diffs)*fps/25;K=np.round(np.array(c[1:-1])*fps).astype(int);g=np.ones(len(D),bool);[g.__setitem__(slice(max(0,k-3),k+3),False) for k in K];z=np.median(D[g]);w=sum(q[0] is not None for q in json.load(open('voix.json')).get('words',[]))/max(1,c[-1])*60 if os.path.exists('voix.json') else 0
        print(f'rythme : mouvement {z:.1f} (bon : 1.0 à 2.7) | plan médian {np.median(L):.2f} s (bon : 1.2 à 2.0) | voix {w:.0f} mots/min sur la vidéo entière (200 à 230 pour les passages vifs)')
        if z>2.7:print('  TROP AGITÉ : ralentis la caméra (avance=.06) et fais tenir les poses (gestes).')
        if z<1.0:print('  Peu de mouvement. Vérifier les tenues voulues, puis le regard et le jeu des autres plans.')
    except Exception as e:print('rythme : non mesuré',e)
    if os.path.exists('stems.json'):print('niveaux :',open('stems.json').read())
def miniature(d,t,texte='',jaune='',cote='gauche'):
    m=load(d);F=m.Histoire();import cv2;from engine.dessin import cairo;im=F.miniature(3840,2160) if hasattr(F,'miniature') else F.frame(int(t*30),3840,2160);im=cv2.resize(im,(1280,720),interpolation=cv2.INTER_AREA);sf=cairo.ImageSurface(cairo.FORMAT_ARGB32,1280,720);c=cairo.Context(sf);c.select_font_face('Fira Sans' if 'Fira' in (subprocess.run(['fc-list'],capture_output=True,text=True).stdout if shutil.which('fc-list') else '') else 'sans-serif',0,1);mots=texte.upper().split();z=132
    def lignes():
        L=[];c.set_font_size(z)
        for w in mots:
            if L and c.text_extents(L[-1]+' '+w)[4]<=560:L[-1]+=' '+w
            else:L.append(w)
        return L
    if mots:
        L=lignes()
        while z>60 and (len(L)>4 or any(c.text_extents(l)[4]>560 for l in L)):z-=4;L=lignes()
        lh=z*(1.2 if any(q in 'ÀÂÉÈÊËÎÏÔÙÛÜ' for l in L[1:] for q in l) else 1.04);c.set_line_join(cairo.LINE_JOIN_ROUND)
        for passe in(0,1):
            for i,l in enumerate(L):
                x=64 if cote!='droite' else 1216-c.text_extents(l)[4];y=64+lh*i+z*.82
                if not passe:c.move_to(x,y);c.text_path(l);c.set_source_rgb(.07,.04,.13);c.set_line_width(z*.24);c.stroke();continue
                for w in l.split(' '):c.move_to(x,y);c.set_source_rgb(*((1,.82,.12) if jaune and jaune.upper() in w else (1,1,1)));c.show_text(w);x+=c.text_extents(w+' ')[4]
    sf.flush();a=np_(sf);k=a[...,3:]/255.;im=(im*(1-k)+a[...,2::-1]).clip(0,255).astype('uint8');cv2.imwrite('miniature.jpg',im[:,:,::-1],[1,93]);print('->',os.path.abspath('miniature.jpg'))
def np_(sf):import numpy as np;return np.ndarray((sf.get_height(),sf.get_width(),4),np.uint8,sf.get_data()).astype('f4')
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or a[0] in('-h','--help'):print(__doc__);sys.exit()
    c=a[0]
    if c in ('bilan','arc'):
        from engine.continuite import arc, verifier_parties
        if len(a)<2 or (c=='arc' and len(a)!=2):
            sys.exit('Préciser un scénario JSON ou les dossiers des parties.')
        if c=='arc':
            sys.exit(arc(a[1]))
        dossiers = [os.path.abspath(q) for q in a[1:]]
        sys.exit(verifier_parties([(q, load(q)) for q in dossiers]).afficher())
    if c=='installer':
        sys.exit(setup() or 0)
    if c=='_w':n,rs=worker((a[1],int(a[2]),int(a[3]),int(a[4]),int(a[5]),a[6],float(a[7])));sys.exit(0)
    if c=='nettoyer':sys.exit(subprocess.run([sys.executable,os.path.join(HERE,'nettoyer_voix.py'),*a[1:]]).returncode)
    if c=='suite':sys.exit(suite(a[1],a[2]) or 0)
    if c=='assembler':sys.exit(assembler(a[1],a[2:]))
    if len(a)<2:
        sys.exit('Indiquer le dossier du projet.')
    d=a[1]
    if c=='nouveau':
        modele=opt('--modele','menteur')
        if modele not in ('menteur','pas-touche','patron','choc'):
            sys.exit('Modèle inconnu. Choisir menteur, pas-touche, patron ou choc.')
        os.makedirs(d,exist_ok=True)
        for nom in ('film.py','arc.json'):
            source=os.path.join(HERE,'..','exemples',modele,nom)
            dest=os.path.join(d,nom)
            if os.path.isfile(source) and not os.path.exists(dest):
                shutil.copy(source,dest)
                print('->',os.path.abspath(dest))
        sys.exit()
    if c=='image':image(d,[float(x) for x in a[2:] if not x.startswith('-')])
    elif c=='bande':bande(d,a[2])
    elif c=='miniature':miniature(d,float(a[2]),*a[3:6])
    else:sys.exit(dict(voix=voix,textes=textes,dialogue=dialogue,casting=casting,planche=planche,son=son,rendu=rendu,controle=controle)[c](d) or 0)
