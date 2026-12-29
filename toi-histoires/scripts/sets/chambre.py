"""CHAMBRE : suite de l'heritier, 6.6 m de large, 3.5 m de haut. Grand lit a gauche (tete au mur du fond, x=-2.1, dessus du matelas z=.50), bureau de marbre avec ordinateur a droite (x=1.9,y=2.1),
grande fenetre au milieu, dressing ouvert a droite, tapis en (.2,-.3). Camera depuis y=-3.4 vers +y, sous z=3.2."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
from .maison import jardin
SKY=(.95,.96,1.);SPP=9
SPOTS=[(.2,-.3,0),(1.9,1.35,0),(-.9,.4,0)]
def build():
    K=Kit();B=K.box;salle(K,6.6,5.2,3.5,'#c49a6a','chevron',MARINE,'#7f93b8','damas',win=[(.25,.35,1.35,2.35)]);rideaux(K,.25,.35,1.35,2.35,2.52,'#2b4a86',2.92)
    lit_l(K,-2.1,1.35,1.6,2.35,'#2b4a86');tableau(K,-2.1,2.52,1.85,1.25,.95,0)
    for x in(-1.02,):commode(K,x,2.28,0,.52,.46,.50,'#f7f1e4',2);lampe(K,x-.08,2.30,.50,1.05);livres(K,x+.14,2.24,.50,2,.2,5)
    # bureau
    table_l(K,1.9,2.1,1.7,.75,.66,0,'marbre');B(1.9,2.26,.66,.30,.18,.015,OR,'or',.005);B(1.9,2.29,.67,.05,.05,.12,OR,'or',.005);B(1.9,2.28,.76,1.02,.045,.54,'#14161f',bevel=.015);B(1.9,2.252,.785,.97,.010,.49,'#3f6fb8',bevel=0,em=.55);[B(1.62+i*.10,2.245,.84,.06,.004,.08+.05*((i*7)%5),'#ffe3a0',bevel=0,em=.7) for i in range(6)];B(1.86,1.94,.66,.46,.15,.018,'#f7f3ea',bevel=.008);[B(1.67+j*.042,1.90+i*.040,.678,.034,.030,.008,'#ffffff',bevel=.003) for i in range(3) for j in range(10)];B(2.20,1.94,.66,.07,.11,.028,'#ffffff',bevel=.012)
    lampe(K,1.24,2.24,.66,.95);vase(K,2.55,2.24,.66,.62,OR,'or','orchidee',2);B(1.40,1.94,.66,.22,.30,.022,BORDEAUX,'velours',.006);B(1.40,1.94,.682,.20,.28,.010,'#fbf7ee',bevel=.002);K.tube([(1.55,1.86,.668),(1.60,2.04,.668)],.008,OR,7,'or');K.lamp((1.9,1.9,1.05),2.4,(.55,.75,1.));O=On(K,(1.85,1.22,0),PI);[O.tube([(0,0,.07),(C_(a)*.27,S_(a)*.27,.03)],.018,OR,7,'or') for a in np.linspace(0,2*PI,6)[:-1]];O.cyl(0,0,.05,.03,.24,OR,'or',n=12);O.box(0,0,.27,.54,.50,.11,CREME,'velours',.045);O.box(0,.25,.36,.52,.11,.70,CREME,'capitonne',.05)
    # vitrine a trophees et objets
    for j,z in enumerate((1.70,2.16,2.62)):etagere_or(K,1.9,2.46,z,1.6,.26)
    [(K.box(1.28+i*.30,2.46,1.735,.10,.10,.05,NUIT,bevel=.008),K.lathe(1.28+i*.30,2.46,1.785,[(.035,0),(.012,.03),(.015,.09),(.06,.14),(.07,.23),(.06,.23)],OR,'or',n=20)) for i in range(5)];livres(K,1.40,2.46,2.195,5,.05,2);K.ball(1.85,2.44,2.32,.115,'#2b5a8a',sub=4);K.tube([(1.85+C_(a)*.14,2.44,2.32+S_(a)*.14) for a in np.linspace(-1.9,1.3,14)],.010,OR,7,'or');K.lathe(1.85,2.44,2.195,[(.06,0),(.02,.02)],OR,'or');vase(K,2.40,2.46,2.195,.6,'#ffffff','flat','branches',2);O=On(K,(1.75,2.46,2.72),0);sportive(K,1.75,2.44,.0,'#c4202e',9.) if False else None;[K.box(1.35+i*.42,2.46,2.655,.24,.16,.18,c,t,.02) for i,(c,t) in enumerate((('#ffffff','marbre'),(BORDEAUX,'capitonne'),(OR,'or'),('#ffffff','marbre_noir')))]
    # dressing ouvert contre le mur droit
    B(3.0,.35,0,.62,2.1,2.7,'#f7f1e4',bevel=.02);B(2.70,.35,.12,.03,1.94,2.46,'#5a3a2c','wood',0);[B(2.60,.35+q*.98,.08,.26,.05,2.56,'#f7f1e4',bevel=.01) for q in(-1,0,1)];B(2.62,.35,2.62,.30,2.12,.05,OR,'or',.01);[K.tube([(2.56,.35+q*.49-.44,2.30),(2.56,.35+q*.49+.44,2.30)],.013,OR,8,'or') for q in(-1,1)];C=('#22335a','#6e2238','#f3ebdc','#1f5a4c','#1b1d2b','#c98a3f','#8a93a8');[(K.box(2.57,.35-.90+i*.115+(.10 if i>7 else 0),1.45+(.0 if i<8 else -.25),.24,.075,.78+(0 if i<8 else .25),C[(i*3)%7],'velours',.03)) for i in range(16)]
    [B(2.58,.35+q*.49,.55+j*.30,.24,.92,.025,'#ffffff','marbre',.006) for q in(-1,1) for j in range(2)];[(K.box(2.56,-.42+i*.22+(.12 if i>3 else 0),.575+j*.30,.20,.075,.055,'#fbf8f2',bevel=.02),K.box(2.60,-.42+i*.22+(.12 if i>3 else 0),.62+j*.30,.11,.07,.05,('#fbf8f2',NUIT,OR,BORDEAUX)[(i+j)%4],'or' if (i+j)%4==2 else 'flat',.02)) for i in range(8) for j in range(2)];[sac_l(K,2.56,.35+q*.49,.10,1.2,c,-PI/2) for q,c in((-1.3,BORDEAUX),(-.6,OR),(.8,MARINE))];K.lamp((2.3,.35,2.5),4.,(1.,.78,.5))
    tapis_l(K,.2,-.3,2.8,1.9,'#efe3cc','#2b4a86');fauteuil_l(K,-2.75,-.85,PI/2+.35,EMERAUDE);tableau(K,-3.24,-.05,1.5,.95,1.2,4,PI/2);applique(K,-3.24,-.85,2.,PI/2);tableau(K,3.24,-1.35,1.45,.75,.98,1,-PI/2);topiaire(K,1.02,2.22,.72,'boule') if False else None
    lustre(K,.2,.3,2.25,3.5,.85,24.);K.lamp((0,-1.5,3.),26);jardin(K,6.);return K
