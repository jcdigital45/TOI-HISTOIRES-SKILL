"""Surfaces imprimees et images des decors : papiers peints, carrelages, tissus, affiches, etiquettes, enseignes, tableaux.
Tout est dessine ici, sans fichier. Un nom = une image :
  MOTIFS (se repetent)  : 'feuilles' 'fleurs' 'etoiles' 'losanges' 'ciment' 'ciment2' 'metro' 'faience' 'lambris' 'vichy' 'rayures' 'plaid' 'pois' 'bitume' 'dalles' 'crepi' 'gazon'
  LUXE                  : 'marbre' 'marbre_noir' 'damier' 'travertin' (polis : le sol reflete) 'chevron' 'boiserie' 'boiserie_or' 'damas' 'capitonne' 'velours' 'or' 'or_rose' 'argent' (metaux brillants) 'eau' 'pelouse' 'pierre'
  IMAGES (une fois)     : 'calendrier' 'dessin|1' 'photo|1' 'oeuvre|0..4' 'horizon|nuit' 'horizon|jour' 'horloge' 'carte' 'emploi' 'postit|texte' 'journal' 'liste|a/b/c' 'tapis|1' 'fenetre|1' 'vitrine|pain'
                          'affiche|voyage' (voyage, concert, sport, espace, fruits, ville, animaux, film)
                          'texte|MOT|#encre|#fond' 'craie|ligne 1/ligne 2' 'etiquette|CAFE|#couleur' """
import math,random,numpy as np,cv2,cairo
POLIS=('marbre','marbre_noir','damier','travertin','chevron','eau');METAUX=('or','or_rose','argent')
REP=dict(marbre=.42,marbre_noir=.42,damier=.5,travertin=.42,chevron=.62,boiserie=1.,boiserie_or=1.,damas=.8,capitonne=2.6,velours=1.2,eau=.25,pelouse=.12,pierre=.4,**{'or':1.},or_rose=1.,argent=1.,feuilles=1.25,fleurs=1.1,etoiles=.8,losanges=1.6,ciment=1.25,ciment2=1.5,metro=1.6,faience=1.1,lambris=1.,vichy=3.2,rayures=2.4,plaid=1.5,pois=2.2,bitume=.22,dalles=.5,crepi=.35,gazon=.45)
def h(c):c=c.lstrip('#');return [int(c[i:i+2],16)/255 for i in(0,2,4)]
def toile(w,hh,fond):s=cairo.ImageSurface(cairo.FORMAT_RGB24,w,hh);c=cairo.Context(s);c.set_source_rgb(*h(fond));c.paint();c.set_line_cap(1);c.set_line_join(1);return s,c
def fin(s):s.flush();a=np.ndarray((s.get_height(),s.get_stride()//4,4),np.uint8,s.get_data())[:,:s.get_width(),2::-1];return a.copy()
def bruit(im,k=.05,f=6,seed=1):
    n,m=im.shape[:2];r=np.random.default_rng(seed);z=np.zeros((n,m))
    for o,a in((f,1.),(f*4,.5),(f*16,.35)):g=r.random((o,o));g=np.pad(g,1,mode='wrap');z+=a*(cv2.resize(g,(int(m*(o+2)/o),int(n*(o+2)/o)),interpolation=cv2.INTER_CUBIC)[int(n/o):int(n/o)+n,int(m/o):int(m/o)+m]-.5)
    return np.clip(im*(1+k*z[...,None]*2),0,255).astype(np.uint8)
F='Fira Sans'
def txt(c,t,x,y,z,col,gras=True,al='c',maxw=None,ital=False,police=None):
    c.select_font_face(police or F,1 if ital else 0,1 if gras else 0);c.set_font_size(z);e=c.text_extents(t)
    if maxw and e.x_advance>maxw:z*=maxw/e.x_advance;c.set_font_size(z);e=c.text_extents(t)
    c.set_source_rgb(*h(col));c.move_to(x-(e.x_advance/2 if al=='c' else 0 if al=='g' else e.x_advance),y+z*.35);c.show_text(t);return e.x_advance
def rr(c,x,y,w,hh,r):c.new_sub_path();[c.arc(x+(w-r if i in(0,3) else r),y+(hh-r if i<2 else r),r,a,a+math.pi/2) for i,a in((0,0),(1,math.pi/2),(2,math.pi),(3,1.5*math.pi))];c.close_path()
def ell(c,x,y,a,b,col,rot=0.):c.save();c.translate(x,y);c.rotate(rot);c.scale(a,b);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*h(col));c.fill()
def poly(c,P,col):c.move_to(*P[0]);[c.line_to(*p) for p in P[1:]];c.close_path();c.set_source_rgb(*h(col));c.fill()
def feuille(c,x,y,L,rot,col):c.save();c.translate(x,y);c.rotate(rot);c.move_to(0,0);c.curve_to(L*.35,-L*.34,L*.8,-L*.2,L,0);c.curve_to(L*.8,L*.2,L*.35,L*.34,0,0);c.set_source_rgb(*h(col));c.fill();c.restore()
def fleur(c,x,y,r,col,coeur='#f0b54a',n=6):[ell(c,x+math.cos(i/n*6.283)*r*.62,y+math.sin(i/n*6.283)*r*.62,r*.42,r*.42,col) for i in range(n)];ell(c,x,y,r*.34,r*.34,coeur)
def etoile(c,x,y,r,col,n=5,k=.45,rot=-1.571):poly(c,[(x+math.cos(rot+i*math.pi/n)*r*(1 if i%2==0 else k),y+math.sin(rot+i*math.pi/n)*r*(1 if i%2==0 else k)) for i in range(2*n)],col)
def boucle(f,N=512):
    """dessine 9 fois pour un raccord parfait"""
    def g(c):
        for dx in(-N,0,N):
            for dy in(-N,0,N):c.save();c.translate(dx,dy);f(c);c.restore()
    return g
def veines(N,fond,col,seed,n=7,ep=2.2,fin_=(1,1,1)):
    """marbre : nuages doux et veines cassees, raccord parfait"""
    r=np.random.default_rng(seed);z=np.zeros((N,N))
    for o,a in((3,1.),(6,.6),(12,.35),(24,.2)):g=np.tile(r.random((o,o)),(3,3));z+=a*(cv2.resize(g,(3*N,3*N),interpolation=cv2.INTER_CUBIC)[N:2*N,N:2*N]-.5)
    y,x=np.mgrid[0:N,0:N]/N;im=np.ones((N,N,3))*np.array(h(fond));im*=(1+.05*z)[...,None]
    for k in range(n):
        a,b=[(1,2),(2,1),(1,-1),(1,3),(2,-1),(3,1),(1,-2)][k%7];q=np.abs(((a*x+b*y+r.random()+z*(.30+.12*(k%3)))%1)-.5);w=ep*(1.6 if k%3==0 else .6)/N*(1+1.4*np.clip(z+.3,0,1.5));m=np.clip(1-q/w/2.2,0,1)**1.5*(.75 if k%3==0 else .38);m+=np.clip(1-q/w/16,0,1)**2*.10;m=np.clip(m*np.clip(.55+z*1.3,.0,1),0,1)[...,None];im=im*(1-m)+np.array(h(col))*m
    return im
def joints(im,n,al=.35,col=.45,px=2):
    N=im.shape[0]
    for i in range(n):
        q=int(i*N/n)
        for sl in(np.s_[q:q+px,:],np.s_[:,q:q+px]):im[sl]=im[sl]*(1-al)+col*al
    return im
def motif(nom):
    N=512;r=random.Random(3);u8=lambda a:np.clip(a*255,0,255).astype(np.uint8)
    if nom=='marbre':return u8(joints(veines(N,'#f7f3ec','#b9a98f',4),2,.4,.62))
    if nom=='marbre_noir':return u8(joints(veines(N,'#1d1c22','#cdb37a',9,6,1.6),2,.5,.02))
    if nom=='travertin':return u8(joints(veines(N,'#e8d9bf','#c9b28c',12,5,6.),2,.4,.55))
    if nom=='damier':
        a,b=veines(N,'#f6f2ea','#bdb09a',4),veines(N,'#24222a','#8f8778',7,5,1.6);y,x=np.mgrid[0:N,0:N];m=(((x//256)+(y//256))%2)[...,None];return u8(joints(a*(1-m)+b*m,2,.5,.35))
    if nom=='chevron':
        im=np.zeros((N,N,3));y,x=np.mgrid[0:N,0:N];g=np.random.default_rng(6);W=128;P=64
        for k in range(4):
            sl=(x//W)==k;u=x-k*W;v=(y+(u if k%2 else W-u))%N;i=v//P;t=np.array([.80,.92,1.,.86,.96,.78,.94,.88])[(i*3+k*5)%8];j=np.minimum(v%P,P-1-v%P);w=np.where((j<1.5)|(u<1.5),.62,1.);fil=1+.05*np.sin((v%P)*.55+i*2.1+.02*u*(1+i%3))+.03*np.sin(v*1.7+i);im[sl]=(np.array([1.,.94,.86])*(t*w*fil)[...,None])[sl]
        return u8(im*.97)
    if nom in('boiserie','boiserie_or'):
        s,c=toile(N,N,'#ffffff');dor=nom=='boiserie_or'
        def cadre_(x,y,w,hh,e):
            for k,(o,co) in enumerate(((0,'#c3b8a6'),(3,'#ffffff'),(7,'#d8b25a' if dor else '#efe8dc'),(13,'#b5aa98'),(16,'#fbf7f0'))):c.rectangle(x+o,y+o,w-2*o,hh-2*o);c.set_source_rgb(*h(co));c.set_line_width(4 if k==2 else 3);c.stroke()
        cadre_(26,22,204,468,0);cadre_(282,22,204,468,0);return fin(s)
    if nom=='damas':
        s,c=toile(N,N,'#ffffff')
        def f(c):
            for x,y in((128,128),(384,384)):
                for sg in(-1,1):
                    for q,L,a in((0,92,-1.15),(24,74,-.55),(50,56,.1),(-40,60,-1.4)):feuille(c,x+sg*6,y+q,L,a if sg>0 else math.pi-a,'#eadcb8')
                    c.move_to(x,y+96);c.curve_to(x+sg*70,y+80,x+sg*84,y-20,x+sg*30,y-96);c.set_source_rgb(*h('#e9d7ab'));c.set_line_width(7);c.stroke()
                fleur(c,x,y-88,30,'#eadcb8','#f3e6c4',8);ell(c,x,y+40,13,20,'#e2cfa0');etoile(c,x+128,y,17,'#ead9b0',4,.4)
        boucle(f)(c);return fin(s)
    if nom=='capitonne':
        y,x=np.mgrid[0:N,0:N]/N*4;a,b=(x+y)/2,(x-y)/2;d=np.minimum(np.abs(a-np.round(a)),np.abs(b-np.round(b)));b_=np.hypot(a-np.round(a),b-np.round(b));l=.74+.30*np.clip(d/.30,0,1)**.6+.08*np.sin(np.pi*2*(b-np.floor(b)));l=np.where(b_<.055,.62,l);return u8(np.repeat(l[...,None],3,2))
    if nom=='velours':return u8(np.repeat((.97+.05*np.sin(np.mgrid[0:N,0:N][1]/N*2*np.pi*2)+.02*np.random.default_rng(3).normal(size=(N,N)))[...,None],3,2))
    if nom in METAUX:return np.full((64,64,3),255,np.uint8)
    if nom=='eau':
        g=np.random.default_rng(8);y,x=np.mgrid[0:N,0:N]/N;z=sum(np.sin(2*np.pi*(a*x+b*y)+p)/(1+i*.25) for i,(a,b,p) in enumerate(((1,2,.3),(3,1,1.7),(2,-3,2.),(4,3,.8),(-3,4,4.),(5,-2,2.7))));l=np.clip(1-np.abs(z)/.55,0,1)**3;return u8(np.stack([.42+.45*l,.86+.14*l,.95+.05*l],2))
    if nom=='pelouse':
        im=np.ones((N,N,3));y,x=np.mgrid[0:N,0:N];im*=np.where((x//128)%2,1.,.90)[...,None];im*=(1+.05*np.random.default_rng(5).normal(size=(N,N)))[...,None];return u8(im*.95)
    if nom=='pierre':
        im=veines(N,'#f4ecdd','#e0d2b8',15,3,9.)
        for j in range(4):
            im[j*128:j*128+3]*=.80
            for i in range(3):q=(i*256+(j%2)*128)%N;im[j*128:j*128+128,q:q+3]*=.84
        return u8(im)
    if nom=='feuilles':
        s,c=toile(N,N,'#ffffff')
        for x in(0,256):c.rectangle(x,0,96,N);c.set_source_rgb(*h('#f1e7d2'));c.fill();[(c.rectangle(x+q,0,5,N),c.set_source_rgb(*h('#e0cfae')),c.fill()) for q in(0,91)]
        def f(c):
            for x,o in((176,0),(432,128)):
                for y in(o,o+256):
                    c.move_to(x,y+70);c.curve_to(x-10,y+30,x+10,y-10,x,y-60);c.set_source_rgb(*h('#8fa07c'));c.set_line_width(5);c.stroke();[feuille(c,x,y+50-i*34,40,(-.7 if i%2 else math.pi+.7),'#8fa07c') for i in range(4)];ell(c,x,y-64,9,9,'#d99a7c')
        boucle(f)(c);return bruit(fin(s),.03)
    if nom=='fleurs':
        s,c=toile(N,N,'#ffffff');P=[(r.uniform(0,N),r.uniform(0,N),r.uniform(20,34),r.choice(('#efc0b4','#f3d9a4','#c9d8e6','#e6b9cc'))) for _ in range(13)]
        def f(c):
            for x,y,q,col in P:[feuille(c,x,y,q*1.7,a,'#b5c7a4') for a in(q,q+2.1)];fleur(c,x,y,q,col)
        boucle(f)(c);return bruit(fin(s),.03)
    if nom=='etoiles':
        s,c=toile(N,N,'#ffffff');P=[(r.uniform(0,N),r.uniform(0,N),r.uniform(9,24),r.random()*3) for _ in range(18)]
        def f(c):
            for i,(x,y,q,a) in enumerate(P):
                if i%6==0:ell(c,x,y,q*1.1,q*1.1,'#f6df9c');ell(c,x+q*.5,y-q*.25,q*.95,q*.95,'#ffffff')
                elif i%6==1:ell(c,x,y,q*.8,q*.8,'#e9b9a0');ell(c,x,y,q*1.5,q*.28,'#cdbfe0',-.4)
                else:etoile(c,x,y,q,'#f3dd9f',rot=a)
        boucle(f)(c);return bruit(fin(s),.025)
    if nom=='losanges':
        s,c=toile(N,N,'#ffffff')
        for i in range(-1,5):
            for j in range(-1,5):x,y=i*128+(j%2)*64,j*128;poly(c,[(x,y-60),(x+58,y),(x,y+60),(x-58,y)],'#ece0cc');poly(c,[(x,y-22),(x+20,y),(x,y+22),(x-20,y)],'#d8a98a')
        return bruit(fin(s),.03)
    if nom in('ciment','ciment2'):
        A=dict(ciment=('#efe4cf','#c9784a','#7d8f96','#efe4cf'),ciment2=('#eef0ea','#3f6f73','#d6a354','#eef0ea'))[nom];s,c=toile(N,N,A[0])
        for i in(0,256):
            for j in(0,256):
                x,y=i+128,j+128
                for a,b in((0,0),(256,0),(0,256),(256,256)):ell(c,i+a,j+b,92,92,A[1]);ell(c,i+a,j+b,62,62,A[0]);ell(c,i+a,j+b,34,34,A[2])
        for i in(0,256):
            for j in(0,256):etoile(c,i+128,j+128,88,A[2],8,.55);etoile(c,i+128,j+128,50,A[0],8,.55);ell(c,i+128,j+128,16,16,A[1])
        for i in(0,256,512):c.rectangle(i-3,0,6,N);c.rectangle(0,i-3,N,6)
        c.set_source_rgba(.25,.2,.18,.55);c.fill();return bruit(fin(s),.12,5)
    if nom=='metro':
        s,c=toile(N,N,'#c9c2b6')
        for j in range(8):
            for i in range(-1,4):x=i*170.67+(j%2)*85.3;v=r.uniform(.93,1);[(rr(c,x+dx+4,j*64+4,162,56,5),c.set_source_rgb(.985*v,.975*v,.95*v),c.fill(),rr(c,x+dx+8,j*64+7,154,9,4),c.set_source_rgba(1,1,1,.6),c.fill()) for dx in(0,)]
        return fin(s)
    if nom=='faience':
        s,c=toile(N,N,'#b9b0a2');K=[(0,1),(2,2),(3,0),(1,3)]
        for i in range(4):
            for j in range(4):
                x,y=i*128,j*128;v=r.uniform(.94,1);rr(c,x+4,y+4,120,120,6);c.set_source_rgb(.97*v,.95*v,.90*v);c.fill()
                if (i,j) in K:m=x+64,y+64;col=('#c9673f','#2f6f78')[(i+j)%2];[feuille(c,*m,50,a*math.pi/2+.785,col) for a in range(4)];[feuille(c,*m,34,a*math.pi/2,'#dba54a') for a in range(4)];ell(c,*m,9,9,'#f4ead6')
        return bruit(fin(s),.03)
    if nom=='lambris':
        s,c=toile(N,N,'#ffffff');[(c.rectangle(i*64,0,5,N),c.set_source_rgb(.62,.62,.62),c.fill(),c.rectangle(i*64+5,0,5,N),c.set_source_rgb(.86,.86,.86),c.fill()) for i in range(8)];return bruit(fin(s),.05)
    if nom=='vichy':
        s,c=toile(N,N,'#ffffff');[(c.rectangle(i*128,0,64,N),c.set_source_rgba(.45,.40,.40,.38),c.fill(),c.rectangle(0,i*128,N,64),c.set_source_rgba(.45,.40,.40,.38),c.fill()) for i in range(4)];return fin(s)
    if nom=='rayures':
        s,c=toile(N,N,'#ffffff');[(c.rectangle(i*128,0,64,N),c.set_source_rgb(.84,.82,.80),c.fill(),c.rectangle(i*128+90,0,8,N),c.set_source_rgb(.72,.68,.66),c.fill()) for i in range(4)];return bruit(fin(s),.03)
    if nom=='plaid':
        s,c=toile(N,N,'#ffffff')
        for a,b,k in((40,120,.30),(300,60,.42),(420,18,.55),(200,14,.5)):c.rectangle(a,0,b,N);c.set_source_rgba(.15,.12,.2,k);c.fill();c.rectangle(0,a,N,b);c.set_source_rgba(.15,.12,.2,k);c.fill()
        return bruit(fin(s),.06,24)
    if nom=='pois':
        s,c=toile(N,N,'#e2dcd6');[ell(c,i*128+(j%2)*64,j*128,26,26,'#ffffff') for i in range(5) for j in range(5)];return fin(s)
    if nom=='bitume':
        s,c=toile(1024,1024,'#e6e4e6')
        im=bruit(fin(s),.16,5);g=np.random.default_rng(1).normal(0,9,im.shape[:2])[...,None];return np.clip(im+g,0,255).astype(np.uint8)
    if nom=='dalles':
        s,c=toile(N,N,'#a8a29a')
        for j in range(4):
            for i in range(-1,3):x=i*256+(j%2)*128;v=r.uniform(.86,1.);rr(c,x+3,j*128+3,250,122,5);c.set_source_rgb(v*.97,v*.95,v*.91);c.fill()
        return bruit(fin(s),.12,7)
    if nom=='crepi':
        im=bruit(np.full((N,N,3),240,np.uint8),.014,3);im=bruit(im,.022,40,4);return im
    if nom=='gazon':
        s,c=toile(N,N,'#d9dcc4')
        def f(c):
            q=random.Random(5)
            for _ in range(1500):x,y=q.uniform(0,N),q.uniform(0,N);v=q.uniform(.66,1.12);c.move_to(x,y);c.line_to(x+q.uniform(-7,7),y-q.uniform(8,20));c.set_source_rgb(min(1,.80*v),min(1,.93*v),min(1,.66*v));c.set_line_width(q.uniform(1.5,3.4));c.stroke()
        boucle(f)(c);return bruit(fin(s),.10,4)
    raise KeyError('motif inconnu : '+nom)
def dessin_enfant(c,W,H,n):
    r=random.Random(n);L=W*.022;tr=lambda P,col,ferme=False:(c.move_to(*P[0]),[c.line_to(*p) for p in P[1:]],c.close_path() if ferme else 0,c.set_source_rgb(*h(col)),c.set_line_width(L),c.stroke())
    c.rectangle(0,H*.78,W,H*.22);c.set_source_rgb(*h('#a9cf7a'));c.fill();ell(c,W*.82,H*.18,W*.10,W*.10,'#f6c63f');[tr([(W*.82+math.cos(a)*W*.13,H*.18+math.sin(a)*W*.13),(W*.82+math.cos(a)*W*.18,H*.18+math.sin(a)*W*.18)],'#f6c63f') for a in np.linspace(0,6.28,9)[:-1]]
    if n%3==0:poly(c,[(W*.2,H*.78),(W*.2,H*.48),(W*.58,H*.48),(W*.58,H*.78)],'#e9a07f');poly(c,[(W*.14,H*.48),(W*.39,H*.26),(W*.64,H*.48)],'#c8503c');poly(c,[(W*.34,H*.78),(W*.34,H*.60),(W*.45,H*.60),(W*.45,H*.78)],'#5b86b8')
    elif n%3==1:
        for x,k,col in((.24,1.,'#5b86b8'),(.45,.8,'#c8503c'),(.64,.6,'#e3a53c')):ell(c,W*x,H*(.78-.34*k),W*.075*k,W*.075*k,'#f6d9bd');tr([(W*x,H*(.78-.27*k)),(W*x,H*(.78-.12*k))],col);tr([(W*(x-.06*k),H*(.78-.2*k)),(W*(x+.06*k),H*(.78-.2*k))],col);tr([(W*(x-.04*k),H*.78),(W*x,H*(.78-.12*k)),(W*(x+.04*k),H*.78)],col)
    else:ell(c,W*.40,H*.60,W*.18,H*.12,'#c79ad0');ell(c,W*.58,H*.48,W*.09,W*.09,'#c79ad0');[tr([(W*x,H*.66),(W*x,H*.80)],'#a878b4') for x in(.30,.40,.50)];ell(c,W*.61,H*.47,W*.014,W*.014,'#2a2340')
def oeuvre(n):
    """tableaux originaux : formes simples, or et couleurs profondes"""
    W,H=512,640;r=random.Random(n+11);F_=(('#1f3a4d','#d9b25c','#c4573f','#f1e4cc'),('#f1e6d2','#1f4a43','#d9b25c','#a8443a'),('#5a2338','#e6c06a','#f0d8c4','#22304a'),('#efe3cf','#27344f','#cf8a4a','#d9b25c'),('#17483f','#e6c06a','#f3ead8','#c96a4a'))[n%5];s,c=toile(W,H,F_[0])
    if n%5==0:ell(c,330,190,96,96,F_[1]);[poly(c,[(0,H),(0,q),(W*.3,q-90),(W*.6,q+30),(W,q-50),(W,H)],co) for q,co in((430,F_[2]),(500,F_[3]),(570,F_[0]))]
    elif n%5==1:[(c.arc(256,400,R,math.pi,0),c.set_source_rgb(*h(F_[1+i%3])),c.set_line_width(34),c.stroke()) for i,R in enumerate((60,110,160,210))];ell(c,256,120,46,46,F_[2])
    elif n%5==2:[feuille(c,256,560,150+i*42,-1.57+(i-3)*.34,F_[1+i%3]) for i in range(7)];ell(c,256,150,60,60,F_[1])
    elif n%5==3:
        for i in range(26):c.move_to(-20,60+i*22);c.curve_to(W*.3,60+i*22-90+r.random()*40,W*.6,60+i*22+90,W+20,40+i*22);c.set_source_rgb(*h(F_[1+i%3]));c.set_line_width(7);c.stroke()
    else:ell(c,190,240,130,130,F_[1]);ell(c,320,380,130,130,F_[3]);ell(c,250,310,60,60,F_[2]);c.rectangle(40,560,W-80,8);c.set_source_rgb(*h(F_[1]));c.fill()
    return fin(s)
def horizon(nuit):
    """grande ville au loin, vue de tres haut"""
    W,H=2048,1024;s,c=toile(W,H,'#0e1838' if nuit else '#f3b98a');g=cairo.LinearGradient(0,0,0,H)
    for q,co in(((0,'#0b1230'),(.5,'#27356f'),(.85,'#8a5f8f'),(1,'#d98f7a')) if nuit else ((0,'#5f8fc4'),(.55,'#f0c39a'),(1,'#f7dcb4'))):g.add_color_stop_rgb(q,*h(co))
    c.set_source(g);c.paint();r=random.Random(4)
    if nuit:[ell(c,r.uniform(0,W),r.uniform(0,H*.45),1.6,1.6,'#ffffff') for _ in range(120)];ell(c,1560,170,52,52,'#fff3d0')
    for k,(co,fe,hm) in enumerate((('#3b4684','#e9b77a',.42),('#26305f','#ffd48a',.58),('#151c40','#ffdf9e',.50)) if nuit else (('#c9a9a4','#f6dcb6',.42),('#94859c','#fbe6bd',.58),('#5f5f80','#ffe9ba',.50))):
        x=-20
        while x<W:
            w=r.randint(54,120);t=int(H*r.uniform(hm*.45,hm));c.rectangle(x,H-t,w,t);c.set_source_rgb(*h(co));c.fill()
            if r.random()<.3:poly(c,[(x+w*.2,H-t),(x+w*.5,H-t-r.randint(40,110)),(x+w*.8,H-t)],co)
            if r.random()<.25:c.rectangle(x+w/2-2,H-t-70,4,70);c.set_source_rgb(*h(co));c.fill()
            for i in range(int(w/15)):
                for j in range(int(t/20)):
                    if r.random()<(.42 if nuit else .30):c.rectangle(x+6+i*15,H-t+9+j*20,7,10)
            c.set_source_rgba(*h(fe),.55+.2*k);c.fill();x+=w+r.randint(-6,10)
    return fin(s)
def image(nom):
    if nom.startswith('oeuvre|'):return oeuvre(int(nom.split('|')[1]))
    if nom.startswith('horizon|'):return horizon(nom.endswith('nuit'))
    P=nom.split('|');k=P[0];a=P[1:]
    if k=='horloge':
        s,c=toile(512,512,'#f7f1e4');ell(c,256,256,250,250,'#f7f1e4')
        for i in range(60):t=i*6*math.pi/180;q=226 if i%5 else 212;c.move_to(256+math.sin(t)*q,256-math.cos(t)*q);c.line_to(256+math.sin(t)*238,256-math.cos(t)*238);c.set_source_rgb(*h('#2a2340'));c.set_line_width(4 if i%5 else 11);c.stroke()
        [txt(c,str(i),256+math.sin(i*math.pi/6)*176,256-math.cos(i*math.pi/6)*176,52,'#2a2340') for i in range(1,13)]
        for t,q,w,col in((math.radians(222),120,18,'#2a2340'),(math.radians(132),176,12,'#2a2340'),(math.radians(20),190,5,'#d0453a')):c.move_to(256-math.sin(t)*24,256+math.cos(t)*24);c.line_to(256+math.sin(t)*q,256-math.cos(t)*q);c.set_source_rgb(*h(col));c.set_line_width(w);c.stroke()
        ell(c,256,256,15,15,'#d0453a');return fin(s)
    if k=='calendrier':
        s,c=toile(512,704,'#faf5ea');c.rectangle(0,0,512,270);c.set_source_rgb(*h('#9cc4d8'));c.fill();poly(c,[(0,270),(130,110),(240,270)],'#6d8f9c');poly(c,[(140,270),(320,70),(512,270)],'#87a9ae');poly(c,[(284,110),(320,70),(358,110),(320,126)],'#ffffff');c.rectangle(0,234,512,36);c.set_source_rgb(*h('#7ea86a'));c.fill();txt(c,(a or['SEPTEMBRE'])[0],256,318,50,'#c4473a',maxw=440)
        for i,q in enumerate('LMMJVSD'):txt(c,q,56+i*67,372,26,'#8a7f74')
        for d in range(1,31):i=(d+1)%7;j=(d+1)//7;txt(c,str(d),56+i*67,420+j*58,28,'#c4473a' if i>4 else '#3a3344',False)
        c.new_path();c.arc(56+3*67,420+2*58,28,0,7);c.set_source_rgb(*h('#d0453a'));c.set_line_width(5);c.stroke();return fin(s)
    if k=='dessin':s,c=toile(512,384,'#fbf8f0');dessin_enfant(c,512,384,int((a or[0])[0]));return fin(s)
    if k=='photo':
        n=int((a or[0])[0]);s,c=toile(384,480,('#b9d4dc','#e9cfa8','#c9d8b6','#e3bfc0')[n%4]);c.rectangle(0,330,384,150);c.set_source_rgb(*h(('#8fb07a','#d2a878','#7fa0b4','#b98a8f')[n%4]));c.fill()
        for i in range(1+n%3):x=192+(i-(n%3)/2)*110;q=1-.18*(i%2);ell(c,x,420,84*q,120*q,('#5b86b8','#c8674a','#dba54a')[(i+n)%3]);ell(c,x,236,66*q,66*q,'#f7f3f4');c.arc(x,232,67*q,math.pi*1.02,math.pi*1.98);c.set_source_rgb(*h(('#5a3a28','#2f2438','#b9773c')[(i+n)%3]));c.fill();[ell(c,x+d*22,240,6,8,'#2a2340') for d in(-1,1)];c.arc(x,254,16,.4,2.7);c.set_source_rgb(*h('#2a2340'));c.set_line_width(5);c.stroke()
        return fin(s)
    if k=='carte':
        s,c=toile(896,560,'#bcd8dc');r=random.Random(4);[(c.move_to(0,i*80),c.line_to(896,i*80),c.move_to(i*112,0),c.line_to(i*112,560)) for i in range(1,8)];c.set_source_rgba(1,1,1,.55);c.set_line_width(2);c.stroke()
        T=[('#e9b872',[(90,90),(250,70),(300,130),(230,200),(190,260),(130,200)]),('#c9d08a',[(230,290),(310,320),(300,400),(250,500),(220,400)]),('#e39a7a',[(420,110),(500,80),(540,140),(480,180),(430,170)]),('#e8c95f',[(420,220),(540,215),(590,290),(530,420),(490,440),(460,320),(410,280)]),('#a9c7a0',[(550,90),(800,80),(830,160),(740,250),(680,300),(620,220),(560,190)]),('#d9a4b4',[(720,380),(810,370),(830,440),(750,460)])]
        for col,Q in T:
            Z=[]
            for i in range(len(Q)):p,q=np.array(Q[i],float),np.array(Q[(i+1)%len(Q)],float);Z+=[p+(q-p)*t+np.array([r.uniform(-9,9),r.uniform(-9,9)]) for t in(0,.33,.66)]
            poly(c,[tuple(z) for z in Z],col)
        c.rectangle(6,6,884,548);c.set_source_rgb(*h('#7a5a42'));c.set_line_width(12);c.stroke();return fin(s)
    if k=='emploi':
        s,c=toile(640,480,'#fbf8f0');txt(c,'EMPLOI DU TEMPS',320,36,34,'#2f4a7a');r=random.Random(6)
        for i in range(5):
            txt(c,('LUN','MAR','MER','JEU','VEN')[i],116+i*112,80,22,'#6b6274')
            for j in range(6):
                if i==2 and j>3:continue
                rr(c,66+i*112,100+j*60,100,52,7);c.set_source_rgb(*h(r.choice(('#e9a07f','#8fb7cf','#f0cf7a','#b4cf95','#cda9d6'))));c.fill();txt(c,r.choice(('MATHS','SPORT','DESSIN','ANGLAIS','LECTURE','MUSIQUE')),116+i*112,126+j*60,17,'#3a3344',maxw=88)
        [txt(c,f'{8+j} H',34,126+j*60,18,'#6b6274') for j in range(6)];return fin(s)
    if k=='postit':s,c=toile(256,256,a[1] if len(a)>1 else '#f7dc73');L=(a or[''])[0].split('/');[txt(c,t,128,128+(i-(len(L)-1)/2)*52,44,'#3a3344',False,maxw=220,ital=True) for i,t in enumerate(L)];return fin(s)
    if k=='liste':
        s,c=toile(448,640,'#fbf6e6');[(c.move_to(0,80+i*52),c.line_to(448,80+i*52)) for i in range(11)];c.set_source_rgb(*h('#b9cfe0'));c.set_line_width(2);c.stroke();c.move_to(56,0);c.line_to(56,640);c.set_source_rgb(*h('#e39a9a'));c.stroke();[txt(c,t,74,60+i*52,34,'#2f4a7a',False,'g',340,True) for i,t in enumerate((a or[''])[0].split('/'))];return fin(s)
    if k=='journal':
        s,c=toile(512,680,'#ece6da');txt(c,(a or['LE MATIN'])[0],256,56,74,'#2a2630',maxw=460,police='Liberation Serif');c.rectangle(26,104,460,4);c.rectangle(26,130,220,170);c.set_source_rgb(*h('#8d8a90'));c.fill();r=random.Random(2);[(c.rectangle(266 if i<10 else 26+(i%2)*240,136+i*17 if i<10 else 330+(i-10)//2*22,r.uniform(150,216),7),c.set_source_rgb(*h('#7d7880')),c.fill()) for i in range(38)];return fin(s)
    if k=='tapis':
        n=int((a or[1])[0]);A=(('#a8433a','#f0dfc0','#2f4a68','#d9a24a'),('#2f5f63','#f0e4cc','#c9673f','#e3b65a'),('#4a4f7a','#efe3d2','#c98a9a','#dcb45c'))[n%3];s,c=toile(1024,704,A[0])
        for i,(m,col) in enumerate(((18,A[1]),(34,A[2]),(84,A[1]),(94,A[0]))):c.rectangle(m,m,1024-2*m,704-2*m);c.set_source_rgb(*h(col));c.fill()
        for i in range(23):[poly(c,[(59+i*41.2,y-17),(59+i*41.2+15,y),(59+i*41.2,y+17),(59+i*41.2-15,y)],A[3]) for y in(59,645)]
        for j in range(15):[poly(c,[(x,59+j*42-17),(x+15,59+j*42),(x,59+j*42+17),(x-15,59+j*42)],A[3]) for x in(59,965)]
        for x,q in((512,1.),(270,.62),(754,.62)):
            for z,col in((210,A[2]),(172,A[1]),(140,A[0]),(84,A[3]),(46,A[1])):etoile(c,x,352,z*q,col,8,.78)
        [fleur(c,x,y,26,A[1],A[3],8) for x in(150,390,634,874) for y in(150,554)];im=bruit(fin(s),.10,20);im[::3]=(im[::3]*.94).astype(np.uint8);return im
    if k=='fenetre':
        n=int((a or[0])[0]);r=random.Random(n);s,c=toile(256,384,('#5f7f95','#6b8496','#54707f','#7d8f98')[n%4]);g=cairo.LinearGradient(0,0,256,384);g.add_color_stop_rgba(0,.86,.93,.97,.75);g.add_color_stop_rgba(.55,.5,.6,.68,.1);c.set_source(g);c.paint()
        if n%5!=4:
            for q in(0,1):
                w=r.uniform(50,88);x=0 if q==0 else 256-w;c.rectangle(x,0,w,384);c.set_source_rgb(*h(('#efe4d0','#e6c9b4','#d9dfe0','#e9d7a4')[n%4]));c.fill();[(c.rectangle(x+i*w/4,0,w/11,384),c.set_source_rgba(.3,.25,.25,.16),c.fill()) for i in range(4)]
        if n%3==0:c.rectangle(0,0,256,r.uniform(60,190));c.set_source_rgb(*h('#e9dfca'));c.fill();
        if n%4==1:ell(c,128,350,34,44,'#6f9a5a');c.rectangle(104,352,48,32);c.set_source_rgb(*h('#b5643f'));c.fill()
        poly(c,[(150,0),(210,0),(60,384),(0,384)],'#dbe8ee') if False else None;c.move_to(170,0);c.line_to(226,0);c.line_to(90,384);c.line_to(34,384);c.close_path();c.set_source_rgba(1,1,1,.16);c.fill();return fin(s)
    if k=='vitrine':
        t=(a or['pain'])[0];s,c=toile(896,512,'#4a4048');r=random.Random(len(t));g=cairo.RadialGradient(448,120,40,448,200,560);g.add_color_stop_rgb(0,.98,.86,.62);g.add_color_stop_rgb(1,.42,.33,.32);c.set_source(g);c.paint()
        for j in range(3):
            y=170+j*148;c.rectangle(24,y,848,14);c.set_source_rgb(*h('#8a5f3c'));c.fill();x=44
            while x<830:
                if t=='pain':w=r.uniform(56,96);ell(c,x+w/2,y-24,w/2,26,r.choice(('#d9954a','#c47a35','#e3ac62')));[(c.move_to(x+w*q,y-38),c.line_to(x+w*q+8,y-18)) for q in(.3,.5,.7)];c.set_source_rgb(*h('#f3d59a'));c.set_line_width(4);c.stroke()
                elif t=='livres':w=r.uniform(16,34);H=r.uniform(74,112);c.rectangle(x,y-H,w,H);c.set_source_rgb(*h(r.choice(('#b5463c','#3f6f8f','#d9a24a','#5f8a5a','#75558a','#e9dfca'))));c.fill();c.rectangle(x+3,y-H*.7,w-6,8);c.set_source_rgba(1,1,1,.6);c.fill()
                elif t=='fleurs':w=r.uniform(60,84);c.rectangle(x+w*.3,y-40,w*.4,40);c.set_source_rgb(*h('#b5643f'));c.fill();[feuille(c,x+w/2,y-38,46,-1.57+d,'#6f9a5a') for d in(-.9,-.4,.4,.9)];[fleur(c,x+w/2+d*22,y-84+abs(d)*12,14,r.choice(('#e39a9a','#f0cf7a','#ffffff','#c79ad0'))) for d in(-1,0,1)]
                else:w=r.uniform(50,80);H=r.uniform(50,96);rr(c,x,y-H,w,H,6);c.set_source_rgb(*h(r.choice(('#c8674a','#5b86b8','#dba54a','#7fa078','#9a78a8'))));c.fill();rr(c,x+8,y-H*.68,w-16,H*.34,4);c.set_source_rgb(*h('#f6efe0'));c.fill()
                x+=w+r.uniform(4,14)
        c.move_to(560,0);c.line_to(700,0);c.line_to(430,512);c.line_to(290,512);c.close_path();c.set_source_rgba(1,1,1,.13);c.fill();return fin(s)
    if k=='texte':
        t,e,f=(a+['#f6ecd6','#8a3a2f'][len(a)-1:])[:3] if len(a)<3 else a[:3];z=200;s0=cairo.ImageSurface(cairo.FORMAT_RGB24,8,8);c0=cairo.Context(s0);c0.select_font_face(F,0,1);c0.set_font_size(z);w=c0.text_extents(t).x_advance;W=int(min(2048,w+z*1.0));s,c=toile(W,300,f);txt(c,t,W/2,152,z,e,maxw=W-z*.5);return fin(s)
    if k=='craie':
        s,c=toile(1536,480,'#2f5547');im=bruit(fin(s),.10,3);s=cairo.ImageSurface(cairo.FORMAT_ARGB32,1536,480);c=cairo.Context(s);L=(a or['']) [0].split('/');z=min(118,360/max(1,len(L))*.86);[txt(c,t,768,240+(i-(len(L)-1)/2)*z*1.22,z,'#f2f1e4',False,maxw=1420,ital=True) for i,t in enumerate(L)];s.flush();A_=np.ndarray((480,1536,4),np.uint8,s.get_data())[...,3:]/255.;g=np.random.default_rng(1).random((480,1536,1));return np.clip(im*(1-A_*.0)+A_*(np.array([242,241,228])-im)*(.62+.38*g),0,255).astype(np.uint8)
    if k=='ardoise':
        s,c=toile(512,768,'#2f4a40');im=bruit(fin(s),.10,3);s=cairo.ImageSurface(cairo.FORMAT_RGB24,512,768);c=cairo.Context(s);c.set_source_surface(cairo.ImageSurface.create_for_data(np.ascontiguousarray(np.dstack([im[...,::-1],np.full(im.shape[:2],255,np.uint8)])),cairo.FORMAT_RGB24,512,768),0,0);c.paint();L=(a or[''])[0].split('/');rr(c,24,24,464,720,20);c.set_source_rgb(*h('#e9e4cf'));c.set_line_width(5);c.stroke();txt(c,L[0],256,120,104,'#f0cf7a',maxw=420);c.rectangle(110,186,292,5);c.set_source_rgb(*h('#e9e4cf'));c.fill();[txt(c,t,256,280+i*110,66,'#f2f1e4',False,maxw=410,ital=True) for i,t in enumerate(L[1:])];return fin(s)
    if k=='etiquette':s,c=toile(384,256,'#f8f1e0');col=a[1] if len(a)>1 else '#b5463c';c.rectangle(12,12,360,232);c.set_source_rgb(*h(col));c.set_line_width(12);c.stroke();txt(c,a[0],192,128,92,col,maxw=310);return fin(s)
    if k=='affiche':
        t=(a or['voyage'])[0];W,H=512,704;s,c=toile(W,H,dict(voyage='#f2b56b',concert='#2f2a4a',sport='#e9dfca',espace='#26305a',fruits='#f6e3b0',ville='#e8a48a',animaux='#cfe0d2',film='#1f2a38')[t])
        if t=='voyage':ell(c,360,250,86,86,'#fbe7b0');poly(c,[(0,470),(170,250),(330,470)],'#b5643f');poly(c,[(190,470),(370,310),(512,470)],'#8f4a3a');c.rectangle(0,466,W,240);c.set_source_rgb(*h('#3f7f86'));c.fill();poly(c,[(120,560),(330,560),(290,602),(160,602)],'#f6ecd6');poly(c,[(222,552),(222,400),(318,552)],'#ffffff');poly(c,[(210,552),(210,430),(140,552)],'#e6d3b4');txt(c,'PARTIR LOIN',256,84,70,'#7a3327',maxw=440)
        elif t=='concert':[c.arc(256,330,40+i*34,0,7) or (c.set_source_rgb(*h(('#e3a53c','#c8674a','#8a5a9a')[i%3])),c.set_line_width(17),c.stroke()) for i in range(6)];ell(c,256,330,30,30,'#f6ecd6');txt(c,'CONCERT',256,74,86,'#f6ecd6',maxw=440);txt(c,'SAMEDI 21 H',256,636,50,'#e3a53c')
        elif t=='sport':ell(c,256,370,150,150,'#c8674a');[(c.arc(x,370,150,b,e),c.set_source_rgb(*h('#3a2f3a')),c.set_line_width(8),c.stroke()) for x,b,e in((90,-.98,.98),(422,2.16,4.12))];c.move_to(106,370);c.line_to(406,370);c.stroke();txt(c,'GRAND TOURNOI',256,96,60,'#3a2f3a',maxw=440);txt(c,'ENTRÉE LIBRE',256,620,46,'#c8674a')
        elif t=='espace':r=random.Random(3);[etoile(c,r.uniform(0,W),r.uniform(0,H),r.uniform(3,10),'#f6df9c') for _ in range(40)];ell(c,350,520,110,110,'#c98a9a');ell(c,350,520,180,30,'#e3b65a',-.35);poly(c,[(190,470),(150,520),(196,500)],'#d0563f');poly(c,[(290,470),(330,520),(284,500)],'#d0563f');ell(c,240,360,52,140,'#f6ecd6');ell(c,240,320,24,24,'#5b86b8');poly(c,[(212,494),(268,494),(240,580)],'#f0a53c')
        elif t=='fruits':
            for x,y,q,col in((180,300,84,'#d0563f'),(330,330,92,'#eda23f'),(240,440,80,'#8fae5a')):ell(c,x,y,q,q,col);feuille(c,x,y-q,50,-.6,'#5f8a4a');ell(c,x-q*.35,y-q*.35,q*.16,q*.22,'#ffffff',.5)
            txt(c,'5 FRUITS',256,92,76,'#7a4a2a',maxw=420);txt(c,'PAR JOUR',256,620,60,'#7a4a2a')
        elif t=='ville':r=random.Random(8);[(c.rectangle(i*64,H-(q:=r.uniform(180,420)),64,q),c.set_source_rgb(*h(('#7a4a5a','#5f4a6a','#94586a')[i%3])),c.fill(),[(c.rectangle(i*64+12+a_*24,H-q+24+b*44,12,20),c.set_source_rgb(*h('#f6d58a')),c.fill()) for a_ in(0,1) for b in range(int(q/48))]) for i in range(8)];ell(c,370,170,60,60,'#fbe7c0')
        elif t=='animaux':ell(c,256,430,130,150,'#c98a4a');ell(c,256,270,100,92,'#d99a58');[poly(c,[(256+d*92,250),(256+d*78,140),(256+d*26,196)],'#c98a4a') for d in(-1,1)];[ell(c,256+d*38,262,12,16,'#2a2340') for d in(-1,1)];poly(c,[(240,296),(272,296),(256,314)],'#7a4a3a');txt(c,'MIAOU',256,640,64,'#3f6f5a')
        else:ell(c,256,300,170,170,'#e8dcc0');poly(c,[(226,470),(286,470),(300,250),(212,250)],'#1f2a38');ell(c,256,230,40,46,'#1f2a38');poly(c,[(190,204),(322,204),(296,186),(284,146),(228,146),(216,186)],'#1f2a38');txt(c,"L'INCONNU",256,570,84,'#e8dcc0',maxw=430);txt(c,'AU CINÉMA',256,650,36,'#c8674a')
        return bruit(fin(s),.04)
    raise KeyError('image inconnue : '+nom)
_vu={}
def make(nom):
    """image RVB dont les cotes sont des puissances de 2 (le moteur l'exige)"""
    if nom not in _vu:
        a=motif(nom) if nom in REP else image(nom);p=[int(min(2048,max(64,2**round(math.log2(q)+.2)))) for q in a.shape[:2]];_vu[nom]=a if a.shape[:2]==tuple(p) else cv2.resize(a,(p[1],p[0]),interpolation=cv2.INTER_AREA if p[0]<a.shape[0] else cv2.INTER_CUBIC)
    return _vu[nom]
def moyenne(nom):
    """couleur moyenne (lumiere lineaire) : sert au calcul de la lumiere du lieu"""
    m=make(nom).reshape(-1,3).mean(0)/255;return np.where(m<=.04045,m/12.92,((m+.055)/1.055)**2.4)
