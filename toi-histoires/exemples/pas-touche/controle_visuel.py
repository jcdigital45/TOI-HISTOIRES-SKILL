"""Contrôle de la fratrie sans texte. Écrire les rendus dans le dossier choisi.
Le décor d’essai est dessiné directement. Les poses et le dessin du corps
sont ceux du moteur. La bande son facultative est le mix de l’ouverture de 27 s.
"""
from pathlib import Path
import argparse
import runpy
import subprocess
import sys

G=Path(__file__).resolve().parent
sys.path.insert(0,str(G.parents[1]/'scripts'))
from engine.studio import *
from engine import sound

sc=runpy.run_path(str(G/'film.py'))
f=sc['Histoire']()
D=f.T
PI=math.pi
def source(c,co,alpha=1):
    if type(co)==str:c.set_source_rgba(*hx('#'+co),alpha)
    else:c.set_source(co)
def grad(x,y,x1,y1,*colors):
    g=cairo.LinearGradient(x,y,x1,y1)
    for i,v in enumerate(colors):g.add_color_stop_rgb(i/(len(colors)-1),*hx('#'+v))
    return g
def helpers(c):
    def fill(co,a=1):source(c,co,a);c.fill()
    def stroke(co,w=1,a=1):source(c,co,a);c.set_line_width(w);c.stroke()
    def rect(x,y,w,h,co,a=1):
        c.rectangle(x,y,w,h);fill(co,a)
    def oval(x,y,w,h,co,a=1):
        c.save();c.translate(x,y);c.scale(w,h);c.new_sub_path();c.arc(0,0,1,0,2*PI);c.restore();fill(co,a)
    def poly(l,co,a=1):
        c.move_to(*l[0])
        for x,y in l[1:]:c.line_to(x,y)
        c.close_path();fill(co,a)
    def line(x,y,x1,y1,co,w=1,a=1):
        c.move_to(x,y);c.line_to(x1,y1);stroke(co,w,a)
    return fill,stroke,rect,oval,poly,line
def contact_sol(p,C,person,q,pos,h):
    J=person.bones(q,pos,h)
    K=person.size*C['F']/project(C,pos)[2]
    _,_,_,oval,_,_=helpers(p.c)
    x,y,z=project(C,pos)
    oval(x+.044*K,y,.42*K,.056*K,'373380',.15)
    for s in 'RL':
        pied=J['sol'+s];avant=J['t'+s]
        pt=pied+.056*person.size*avant
        xx,yy,_=project(C,(*pt[:2],pos[2]))
        cote=np.linalg.norm([avant[0],avant[2]])
        intens=max(.2,1.-(pied[2]-pos[2])/(.13*person.size))
        for n,alpha in ((1.15,.09),(1,.17),(.82,.36)):
            oval(xx,yy+.005*K,(.098+.075*cote)*K*n,.024*K*n,'2f2265',alpha*intens)
def portrait(sortie):
    p=Pen(3840,2160,3)
    c=p.c;c.save();c.scale(2,2)
    fill,stroke,rect,oval,poly,line=helpers(c)
    rect(0,0,1920,1080,grad(0,0,0,1080,'1269c7','64d9ff','e9ffff'))
    dor=grad(0,0,0,980,'ffcf59','fff5a3','ffac23','ffda59','b76d14')
    for i,(a,b) in enumerate((('38c8eb','cbfff9'),('ff9977','fff1b7'),('7583fd','dcdfff'))):
        x=640*i+320
        def arch(r):
            c.move_to(x-r,870);c.line_to(x-r,359);c.arc(x,359,r,PI,2*PI);c.line_to(x+r,870)
        arch(305);c.close_path();fill(grad(x,25,x,882,a,b))
        for r,co,w in ((309,'054398',3),(305,dor,10),(301,'fff8d2',3),(288,'ffffff',2)):
            arch(r);stroke(co,w,.67 if r==288 else 1)
        for u in (x-318,x+318):
            rect(u-10,0,20,865,grad(u-10,0,u+10,0,'b36616','fff5bd','ffbf26','f7a323','c4791d'))
        for k in (-1,1):
            for dx,dy,r in [(245,210,14),(265,240,6),(255,690,12)]:
                xx=x+dx*k
                poly([(xx-r,dy),(xx-2,dy-3),(xx,dy-1.65*r),(xx+2,dy-3),(xx+r,dy),(xx+2,dy+2),(xx,dy+1.65*r),(xx-2,dy+2)],'ffffff',.9)
    rect(0,807,1920,20,grad(0,807,0,827,'ffdd51','fffaab','ffb61e','93463d'))
    rect(0,827,1920,253,grad(0,827,0,1080,'a6d8fb','eaffff','caeeff'))
    for x in [0,640,1280,1920]:line(x,828,960+1.1*(x-960),1080,'428dd1',1.3,.44)
    for y in [898,969,1045]:line(0,y,1920,y,'4789cc',1,.3)
    c.restore()
    for i,rot in enumerate((0.,PI/2,.66)):
        for n,x in [('toi',175),('soeur',461)]:
            if i==2:x=223 if n=='toi' else 457
            if i==1:x=196 if n=='toi' else 475
            z=PI+rot
            C=cam((0,-9,1.31),(0,0,.73),23.35,3840,2160)
            C['M'][0]+=C['M'][2]*(2*(i*640+x)-1920)
            C['M'][1]+=C['M'][2]*30
            q=debout(.36,.3)
            if i==1:q=marche(.075) if n=='toi' else marche(.415)
            if i==2:
                if n=='toi':
                    q=salue(.08,'R')
                    q['hR'].update(p=(.424,-.052,1.137),dir=(.08,0,1),flip=1,z='top',pole=(1,-.43,-1))
                    q['head']=(-.08,-.10,.025)
                    q['hL'].update(p=(-.219,.067,.63),dir=(.22,0,-1),z='mid')
                else:
                    q=debout(.43)
                    q['hR'].update(p=(.16,.20,.73),dir=(-.95,.1,.04),hand='thumb',flip=-1,z='top')
                    q['head']=(.08,.03,.04)
                    z=PI-.48
            fa=face('patronne' if i==2 and n=='soeur' else 'content',look=(.13 if n=='toi' else -.13,0.))
            if i==2 and n=='toi':fa.update(mouth='grin')
            contact_sol(p,C,D[n],q,(0,0,0),z)
            D[n].draw(p,C,q,fa,(0,0,0),z)
    p.sf.write_to_png(str(sortie/'TOI-Fratrie-4K.png'))

def galerie(c):
    fill,stroke,rect,oval,poly,line=helpers(c)
    rect(0,-300,1920,1700,grad(0,-50,0,800,'117de9','51dfff','cdfffa','bdf2ff'))
    for d,co in [(0,'69c3f6'),(1,'31a7ed')]:
        c.move_to(-15,800)
        for i in range(51):
            c.line_to(-10+i*44,425+d*50+23*math.cos(i*.5+d)+34*math.sin(i*.155+4*d))
        c.line_to(2040,800);fill(co)
    rect(0,531,1920,310,grad(0,531,0,808,'1fbcf0','63f4f0','ffffff'))
    for i in range(55):
        x=1920*((i*.2113)%1);y=545+(i*47)%87
        line(x,y,x+23+19*math.sin(i),y,'e6ffff',2,.67)
    for x,y in [(172,210),(655,356),(1110,142),(1490,296),(1990,213)]:
        for a,b,w,h in [(0,0,146,25),(-46,-22,63,40),(8,-43,60,68),(59,-14,63,39)]:
            oval(x+a,y+b,w,h,'ffffff',.83)
    rect(0,620,1920,242,'bde6ff',.4)
    for i in range(22):
        x=100*i-85
        rect(x,630,10,202,grad(x,0,x+10,0,'0862b1','fffec8','d78a32'))
        poly([(x+5,663),(x+54,717),(x+5,774),(x-44,717)],'3995d7',.44)
        poly([(x+5,670),(x+47,717),(x+5,767),(x-37,717)],'a7faff',.93)
        oval(x+5,717,8,9,'fff9b8')
    rect(0,612,1920,23,grad(0,612,0,635,'9a4a1b','ffda48','fffbc8','ffbc11','af5b24'))
    rect(0,797,1920,66,grad(0,797,0,863,'fffbdf','82cff6','fff3e6','7f99d8'))
    for a in (-110,600,1310,2020):
        for r,co,w in [(340,'137dcf',100),(338,'20c2e8',86),(318,'1a99de',9),(303,'96451f',14),(303,'ffcb31',11),(299,'fff8ad',4)]:
            c.move_to(a-r,810);c.line_to(a-r,298);c.arc(a,298,r,PI,2*PI);c.line_to(a+r,810);stroke(co,w)
    for x in (245,955,1665):
        rect(x-63,-30,126,855,grad(x-63,0,x+63,0,'6596d4','e0ffff','ffffff','b9ecff','87acdf'))
        for k in range(4):
            x0=x-36+k*24
            rect(x0,200,11,520,grad(x0,0,x0+11,0,'5597e0','c3e4ff','ffffff'),.44)
        for y,w,h in [(85,105,41),(127,84,28),(155,71,15),(755,77,21),(776,91,46),(822,105,30)]:
            rect(x-w,y,2*w,h,grad(x-w,0,x+w,0,'b96c19','ffe551','fff7c1','ffb812','c0761d'))
            rect(x-w,y+1,2*w,4,'fffee0',.9)
            rect(x-w,y+h-4,2*w,4,'7a3419',.58)
    rect(0,852,1920,400,grad(0,852,0,1170,'82bfe9','d5faff','fffdf9','abd7fe'))
    for i in range(-7,8):
        line(960+i*203,852,960+i*403,1220,'498cd1',2,.72)
        line(964+i*203,852,964+i*403,1220,'fffdfc',3,.76)
    for y in (866,900,955,1037,1155):
        line(0,y,1920,y,'6493cf',2,.72);line(0,y+4,1920,y+4,'ffffff',3,.94)
    for i in range(4):
        x=215+420*i
        poly([(x,854),(x+96,854),(x-148,1154),(x-370,1154)],'ffffff',.42)
    for x in (82,1836):
        for i in range(19):
            a=.75*PI+1.5*PI*i/18
            xx=math.cos(a)*(110+(i*49)%75);yy=math.sin(a)*135-100
            c.move_to(x,670);c.rel_curve_to(xx*.35-80,yy*.25,xx*.60,yy*.64,xx,yy)
            c.rel_curve_to(-xx*.62,-yy*.14,-xx*.15,-yy*.42,-xx,-yy)
            fill(('0a9e83','0ccc8e','20c8ad','0d9d99','5ee473')[i%5])
            line(x,672,x+xx*.84,670+yy*.84,'c6ffac',2,.56)
        col=grad(x-85,0,x+85,0,'1c3189','0965d2','28b7f1','155ac7','192679')
        poly([(x-90,667),(x+90,667),(x+52,851),(x-52,851)],col)
        for y,w in [(664,97),(681,87),(841,62)]:
            rect(x-w,y,w*2,11,grad(x-w,0,x+w,0,'e48a16','fff8a4','ffcf36','b46112'))
        for i in range(3):
            poly([(x,702+i*34),(x+19,719+i*34),(x,736+i*34),(x-19,719+i*34)],'ffdc70')
    for x,y in ((314,149),(1664,808),(798,623),(1534,244),(170,704),(1110,621)):
        r=16
        poly([(x-r,y),(x-3,y-3),(x,y-r*1.65),(x+3,y-3),(x+r,y),(x+3,y+3),(x,y+r*1.65),(x-3,y+3)],'fffed4')
def image_film(t,w=1920):
    h=w*9//16
    p=Pen(w,h,4);c=p.c
    u=t-2
    if t<2.:
        cap=PI*1.5
        q,pos=trajet(D['toi'],t*1.13-.105,(-.65,0,0),cap,k=1.10)
        q['hL']=dict(p=(-.24,.27,.83+.012*math.cos(t*7)),dir=(0,.13,1),
                      hand='hold',over=sc['COOKIE'],objet_flip=1,z='mid',pole=(-.50,-.9,-.64))
        q['head']=(-.035,.012-.13*E3((t-1.22)/.63),0)
        acteurs=[('toi',q,face('content',look=(.25,.05+.63*E3((t-1.2)/.59)),blink=blink(t+1.77)),pos,cap)]
        plan=((0,-5,1.05),(0,0,.715),31.9)
        zoom=1.
    else:
        acteurs=f.duo(u)
        acteurs=[(n,q,dict(fa,blink=blink(u+v)),pos,cap)
                 for (n,q,fa,pos,cap),v in zip(acteurs,(1.38,2.22))]
        if u<1.76:
            plan=((.27,-2.46,.865),(.233,0,.752),27.4-2.7*E3(u/1.76))
            acteurs=acteurs[1:]
            zoom=1.68
        elif u<2.98:
            plan=((0,-3.8,1.03),(0,0,.712),41.8)
            zoom=1.
        elif u<3.93:
            plan=((.014,-1.93,.704),(.025,-.121,.63),27.2)
            zoom=1.9
        else:
            plan=((0,-4.16,1.08),(.107,0,.715),38.8)
            zoom=1.
    if t>=2.:plan=(np.array(plan[0])+[0,-2.2,.012],np.array(plan[1])+[0,-2.2,.012],plan[2])
    C=cam(*plan,w,h)
    c.save();c.scale(w/1920,w/1920)
    c.translate(960,540);c.scale(zoom,zoom);c.translate(-960,-540)
    galerie(c);c.restore()
    for n,q,fa,pos,cap in acteurs:contact_sol(p,C,D[n],q,pos,cap)
    for n,q,fa,pos,cap in acteurs:D[n].draw(p,C,q,fa,pos,cap)
    return p

def son(mix,wav):
    from scipy.io import wavfile
    a=sound.Effects(9.30)
    a.steps([(.105+.5*i)/1.13 for i in range(5)],'dur',.18)
    a.steps([6.41,6.78],'dur',.055,.4,k=1.27)
    a.cloth(1.7,.09)
    a.ring(.19,784,.55,8,.042,-.4)
    a.ring(.41,987,.51,7,.044,-.25)
    a.ring(.74,1175,.65,8,.05,.05)
    a.ring(1.09,1568,.94,6,.033,.26)
    a.ring(5.54,1318,.43,13,.042,.35)
    y=a.B.out().T
    src=str(mix)
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',src,'-t','7.3','-ar','48000','-ac','2','-f','f32le','-']),dtype='<f4').reshape(-1,2)
    if len(x)!=350400:raise ValueError('Prévoir au moins 7,3 secondes pour le mix.')
    y[96000:96000+len(x)]+=x
    y[-16000:]*=np.linspace(1.,0.,16000)[:,None]
    y*=.93/max(.93,np.max(abs(y)))
    wavfile.write(wav,48000,y.astype('float32'))
    env=np.max(abs(x.reshape((-1,800,2))),axis=(1,2))/.26
    env=np.minimum(1.,np.convolve(env,[.2,.6,.2],'same'))
    f.cache['env']={'env':list(env),'lines':{'s1':(4.28,4.903),'f1':(19.58,20.7),'s2':(17.35,18.6),'s3':(21.9,23.12)}}

def film(sortie,wav):
    commande=['ffmpeg','-hide_banner','-loglevel','error','-n','-f','rawvideo',
              '-pixel_format','bgra','-video_size','1920x1080','-framerate','30','-i','pipe:0']
    if wav:commande+=['-i',str(wav),'-c:a','aac','-b:a','224k']
    commande+=['-c:v','libx264','-pix_fmt','yuv420p','-threads','4','-crf','14',
               '-preset','fast','-movflags','+faststart',str(sortie/'TOI-Pas-Touche-Essai.mp4')]
    with subprocess.Popen(commande,stdin=subprocess.PIPE) as en:
        for i in range(279):
            p=image_film(i/30)
            en.stdin.write(p.array().data)
        en.stdin.close()
        if en.wait():raise RuntimeError('Encodage interrompu')

if __name__=='__main__':
    import tempfile
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('mode',choices=['planche','film','tout'])
    args.add_argument('sortie',type=Path,help='Dossier de destination')
    args.add_argument('--mix',type=Path,help='Bande son de Pas touche ! facultative')
    choix=args.parse_args()
    choix.sortie.mkdir(parents=True,exist_ok=True)
    if choix.mode!='film':
        if (choix.sortie/'TOI-Fratrie-4K.png').exists():args.error('La planche existe déjà.')
        portrait(choix.sortie)
    if choix.mode!='planche':
        if (choix.sortie/'TOI-Pas-Touche-Essai.mp4').exists():args.error('Le film existe déjà.')
        with tempfile.TemporaryDirectory() as d:
            wav=Path(d)/'controle.wav' if choix.mix else None
            if choix.mix:son(choix.mix,wav)
            film(choix.sortie,wav)
