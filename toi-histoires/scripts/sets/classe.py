"""CLASSE : salle d'une ecole privee prestigieuse, 9 m de large, 4 m de haut. Tableau noir au cadre dore au fond (x=0, y=3.2), bureau du prof en acajou en (2.5,2.35), le prof se tient en (-1.2,2.4).
6 tables doubles : x=-2.5,0,2.5 ; y=-.2 et 1.0. Les eleves sont assis derriere en (x-.34 ou x+.34, y+.50), assise z .32, table z .62, tournes vers la camera (pi).
Camera depuis y=-3.8 vers +y, sous z=3.6. Le texte du tableau : TABLEAU dans sets/mots.py (pour l'histoire, copie ce fichier et ecris le tien)."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
from .maison import jardin
CRAIE=mots.TABLEAU
SKY=(1.,.98,.95);SPP=9
SPOTS=[(x+q*.34,y+.50,0) for y in(-.2,1.0) for x in(-2.5,0,2.5) for q in(-1,1)]
def pupitre(K,x,y):
    B=K.box;B(x,y,.575,1.52,.60,.045,'#6a3626','wood',.015);B(x,y-.305,.58,1.50,.012,.03,OR,'or',.004);B(x,y+.03,.40,1.38,.48,.03,'#5a2c20','wood',.01);B(x,y-.28,.16,1.36,.03,.42,'#5a2c20','wood',.012);moulure(K,x,y-.30,.20,1.22,.34,0,.012);[(K.tube([(x+q*.70,y-.24,.58),(x+q*.70,y-.27,0)],.022,OR,8,'or'),K.tube([(x+q*.70,y+.24,.58),(x+q*.70,y+.27,0)],.022,OR,8,'or')) for q in(-1,1)]
def build():
    K=Kit();B=K.box;r=random.Random(9);salle(K,9.,6.6,4.,'#b98a5c','chevron','#17483f','#d8c49a','damas',win=[(-3.55,.55,1.15,2.6),(3.55,.55,1.15,2.6)]);[rideaux(K,x,.55,1.15,2.6,3.22,'#1f5a4c',3.36) for x in(-3.55,3.55)]
    B(0,3.27,1.05,4.7,.04,1.60,'#4a2418','wood',.02);[B(0,3.235,z,4.78,.06,.06,OR,'or',.015) for z in(1.02,2.60)];[B(q*2.36,3.235,1.02,.06,.06,1.64,OR,'or',.015) for q in(-1,1)];K.panneau(0,3.236,1.10,4.6,1.48,'craie|'+CRAIE);B(0,3.18,.98,4.6,.14,.04,'#ffffff','marbre',.012);[B(-1.6+i*.42,3.17,1.02,.10,.03,.025,c,bevel=.005) for i,c in enumerate(('#f6f1e6','#f0cf7a','#e39a9a','#8fb7cf'))]
    B(0,3.20,2.86,3.0,.08,.42,'#17483f',bevel=.02);moulure(K,0,3.155,2.88,2.94,.38,0,.02);K.panneau(0,3.150,2.93,2.2,.28,f'texte|{mots.ECOLE}|#f0cc72|#17483f');[applique(K,q*2.66,3.18,2.45) for q in(-1,1)]
    # bureau du prof
    B(2.5,2.35,.60,1.6,.74,.05,'#ffffff','marbre_noir',.015);B(2.5,2.35,.0,1.46,.62,.60,'#4a2418','wood',.02);[moulure(K,2.5+q*.47,2.035,.10,.40,.42,0,.014) for q in(-1,0,1)];livres(K,2.02,2.35,.65,4,.1,2);lampe(K,3.10,2.42,.65,.8);K.panneau(2.42,2.25,.653,.30,.22,'emploi',.2,plat=True);chaise_l(K,2.5,2.98,0,BORDEAUX);K.ball(2.02,2.50,.98,.14,'#2b5a8a',sub=4) if False else None
    K.lathe(-2.55,2.75,0,[(.24,0),(.24,.03),(.04,.07),(.035,.62),(.10,.70)],OR,'or',n=22);K.ball(-2.55,2.75,1.0,.28,'#2b5a8a',sub=4);[K.ball(-2.55+a,2.75-.21,1.0+b,.09,'#c9a85a',sub=2,sq=(1.3,.5,1)) for a,b in((-.09,.09),(.10,-.06),(.02,-.17))];K.tube([(-2.55+C_(a)*.32,2.75,1.0+S_(a)*.32) for a in np.linspace(-1.9,1.3,16)],.016,OR,8,'or')
    k=0
    for y in(-.2,1.0):
        for x in(-2.5,0,2.5):
            pupitre(K,x,y);[chaise_l(K,x+q*.34,y+.50,0,'#1f5a4c') for q in(-1,1)]
            for q in(-1,1):
                k+=1;X=x+q*.34;a=r.uniform(-.10,.10);B(X-.02,y-.02,.62,.25,.31,.018,(MARINE,BORDEAUX)[k%2],'velours',.005,rz=a);K.panneau(X-.02,y-.02,.640,.21,.27,('liste|3+4=7/6+5=11','emploi')[k%2],a,plat=True);K.tube([(X+.16,y-.12,.630),(X+.18,y+.08,.630)],.007,OR,7,'or')
                if k%3==0:livres(K,X-.23,y+.14,.62,2,.05,k)
    [bibliotheque(K,-4.22,y,PI/2,1.5,2.7,i+5) for i,y in enumerate((-.9,.75))];[(tableau(K,4.42,y,1.55,.78,1.02,n,-PI/2)) for y,n in((1.15,1),(-.05,2))];[applique(K,4.44,y,2.2,-PI/2) for y in(.55,-.75)];console(K,4.20,.55,-PI/2,1.5);[K.lathe(4.20,.10+i*.30,.84,[(.05,0),(.015,.04),(.02,.10),(.08,.17),(.09,.29),(.08,.29)],OR,'or',n=22) for i in range(4)];[topiaire(K,q*2.35,3.0-.05,.01) for q in ()];topiaire(K,1.62,2.95,.8,'boule')
    [lustre(K,x,.2,2.65,4.,.85,24.,2) for x in(-2.3,2.3)];K.lamp((0,-2.2,3.4),36);K.lamp((0,2.2,3.5),12);jardin(K,6.4);return K
