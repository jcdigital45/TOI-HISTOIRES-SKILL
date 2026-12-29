"""Le grand luxe : marbre, dorures, velours, cristal, voitures de sport, jardins tailles. Premier argument : le Kit K.
Position = centre, dessous. yaw tourne l'objet ; son devant est vers -y quand yaw=0. Tout est neuf, propre, range."""
import math,random,numpy as np
from .parts import On,PI,_dk,tree,bush,hedge,room
from .objets import plante,livres,tasse
C_,S_=math.cos,math.sin
OR='#e8b84a';ROSE='#e2a184';ARG='#dfe3ea';CREME='#f3ebdc';MARINE='#22335a';EMERAUDE='#1f5a4c';BORDEAUX='#6e2238';NUIT='#1b1d2b'
def moulure(K,x,y,z,w,h,yaw=0.,b=.022,col=OR):
    """cadre dore en relief sur un mur"""
    O=On(K,(x,y,z),yaw);[O.box(0,0,q,w,.022,b,col,'or',.005) for q in(0,h-b)];[O.box(q,0,0,b,.022,h,col,'or',.005) for q in(-w/2+b/2,w/2-b/2)]
def tableau(K,x,y,z,w,h,n=0,yaw=0.,b=.055):
    O=On(K,(x,y,z),yaw);[O.box(0,0,q,w+2*b,.06,b,OR,'or',.015) for q in(-b,h)];[O.box(q,0,0,b,.06,h,OR,'or',.015) for q in(-w/2-b/2,w/2+b/2)];O.box(0,.01,0,w,.02,h,'#8a7a5a',bevel=0);X,Y,_=O.p(0,-.004);K.panneau(X,Y,z,w,h,f'oeuvre|{n}',yaw)
    O.box(0,-.10,h+b+.10,w*.42,.03,.03,OR,'or',.01);O.tube([(0,0,h+b+.02),(0,-.09,h+b+.11)],.008,OR,6,'or');X,Y,Z=O.p(0,-.16,h+b+.08);K.lamp((X,Y,Z),1.6)
def lustre(K,x,y,z,haut,s=1.,power=26.,etages=2):
    """lustre en cristal et or. z = bas des pampilles, haut = plafond"""
    K.tube([(x,y,z+.55*s),(x,y,haut)],.012*s,OR,8,'or');K.lathe(x,y,haut-.07,[(.16*s,.07),(.13*s,.02),(.03*s,0)],OR,'or');K.lathe(x,y,z+.12*s,[(0,0),(.05*s,.03*s),(.09*s,.12*s),(.04*s,.24*s),(.07*s,.34*s),(.03*s,.46*s)],OR,'or',n=20);K.ball(x,y,z+.07*s,.055*s,'#ffffff',sub=3,em=.55)
    for e in range(etages):
        R=(.62-.24*e)*s;Z=z+(.20+.24*e)*s;n=(10,6)[e%2]
        for i in range(n):
            a=i/n*2*PI+e*.3;q=(x+C_(a)*R,y+S_(a)*R);K.tube([(x+C_(a)*.05*s,y+S_(a)*.05*s,Z+.05*s),(x+C_(a)*R*.55,y+S_(a)*R*.55,Z-.08*s),(q[0],q[1],Z)],.011*s,OR,6,'or');K.lathe(*q,Z,[(.02*s,0),(.045*s,.02*s),(.04*s,.03*s)],OR,'or',n=12);K.cyl(*q,Z+.03*s,.016*s,.08*s,CREME,n=10);K.ball(*q,Z+.135*s,.024*s,'#ffe3a4',sub=2,sq=(1,1,1.6),em=2.2);[K.ball(q[0],q[1],Z-(.05+.055*k)*s,(.022-.004*k)*s,'#ffffff',sub=2,em=.42) for k in range(3)]
        m=n*4;[K.ball(x+C_(a)*R*.97,y+S_(a)*R*.97,Z-(.045+.06*abs(math.sin(a*n/2)))*s,.013*s,'#ffffff',sub=1,em=.45) for a in np.linspace(0,2*PI,m,endpoint=False)]
    K.lamp((x,y,z-.12),power,(1.,.74,.46))
def applique(K,x,y,z,yaw=0.,power=3.):
    O=On(K,(x,y,z),yaw);O.box(0,0,-.12,.07,.03,.26,OR,'or',.012)
    for q in(-1,1):O.tube([(0,-.02,-.02),(q*.09,-.10,-.05),(q*.10,-.10,.02)],.009,OR,6,'or');X,Y,Z=O.p(q*.10,-.10,.02);K.lathe(X,Y,Z,[(.055,0),(.035,.10)],'#fff0cf',n=14,em=1.1)
    X,Y,Z=O.p(0,-.22,.10);K.lamp((X,Y,Z),power,(1.,.72,.42))
def lampe(K,x,y,z,s=1.,pied=OR,tex='or',power=5.):K.lathe(x,y,z,[(.07*s,0),(.075*s,.015*s),(.025*s,.04*s),(.06*s,.14*s),(.055*s,.20*s),(.015*s,.27*s),(.012*s,.33*s)],pied,tex,n=20);K.lathe(x,y,z+.31*s,[(.15*s,0),(.10*s,.21*s)],'#fff0cf',n=26,em=.85);K.lamp((x,y,z+.42*s),power,(1.,.74,.46))
def lampadaire_or(K,x,y,h=1.7,power=9.):K.lathe(x,y,0,[(.16,0),(.16,.02),(.03,.05)],OR,'or');K.tube([(x,y,.04),(x,y,h)],.014,OR,8,'or');K.lathe(x,y,h-.04,[(.22,0),(.15,.28)],'#fff0cf',n=28,em=.9);K.lamp((x,y,h+.1),power,(1.,.74,.46))
def rideaux(K,x,z,w,h,y,col=BORDEAUX,haut=None):
    """rideaux de velours jusqu'au sol, tringle et embrasses dorees"""
    top=haut or z+h+.14
    for sg in(-1,1):
        P=[];n=22
        for zz,k in((top,1.),(1.25,.62),(1.12,.52),(.98,.60),(.02,.82)):P.append([(x+sg*(w*.5+.26-(.62*k)*(1-j/n)),y-.07-.042*math.sin(j*2.05),zz) for j in range(n+1)]+[(x+sg*(w*.5+.26-(.62*k)*(1-j/n)),y-.03-.042*math.sin(j*2.05),zz) for j in range(n,-1,-1)])
        K.ring(P if sg>0 else [q[::-1] for q in P],col,'velours');K.box(x+sg*(w*.5+.10),y-.075,1.09,.36,.10,.05,OR,'or',.02);[K.ball(x+sg*(w*.5+.02),y-.14,1.02-.03*q,.022,OR,'or',sub=2) for q in range(3)]
    K.tube([(x-w*.5-.42,y-.07,top+.03),(x+w*.5+.42,y-.07,top+.03)],.024,OR,10,'or');[K.ball(x+sg*(w*.5+.45),y-.07,top+.03,.05,OR,'or',sub=3) for sg in(-1,1)]
    n=int(w/.34);W=(w+.5)/n;[K.ring([[(x-w/2-.25+(i+.5)*W+math.cos(a)*W*.52,y-.12-.05*math.sin(a),top+.02-(.0 if k==0 else (.16+.16*math.sin((i+.5)*W/ (w+.5)*PI)**0*(.4+.6*abs(math.sin(a/2))) ))) for a in np.linspace(0,2*PI,14,endpoint=False)] for k in(1,0)],_dk(col,.92),'velours') for i in range(n)]
def salle(K,w,d,h,sol='#ffffff',stex='marbre',bas=MARINE,haut_='#d9c9a8',thaut='damas',win=(),rail=1.0,plafond='#f7f1e6',corniche=True):
    """grande piece : soubassement a boiseries dorees, mur tendu, corniche doree, plafond mouluré"""
    room(K,w,d,h,sol,bas,haut_,trim='#f7f1e4',ftex=stex,win=win,split=rail,ceil=plafond,tlo='boiserie_or',tup=thaut);Y=d/2
    for z,e in((rail+.035,.018),(.155,.016)):
        q=-w/2
        for a,b in sorted((x-ww/2-.06,x+ww/2+.06) for x,zz,ww,hh in win if zz-.12<z<zz+hh)+[(w/2,w/2)]:
            if a-q>.02:K.box((q+a)/2,Y-.05,z,a-q,.03,e,OR,'or',.004)
            q=b
        [K.box(sg*(w/2-.055),-1.,z,.03,d+2.3,e,OR,'or',.004) for sg in(-1,1)]
    if corniche:
        for o,z,hh,c,t in((.02,h-.16,.16,'#f7f1e4','flat'),(.09,h-.09,.09,'#fbf7ee','flat'),(.055,h-.185,.028,OR,'or')):K.box(0,Y-o,z,w,.10+o,hh,c,t,.02);[K.box(sg*(w/2-o),-1.,z,.10+o,d+2.3,hh,c,t,.02) for sg in(-1,1)]
def colonne(K,x,y,h,r=.17,col='#ffffff',tex='marbre'):
    K.box(x,y,0,r*3,r*3,.14,col,tex,.02);K.lathe(x,y,.14,[(r*1.3,0),(r*1.34,.04),(r*1.1,.08),(r,.10)],OR,'or');K.cyl(x,y,.24,r,h-.62,col,tex,r2=r*.88,n=28);K.lathe(x,y,h-.38,[(r*.88,0),(r*1.0,.04),(r*.95,.08),(r*1.35,.22),(r*1.4,.26)],OR,'or');K.box(x,y,h-.12,r*3.1,r*3.1,.12,col,tex,.02)
def canape_l(K,x,y,yaw=0.,w=2.4,col=EMERAUDE):
    """grand canape capitonne, assise z=.46"""
    O=On(K,(x,y,0),yaw);[O.lathe(a*(w/2-.14),b*.32,0,[(.018,0),(.034,.10),(.03,.13)],OR,'or',n=12) for a in(-1,1) for b in(-1,1)];O.box(0,0,.13,w,.90,.17,_dk(col,.9),'velours',.05);O.box(0,-.44,.15,w-.1,.02,.03,OR,'or',.008);O.box(0,.36,.26,w,.22,.62,col,'capitonne',.09);O.tube([(-w/2+.1,.33,.90),(w/2-.1,.33,.90)],.085,col,14,'velours')
    for q in(-1,1):O.box(q*(w/2-.10),-.03,.14,.20,.86,.44,col,'velours',.07);O.cyl(q*(w/2-.10),-.46+.43,.60,.125,.88,col,'velours',axis='y',n=22,bevel=.03);O.cyl(q*(w/2-.10),-.465,.60,.05,.012,OR,'or',axis='y',n=16)
    n=2 if w<2.2 else 3;W=(w-.44)/n;[O.box(-w/2+.22+(i+.5)*W,-.10,.29,W-.015,.66,.17,col,'velours',.065) for i in range(n)];return O
def fauteuil_l(K,x,y,yaw=0.,col=BORDEAUX):
    O=On(K,(x,y,0),yaw);[O.lathe(a*.30,b*.28,0,[(.016,0),(.03,.12),(.026,.15)],OR,'or',n=12) for a in(-1,1) for b in(-1,1)];O.box(0,0,.14,.82,.78,.15,_dk(col,.9),'velours',.05);O.box(0,-.06,.28,.54,.62,.17,col,'velours',.065);O.box(0,.31,.26,.80,.18,.76,col,'capitonne',.08);[O.box(q*.345,-.03,.16,.17,.74,.42,col,'velours',.07) for q in(-1,1)];O.box(0,-.385,.16,.74,.015,.025,OR,'or',.006);return O
def coussin_l(K,x,y,z,col=OR,yaw=0.,s=.40,tex='velours'):K.box(x,y,z,s,.15,s,col,tex,.065,rz=yaw,rx=-.33);
def chaise_l(K,x,y,yaw=0.,col=MARINE,h=.32):
    """chaise de velours a dossier rond, pieds dores. assise h"""
    O=On(K,(x,y,0),yaw);[O.tube([(a*.17,b*.16,h-.06),(a*.20,b*.19,0)],.016,OR,8,'or') for a in(-1,1) for b in(-1,1)];O.box(0,0,h-.07,.48,.46,.09,col,'velours',.04);O.tube([(-.17,.20,h-.02),(-.18,.23,h+.12)],.014,OR,7,'or');O.tube([(.17,.20,h-.02),(.18,.23,h+.12)],.014,OR,7,'or');O.box(0,.23,h+.08,.46,.075,.42,col,'capitonne',.055);[O.tube([(C_(a)*.235,.23,h+.29+S_(a)*.215) for a in np.linspace(0,2*PI,25)],.012,OR,6,'or')]
def table_l(K,x,y,w=1.7,d=.95,h=.62,yaw=0.,tex='marbre',col='#ffffff'):
    """plateau de marbre, pieds dores"""
    O=On(K,(x,y,0),yaw);O.box(0,0,h-.055,w,d,.055,col,tex,.02);O.box(0,0,h-.075,w-.06,d-.06,.02,OR,'or',.006)
    for q in(-1,1):X=q*(w/2-.28);[O.tube([(X,b*(d/2-.12),h-.07),(X,b*.05,h*.48),(X,b*(d/2-.14),.03)],.024,OR,10,'or') for b in(-1,1)];O.box(X,0,0,.09,d-.16,.035,OR,'or',.012)
    O.tube([(-w/2+.28,0,h*.48),(w/2-.28,0,h*.48)],.016,OR,8,'or');return O
def table_ronde(K,x,y,r=.55,h=.62,tex='marbre_noir',col='#ffffff'):K.lathe(x,y,0,[(r*.52,0),(r*.50,.025),(.05,.06),(.045,h*.5),(.05,h-.12),(r*.35,h-.05)],OR,'or',n=30);K.cyl(x,y,h-.05,r,.05,col,tex,n=48,bevel=.015);K.cyl(x,y,h-.058,r*.97,.012,OR,'or',n=48)
def console(K,x,y,yaw=0.,w=1.4,d=.42,h=.84,tex='marbre',col='#ffffff'):
    O=On(K,(x,y,0),yaw);O.box(0,0,h-.05,w,d,.05,col,tex,.015);O.box(0,0,h-.15,w-.08,d-.06,.10,NUIT,'flat',.01);O.box(0,-d/2+.022,h-.11,w-.2,.012,.02,OR,'or',.004);[O.tube([(a*(w/2-.08),b*(d/2-.07),h-.14),(a*(w/2-.05),b*(d/2-.05),h*.5),(a*(w/2-.09),b*(d/2-.08),0)],[.024,.018,.012],OR,9,'or') for a in(-1,1) for b in(-1,1)];return O
def commode(K,x,y,yaw=0.,w=1.3,d=.5,h=.86,col=NUIT,n=3):
    O=On(K,(x,y,0),yaw);O.box(0,0,.08,w,d,h-.13,col,'flat',.02);O.box(0,0,h-.05,w+.05,d+.04,.05,'#ffffff','marbre',.015);[O.lathe(a*(w/2-.07),b*(d/2-.07),0,[(.014,0),(.03,.08)],OR,'or',n=10) for a in(-1,1) for b in(-1,1)]
    for j in range(n):z=.12+j*(h-.2)/n;H=(h-.2)/n-.03;moulure(K,*O.p(0,-d/2-.008)[:2],z,w-.10,H,O.y,.012);[O.ball(q*w*.24,-d/2-.03,z+H/2,.022,OR,'or',sub=2) for q in(-1,1)]
    return O
def vase(K,x,y,z,s=1.,col='#ffffff',tex='flat',fleurs='orchidee',seed=0):
    """vase avec orchidees, roses ou branches"""
    r=random.Random(seed+3);K.lathe(x,y,z,[(.05*s,0),(.09*s,.04*s),(.11*s,.14*s),(.06*s,.25*s),(.065*s,.29*s)],col,tex,n=26);K.lathe(x,y,z+.285*s,[(.066*s,0),(.07*s,.012*s),(.055*s,.012*s)],OR,'or',n=26)
    if fleurs=='orchidee':
        for i in range(4):
            a=i*1.7+.4;P=[(x,y,z+.26*s),(x+C_(a)*.06*s,y+S_(a)*.06*s,z+.62*s),(x+C_(a)*.24*s,y+S_(a)*.20*s,z+.80*s),(x+C_(a)*.40*s,y+S_(a)*.30*s,z+.72*s)];K.tube(P,.007*s,'#5f8a4a',5)
            for k in range(6):q=.30+k*.13;j=min(int(q*3),2);t=q*3-j;c=[P[j][m]*(1-t)+P[j+1][m]*t for m in range(3)];[K.ball(c[0]+C_(b)*.028*s,c[1]-.02*s,c[2]+S_(b)*.028*s,.026*s,'#fbeef3',sub=2,sq=(1,.45,1)) for b in np.linspace(0,2*PI,6)[:-1]];K.ball(c[0],c[1]-.035*s,c[2],.012*s,'#c9417a',sub=1)
    elif fleurs=='roses':
        for i in range(17):q=(i/17)**.5;a=i*2.4;c=(x+C_(a)*.17*s*q,y+S_(a)*.17*s*q,z+(.44-.10*q*q)*s);K.ball(*c,.050*s,r.choice(('#c4304a','#d9486a','#e9b7c0','#f6ece4')),sub=3,rough=.12,f=5)
        [K.ball(x+C_(a)*.18*s,y+S_(a)*.18*s,z+.31*s,.05*s,'#4f8a4a','leaf',sub=2,sq=(1,1,.6)) for a in np.linspace(0,2*PI,9)[:-1]]
    else:[(K.tube([(x,y,z+.25*s),(x+C_(a)*.10*s,y+S_(a)*.10*s,z+.6*s),(x+C_(a)*.26*s,y+S_(a)*.26*s,z+1.0*s)],.007*s,'#6a4a33',5),[K.ball(x+C_(a)*(.08+.045*k)*s,y+S_(a)*(.08+.045*k)*s,z+(.52+.12*k)*s,.022*s,'#f6d9de',sub=1) for k in range(5)]) for a in(0,1.1,2.3,3.4,4.5,5.5)]
def buste(K,x,y,z=0.,s=1.,socle=True):
    """sculpture moderne en marbre et or sur socle"""
    if socle:K.box(x,y,z,.40*s,.40*s,.95*s,'#ffffff','marbre_noir',.015);K.box(x,y,z+.95*s,.44*s,.44*s,.03*s,OR,'or',.008);z+=.98*s
    K.cyl(x,y,z,.09*s,.05*s,NUIT,n=20,bevel=.01);a=np.linspace(-PI*.5,PI*1.35,30);K.tube([(x+C_(t)*(.20-.012*i*.5)*s,y+.05*s*S_(t*2),z+(.30+S_(t)*.22)*s) for i,t in enumerate(a)],[(.030+.022*math.sin(i/29*PI))*s for i in range(30)],OR,12,'or');K.ball(x,y,z+.30*s,.075*s,'#ffffff',sub=3)
def cheminee(K,x,y,yaw=0.,w=1.9,h=1.25):
    """cheminee de marbre blanc, feu allume"""
    O=On(K,(x,y,0),yaw);[O.box(q*(w/2-.17),0,0,.34,.34,h-.14,'#ffffff','marbre',.02) for q in(-1,1)];O.box(0,0,h-.42,w-.6,.30,.30,'#ffffff','marbre',.01);O.box(0,-.03,h-.14,w+.16,.46,.08,'#ffffff','marbre',.02);O.box(0,-.05,h-.17,w+.05,.40,.03,OR,'or',.01);O.box(0,.12,0,w-.66,.06,h-.40,'#1c1a20',bevel=0);[O.box(q*(w/2-.355),-.02,0,.02,.28,h-.42,'#2a262c',bevel=0) for q in(-1,1)];O.box(0,-.20,0,w-.2,.55,.03,'#ffffff','marbre_noir',.01)
    [O.tube([(-.28+.05*i,-.02+.05*(i%2),.10+.07*(i//2)),(.28-.04*i,.02,.11+.07*(i//2))],.045,'#5a3a28',9,'bark') for i in range(4)]
    for i in range(9):a=(i-4)*.065;H=.20+.17*math.cos(a*5)+.05*(i%2);O.lathe(a,-.02+.03*(i%3),.18,[(.035,0),(.055,H*.3),(.03,H*.7),(0,H)],('#ff8a2a','#ffc04a','#ffe08a')[i%3],n=10,em=1.7)
    X,Y,Z=O.p(0,-.42,.42);K.lamp((X,Y,Z),9.,(1.,.45,.16));O.tube([(-w/2+.36,-.30,.03),(-w/2+.36,-.30,.32),(w/2-.36,-.30,.32),(w/2-.36,-.30,.03)],.012,OR,7,'or');return O
def piano(K,x,y,yaw=0.,col='#17171f'):
    """piano a queue ; clavier vers -y, tabouret devant"""
    O=On(K,(x,y,0),yaw);P=[(-.75,-.65),(.75,-.65),(.75,.15),(.62,.55),(.25,.70),(.02,1.05),(-.35,1.22),(-.68,1.05),(-.75,.6)];n=len(P)
    for z,hh,c,k,t in((.50,.24,col,1.,'argent'),(.485,.02,OR,1.005,'or')):K.ring([[O.p(a*k,b*k,z+q) for a,b in P] for q in(0,hh)],c,t if t=='or' else 'flat')
    K.quads([O.p(a,b,.745) for a,b in((-.70,.0),(.70,.0),(.62,.5),(-.70,.55))],[(0,1,2,3)],'#b98a3a','or');D=[(-.75,1.05),(-.75,-.18),(.72,-.18),(.70,.18),(.55,.52),(.22,.68),(0,1.0),(-.35,1.2)];L=lambda a,b,o=0.:O.p(-.75+(a+.75)*C_(.72)-o*S_(.72),b,.75+(a+.75)*S_(.72)+o*C_(.72));K.ring([[L(a,b,o) for a,b in D] for o in(0,.03)],col);O.tube([(.35,.2,.75),(.12,.2,1.45)],.010,OR,6,'or')
    O.box(0,-.70,.56,1.46,.20,.05,col,bevel=.01);O.box(0,-.715,.615,1.30,.15,.018,'#fbf8f0',bevel=.004);[O.box(-.62+i*.0365,-.69,.632,.016,.09,.016,'#17171f',bevel=.003) for i in range(35) if i%7 not in(2,6)];O.box(0,-.30,.76,.60,.02,.26,col,bevel=.01,rx=-.2);[O.lathe(a,b,0,[(.02,0),(.045,.08),(.035,.2),(.06,.48)],col,n=14) for a,b in((-.62,-.5),(.62,-.5),(-.35,.9))];[O.ball(a,b,.03,.032,OR,'or',sub=2) for a,b in((-.62,-.5),(.62,-.5),(-.35,.9))]
    O.box(0,-1.22,.36,.62,.34,.09,BORDEAUX,'capitonne',.035);[O.tube([(a*.26,-1.22+b*.12,.36),(a*.27,-1.22+b*.13,0)],.016,OR,7,'or') for a in(-1,1) for b in(-1,1)];return O
def tapis_l(K,x,y,w=3.4,d=2.2,col='#f1e6d2',bord=MARINE):
    K.box(x,y,.004,w,d,.012,bord,'velours',.004);K.box(x,y,.010,w-.22,d-.22,.010,OR,'velours',.003);K.box(x,y,.012,w-.30,d-.30,.012,col,'velours',.003);[K.quads([(x+a*(w/2-.55)+C_(t)*.17*(1 if i%2 else .45),y+b*(d/2-.45)+S_(t)*.17*(1 if i%2 else .45),.0255) for i,t in enumerate(np.linspace(0,2*PI,9)[:-1])],[(0,1,2,3),(0,3,4,5),(0,5,6,7)],OR,'velours') for a in(-1,1) for b in(-1,1)]
def bibliotheque(K,x,y,yaw=0.,w=1.6,h=2.6,seed=0,col='#4a2c22',rangs=6):
    """bibliotheque en acajou, livres relies et objets d'art, eclairee"""
    O=On(K,(x,y,0),yaw);r=random.Random(seed);O.box(0,.15,0,w,.04,h,_dk(col,.8),'wood',.01);[O.box(q*w/2,0,0,.07,.36,h,col,'wood',.015) for q in(-1,1)];O.box(0,-.02,h,w+.16,.42,.10,col,'wood',.02);O.box(0,-.20,h+.02,w+.10,.02,.022,OR,'or',.006);O.box(0,0,0,w,.36,.10,col,'wood',.01);H=(h-.12)/rangs;C=('#6e2238','#22335a','#1f5a4c','#8a5a2f','#3a2a4a','#e4d6b8')
    for j in range(rangs):
        z=.10+j*H;O.box(0,0,z,w,.34,.03,col,'wood',.008);O.box(0,-.172,z+.006,w-.08,.008,.016,OR,'or',.003);q=-w/2+.08
        while q<w/2-.12:
            if r.random()<.13:
                if q+.24>w/2-.06:break
                X,Y,Z=O.p(q+.12,-.03,z+.03);k=r.randrange(3)
                if k==0:K.lathe(X,Y,Z,[(.035,0),(.07,.05),(.05,.15),(.03,.19)],r.choice(('#ffffff',MARINE)),n=18);K.lathe(X,Y,Z+.185,[(.032,0),(.036,.012)],OR,'or',n=18)
                elif k==1:K.ball(X,Y,Z+.11,.075,OR,'or',sub=3);K.box(X,Y,Z,.07,.07,.04,NUIT,bevel=.008)
                else:K.box(X,Y,Z,.12,.09,.10,'#ffffff','marbre',.01);K.ball(X,Y,Z+.14,.045,'#ffffff',sub=3)
                q+=.25;continue
            c=r.choice(C);n=r.randint(4,8);t=r.uniform(.034,.05);hh=H*r.uniform(.60,.78)
            for i in range(n):
                if q+t>w/2-.06:break
                O.box(q+t/2,-.02,z+.03,t-.002,.21,hh,c,bevel=.008);[O.box(q+t/2,-.127,z+.03+hh*v,t*.86,.003,.010,OR,'or',0) for v in(.16,.80)];q+=t
            q+=.02
    return O
def lit_l(K,x,y,w=1.6,l=2.35,col=MARINE,drap='#fbf7ef'):
    """grand lit : tete capitonnee contre le mur (y+), dessus du matelas z=.50. (x,y) = centre"""
    Y=y+l/2;K.box(x,y,.08,w,l,.20,col,'velours',.05);K.box(x,y-l/2-.01,.12,w-.1,.02,.025,OR,'or',.006);[K.lathe(x+a*(w/2-.1),y+b*(l/2-.1),0,[(.018,0),(.035,.09)],OR,'or',n=10) for a in(-1,1) for b in(-1,1)];K.box(x,y-.02,.27,w-.06,l-.10,.21,drap,bevel=.08);K.box(x,Y,0,w+.36,.14,1.45,col,'capitonne',.06);moulure(K,x,Y-.08,.02,w+.36,1.43,0,.03)
    K.box(x,y-.36,.36,w+.04,l*.62,.15,col,'velours',.065);K.box(x,y+.42,.45,w+.05,.34,.07,drap,'velours',.03);K.box(x,y-l*.36,.47,w+.06,.46,.055,OR,'velours',.025);[K.box(x+q*w*.24,Y-.27,.46,w*.45,.40,.17,drap,'velours',.075) for q in(-1,1)];[coussin_l(K,x+q*w*.22,Y-.50,.50,c,q*.1,.36) for q,c in((-1,OR),(1,col))]
def etagere_or(K,x,y,z,w=1.4,d=.24,yaw=0.):O=On(K,(x,y,z),yaw);O.box(0,0,0,w,d,.035,'#ffffff','marbre',.01);O.box(0,-d/2-.004,.004,w,.012,.027,OR,'or',.004);[O.tube([(q*w*.4,d/2-.02,-.14),(q*w*.4,-d*.25,0)],.010,OR,7,'or') for q in(-1,1)];return O
def flacon(K,x,y,z,s=1.,col='#e9c6cf'):K.box(x,y,z,.085*s,.045*s,.10*s,col,bevel=.012);K.box(x,y,z+.10*s,.03*s,.03*s,.02*s,OR,'or',.004);K.ball(x,y,z+.14*s,.024*s,OR,'or',sub=2)
def sac_l(K,x,y,z,s=1.,col=BORDEAUX,yaw=0.):
    """sac a main de cuir matelasse"""
    O=On(K,(x,y,z),yaw);O.box(0,0,0,.30*s,.12*s,.20*s,col,'capitonne',.03);O.box(0,-.062*s,.09*s,.30*s,.012,.11*s,_dk(col,.88),'velours',.006);O.box(0,-.072*s,.095*s,.06*s,.014,.035*s,OR,'or',.006);O.tube([(-.10*s,0,.19*s),(-.085*s,0,.31*s),(0,0,.36*s),(.085*s,0,.31*s),(.10*s,0,.19*s)],.010*s,OR,8,'or')
def escarpin(K,x,y,z,yaw=0.,col='#c4304a',s=1.):
    O=On(K,(x,y,z),yaw)
    for q in(-.055,.055):O.tube([(q*s,-.12*s,.018*s),(q*s,-.05*s,.03*s),(q*s,.05*s,.085*s),(q*s,.10*s,.11*s)],[.018*s,.032*s,.026*s,.030*s],col,10);O.tube([(q*s,.105*s,.10*s),(q*s,.115*s,0)],[.014*s,.006*s],OR,7,'or')
def mannequin(K,x,y,z=0.,col=EMERAUDE,s=1.):
    """robe de soiree sur buste de couture"""
    K.lathe(x,y,z,[(.19*s,0),(.19*s,.02*s),(.02*s,.05*s)],OR,'or');K.tube([(x,y,z),(x,y,z+.3*s)],.014,OR,8,'or');K.lathe(x,y,z+.12*s,[(.36*s,0),(.33*s,.12*s),(.22*s,.50*s),(.125*s,.86*s),(.155*s,1.02*s),(.17*s,1.12*s),(.13*s,1.20*s)],col,'velours',n=30);K.lathe(x,y,z+.96*s,[(.131*s,0),(.134*s,.035*s)],OR,'or',n=30);K.lathe(x,y,z+1.30*s,[(.12*s,0),(.07*s,.06*s),(.045*s,.10*s),(.045*s,.18*s)],CREME,n=22);K.ball(x,y,z+1.52*s,.045*s,OR,'or',sub=3)
def sportive(K,x,y,yaw=0.,col='#c4202e',z=0.):
    """voiture de sport basse, neuve ; avance vers +x local"""
    O=On(K,(x,y,z),yaw);w=1.86
    def prof(pts,W,c,tex='flat',em=0.):O.poly(pts,W,c,tex,-W/2,em)
    prof([(-2.15,.30),(2.20,.24),(2.28,.40),(2.10,.56),(1.15,.76),(.55,.84),(-1.25,.90),(-1.95,.86),(-2.20,.70),(-2.22,.44)],w,col);prof([(-1.90,.40),(1.95,.36),(1.95,.50),(.9,.66),(-1.7,.74)],w+.05,_dk(col,.93));prof([(-1.45,.86),(1.02,.76),(.18,1.16),(-.20,1.21),(-.85,1.18)],w*.74,'#1c2430');prof([(-1.05,1.13),(-.86,1.215),(-.20,1.235),(.12,1.19),(.02,1.17),(-.22,1.20),(-.84,1.18)],w*.76,col)
    O.box(-1.95,0,.98,.34,w*.90,.035,col,bevel=.012);[O.box(-1.92,q*.6,.86,.10,.05,.13,NUIT,bevel=.01) for q in(-1,1)];O.box(0,0,.20,4.1,w*.94,.10,'#17171f',bevel=.03);prof([(-1.0,.42),(-.55,.42),(-.45,.66),(-.95,.70)],w+.062,'#17171f')
    for q in(-1.32,1.36):
        for sg in(-1,1):
            O.cyl(q,sg*(w/2-.13),.35,.355,.28,'#17171f',axis='y',n=32,bevel=.03);O.cyl(q,sg*(w/2+.018),.35,.255,.02,NUIT,axis='y',n=28);[O.tube([(q,sg*(w/2+.034),.35),(q+C_(a)*.24,sg*(w/2+.030),.35+S_(a)*.24)],[.030,.018],OR,6,'or') for a in np.linspace(0,2*PI,11)[:-1]];O.tube([(q+C_(a)*.25,sg*(w/2+.028),.35+S_(a)*.25) for a in np.linspace(0,2*PI,25)],.014,OR,6,'or');O.cyl(q,sg*(w/2+.040),.35,.045,.02,OR,'or',axis='y',n=14)
    [(O.box(2.06,sg*.62,.50,.24,.36,.055,'#fdfaf0',bevel=.02,em=.7,ry=.30),O.box(-2.215,sg*.60,.66,.03,.50,.05,'#ff3a30',bevel=.01,em=.7),O.box(.62,sg*(w/2+.05),.86,.16,.14,.09,col,bevel=.03),O.cyl(-2.24,sg*.30,.34,.05,.06,ARG,'argent',axis='x',n=16)) for sg in(-1,1)];O.box(2.27,0,.28,.04,1.1,.14,'#17171f',bevel=.01);O.tube([(-1.2,-w/2-.028,.60),(1.0,-w/2-.028,.52)],.008,OR,5,'or');return O
def berline(K,x,y,yaw=0.,col='#1b1d2b',z=0.):
    """grande berline avec chauffeur ; avance vers +x local"""
    O=On(K,(x,y,z),yaw);w=1.84
    def prof(pts,W,c,tex='flat'):O.poly(pts,W,c,tex,-W/2)
    prof([(-2.45,.34),(2.45,.32),(2.52,.60),(2.46,.90),(1.25,1.00),(-1.75,1.02),(-2.42,.96),(-2.52,.64)],w,col);prof([(-1.80,1.0),(1.18,.98),(.62,1.42),(.40,1.49),(-1.05,1.49),(-1.38,1.42)],w*.82,'#26303c');prof([(-1.36,1.42),(-1.05,1.51),(.40,1.51),(.64,1.42),(.40,1.46),(-1.05,1.46)],w*.84,col)
    for q in(-1.55,1.60):
        for sg in(-1,1):O.cyl(q,sg*(w/2-.12),.36,.36,.24,'#17171f',axis='y',n=30,bevel=.03);O.cyl(q,sg*(w/2+.012),.36,.25,.02,ARG,'argent',axis='y',n=28);O.cyl(q,sg*(w/2+.026),.36,.07,.02,OR,'or',axis='y',n=16)
    [O.tube([(-2.3,sg*(w/2+.008),.74),(2.35,sg*(w/2+.008),.72)],.012,ARG,6,'argent') for sg in(-1,1)];O.box(2.52,0,.46,.05,.72,.42,ARG,'argent',.02);[O.box(2.55,-.28+i*.07,.49,.012,.018,.36,'#3a3d48',bevel=0) for i in range(9)];[(O.ball(2.47,sg*.66,.72,.13,'#fdfaf0',sub=3,sq=(.35,1.1,.8),em=.6),O.box(-2.52,sg*.66,.66,.03,.22,.20,'#d6322f',bevel=.01,em=.4)) for sg in(-1,1)];O.lathe(2.36,0,.92,[(.012,0),(.02,.05),(0,.11)],OR,'or',n=10);O.box(0,0,.26,4.7,w*.9,.10,'#17171f',bevel=.03);return O
def palmier(K,x,y,s=1.,seed=0):
    r=random.Random(seed);H=4.4*s;P=[(x+.10*s*math.sin(i/9*2.2),y,H*i/9) for i in range(10)];K.tube(P,[(.20-.09*i/9)*s for i in range(10)],'#a98a62',12,'bark');[K.lathe(P[i][0],P[i][1],P[i][2],[(.20*s*(1-.045*i),0),(.225*s*(1-.045*i),.05*s),(.19*s*(1-.045*i),.09*s)],'#96794f',n=12) for i in range(1,9)];X,Y,Z=P[-1]
    for i in range(18):
        a=i*2.4;e=(i%3)*.35;L=(1.9-.25*(i%3))*s;q=[(X+C_(a)*L*t,Y+S_(a)*L*t,Z+(.55-.25*e)*s*math.sin(t*2.3)-(.85+e*.6)*s*t*t) for t in np.linspace(0,1,9)];K.tube(q,.014*s,'#6f9a4a',4);d=np.array([-S_(a),C_(a),0.])
        for j in range(1,9):
            b=np.array(q[j]);f=np.array(q[j])-np.array(q[j-1]);W=.42*s*math.sin(min(1,j/8+.12)*PI*.86)+.05
            for sg in(-1,1):t=b+d*sg*W+f*.7+[0,0,-.13*s];K.add([b-f*.5,b+f*.45,t],[[0,1,2],[0,2,1]],('#4f8a3f','#68a04c','#3f7838')[(i+j)%3])
def topiaire(K,x,y,s=1.,genre='boule',pot='#ffffff',tex='marbre'):
    """arbuste taille dans un pot de marbre et or"""
    V=('#3f7a43','#4d8a4c');K.lathe(x,y,0,[(.16*s,0),(.17*s,.03*s),(.22*s,.36*s),(.25*s,.38*s),(.25*s,.44*s),(.20*s,.44*s)],pot,tex,n=26);K.lathe(x,y,.355*s,[(.222*s,0),(.228*s,.02*s)],OR,'or',n=26);z=.42*s
    if genre=='boule':K.tube([(x,y,z),(x,y,z+.45*s)],.03*s,'#8a6a48',8,'bark');K.ball(x,y,z+.72*s,.36*s,V[0],'leaf',sub=4,rough=.03,f=5)
    elif genre=='double':K.tube([(x,y,z),(x,y,z+1.1*s)],.03*s,'#8a6a48',8,'bark');[K.ball(x,y,z+q*s,R*s,V[i],'leaf',sub=4,rough=.03,f=5) for i,(q,R) in enumerate(((.42,.32),(.98,.24)))]
    else:K.lathe(x,y,z,[(.26*s,0),(.30*s,.06*s),(.20*s,.7*s),(.02*s,1.35*s),(0,1.36*s)],V[1],'leaf',n=22)
def fontaine(K,x,y,s=1.):
    K.lathe(x,y,0,[(1.5*s,0),(1.55*s,.08*s),(1.5*s,.40*s),(1.58*s,.46*s),(1.36*s,.46*s),(1.34*s,.30*s)],'#ffffff','marbre',n=44);K.cyl(x,y,.26*s,1.36*s,.06*s,'#7fd3e6','eau',n=44);K.lathe(x,y,.30*s,[(.24*s,0),(.12*s,.3*s),(.14*s,.62*s),(.72*s,.80*s),(.76*s,.86*s),(.10*s,.80*s),(.09*s,1.2*s),(.36*s,1.34*s),(.38*s,1.38*s),(0,1.34*s)],'#ffffff','marbre',n=34);K.ball(x,y,1.80*s,.12*s,OR,'or',sub=3)
    for R,z0,z1,n in((.74,1.12,.32,18),(.37,1.66,1.14,12)):[K.tube([(x+C_(a)*(R+.30*t)*s,y+S_(a)*(R+.30*t)*s,(z0+.10*t-(z0-z1+.10)*t*t)*s) for t in np.linspace(0,1,7)],.013*s,'#dff6fb',5,em=.12) for a in np.linspace(0,2*PI,n,endpoint=False)]
def transat(K,x,y,yaw=0.,col='#ffffff'):O=On(K,(x,y,0),yaw);[O.box(q*.30,0,.20,.04,1.75,.05,OR,'or',.012) for q in(-1,1)];[O.tube([(a*.30,b*.70,.2),(a*.30,b*.72,0)],.018,OR,7,'or') for a in(-1,1) for b in(-1,1)];O.box(0,-.28,.25,.60,1.12,.11,col,'velours',.04);O.box(0,.55,.40,.60,.72,.11,col,'velours',.04,rx=.62);O.box(0,.70,.62,.42,.20,.09,MARINE,'velours',.04,rx=.62)
def parasol(K,x,y,h=2.5,r=1.4,col='#ffffff',bord=OR):K.lathe(x,y,0,[(.28,0),(.28,.06),(.04,.10)],'#ffffff','marbre');K.cyl(x,y,.08,.025,h,OR,'or',n=12);n=16;[K.add([(x,y,h+.35),(x+C_(a0)*r,y+S_(a0)*r,h),(x+C_(a1)*r,y+S_(a1)*r,h)],[[0,1,2],[0,2,1]],col,'velours') for a0,a1 in((i/n*2*PI,(i+1)/n*2*PI) for i in range(n))];K.tube([(x+C_(a)*r,y+S_(a)*r,h) for a in np.linspace(0,2*PI,33)],.02,bord,6,'or');K.ball(x,y,h+.38,.05,OR,'or',sub=2)
def lanterne(K,x,y,h=3.2,power=26.):
    """reverbere de prestige a deux lanternes"""
    K.lathe(x,y,0,[(.17,0),(.17,.08),(.09,.16),(.07,.42),(.045,.50)],NUIT,n=18);K.tube([(x,y,.4),(x,y,h)],.042,NUIT,10);[K.lathe(x,y,q,[(.05,0),(.07,.03),(.05,.06)],OR,'or',n=16) for q in(.48,1.5,h-.25)];K.ball(x,y,h+.05,.06,OR,'or',sub=3)
    for q in(-1,1):X=x+q*.40;K.tube([(x,y,h-.18),(x+q*.22,y,h-.02),(X,y,h-.06)],.022,NUIT,8);K.lathe(X,y,h-.52,[(.05,0),(.12,.05),(.15,.36),(.0,.36)],'#fff1c9',n=8,em=1.3);K.lathe(X,y,h-.17,[(.18,0),(.14,.06),(.03,.16),(0,.18)],NUIT,n=8);K.ball(X,y,h+.03,.028,OR,'or',sub=2)
    K.lamp((x,y,h-.7),power)
def cordon(K,x0,y0,x1,y1,n=3,col=BORDEAUX):
    P=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n) for i in range(n+1)]
    for a,b in P:K.lathe(a,b,0,[(.15,0),(.15,.02),(.022,.05),(.022,.86),(.05,.90),(.05,.93),(0,.97)],OR,'or',n=18)
    [K.tube([(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,.86-.22*4*t*(1-t)) for t in np.linspace(0,1,11)],.028,col,9,'velours') for a,b in zip(P,P[1:])]
def immeuble(K,x,y,yaw=0.,w=7.,d=5.,etages=4,store=None,nom=None,vitrine='sacs',col='#ffffff',seed=0,lit=1.):
    """immeuble de pierre de taille : boutique de luxe au rez-de-chaussee, balcons noir et or, toit d'ardoise"""
    from .parts import window
    O=On(K,(x,y,0),yaw);B=O.box;r=random.Random(seed);f0=3.5;fh=2.75;H=f0+fh*(etages-1);B(0,d/2,0,w,d,H,col,'pierre',.03);B(0,-.05,f0-.16,w+.10,.22,.20,'#f6efe0',bevel=.03);B(0,-.10,H-.12,w+.26,.36,.22,'#f6efe0',bevel=.04);[B(-w/2+.3+i*(w-.6)/int(w/.42),-.18,H-.24,.12,.16,.13,'#f6efe0',bevel=.02) for i in range(int(w/.42)+1)];n=max(2,int(w/2.1));xs=[(i+.5)/n*w-w/2 for i in range(n)]
    for f in range(1,etages):
        z=f0+(f-1)*fh
        for xx in xs:
            B(xx,-.03,z+.18,1.16,.10,2.22,'#f6efe0',bevel=.03);B(xx,-.055,z+.24,.92,.06,2.05,'#7fa3bd',bevel=0,em=.77 if r.random()<.6 else 0);[B(xx+q*.225,-.09,z+.24,.022,.03,2.05,'#fbf8f0',bevel=.004) for q in(-2,0,2)];[B(xx,-.09,z+q,.92,.03,.03,'#fbf8f0',bevel=.004) for q in(.24,.95,1.62,2.27)];B(xx,-.13,z+2.36,1.24,.16,.09,'#f6efe0',bevel=.02)
            if f in(1,etages-1) or f%2:
                B(xx,-.26,z+.06,1.34,.46,.09,'#f6efe0',bevel=.02);O.tube([(xx-.64,-.46,z+.86),(xx+.64,-.46,z+.86)],.020,OR,6,'or');[O.tube([(xx-.62+1.24*j/9,-.46,z+.14),(xx-.62+1.24*j/9,-.46,z+.86)],.011,NUIT,5) for j in range(10)];[O.tube([(xx-.62+1.24*(j+.5)/5+C_(a)*.09,-.465,z+.5+S_(a)*.14) for a in np.linspace(0,2*PI,11)],.009,NUIT,4) for j in range(5)]
                if r.random()<.6:[O.ball(xx-.40+i*.2,-.34,z+.26,.10,('#3f7a43','#4d8a4c')[i%2],'leaf',sub=2) for i in range(5)];[O.ball(xx-.45+i*.13,-.42,z+.33,.035,('#f6ece4','#e9b7c0')[i%2],sub=1) for i in range(8)]
    R=[(-w/2-.05,H+.08),(w/2+.05,H+.08),(w/2-.35,H+1.55),(-w/2+.35,H+1.55)];O.poly(R,d-.5,'#5b6478','tile',.25);[B(xx,.30,H+.30,.80,.5,.95,'#f6efe0',bevel=.03) for xx in xs];[B(xx,.04,H+.42,.54,.04,.70,'#7fa3bd',bevel=0) for xx in xs];O.tube([(-w/2+.35,.3,H+1.58),(w/2-.35,.3,H+1.58)],.05,OR,8,'or')
    if store:
        B(0,-.10,0,w-.30,.16,f0-.22,store,'flat',.02);[moulure(K,*O.p(q*(w/2-.42),-.19)[:2],.20,.34,f0-1.0,O.y,.018) for q in(-1,1)];B(0,-.20,f0-.72,w-.34,.10,.48,store,bevel=.02);[B(0,-.255,f0-.72+q,w-.36,.012,.018,OR,'or',.003) for q in(.02,.44)]
        if nom:X,Y,_=O.p(0,-.262);K.panneau(X,Y,f0-.66,min(w-1.,len(nom)*.25+.4),.36,f'texte|{nom}|#f0cc72|{store}',O.y)
        W=(w-1.5-1.1)/2
        for q in(-1,1):
            cx=q*(.55+W/2+.12);B(cx,-.195,.42,W,.02,f0-1.35,'#fff3da',bevel=0,em=.42);X,Y,_=O.p(cx,-.21);moulure(K,X,Y,.40,W+.06,f0-1.31,O.y,.032);B(cx,-.40,.10,W,.42,.34,store,bevel=.02);B(cx,-.40,.44,W+.04,.44,.03,'#ffffff','marbre',.01);X,Y,Z=O.p(cx,-.42,.47)
            for zz in((0,) if vitrine=='couture' else(0,.88)):
                if zz:B(cx,-.36,.42+zz,W-.10,.34,.035,'#eef4f4',bevel=.005);B(cx,-.535,.42+zz,W-.08,.02,.04,OR,'or',.004)
                if vitrine=='sacs':[sac_l(K,*O.p(cx+(i-1)*W*.30,-.40)[:2],.47+zz+(.28 if i==1 else 0),1.35,c,O.y) for i,c in enumerate((BORDEAUX,OR,EMERAUDE))];B(cx,-.38,.47+zz,.34,.26,.28,'#ffffff','marbre',.01)
                elif vitrine=='bijoux':[(K.box(*O.p(cx+(i-1.5)*W*.23,-.40)[:2],.47+zz,.20,.20,.22+.16*(i%2),NUIT,'velours',.01,rz=O.y),K.lathe(*O.p(cx+(i-1.5)*W*.23,-.40)[:2],.69+zz+.16*(i%2),[(.05,0),(.075,.03),(.05,.16),(.03,.20)],'#2a2d40',n=16),[K.ball(*O.p(cx+(i-1.5)*W*.23+C_(a)*.066,-.47+zz)[:2],.77+zz+.16*(i%2)+S_(a)*.05,.014,OR,'or',sub=1) for a in np.linspace(PI,2*PI,8)]) for i in range(4)]
                elif vitrine=='couture':[mannequin(K,*O.p(cx+j*W*.26,-.34)[:2],.47,c,.92) for j,c in((-1,(EMERAUDE,BORDEAUX)[q>0]),(1,(OR,MARINE)[q>0]))]
                elif vitrine=='parfum':[flacon(K,*O.p(cx+(i-2)*W*.18,-.42)[:2],.47+zz+(.0 if i%2 else .20),1.9,c) for i,c in enumerate(('#e9c6cf','#f3d9a0','#bcd3e6','#d9c6e9','#f0c0a0'))];[B(cx+(i-2)*W*.18,-.42,.47+zz,.22,.20,.20,'#ffffff','marbre',.01) for i in(0,2,4)]
                else:[(K.lathe(*O.p(cx+(i-1)*W*.30,-.42)[:2],.47+zz,[(.09,0),(.03,.03),(.03,.16),(.17,.18),(.17,.20)],OR,'or',n=22),[K.ball(*O.p(cx+(i-1)*W*.30+C_(a)*.09,-.42+S_(a)*.09)[:2],.70+zz,.045,c,sub=2) for a,c in zip(np.linspace(0,2*PI,7)[:-1],('#6a3a24','#f3e3c8','#8a4a2f')*2)],K.ball(*O.p(cx+(i-1)*W*.30,-.42)[:2],.77+zz,.05,'#c4304a',sub=2)) for i in range(3)]
            X,Y,Z=O.p(cx,-.62,2.1);K.lamp((X,Y,Z),6.,(1.,.78,.5))
            m=6;P=[]                                               # store bombe
            for j in range(m+1):a=j/m*PI/2;P.append([(cx-W/2-.06,-.24-S_(a)*.62,f0-.66-(1-C_(a))*.52),(cx+W/2+.06,-.24-S_(a)*.62,f0-.66-(1-C_(a))*.52)])
            for j in range(m):q4=[O.p(*P[j][0]),O.p(*P[j][1]),O.p(*P[j+1][1]),O.p(*P[j+1][0])];K.quads(q4,[(0,1,2,3),(3,2,1,0)],store,'velours')
            B(cx,-.865,f0-1.31,W+.12,.012,.14,store,bevel=.004);B(cx,-.875,f0-1.30,W+.12,.010,.022,OR,'or',.003)
        B(0,-.20,.06,1.0,.05,2.45,'#17202c',bevel=.01);moulure(K,*O.p(0,-.235)[:2],.05,1.04,2.5,O.y,.045);B(0,-.235,.06,.03,.02,2.45,OR,'or',.004);[O.tube([(q*.08,-.26,.95),(q*.08,-.30,1.0),(q*.08,-.30,1.45),(q*.08,-.26,1.5)],.014,OR,7,'or') for q in(-1,1)]
    else:
        for xx in xs:B(xx,-.03,.0,1.35,.12,2.75,'#f6efe0',bevel=.03);B(xx,-.07,.10,1.02,.06,2.5,'#2a3a4c',bevel=.01);moulure(K,*O.p(xx,-.105)[:2],.10,1.04,2.5,O.y,.03)
    return O
