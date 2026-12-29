"""VILLA : exterieur d'une grande villa, terrasse et piscine. Piscine de x=-4.5 a 4.5, y=1 a 4.6 ; terrasse de marbre devant (y=-3.5 a .8, z=0) : c'est la que les personnages se tiennent. Transats a gauche (-3.4,-.6), salon de jardin a droite (3.6,-.8).
Villa blanche derriere (y=9). Voiture de sport a droite (9,3). Camera depuis y=-6 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
SKY=(.62,.76,1.);SPP=9
SPOTS=[(-1.4,-1.,0),(1.4,-1.,0),(0,-2.,0),(-2.4,-2.2,0),(2.4,-2.2,0)]
def build():
    K=Kit();B=K.box;grass_ground(K,140,'#86b25a');[B(-24+i*4,-8,.0,2,40,.004,'#93bf66','flat',0) for i in range(13)] if False else None
    [B(x,y,-.10,w,d,.112,'#ffffff','marbre',0) for x,y,w,d in((0,-1.6,19,5.2),(0,6.6,19,4.),(-7.,2.8,5.,3.6),(7.,2.8,5.,3.6))];B(0,2.8,-.02,9.,3.6,.030,'#e6fbff','eau',0);[B(x,y,-.02,w,d,.045,'#f7f1e4',bevel=.015) for x,y,w,d in((0,.92,9.4,.24),(0,4.68,9.4,.24),(-4.6,2.8,.24,3.9),(4.6,2.8,.24,3.9))];[K.tube([(4.0,q,.02),(4.0,q,.55),(4.35,q,.68),(4.75,q,.55),(4.75,q,.02)],.022,OR,9,'or') for q in(2.2,2.7)]
    # villa blanche, colonnes, baies, balcon dore
    Y=8.8;B(0,Y+3.2,0,15.,6.4,3.6,'#fbf6ea',bevel=.03);B(0,Y+3.8,3.6,11.,5.2,3.2,'#fbf6ea',bevel=.03);[B(0,Y+a,z,w,d,.22,'#ffffff',bevel=.03) for a,z,w,d in((2.9,3.55,15.8,7.6),(3.6,6.75,11.8,6.2))];[B(0,Y+a,z,w,.03,.05,OR,'or',.01) for a,z,w in((-.92,3.62,15.8),(.49,6.82,11.8))]
    [colonne(K,x,Y-.55,3.5,.20) for x in(-7.2,-4.8,-2.4,2.4,4.8,7.2)]
    for x in(-6.,-3.6,3.6,6.):B(x,Y-.02,.12,1.85,.06,2.75,'#3c5a70',bevel=.01,em=.12);moulure(K,x,Y-.06,.10,1.92,2.80,0,.05);B(x,Y-.06,.12,.03,.03,2.75,OR,'or',.005)
    B(0,Y-.02,.05,2.4,.08,3.05,'#17202c',bevel=.02);moulure(K,0,Y-.08,.04,2.46,3.1,0,.07);[K.tube([(q*.12,Y-.12,1.1),(q*.12,Y-.17,1.2),(q*.12,Y-.17,1.8),(q*.12,Y-.12,1.9)],.022,OR,8,'or') for q in(-1,1)];K.panneau(0,Y-.94,3.655,2.6,.01,'texte|.|#ffffff|#ffffff') if False else None
    for x in(-4.2,-1.4,1.4,4.2):B(x,Y+1.18,3.95,1.5,.06,2.35,'#3c5a70',bevel=.01,em=.12);moulure(K,x,Y+1.14,3.93,1.56,2.40,0,.045)
    K.tube([(-7.6,Y-.7,4.55),(7.6,Y-.7,4.55)],.035,OR,9,'or');[K.lathe(-7.5+i*.30,Y-.7,3.78,[(.05,0),(.03,.08),(.07,.28),(.03,.52),(.05,.74)],'#ffffff',n=10) for i in range(51)]
    [B(0,Y-1.0-.35*i,0,3.4+.5*i,.36,.30-.10*i,'#ffffff','marbre',.01) for i in range(3)];[topiaire(K,q*2.35,Y-1.55,1.35,'double') for q in(-1,1)];[topiaire(K,x,Y-1.2,1.2,'cone') for x in(-6,-3.7,3.7,6)];[lampadaire_or(K,q*1.75,Y-.35,.01) for q in ()];K.lamp((0,Y-1.2,3.1),10.)
    # mobilier
    [transat(K,x,-.5,.0,'#ffffff') for x in(-4.6,-3.4)];parasol(K,-4.0,.25,2.45,1.35);table_ronde(K,-4.0,-.65,.20,.40,'marbre');K.lathe(-4.0,-.65,.40,[(.03,0),(.006,.01),(.006,.07),(.04,.12),(.035,.17)],'#f2a65a',n=16)
    canape_l(K,4.6,-.2,-.25,2.3,CREME);[coussin_l(K,4.6+q,-.32,.62,c,-.25,.40) for q,c in((-.7,MARINE),(.7,OR))];table_l(K,4.15,-1.55,1.15,.65,.36,-.25,'marbre_noir');vase(K,4.05,-1.52,.36,.7,'#ffffff','flat','roses',3);K.lathe(4.45,-1.62,.36,[(.10,0),(.12,.02),(.13,.20),(.12,.20)],OR,'or',n=24);bouteille(K,4.45,-1.62,.42,'#3a4a2a',1.1);fauteuil_l(K,6.3,-1.6,-PI/2-.1,CREME)
    [topiaire(K,x,.45,1.15,'boule') for x in(-7.6,-2.3,2.3,7.9)];[palmier(K,x,y,s,i) for i,(x,y,s) in enumerate(((-9.6,3.2,1.25),(-8.4,6.6,1.0),(9.4,6.8,1.1),(-11.2,8.,1.35),(11.8,8.4,1.3)))]
    B(10.6,2.4,-.08,5.6,4.6,.09,'#efe2c8','pierre',0);sportive(K,10.4,2.4,-.35+PI,'#c4202e',.02);buste(K,-7.6,-2.4,0,1.05);hedge(K,-22,12,-9.5,12,1.2);hedge(K,9.5,12,22,12,1.2);[tree(K,x,17+(i%2)*2,1.5,i+3) for i,x in enumerate((-20,-14.5,-9.8,9.8,14.6,20))]
    hedge(K,-22,-9.5,22,-9.5,1.1);[palmier(K,x,-12,1.2,i+9) for i,x in enumerate((-12,-4,4,12))];flowers(K,-9,-7.8,-4,2,60);flowers(K,-16,-10,-7,-3,120);flowers(K,10,16,-7,-3,120);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,44,25),3.6),((14,50,30),4.4),((36,30,22),3.),((-48,8,24),3.4),((6,-48,24),3.6)))];return K
