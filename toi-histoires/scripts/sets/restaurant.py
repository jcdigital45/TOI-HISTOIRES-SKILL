"""RESTAURANT : grand restaurant etoile, 10 m de large, 4.2 m de haut. Table principale en (0,.3, dessus z=.62) avec 2 chaises en (-.75,.3) et (.75,.3) tournees l'une vers l'autre (assise z .32), autres tables en (-3.1,1.4), (3.1,1.4), (-3.2,-1.), (3.2,-1.).
Le serveur se tient en (0,1.5). Camera depuis y=-3.9 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
from .maison import jardin
SKY=(1.,.95,.88);SPP=9
SPOTS=[(-.75,.3,0),(.75,.3,0),(0,1.5,0)]
def dresser(K,x,y,r=.55,n=2,seed=0,ch=BORDEAUX):
    K.lathe(x,y,0,[(r*1.06,.0),(r*1.02,.2),(r*.99,.56),(r,.615),(0,.62)],'#fdf9f0','velours',n=40);K.lathe(x,y,.03,[(r*1.068,0),(r*1.062,.035)],OR,'or',n=40);vase(K,x,y+.12,.62,.55,OR,'or','roses',seed);K.cyl(x+.13,y+.02,.62,.022,.10,CREME,n=12);K.ball(x+.13,y+.02,.745,.016,'#ffd98a',sub=2,sq=(1,1,1.7),em=2.)
    for i in range(n):a=i*2*PI/n+(0 if n==2 else PI/4);X,Y=x+C_(a)*r*.58,y+S_(a)*r*.58;K.lathe(X,Y,.622,[(.08,0),(.125,.012),(.122,.016),(.07,.006)],'#ffffff',n=26);K.tube([(X+C_(t)*.118,Y+S_(t)*.118,.637) for t in np.linspace(0,2*PI,23)],.004,OR,5,'or');K.lathe(X+C_(a+1.5)*.19,Y+S_(a+1.5)*.19,.622,[(.03,0),(.006,.01),(.006,.08),(.036,.12),(.030,.19)],'#eef6f8',n=14);chaise_l(K,x+C_(a)*(r+.24),y+S_(a)*(r+.24),a-PI/2,ch)
def build():
    K=Kit();B=K.box;salle(K,10.,6.6,4.2,'#ffffff','damier',BORDEAUX,'#c9a88a','damas',win=[(-3.3,.40,1.4,2.8),(3.3,.40,1.4,2.8)]);[rideaux(K,x,.40,1.4,2.8,3.22,'#8a2a40',3.46) for x in(-3.3,3.3)]
    dresser(K,0,.3,.52,2,1);[dresser(K,x,y,.52,4 if y>0 else 2,i+2,(MARINE,EMERAUDE)[i%2]) for i,(x,y) in enumerate(((-3.1,1.4),(3.1,1.4),(-3.3,-1.),(3.3,-1.)))]
    B(0,3.0,0,3.0,.50,1.0,'#4a2418','wood',.03);B(0,2.98,1.0,3.2,.60,.05,'#ffffff','marbre_noir',.02);[moulure(K,-1.05+i*.70,2.735,.12,.58,.72,0,.02) for i in range(4)];tableau(K,0,3.22,1.62,2.0,1.35,0);[lampe(K,q*1.3,2.98,1.05,1.2) for q in(-1,1)];K.lathe(-.5,2.95,1.05,[(.16,0),(.18,.02),(.19,.26),(.18,.26)],ARG,'argent',n=28);[bouteille(K,-.56+i*.10,2.95,1.12,'#3a4a2a',1.15) for i in range(2)];K.lathe(.35,2.95,1.05,[(.24,0),(.25,.02),(.22,.03),(.20,.10),(.12,.20),(.02,.25),(.03,.28),(0,.30)],ARG,'argent',n=32);vase(K,.86,3.0,1.05,.8,'#ffffff','flat','orchidee',4)
    K.panneau(0,3.170,3.18,2.4,.32,f'texte|{mots.RESTO}|#f0cc72|#6e2238');moulure(K,0,3.16,3.15,2.5,.38,0,.022);[colonne(K,q*1.85,3.0,4.02,.16) for q in(-1,1)]
    [tableau(K,sg*4.94,y,1.6,.95,1.2,n,-sg*PI/2) for sg,y,n in((-1,.7,2),(-1,-1.,4),(1,.7,1),(1,-1.,3))];[applique(K,sg*4.94,-.15,2.25,-sg*PI/2) for sg in(-1,1)];[topiaire(K,sg*4.45,2.65,1.2,'double') for sg in(-1,1)]
    lustre(K,0,-.85,3.0,4.2,1.0,40.,2);[lustre(K,x,.3,2.75,4.2,.80,20.,2) for x in(-3.2,3.2)];K.lamp((0,-2.2,3.5),30);jardin(K,6.6);return K
