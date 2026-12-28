"""Objets du quotidien pour remplir un lieu. Premier argument : le Kit K. Un lieu vivant = 25 objets ou plus, a des hauteurs differentes, un peu de travers.
Position (x,y,z) = centre, dessous. yaw tourne l'objet ; son devant est vers -y quand yaw=0."""
import math,random,numpy as np
from .parts import On,PI,_dk,table,tree
C_=math.cos;S_=math.sin
def cadre(K,x,y,z,w,h,art,yaw=0.,bois='#8a5f3c',b=.035,rot=0.):
    """tableau, affiche ou photo encadree (bois=None : simple papier punaise)"""
    n=(S_(yaw),-C_(yaw))
    if bois:
        for a,c,ww,hh in((0,-b,w+2*b,b),(0,h,w+2*b,b),(-w/2-b/2,0,b,h),(w/2+b/2,0,b,h)):K.box(x+a*C_(yaw)+n[0]*.012,y+a*S_(yaw)+n[1]*.012,z+c,ww,.035,hh,bois,'wood',.006,rz=yaw)
    K.panneau(x+n[0]*.018,y+n[1]*.018,z,w,h,art,yaw,rot=rot)
    if not bois:K.ball(x+n[0]*.03,y+n[1]*.03,z+h-.03,.016,'#d0453a',sub=2)
def horloge(K,x,y,z,r=.2,yaw=0.,col='#7a3f33'):
    O=On(K,(x,y,z),yaw);O.cyl(0,0,0,r*1.14,.07,col,axis='y',n=36,bevel=.02);n=28;a=np.linspace(0,2*PI,n,endpoint=False);P=[O.p(C_(t)*r,-.040,S_(t)*r) for t in a]+[O.p(0,-.040,0)];uv=[(.5+C_(t)*.49,.5-S_(t)*.49) for t in a]+[(.5,.5)];K.add(P,[[i,(i+1)%n,n] for i in range(n)],'#ffffff','horloge',uv=uv)
def radiateur(K,x,y,w=1.,h=.62,yaw=0.,col='#efe9dd'):
    O=On(K,(x,y,.10),yaw);n=int(w/.095);[O.box(-w/2+(i+.5)*w/n,0,0,w/n*.72,.11,h,col,bevel=.03) for i in range(n)];[O.tube([(-w/2,0,z),(w/2,0,z)],.022,col,8) for z in(.08,h-.08)];O.tube([(w/2,0,.08),(w/2+.09,0,.08),(w/2+.09,0,-.10)],.016,'#c9a25a',7);O.cyl(w/2+.06,0,.06,.035,.07,'#f7f3ea',axis='x',n=12)
def plante(K,x,y,z=0.,s=1.,genre='large',seed=0,pot='#b9694a'):
    """genre : large (feuilles), palmier, cactus, tombante, herbes"""
    r=random.Random(seed+int(x*17+y*31));K.lathe(x,y,z,[(.10*s,0),(.13*s,.02*s),(.17*s,.22*s),(.19*s,.23*s),(.19*s,.28*s),(.15*s,.28*s),(.14*s,.24*s)],pot,n=22);K.cyl(x,y,z+.22*s,.145*s,.02*s,'#4a3628',n=16);V=('#4f7f4a','#6a9a55','#3d6b45')
    def feuille(b,t,w,col):
        b,t=np.array(b,float),np.array(t,float);d=t-b;u=np.cross(d,(0,0,1.));u/=np.linalg.norm(u)+1e-9;m=b+d*.45+[0,0,.12*np.linalg.norm(d)];P=[b,m+u*w,t,m-u*w,m+[0,0,-.02*s]];K.add(P,[[0,1,4],[1,2,4],[2,3,4],[3,0,4],[4,1,0],[4,2,1],[4,3,2],[4,0,3]],col)
    if genre=='cactus':K.lathe(x,y,z+.24*s,[(.07*s,0),(.09*s,.10*s),(.09*s,.34*s),(.05*s,.44*s),(0,.46*s)],'#5f8f5a',n=12);[(K.tube([(x+q*.08*s,y,z+a*s),(x+q*.17*s,y,z+a*s),(x+q*.18*s,y,z+(a+.14)*s)],.036*s,'#5f8f5a',8),K.ball(x+q*.18*s,y,z+(a+.15)*s,.037*s,'#5f8f5a',sub=2)) for q,a in((-1,.40),(1,.48))];K.ball(x,y,z+.71*s,.035*s,'#e39a9a',sub=2);return
    if genre=='tombante':
        for i in range(12):a=i*.524+r.uniform(-.2,.2);R=r.uniform(.18,.27)*s;L=r.uniform(.18,.55)*s;P=[(x,y,z+.26*s),(x+C_(a)*R*.7,y+S_(a)*R*.7,z+.34*s),(x+C_(a)*R,y+S_(a)*R,z+.18*s),(x+C_(a)*R*1.04,y+S_(a)*R*1.04,z+.24*s-L)];K.tube(P,.006*s,'#4f7f4a',4);[feuille(np.array(P[2])+(np.array(P[3])-P[2])*q,np.array(P[2])+(np.array(P[3])-P[2])*q+[C_(a+j*2.2)*.07*s,S_(a+j*2.2)*.07*s,-.03*s],.028*s,V[(i+j)%3]) for j,q in enumerate((0,.35,.7,1.))]
        return
    n,L,w=dict(large=(13,.62,.11),palmier=(16,.80,.05),herbes=(26,.24,.022))[genre]
    for i in range(n):
        a=i*2.4+r.uniform(-.2,.2);q=(i+1)/n;H=(.45+.55*(1-q))*L*s;R=(.25+.55*q)*L*s;b=(x,y,z+.24*s);k=(x+C_(a)*R*.45,y+S_(a)*R*.45,z+.24*s+H*.85);K.tube([b,((b[0]+k[0])/2,(b[1]+k[1])/2,(b[2]+k[2])/2+.05*s),k],.010*s,'#5b7f45',5);feuille(k,(x+C_(a)*R*1.25,y+S_(a)*R*1.25,z+.24*s+H*(.95-.35*q)),w*s,V[i%3])
def livres(K,x,y,z,n=4,yaw=0.,seed=0):
    r=random.Random(seed);h=z
    for i in range(n):t=r.uniform(.025,.05);K.box(x+r.uniform(-.01,.01),y,h,r.uniform(.20,.27),r.uniform(.15,.19),t,r.choice(('#b5463c','#3f6f8f','#d9a24a','#5f8a5a','#75558a','#e9dfca')),bevel=.006,rz=yaw+r.uniform(-.25,.25));h+=t
    return h
def tasse(K,x,y,z,col='#c8674a',s=1.):K.lathe(x,y,z,[(.032*s,0),(.042*s,.01*s),(.044*s,.09*s),(.038*s,.09*s),(.036*s,.075*s)],col,n=18);a=np.linspace(-1.4,1.4,7);K.tube([(x+(.04+.028*C_(t))*s,y,z+(.048+.028*S_(t))*s) for t in a],.006*s,col,6)
def bouteille(K,x,y,z,col='#5f8a5a',s=1.,art=None):K.lathe(x,y,z,[(.036*s,0),(.04*s,.02*s),(.04*s,.17*s),(.015*s,.23*s),(.015*s,.29*s),(0,.29*s)],col,n=18);K.cyl(x,y,z+.06*s,.0408*s,.07*s,'#f6efe0',n=18)
def assiettes(K,x,y,z,n=5,r=.11):[K.lathe(x,y,z+i*.014,[(r*.6,0),(r,.018),(r*.98,.022),(r*.58,.006)],('#f6f1e6','#e6dcc8')[i%2],n=24) for i in range(n)]
def bocal(K,x,y,z,art,r=.07,h=.18,col='#e9dfca'):
    K.cyl(x,y,z,r,h,col,n=20,bevel=.012);K.cyl(x,y,z+h,r*.86,.035,'#a8713f','wood',n=20,bevel=.008);w=r*1.3;K.panneau(x,y-r*1.005,z+h*.25,w,h*.5,art)
def bouilloire(K,x,y,z,col='#b5463c'):K.lathe(x,y,z,[(.09,0),(.115,.02),(.11,.13),(.07,.19),(.02,.205)],col,n=24);K.ball(x,y,z+.215,.018,'#33304a',sub=2);K.tube([(x+.10,y,z+.08),(x+.17,y,z+.15),(x+.19,y,z+.175)],[.022,.016,.013],col,8);a=np.linspace(.35,PI-.35,9);K.tube([(x+C_(t)*.095,y,z+.15+S_(t)*.13) for t in a],.011,'#33304a',7)
def grille_pain(K,x,y,z,yaw=0.,col='#e9dfca'):O=On(K,(x,y,z),yaw);O.box(0,0,.015,.30,.17,.18,col,bevel=.05);[O.box(0,q*.035,.18,.22,.028,.02,'#3a3344',bevel=.004) for q in(-1,1)];[O.box(0,q*.035,.17,.17,.018,.07,'#c98a4a',bevel=.012) for q in(-1,1)];O.box(.155,0,.11,.02,.04,.02,'#33304a',bevel=.005);O.box(0,0,0,.27,.14,.02,'#33304a',bevel=.005)
def ustensiles(K,x,y,z,pot='#7d8f96'):
    K.lathe(x,y,z,[(.055,0),(.065,.01),(.07,.15),(.06,.15),(.055,.13)],pot,n=20)
    for i,(a,c) in enumerate(((.2,'#a8713f'),(1.6,'#c98a4a'),(3.1,'#8a5f3c'),(4.5,'#b5463c'))):q=(x+C_(a)*.055,y+S_(a)*.05,z+.30);K.tube([(x+C_(a)*.015,y+S_(a)*.015,z+.06),q],.008,c,6);K.ball(*q,.028,c,sub=2,sq=(1,.35,1.4)) if i%2==0 else K.box(q[0],q[1],q[2]-.03,.045,.01,.08,c,bevel=.004)
def planche(K,x,y,z,yaw=0.,pain=True):
    K.box(x,y,z,.36,.24,.022,'#c98a4a','wood',.01,rz=yaw)
    if pain:K.ball(x-.05,y,z+.07,.075,'#c47a35',sub=3,sq=(1.7,.85,.75));[K.box(x+.10+i*.032,y,z+.022,.018,.10,.085,'#e9c98a',bevel=.008,rz=yaw,ry=.22) for i in range(2)]
def torchon(K,x,y,z,w=.22,h=.36,col='#c8674a',tex='vichy'):K.box(x,y,z,w,.022,h,col,tex,.006)
def prise(K,x,y,z,yaw=0.):O=On(K,(x,y,z),yaw);O.box(0,0,0,.085,.014,.085,'#f7f3ea',bevel=.006);O.cyl(0,-.008,.042,.026,.006,'#d9d3c6',axis='y',n=14)
def interrupteur(K,x,y,z,yaw=0.):O=On(K,(x,y,z),yaw);O.box(0,0,0,.08,.014,.08,'#f7f3ea',bevel=.006);O.box(0,-.012,.02,.03,.012,.04,'#e6dfd0',bevel=.004)
def corbeille(K,x,y,col='#7d8f96',papier=True):
    K.lathe(x,y,0,[(.10,0),(.14,.30),(.15,.30),(.13,.28),(.095,.03)],col,n=20)
    if papier:[K.ball(x+dx,y+dy,.29+dz,.045,'#f6f1e6',sub=1,rough=.3) for dx,dy,dz in((0,.03,0),(-.05,-.02,-.01),(.05,-.03,.01))];K.ball(x+.24,y-.08,.035,.036,'#f6f1e6',sub=1,rough=.3)
def pateres(K,x,y,z,w=1.,yaw=0.):
    O=On(K,(x,y,z),yaw);O.box(0,0,0,w,.03,.09,'#8a5f3c','wood',.01)
    for i,(c,t,l) in enumerate((('#3f6f8f','flat',.72),('#c98a3f','cloth',.60),('#8a3f3a','rayures',.50))):q=-w/2+(i+.5)*w/3;O.tube([(q,-.02,.045),(q,-.075,.05),(q,-.08,.08)],.010,'#c9a25a',6);P=[[(q+a*wd*C_(j/14*2*PI)*.5,-.085+.055*S_(j/14*2*PI)*b,zz) for j in range(14)] for a,wd,b,zz in((1,.05,.4,.06),(1,.24,.9,-.05),(1,.28,1.1,-l*.5),(1,.32,1.2,-l))];K.ring([[O.p(*p) for p in R] for R in P][::-1],c,t)
def sac_a_dos(K,x,y,z=0.,yaw=0.,col='#c8674a'):O=On(K,(x,y,z),yaw);O.box(0,0,0,.30,.18,.40,col,'cloth',.08);O.box(0,-.10,.04,.23,.07,.18,_dk(col,.86),'cloth',.03);O.tube([(-.05,.0,.38),(0,0,.46),(.05,0,.38)],.012,_dk(col,.6),7);O.box(0,-.139,.15,.17,.008,.012,'#e9c36a',bevel=0)
def chaussures(K,x,y,yaw=0.,col='#b5463c'):
    O=On(K,(x,y,0),yaw)
    for q,a in((-.075,.05),(.075,-.12)):O.box(q,a,0,.095,.25,.025,'#f7f3ea',bevel=.012);O.box(q,a+.05,.02,.085,.14,.085,col,bevel=.03);O.box(q,a-.06,.02,.085,.12,.05,col,bevel=.024)
def coussin(K,x,y,z,col='#d9a24a',tex='pois',yaw=0.,s=.40,rx=-.35):K.box(x,y,z,s,.14,s,col,tex,.06,rz=yaw,rx=rx)
def canape(K,x,y,yaw=0.,w=2.1,col='#5f7f78'):
    O=On(K,(x,y,0),yaw);[O.cyl(a*(w/2-.12),b*.30,0,.03,.12,'#6a4a33',n=10) for a in(-1,1) for b in(-1,1)];O.box(0,0,.11,w,.86,.18,_dk(col,.9),'cloth',.05);O.box(0,.34,.25,w,.22,.56,col,'cloth',.09);[O.box(q*(w/2-.10),-.02,.12,.22,.84,.44,col,'cloth',.09) for q in(-1,1)];n=2 if w<2.2 else 3;W=(w-.42)/n;[(O.box(-w/2+.21+(i+.5)*W,-.10,.27,W-.015,.62,.17,col,'cloth',.06),O.box(-w/2+.21+(i+.5)*W,.20,.42,W-.03,.16,.38,_dk(col,1.0),'cloth',.07)) for i in range(n)]
    return O
def fauteuil(K,x,y,yaw=0.,col='#c98a3f'):return canape(K,x,y,yaw,1.02,col) if False else _fauteuil(K,x,y,yaw,col)
def _fauteuil(K,x,y,yaw,col):O=On(K,(x,y,0),yaw);[O.cyl(a*.30,b*.28,0,.026,.14,'#6a4a33',n=10) for a in(-1,1) for b in(-1,1)];O.box(0,0,.12,.80,.78,.16,_dk(col,.9),'cloth',.05);O.box(0,-.06,.26,.52,.60,.17,col,'cloth',.06);O.box(0,.30,.24,.80,.20,.66,col,'cloth',.09);[O.box(q*.34,-.02,.14,.17,.74,.40,col,'cloth',.07) for q in(-1,1)];return O
def tele(K,x,y,z,w=1.2,yaw=0.,art='affiche|ville',em=.0):O=On(K,(x,y,z),yaw);O.box(0,0,0,w*.36,.20,.02,'#2f2d3a',bevel=.006);O.box(0,.02,.02,.06,.05,.08,'#2f2d3a',bevel=.006);O.box(0,0,.08,w,.05,w*.58,'#2f2d3a',bevel=.012);X,Y,Z=O.p(0,-.029,.105);K.box(X,Y,Z,w-.05,.004,w*.58-.05,'#3f5f74',bevel=0,rz=yaw,em=em)
def lampadaire(K,x,y,h=1.6,col='#e9d2a4',power=8.):K.cyl(x,y,0,.15,.03,'#5a4a44',n=24,bevel=.01);K.tube([(x,y,0),(x,y,h)],.013,'#5a4a44',8);K.lathe(x,y,h-.05,[(.21,0),(.13,.28)],col,n=26,em=.9);K.lamp((x,y,h+.08),power)
def guirlande(K,a,b,n=12,sag=.18,power=0.):
    P=lambda t:np.array([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t-sag*4*t*(1-t)]);K.tube([P(i/30) for i in range(31)],.005,'#4a4458',4);[(K.cyl(*(P((i+.5)/n)-[0,0,.035]),.010,.025,'#4a4458',n=8),K.ball(*(P((i+.5)/n)-[0,0,.052]),.022,'#ffe3a4',sub=2,em=1.5)) for i in range(n)]
def linge(K,a,b,n=6,seed=1):
    r=random.Random(seed);K.tube([a,((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2-.12),b],.008,'#5b5470',5)
    for i in range(n):t=(i+.5)/n;p=np.array(a)+(np.array(b)-a)*t;z=p[2]-.12*4*t*(1-t);w=r.uniform(.35,.55);H=r.uniform(.4,.8);K.box(p[0],p[1],z-H,w,.03,H,r.choice(('#f6f1e6','#8fb7cf','#e0a08a','#e3c36a','#a9bf95')),r.choice(('cloth','rayures','vichy','flat')),.012,rz=math.atan2(b[1]-a[1],b[0]-a[0]))
# ---------------------------------------------------------------- dehors
def enseigne(K,x,y,z,texte,w=2.6,h=.44,yaw=0.,encre='#f6ecd6',fond='#8a3a2f'):O=On(K,(x,y,z),yaw);O.box(0,0,0,w,.09,h,fond,'wood',.02);X,Y,_=O.p(0,-.048);K.panneau(X,Y,z+.03,min(w-.1,(h-.06)*(.42*len(texte)*2+2.4)*.72),h-.06,f'texte|{texte}|{encre}|{fond}',yaw)
def drapeau(K,x,y,z,art,yaw=0.,s=.62,col='#33405e'):
    """enseigne ronde qui depasse du mur"""
    O=On(K,(x,y,z),yaw);O.tube([(0,0,s*.62),(0,-s*1.1,s*.62)],.018,col,7);O.box(0,-s*.62,0,.05,s*.84,s*.52,col,bevel=.02);[K.panneau(*O.p(q*.030,-s*.62)[:2],z+.03,s*.76,s*.44,art,yaw+q*PI/2) for q in(-1,1)]
def voiture(K,x,y,yaw=0.,col='#b5463c',z=0.):
    """petite citadine ronde ; avance vers +x local"""
    O=On(K,(x,y,z),yaw);w=1.55
    def prof(pts,W,c,y0=0.,tex='flat'):O.poly(pts,W,c,tex,y0-W/2)
    prof([(-1.75,.34),(1.78,.34),(1.86,.56),(1.80,.78),(1.10,.90),(-1.60,.94),(-1.84,.80),(-1.86,.50)],w,col);prof([(-1.52,.90),(1.00,.88),(.52,1.40),(.30,1.47),(-1.05,1.47),(-1.32,1.36)],w*.86,'#3b4c5c');prof([(-1.30,1.37),(-1.05,1.485),(.30,1.485),(.54,1.39),(.44,1.37),(.28,1.43),(-1.03,1.43),(-1.22,1.35)],w*.88,col);[O.box(q,sg*w*.432,.92,.07,.03,.50,col,bevel=.01) for q in(-.32,) for sg in(-1,1)]
    for q in(-1.12,1.12):
        for sg in(-1,1):O.cyl(q,sg*(w/2-.10),.33,.33,.22,'#2f2d3a',axis='y',n=26,bevel=.03);O.cyl(q,sg*(w/2+.012),.33,.19,.02,'#d9d5cc',axis='y',n=20);O.cyl(q,sg*(w/2+.024),.33,.05,.02,'#8d8a90',axis='y',n=12)
    O.box(0,0,.26,3.5,w*.9,.12,'#3a3844',bevel=.03);[O.ball(1.80,sg*.52,.68,.11,'#fff3d0',sub=3,sq=(.4,1,1),em=.25) for sg in(-1,1)];[O.box(-1.85,sg*.58,.62,.03,.16,.13,'#c4342c',bevel=.01) for sg in(-1,1)];[O.box(q,0,.36,.09,w*.98,.12,'#d9d5cc',bevel=.03) for q in(1.86,-1.88)];[O.box(sg0,0,.44,.012,.44,.10,'#f6f1e6',bevel=0) for sg0 in(1.912,-1.932)];[O.box(-.16,sg*(w/2+.006),.78,.16,.012,.025,'#d9d5cc',bevel=.004) for sg in(-1,1)];[O.box(.72,sg*(w/2+.07),.94,.09,.16,.10,col,bevel=.03) for sg in(-1,1)]
def velo(K,x,y,yaw=0.,col='#3f7f86',z=0.):
    O=On(K,(x,y,z),yaw);R=.31
    for q in(-.5,.5):a=np.linspace(0,2*PI,25);O.tube([(q+C_(t)*R,0,R+S_(t)*R) for t in a],.020,'#33304a',6);[O.tube([(q,0,R),(q+C_(t)*R,0,R+S_(t)*R)],.004,'#b9b5ac',3) for t in a[:-1:3]]
    T=lambda P,r=.016,c=col:O.tube(P,r,c,7);T([(-.5,0,R),(-.10,0,.32),(.38,0,.72),(-.20,0,.74),(-.10,0,.32)]);T([(-.5,0,R),(-.20,0,.74)]);T([(.5,0,R),(.38,0,.72),(.35,0,.92)]);T([(-.20,0,.74),(-.23,0,.86)],.013,'#8d8a90');O.box(-.25,0,.85,.24,.11,.05,'#6a4a33',bevel=.02);T([(.28,-.22,.95),(.36,0,.93),(.28,.22,.95)],.013,'#8d8a90');O.box(.58,0,.66,.24,.26,.18,'#c98a4a','wood',.02);O.cyl(-.10,0,.32,.08,.02,'#8d8a90',axis='y',n=16)
def poubelle(K,x,y,z=0.,col='#4f6f5a'):K.cyl(x,y,z,.22,.72,col,n=22,bevel=.03);K.cyl(x,y,z+.72,.24,.05,_dk(col,.8),n=22,bevel=.015);[K.cyl(x,y,z+q,.226,.03,_dk(col,.85),n=22) for q in(.18,.36,.54)]
def boite_lettres(K,x,y,z=0.,yaw=0.):O=On(K,(x,y,z),yaw);O.box(0,0,0,.07,.07,.75,'#5a4a44',bevel=.01);O.box(0,0,.72,.42,.30,.58,'#dba23a',bevel=.05);O.box(0,-.155,1.12,.28,.02,.035,'#33304a',bevel=.005);X,Y,_=O.p(0,-.158);K.panneau(X,Y,z+.84,.28,.17,'texte|LETTRES|#5a3a20|#f3dfa8',yaw)
def terrasse(K,x,y,z=0.,col='#8a3a2f',paras=True,seed=0):
    """table ronde, 2 chaises, tasses, parasol"""
    K.cyl(x,y,z,.18,.03,'#4a4458',n=18);K.cyl(x,y,z,.028,.66,'#4a4458',n=10);K.cyl(x,y,z+.65,.34,.03,'#e9dfca',n=28,bevel=.01);tasse(K,x-.12,y-.06,z+.68,'#f6f1e6',.9);tasse(K,x+.13,y+.05,z+.68,'#f6f1e6',.9);K.box(x+.02,y+.18,z+.68,.10,.05,.10,'#5a4a44',bevel=.008)
    for q in(-1,1):
        O=On(K,(x+q*.62,y+.04,z),-q*PI/2);O.box(0,0,.36,.40,.38,.035,'#c98a4a','wood',.012);[O.tube([(a*.17,b*.16,0),(a*.17,b*.16,.36)],.014,'#4a4458',6) for a in(-1,1) for b in(-1,1)];O.tube([(-.17,.17,.36),(-.18,.21,.78),(.18,.21,.78),(.17,.17,.36)],.014,'#4a4458',6);O.box(0,.205,.56,.33,.02,.16,'#c98a4a','wood',.01)
    if paras:K.cyl(x,y+.42,z,.02,2.3,'#c98a4a','wood',n=10);n=10;[K.add([(x,y+.42,z+2.42),(x+C_(a0)*1.15,y+.42+S_(a0)*1.15,z+2.05),(x+C_(a1)*1.15,y+.42+S_(a1)*1.15,z+2.05)],[[0,1,2],[0,2,1]],col if i%2 else '#f0e4cc','cloth') for i in range(n) for a0,a1 in((i/n*2*PI,(i+1)/n*2*PI),)]
def panneau_route(K,x,y,z=0.,yaw=0.,genre='passage'):
    O=On(K,(x,y,z),yaw);O.cyl(0,.03,0,.028,2.5,'#9a97a0',n=10)
    if genre=='stop':a=[PI/8+i*PI/4 for i in range(8)];O.poly([(C_(t)*.31,2.32+S_(t)*.31) for t in a],-.02,'#f6f1e6');O.poly([(C_(t)*.285,2.32+S_(t)*.285) for t in a],-.02,'#bf3a30',y=-.012);X,Y,_=O.p(0,-.036);K.panneau(X,Y,z+2.24,.42,.16,'texte|STOP|#f6f1e6|#bf3a30',yaw)
    else:O.box(0,0,2.05,.52,.02,.52,'#3f6f9f',bevel=.01);O.poly([(-.18,2.12),(.18,2.12),(0,2.48)],-.012,'#f6f1e6',y=-.012);O.ball(0,-.03,2.35,.03,'#33304a',sub=2);O.box(0,-.03,2.20,.05,.01,.12,'#33304a',bevel=0)
def plaque_egout(K,x,y,z=0.):K.cyl(x,y,z,.33,.012,'#7a7680',n=28);[K.box(x,y-.24+i*.08,z+.011,.40-abs(i-3)*.05,.03,.006,'#5b5862',bevel=0) for i in range(7)]
def passage_pieton(K,x,y,L=5.,w=2.4,z=.02):n=int(L/.9);[K.box(x,y-L/2+(i+.5)*L/n,z,w,.45,.008,'#f0ece2','bitume',0) for i in range(n)]
def jardiniere(K,x,y,z=0.,w=1.2,seed=0):
    r=random.Random(seed);K.box(x,y,z,w,.42,.40,'#a8653f','wood',.03);K.box(x,y,z+.37,w-.08,.34,.04,'#4a3628',bevel=0);[K.ball(x-w/2+.12+i*(w-.24)/5,y+r.uniform(-.06,.06),z+.50+r.uniform(0,.06),.15,('#5f8a4a','#7aa35a')[i%2],'leaf',sub=3,rough=.06,f=3) for i in range(6)];[K.ball(x+r.uniform(-w/2+.1,w/2-.1),y-r.uniform(.05,.2),z+.60+r.uniform(-.05,.08),.034,r.choice(('#e3a0a8','#f0cf7a','#f6f1e6','#c8674a')),sub=2) for _ in range(16)]
def gouttiere(K,x,y,z0,z1,col='#a39a90'):K.tube([(x,y,z0),(x,y,z1)],.045,col,9);[K.cyl(x,y,z,.056,.05,_dk(col,.8),n=12) for z in np.arange(z0+.6,z1,1.4)]
def chat(K,x,y,z=0.,yaw=0.,col='#d9934f'):
    """chat assis"""
    O=On(K,(x,y,z),yaw);O.ball(0,.03,.13,.115,col,sub=3,sq=(.85,1.05,1.25));O.ball(0,-.05,.31,.078,col,sub=3);[O.lathe(q*.045,-.04,.355,[(.026,0),(.0,.055)],col,n=8) for q in(-1,1)];[O.ball(q*.028,-.122,.322,.010,'#2a2340',sub=2) for q in(-1,1)];O.ball(0,-.126,.302,.008,'#e39a9a',sub=1);[O.box(q*.045,-.09,0,.045,.10,.05,col,bevel=.02) for q in(-1,1)];O.tube([(.05,.13,.03),(.16,.10,.03),(.18,0,.035),(.12,-.06,.04)],[.024,.022,.02,.014],col,8)
