"""BOUTIQUE : maison de mode, 8 m de large, 4 m de haut. Comptoir de marbre au milieu (y=.9, dessus z=.80) ; la personne qui vend se tient derriere en (0,1.6), les clients devant en (x,-.1).
Sacs et chaussures en vitrines eclairees au fond, robes a gauche, costumes a droite. Camera depuis y=-3.6 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
SKY=(1.,.98,.95);SPP=9
SPOTS=[(-1.8,-.3,0),(0,-.4,0),(1.8,-.3,0)]
def niche(K,x,y,yaw,w,h,seed,quoi):
    O=On(K,(x,y,0),yaw);O.box(0,.10,.2,w,.05,h,'#e9d9bc','velours',0,em=.10);moulure(K,*O.p(0,-.10)[:2],.16,w+.10,h+.10,yaw,.045);C=(BORDEAUX,OR,MARINE,CREME,EMERAUDE,'#c98a6a',NUIT);r=random.Random(seed);n=4;H=(h-.05)/n
    for j in range(n):
        z=.24+j*H;O.box(0,-.05,z-.03,w,.34,.03,'#ffffff','marbre',.006);O.box(0,-.225,z-.028,w,.010,.024,OR,'or',.003);m=int(w/.46)
        for i in range(m):
            X,Y,_=O.p(-w/2+(i+.5)*w/m,-.06);c=C[(i*2+j*3+seed)%7]
            if (j+quoi)%2:sac_l(K,X,Y,z,.95 if H>.5 else .85,c,yaw)
            else:escarpin(K,X,Y,z,yaw+.5,('#c4304a',OR,NUIT,CREME,'#2b4a86')[(i+j)%5],1.05)
        X,Y,Z=O.p(0,-.42,z+H*.8)
        if j%2:K.lamp((X,Y,Z),2.6,(1.,.80,.54))
def build():
    K=Kit();B=K.box;salle(K,8.,5.8,4.,'#ffffff','damier','#2a2438','#cdb7a0','flat',rail=.16);[niche(K,x,2.80,0,1.95,2.45,i+1,i) for i,x in enumerate((-2.7,0,2.7))];[colonne(K,q*1.35,2.72,3.82,.13) for q in(-1,1)]
    B(0,2.78,3.02,3.9,.10,.52,'#2a2438',bevel=.02);moulure(K,0,2.725,3.04,3.84,.48,0,.022);K.panneau(0,2.720,3.13,2.35,.28,f'texte|{mots.MAISON_MODE}|#f0cc72|#2a2438')
    # comptoir
    B(0,.9,0,4.4,.66,.75,'#2a2438',bevel=.03);B(0,.9,.75,4.6,.80,.06,'#ffffff','marbre',.02);B(0,.9,.735,4.5,.72,.018,OR,'or',.005);[moulure(K,-1.75+i*.70,.555,.12,.60,.52,0,.018) for i in range(6)];B(0,.55,.0,4.4,.05,.07,OR,'or',.01)
    B(1.55,.92,.81,.42,.30,.03,NUIT,bevel=.01);B(1.55,1.02,.84,.40,.03,.28,NUIT,bevel=.01,rx=-.2);sac_l(K,-1.55,.90,.81,1.25,BORDEAUX);escarpin(K,-.85,.88,.81,.5,OR,1.2);[flacon(K,.62+i*.16,.92,.81,1.25,c) for i,c in enumerate(('#e9c6cf','#f3d9a0','#bcd3e6'))];vase(K,2.02,.94,.81,.9,'#ffffff','flat','orchidee',2);K.box(.05,.80,.81,.30,.20,.10,CREME,'velours',.01);B(.05,.80,.90,.31,.05,.012,OR,'or',.003)
    # robes a gauche, costumes a droite
    for sg,cs in((-1,(EMERAUDE,OR,BORDEAUX,CREME,MARINE,'#c98a9a')),(1,(NUIT,MARINE,'#5a5f70',CREME,BORDEAUX,NUIT))):
        X=sg*3.55;K.tube([(X,-1.5,1.85),(X,.95,1.85)],.020,OR,9,'or');[K.tube([(X,y,0),(X,y,1.86)],.020,OR,9,'or') for y in(-1.5,.95)];[(K.lathe(X,-1.32+i*.17,.52 if sg<0 else .95,[(.20,0),(.14,.45),(.11,.85),(.15,1.10),(.03,1.18)] if sg<0 else [(.17,0),(.16,.45),(.19,.72),(.03,.82)],cs[(i*5)%6],'velours',n=16,m=Matrix.S(1.2,.32,1.))) for i in range(13)];moulure(K,sg*3.94,-.3,1.15,2.4,1.9,-sg*PI/2,.03);applique(K,sg*3.94,-1.75,2.3,-sg*PI/2)
    mannequin(K,-2.75,-.75,0,EMERAUDE,1.02);mannequin(K,2.75,-.85,0,OR,1.02);fauteuil_l(K,2.35,-1.75,-PI/2-.5,BORDEAUX) if False else None;tapis_l(K,0,-1.05,3.0,1.6,'#efe3cc','#6e2238');topiaire(K,-3.55,1.75,1.05,'double');topiaire(K,3.55,1.75,1.05,'double')
    lustre(K,0,-.75,2.95,4.,.95,40.,2);[lustre(K,x,.1,2.85,4.,.60,14.,1) for x in(-2.6,2.6)];K.lamp((0,1.9,3.4),16);K.lamp((0,-2.4,3.3),28);return K
