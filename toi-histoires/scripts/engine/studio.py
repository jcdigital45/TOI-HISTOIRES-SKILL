"""The film: places, people, camera, light, shadows and the final picture. A story file makes a class from Film."""
import math,os,importlib,json,numpy as np,cv2
from .dessin import cairo
from .render import Stage,cam,project,skydome,Atlas
from .toon import *
from .moves import *
from . import moves as M
from .props import *
from .distribution import distribution
from . import fx as FX,bake
from .gros_plans import GrosPlans
from .animaux import Animal,assis_,quatre,trotte,patte,couche,ordre
from .native import CACHE,HERE
FPS=30;TX=448
lerp=lambda a,b,k:np.asarray(a,float)*(1-k)+np.asarray(b,float)*k
def cat(*m):m=[q for q in m if q is not None];return (np.concatenate([q[0] for q in m]),np.concatenate([q[1] for q in m])) if m else None
def shake(t,a=.05,f=1.,d=5.):
    """camera kick that dies away after t=0"""
    k=a*math.exp(-d*max(t,0))*(t>=0);return np.array([M.noise(t*3.1*f,1),M.noise(t*3.1*f,2),M.noise(t*3.1*f,3)])*k
_sky={}
def sky(kind):
    if kind not in _sky:
        _sky[kind]=dict(jour=lambda:skydome((.02,.13,.60),(.05,.27,.82),(.34,.62,.95)),soir=lambda:skydome((.16,.14,.42),(.62,.30,.42),(1.10,.62,.36)),nuit=lambda:skydome((.006,.010,.055),(.014,.026,.12),(.045,.075,.21),stars=260,moon=((-.5,.8,.42),(.9,.95,1.1),.055,.30)),matin=lambda:skydome((.16,.36,.74),(.44,.60,.86),(1.0,.86,.72)),nuageux=lambda:skydome((.30,.38,.52),(.44,.52,.64),(.66,.72,.80)))[kind]()
    return _sky[kind]
SHADE=[[1,1,1]]*8
def look(kind='jour',**k):
    """light of a scene. outdoors: din (bright noon), subah, shaam (sunset), raat, badal. indoors: ghar_din, ghar_raat, ghar_shaam. dramatic: khatra (red alarm), sapna (dream)
    change anything: look('din',sun=(-.5,-.7,.8),mul=(1,.95,.9))"""
    P=dict(jour=dict(s='jour',sun=(-.55,-.62,.80),c=(1.0,.93,.80),e=1.42,a=((.50,.56,.68),(.36,.35,.34)),k0=(.74,.79,.88),k1=0.,mul=(1,1,1)),matin=dict(s='matin',sun=(-.80,-.45,.42),c=(1.,.80,.58),e=1.45,a=((.46,.46,.58),(.32,.28,.27)),k0=(.60,.56,.62),k1=0.,mul=(1.,.97,.95)),
        soir=dict(s='soir',sun=(-.90,-.35,.26),c=(1.,.56,.26),e=1.75,a=((.44,.32,.50),(.30,.20,.24)),k0=(.62,.44,.62),k1=.35,mul=(1.,.90,.87)),nuit=dict(s='nuit',sun=(-.4,-.5,.8),c=(.36,.50,1.),e=.34,a=((.10,.13,.32),(.07,.07,.17)),k0=(.10,.15,.36),k1=1.,mul=(.66,.62,.86)),nuageux=dict(s='nuageux',sun=(-.3,-.4,.9),c=(.8,.85,1.),e=.55,a=((.50,.54,.62),(.34,.34,.36)),k0=(.74,.78,.86),k1=.1,mul=(.93,.94,.99)),
        maison_jour=dict(s='jour',sun=(-.55,.70,.62),c=(1.,.84,.58),e=2.7,a=((.50,.46,.48),(.32,.285,.30)),k0=(1.46,1.34,1.26),k1=.86,mul=(1.,.97,.945)),maison_soir=dict(s='soir',sun=(-.65,.70,.36),c=(1.,.55,.25),e=1.9,a=((.50,.36,.40),(.34,.23,.25)),k0=(1.05,.74,.74),k1=1.05,mul=(1.,.91,.86)),maison_nuit=dict(s='nuit',sun=(-.4,.6,.6),c=(.4,.55,1.),e=.30,a=((.26,.20,.30),(.18,.13,.18)),k0=(.12,.16,.38),k1=1.7,mul=(.90,.82,.90)),
        danger=dict(s='nuit',sun=(-.5,-.5,.7),c=(1.,.16,.14),e=1.0,a=((.24,.05,.12),(.16,.03,.08)),k0=(.30,.07,.14),k1=.5,mul=(1.,.66,.72)),reve=dict(s='matin',sun=(-.4,-.6,.8),c=(1.,.80,.95),e=1.2,a=((.62,.48,.72),(.46,.34,.52)),k0=(.80,.62,.92),k1=.2,mul=(1.,.94,1.)))[kind]
    P={**P,**{q:v for q,v in k.items() if q in P}};k={q:v for q,v in k.items() if q not in P};a=np.array(P['a']);h=sky(P['s'])[-40:].mean((0,1))
    L=dict(sky=sky(P['s']),lights=[dict(type='sun',pos=P['sun'],col=P['c'],e=P['e'],half=16,c=(0,0,0),phalf=6.,S=3072,S2=2048,size=.045,env=1.,chr=1.,rim=0.)],amb=a,shade=SHADE,fog=(*(h*.9),.0035 if 'maison' not in kind else 0.,14.),lm0=[('sky',P['k0'])],lm1=[('lamps',(P['k1'],)*3)],lmk=[1]*6,em=(1.,1.,1.) if P['k1']>.5 else (.45+.5*P['k1'],)*3,ink=0,expo=1.02,sat=1.16,vig=.24 if 'maison' in kind else .18,lo=(.006,.0,.014),hi=(.008,.004,-.004),bth=1.05,bloom=.30,grain=.004,mul=P['mul'],kind=kind);L.update(k);return L
class Film(GrosPlans):
    """subclass it: people (dict), cuts [(shot name, end time)], END, LINES, and one function per shot"""
    cuts=[];END=0.;people={}
    def __init__(s):
        s.st={};s.T=dict(s.people() if callable(s.people) else s.people);s.names=list(s.T);s.cache={};s.shots=[];q=0.
        for n,e in s.cuts:s.shots.append((n,q,e));q=e
        s.setup()
    def setup(s):pass
    def stage(s,place):
        if place not in s.st:
            p=ensure(place);s.st.pop(next(iter(s.st))) if len(s.st)>2 else None;q=type('Tx',(),{})();q.tex=[np.zeros((TX,TX,4),np.uint8) for _ in range(12)];s.st[place]=st=Stage(p,people=[q]);st.slot=q.texbase
        return s.st[place]
    # ---- one picture
    def scene(s,place,cam_,light='jour',actors=(),props=(),W=1920,H=1080,focus=None,ap=0.,seed=1,shadow=True,fade=1.,hide=None,contact=True):
        """cam_ = (eye, look-at, fov[, roll]) ; actors = [(name, pose, face, (x,y[,z]), heading)] ; props = results of Thing.at() / dhool() / tukde()
        heading 0 = looks along +y, pi = toward -y. Nearer people are drawn over farther ones and hide behind things in the place."""
        s.tetes=[];s._qui=(place,actors);st=s.stage(place);L=look(light) if isinstance(light,str) else light;C=cam(cam_[0],cam_[1],cam_[2],W,H,roll=cam_[3] if len(cam_)>3 else 0.);s.C=C;sun=L['lights'][0];pr=cat(*props);act=[(a if len(a)>4 else (*a,math.pi)) for a in actors];ctr=np.mean([np.r_[a[3],[0]*(3-len(a[3]))] for a in act],0) if act else np.array([0,0,0.]);sun['pc']=(float(ctr[0]),float(ctr[1]),.8);rng=max([np.hypot(*(np.asarray(a[3][:2])-ctr[:2])) for a in act] or [0]);sun['phalf']=float(min(14,max(4.,rng+3.2)));gh=[pr] if pr else []
        if shadow and act:
            d=np.asarray(sun['pos'],float);d/=np.linalg.norm(d)
            for i,a in enumerate(act[:12]):gh.append(s._caster(st,i,a,d))
        if not hasattr(st,'win'):st.win=np.abs(st.f0[:,3]-.77)<.004;st.wc=st.f0[st.win][:,:4].copy();st.on=None
        on=L['kind'] in('nuit','soir','maison_nuit','danger','maison_soir')
        if st.on!=on:      # windows light up after dark
            st.f0[st.win,:4]=(1.,.62,.20,1.) if on else st.wc*[1,1,1,0];st.on=on
        if hide is not None:sv=st.f0[:,5].copy();st.hide(hide)
        rgb,dep,nr=st.render(C,L,pr,ghost=cat(*gh) if gh else None,threads=s.threads,vol=False);im=st.post(rgb,dep,C,L,focus,ap,seed,fade)
        if hide is not None:st.f0[:,5]=sv;st.cache.clear()
        if contact and act:im=s._contact(im,C,act,dep,L)
        V_=[];s.sol=(nr[...,3]==8) if st.poli else None
        for a in act:p=np.r_[a[3],[0]*(3-len(a[3]))];V_.append((project(C,p+np.array([0,0,.9]))[2],a))
        if s.sol is not None and s.sol.any():
            for z,a in sorted(V_,key=lambda q:-q[0]):
                if z>.4 and not a[1].get('air'):s._reflet(im,C,a,L)
        for z,a in sorted(V_,key=lambda q:-q[0]):
            if z<.12:continue
            im=s._person(im,C,a,z,dep,L,fade)
        s.dep=dep;return im
    threads=2
    def _caster(s,st,i,a,d):
        n,q,f,pos,h=a[:5];t=s.T[n];p=np.r_[pos,[0]*(3-len(pos))].astype(float)+[0,0,.95*t.size];sz=1.75*t.size;eye=p+d*60;C=cam(eye,p,math.degrees(2*math.atan(sz/60)),TX,TX);pen=Pen(TX,TX,2);t.draw(pen,C,{**q,'extra':None},f,pos,h);im=pen.array().copy();o,w,hh,lv,_=st.at.info[st.slot+i];st.at.a[o:o+im.size]=im.reshape(-1);fw=-d;r=np.cross(fw,(0,0,1));r/=np.linalg.norm(r);u=np.cross(r,fw);P=np.array([p-r*sz-u*sz,p+r*sz-u*sz,p+r*sz+u*sz,p-r*sz+u*sz]);uv=np.array([(0,1),(1,1),(1,0),(0,0)],float);T=np.array([[0,1,2],[0,2,3]]);v=np.zeros((2,3,10),'f4');v[:,:,:3]=P[T];v[:,:,5]=1;v[:,:,6:8]=uv[T];A=np.zeros((2,8),'f4');A[:,:3]=1;A[:,4]=st.slot+i;A[:,5]=1;A[:,6]=1;return v,A
    def _contact(s,im,C,act,dep,L):
        H,W=im.shape[:2];w,h=W//4,H//4;sf=cairo.ImageSurface(cairo.FORMAT_A8,w,h);c=cairo.Context(sf)
        for a in act:
            if a[1].get('air'):continue
            t=s.T[a[0]];p=np.r_[a[3],[0]*(3-len(a[3]))].astype(float);R=Rz(a[4]);hp=a[1].get('hip',(0,0,0));z=project(C,p)[2]
            if z<.3:continue
            if not hasattr(t,'espece'):
                j=t.bones(a[1],p,a[4])
                for sd in 'LR':
                    bas=j['sol'+sd]
                    al=.54*max(0.,1.-(bas[2]-p[2])/(.12*t.size))
                    if al<=0:continue
                    avant=j['t'+sd]
                    cote=np.cross(avant,j['u'+sd])
                    c.new_path()
                    for i in range(25):
                        v=bas+t.size*((.058+.162*math.cos(i*math.pi/12))*avant+
                                      .081*math.sin(i*math.pi/12)*cote)
                        x,y,zz=project(C,(*v[:2],p[2]+.002))
                        if zz>.1:(c.line_to if i else c.move_to)(x/4,y/4)
                    c.set_source_rgba(0,0,0,al)
                    c.fill()
            for r,al in((.30,.19),(.20,.14)):
                for i in range(25):q=p+R@np.array([math.cos(i*.2618)*r*1.15*t.size+hp[0],math.sin(i*.2618)*r*.85*t.size+hp[1]*.5+.02,.004]);x,y,zz=project(C,q);(c.line_to if i else c.move_to)(x/4,y/4) if zz>.1 else None
                c.set_source_rgba(0,0,0,al);c.fill()
        sf.flush();m=np.ndarray((h,sf.get_stride()),np.uint8,sf.get_data())[:,:w].astype('f4')/255;ok=np.zeros((h,w),'f4');yy,xx=np.mgrid[0:h,0:w].astype('f4');dd=cv2.resize(dep,(w,h),interpolation=cv2.INTER_AREA)
        for a in act:           # only on the floor itself, not on a table standing in front
            p=np.r_[a[3],[0]*(3-len(a[3]))].astype(float);A_=[];B_=[]
            for o in((-.4,-.4),(.4,-.4),(0,.5)):
                x,y,z=project(C,p+[*o,0]);A_.append((x/4,y/4,1));B_.append(1/max(z,.05))
            try:c_=np.linalg.solve(np.array(A_),np.array(B_))
            except np.linalg.LinAlgError:continue
            pl=c_[0]*xx+c_[1]*yy+c_[2];ok=np.maximum(ok,(np.abs(dd-pl)<.05*np.abs(pl)).astype('f4'))
        m=m*ok
        if m.max()<=0:return im
        m=cv2.GaussianBlur(m,(0,0),max(1.2,W/620));m=cv2.resize(m,(W,H));ys=np.flatnonzero(m.max(1)>.004);y0,y1=ys[0],ys[-1]+1;k=1-m[y0:y1,:,None]*np.array([.92,.90,.72],'f4');im[y0:y1]=(im[y0:y1]*k).astype(np.uint8);return im
    def _reflet(s,im,C,a,L):
        """reflet doux du personnage dans un sol poli"""
        n,q,f,pos,h=a[:5];t=s.T[n];H,W=im.shape[:2];p0=np.r_[pos,[0]*(3-len(pos))].astype(float)
        if p0[2]>.06:return
        y0=project(C,p0)[1]
        if not -.2*H<y0<1.0*H:return
        w,hh=W//2,H//2;C2={**C,'M':C['M'].copy(),'F':C['F']/2,'W':w,'H':hh};C2['M'][:2]*=.5;p=Pen(w,hh,2);t.draw(p,C2,{**q,'extra':None},f,pos,h);A=p.array()
        A=cv2.GaussianBlur(A,(0,0),max(.8,W/1500));A=cv2.resize(A,(W,H));n_=int(H-y0);y1=int(y0);k=min(n_,y1)
        if k<4:return
        F=A[y1-k:y1][::-1].astype('f4');m=s.sol[y1:y1+k];g=np.linspace(.30,.07,k)[:,None]*(F[...,3]/255)*m[:k];im[y1:y1+k]=np.clip(im[y1:y1+k]*(1-g[...,None])+F[...,2::-1]*(g/np.maximum(F[...,3]/255,.02))[...,None]*np.array(L['mul'],'f4')*.8,0,255).astype(np.uint8)
    def _person(s,im,C,a,z,dep,L,fade=1.):
        n,q,f,pos,h=a[:5];t=s.T[n];H,W=im.shape[:2];mul=np.array(q.get('mul',L['mul']),'f4')*fade
        def layer(only=None):p=Pen(W,H,3);s._bk=t.draw(p,C,q,f,pos,h,only)['back'];return p.array()
        def comp(A,occ):
            al=A[...,3];ys=np.flatnonzero(al.max(1));xs=np.flatnonzero(al.max(0))
            if not len(ys):return
            y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1;q_=A[y0:y1,x0:x1].astype('f4');k=q_[...,3:]/255;co=q_[...,2::-1]
            if occ:k0=1-np.clip((dep[y0:y1,x0:x1]*z-1.010)/.007,0,1)[...,None];k=k*k0;co=co*k0
            co=co*mul;b=im[y0:y1,x0:x1];b[:]=np.clip(b*(1-k)+co,0,255).astype(np.uint8)
        comp(layer(),True);s.tetes.append((n,*t.ecran,z))
        if q.get('desk') and not s._bk:comp(layer('arms'),False)
        return im
    # ---- helpers for shots
    def px(s,p,W=1920):
        """screen place (in 1920 units) of a point of the last picture"""
        x,y,z=project(s.C,p);k=1920/s.C['W'];return x*k,y*k
    PLANS=dict(yeux=(.62,1.42,32),visage=(.92,1.34,34),poitrine=(1.32,1.20,38),taille=(1.72,1.06,42),pied=(2.35,.88,46),large=(4.2,1.05,54))
    def cadre(s,pos,size=1.,plan='poitrine',cote=.25,haut=.06,decal=0.,k=0.,avance=.13,penche=0.,vers=math.pi):
        """camera prete a l'emploi pour une personne : yeux, visage, poitrine, taille, pied, large.
        cote : angle autour d'elle (radians) ; haut : + plongee, - contre-plongee ; decal : -.25 la place a gauche, +.25 a droite ; k : 0..1 temps du plan, avance : part du chemin parcouru"""
        h,z,f=s.PLANS[plan];D=h*size*16/9/2/math.tan(math.radians(f)/2)*(1-avance*E3(k));p=np.r_[pos,[0]*(3-len(pos))].astype(float)+[0,0,z*size];a=vers+cote;d=np.array([-math.sin(a),math.cos(a),0.]);r=np.array([-d[1],d[0],0.]);p=p-r*decal*h*size*16/9;e=p+d*D*math.cos(haut)+[0,0,D*math.sin(haut)];return (e,p,f,penche)
    def file(s,A,B,t,t0=.5,d=.20):
        """caméra qui file de A à B (deux résultats de s.cadre) à la seconde t0. Rend (caméra, flou) : cam,fl=s.file(A,B,t,.6) puis im=FX.whip(im,fl) si 0<fl<1"""
        k=(t-t0)/d;e=out(min(max(k,0),1),3) if k>0 else 0.;u=[lerp(a,b,e) if np.ndim(a) else a*(1-e)+b*e for a,b in zip(A,B)];return tuple(u),(k if 0<k<1 else 0.)
    def compteur(s,im,pos,size,texte,t=9.,k=1.,col='#241a4a'):
        """etiquette au-dessus de la tete de quelqu'un"""
        x,y=s.px(np.r_[pos,[0]*(3-len(pos))].astype(float)+[0,0,1.80*size]);return FX.etiquette(im,x,max(y,96*k),texte,k,col,t=t)
    def headpos(s,pos,size=1.):p=np.r_[pos,[0]*(3-len(pos))].astype(float);return p+[0,0,1.39*size]
    def defauts(s):
        """ce que l'on peut verifier par le calcul sur la derniere image : tetes coupees ou cachees"""
        W,H=s.C['W'],s.C['H'];o=[];T=[q for q in getattr(s,'tetes',[]) if q[3]>.035*H and -q[3]<q[1]<W+q[3] and -q[3]<q[2]<H+q[3]]
        for n,x,y,r,z in T:
            if r>.36*H:continue      # tres gros plan voulu
            if y-r<-.10*r:o.append(f'{n} : tete coupee en haut')
            if r>.10*H and (x-r<-.30*r or x+r>W+.30*r):o.append(f'{n} : tete coupee sur le cote')
            for n2,x2,y2,r2,z2 in T:
                if z2<z and math.hypot(x-x2,y-y2)<.75*max(r,r2) and r2>.5*r:o.append(f'{n2} cache le visage de {n}')
        o+=s.coinces();return o
    def coinces(s):
        """personnages debout dont le corps traverse un meuble, un mur ou quelqu'un d'autre"""
        place,act=getattr(s,'_qui',(None,()));o=[]
        if not act:return o
        st=s.stage(place)
        if not hasattr(st,'cen'):
            d=np.load(ensure(place)+'.npz');v=d['pos'];st.cen=np.concatenate([v.mean(1),v.reshape(-1,3),(v+np.roll(v,1,1)).reshape(-1,3)/2])
        P=[]
        for a in act:
            t=s.T[a[0]];q=a[1];p=np.r_[a[3],[0]*(3-len(a[3]))].astype(float);z=t.size;bete=hasattr(t,'espece')
            if q.get('air') or q.get('tilt') or q.get('hip',(0,0,0))[2]<-.15:continue
            r=.10*z;h=(.22,.62) if bete else (.35,1.15);c=st.cen;m=(np.hypot(c[:,0]-p[0],c[:,1]-p[1])<r)&(c[:,2]>p[2]+h[0]*z)&(c[:,2]<p[2]+h[1]*z)
            if m.sum()>3:o.append(f'{a[0]} : dans un meuble ou un mur, deplace-le')
            for n,b,zb in P:
                if np.hypot(*(b-p)[:2])<.17*(z+zb) and abs(b[2]-p[2])<.5:o.append(f'{a[0]} et {n} : l un dans l autre')
            P.append((a[0],p,z))
        return o
    def mouth(s,t,line=None):
        """how open the mouth is while the voice speaks (0..1), for people who talk"""
        if 'env' not in s.cache:
            try:s.cache['env']=json.load(open(os.path.join(s.dir,'voix.json')))
            except (OSError,AttributeError):s.cache['env']=dict(env=[],lines={})
        e=s.cache['env'];i=int(t*60)
        if line and line in e['lines'] and not e['lines'][line][0]<=t<=e['lines'][line][1]:return 0.
        return e['env'][i] if 0<=i<len(e['env']) else 0.
    def frame(s,i,W,H):
        t=i/FPS
        if not s.shots or t>=s.shots[-1][2]-1e-6:return np.zeros((H,W,3),np.uint8)
        n,a,b=[q for q in s.shots if t<q[2]-1e-6][0];s.now=t;return getattr(s,n)(t-a,b-a,W,H)
def blink(t,s=0.):
    """0..1, a natural blink about every three seconds"""
    p=(t+s*1.37)%3.1;return max(0.,1-abs(p-2.6)/.075)
def ensure(place,say=print):
    """build and light a place on first use, then keep it"""
    import hashlib,importlib.util;m=importlib.import_module('sets.'+place if importlib.util.find_spec('sets.'+place) else place)
    src=open(m.__file__,'rb').read()+open(os.path.join(os.path.dirname(HERE),'sets','parts.py'),'rb').read()+open(os.path.join(HERE,'kit.py'),'rb').read()+open(os.path.join(HERE,'art.py'),'rb').read()+b''.join(open(q,'rb').read() for q in(os.path.join(os.path.dirname(HERE),'sets',z) for z in('objets.py','luxe.py','mots.py')) if os.path.exists(q))+open(os.path.join(HERE,'bake.c'),'rb').read();h=hashlib.sha1(src).hexdigest()[:10];p=os.path.join(CACHE,f'{place}-{h}')
    if not all(os.path.exists(p+x) for x in('.npz','_sky.npy','_lamps.npy')):say(f'  préparation du décor « {place} » (première fois seulement, 1 à 4 minutes)');bake.make(m.build(),p,sky=getattr(m,'SKY',(.7,.8,1.)),spp=int(os.environ.get('SPP',getattr(m,'SPP',40))),say=say)
    return p
