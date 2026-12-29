"""SALON : grand salon de villa, 9 m de large, 4.2 m de haut. Canape contre le mur du fond (0,1.95, assise z=.46, on s'y assoit a y=1.75 en regardant vers -y), table basse en (0,.45), fauteuil a gauche (-2.5,.5) tourne vers la droite,
piano a queue a droite (3.1,.6), cheminee a gauche contre le mur (-4.25,.6), bibliotheques au fond a gauche et a droite (x=-3.4 et 3.4), deux grandes fenetres. Camera depuis y=-3.8 vers +y, sous z=3.6."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
from .maison import jardin
SKY=(1.,.96,.90);SPP=9
SPOTS=[(-1.2,.0,0),(1.3,.0,0),(-2.2,-.8,0)]
def build():
    K=Kit();B=K.box;salle(K,9.,6.2,4.2,'#ffffff','marbre',MARINE,'#8fa0b4','damas',win=[(-1.75,.30,1.15,2.85),(1.75,.30,1.15,2.85)]);[rideaux(K,x,.30,1.15,2.85,3.02,BORDEAUX,3.42) for x in(-1.75,1.75)]
    canape_l(K,0,2.0,0,2.5,EMERAUDE);[coussin_l(K,x,1.88,.62,c,a,.42) for x,c,a in((-.78,OR,.12),(.80,OR,-.14),(-.42,CREME,-.08),(.46,CREME,.1))];tableau(K,0,3.03,1.62,1.35,1.55,3);[applique(K,x,3.05,2.35,0,3.) for x in(-.92,.92)]
    [bibliotheque(K,x,2.86,0,1.55,3.2,i+2) for i,x in enumerate((-3.55,3.55))]
    tapis_l(K,0,.45,4.2,2.7,'#f1e6d2',MARINE);table_l(K,0,.45,1.45,.80,.38,0,'marbre_noir');vase(K,-.34,.50,.38,.75,'#ffffff','flat','roses',3);livres(K,.36,.52,.38,3,.2,4);K.ball(.36,.52,.50,.045,OR,'or',sub=3);K.lathe(.02,.30,.38,[(.05,0),(.03,.02),(.11,.05),(.115,.07)],OR,'or',n=24)
    fauteuil_l(K,-2.45,.45,PI/2+.25,BORDEAUX);fauteuil_l(K,2.0,-.55,-PI/2-.55,BORDEAUX) if False else None;coussin_l(K,-2.62,.42,.50,OR,PI/2+.25,.34);lampadaire_or(K,-3.15,1.45,1.75)
    piano(K,3.05,.75,-PI/2-.35);vase(K,3.55,.45,.78,.01) if False else None
    cheminee(K,-4.28,.35,PI/2,1.9,1.25);tableau(K,-4.42,.35,1.62,1.25,1.35,2,PI/2);[vase(K,-4.30,.35+q*.72,1.19,.62,OR,'or','branches',i) for i,q in enumerate((-1,1))];[applique(K,-4.44,.35+q*1.25,2.15,PI/2) for q in(-1,1)]
    [colonne(K,q*2.62,2.95,4.02,.15) for q in(-1,1)];buste(K,-2.62,2.45,0,.01) if False else None;buste(K,4.10,-1.35,0,.95);tableau(K,4.44,-.2,1.6,1.05,1.35,4,-PI/2);[applique(K,4.44,q,2.3,-PI/2) for q in(-1.05,.75)];topiaire(K,-4.05,1.85,1.1,'double');topiaire(K,4.05,1.95,1.1,'double')
    lustre(K,0,.10,2.62,4.2,1.15,44.,2);K.lamp((0,-1.7,3.5),34);K.lamp((-3,-1.2,3.2),10);K.lamp((3,-1.2,3.2),10)
    for sx in(-1,1):moulure(K,sx*2.9,0,4.19,.01,.01) if False else None
    [B(x,y,4.17,w,d,.03,OR,'or',.004) for x,y,w,d in((0,1.9,5.6,.03),(0,-1.3,5.6,.03),(-2.8,.3,.03,3.2),(2.8,.3,.03,3.2))];jardin(K,6.4);return K
