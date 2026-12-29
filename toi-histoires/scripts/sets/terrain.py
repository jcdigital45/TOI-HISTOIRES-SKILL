"""TERRAIN : terrain de foot d'un club prive. Gazon parfait raye, lignes blanches, but en x=13.9, piste bleue devant (y -4..-8), tribune blanche a colonnes derriere a gauche (x=-4), pavillon du club, palmiers, jardins.
On se tient n'importe ou a z=0. Bon pour le sport, les courses, les bagarres. Camera en general vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
SKY=(.62,.76,1.);SPP=9
SPOTS=[(-9+i*.62,9.75+.72*(i%3),.42+.36*(i%3)) for i in range(18)]
def build():
    K=Kit();B=K.box;grass_ground(K,140,'#7fae52')
    for i in range(12):
        if i%2:B(-22+i*4,1.5,.0,4,17,.006,'#8ec060','gazon',0)
    for x0,y0,x1,y1 in((-14,-3,14,-3),(-14,8,14,8),(-14,-3,-14,8),(14,-3,14,8),(0,-3,0,8)):B((x0+x1)/2,(y0+y1)/2,.004,max(.11,abs(x1-x0)),max(.11,abs(y1-y0)),.008,'#ffffff',bevel=0)
    K.quads([(C_(a)*r,2.5+S_(a)*r,.013) for a in np.linspace(0,2*PI,49)[:-1] for r in(2.0,2.11)],[(2*i,2*i+1,(2*i+3)%96,(2*i+2)%96) for i in range(48)],'#ffffff')
    B(0,-6.1,.0,90,4.6,.014,'#2f5f9a','crepi',0);[B(0,-8.35+i*.92,.012,90,.06,.008,'#ffffff',bevel=0) for i in range(6)];[B(0,y,0,90,.18,.10,'#ffffff','marbre',.02) for y in(-3.72,-8.55)]
    for sg in(-1,1):
        X=sg*13.9;[K.cyl(X,2.5+q*1.7,0,.06,2.1,'#ffffff',n=14) for q in(-1,1)];K.tube([(X,.8,2.08),(X,4.2,2.08)],.06,'#ffffff',10);[K.tube([(X,.8+i*.34,2.05),(X+sg*1.0,.8+i*.34,.02)],.010,'#f1f1f8',4) for i in range(11)];[K.tube([(X+sg*i*.2,.8,2.05-i*.40),(X+sg*i*.2,4.2,2.05-i*.40)],.010,'#f1f1f8',4) for i in range(1,5)]
    # tribune : marbre, sieges de velours, colonnes, toit blanc et or
    for i in range(3):
        B(-4,9.7+i*.72,0,11.5,.74,.40+i*.36,'#ffffff','marbre',.02);[(B(-9.3+j*.62,9.72+i*.72,.40+i*.36,.50,.42,.10,MARINE,'velours',.035),B(-9.3+j*.62,9.92+i*.72,.46+i*.36,.50,.08,.40,MARINE,'capitonne',.03)) for j in range(18)];B(-4,9.345+i*.72,.36+i*.36,11.5,.012,.03,OR,'or',.003)
    B(-4,12.3,0,11.8,.12,3.5,'#8a9ab8',bevel=.02);[moulure(K,-8.4+i*2.2,12.22,1.75,1.9,1.35,0,.03) for i in range(5)];[colonne(K,-9.6+i*3.73,9.25,3.55,.13) for i in range(4)];B(-4,10.8,3.55,12.6,3.8,.20,'#fbf6ea',bevel=.03);B(-4,8.885,3.58,12.64,.03,.12,OR,'or',.01);K.panneau(-4,8.86,3.80,.01,.01,'texte|.|#ffffff|#ffffff') if False else None;B(-4,9.0,3.75,4.6,.12,.62,MARINE,bevel=.02);moulure(K,-4,8.93,3.78,4.5,.56,0,.03);K.panneau(-4,8.925,3.86,3.2,.40,f'texte|{mots.CLUB}|#f0cc72|{MARINE}')
    # pavillon du club et parking
    [immeuble(K,x,17.5,0,7.,5,3,None,None,seed=i+2) for i,x in enumerate((8,15.2,22.4))];immeuble(K,-18,17.5,0,9.,5,3,None,None,seed=7);sportive(K,6.2,11.6,.25,'#c4202e',.0);sportive(K,11.6,11.8,.2,'#e9b52a',.0);berline(K,17.,11.8,.15,'#1b1d2b',.0);B(12,11.8,-.02,17,3.2,.03,'#efe2c8','pierre',0)
    hedge(K,3.2,9.6,22,9.6,.62);hedge(K,-24,9.6,-10.8,9.6,.62);[palmier(K,x,14.2,1.25,i) for i,x in enumerate((-22,-14.4,-11.6,3.6,8.8,14,19.4))];[topiaire(K,x,8.9,1.05,g) for x,g in((-10.6,'double'),(2.6,'double'),(-12.4,'cone'),(5.2,'cone'),(8.,'cone'))];[(O:=On(K,(sg*2.6-.9,8.75,0),0)).box(0,0,.36,1.8,.46,.10,CREME,'velours',.04) for sg in(-1,1)];[K.tube([(sg*2.6-.9+q*.75,8.75,0),(sg*2.6-.9+q*.75,8.75,.36)],.03,OR,8,'or') for sg in(-1,1) for q in(-1,1)]
    K.lathe(-.6,8.75,0,[(.22,0),(.24,.02),(.26,.40),(.24,.40)],ARG,'argent',n=26);[bouteille(K,-.66+i*.10,8.75,.20,'#8fb7cf',1.1) for i in range(2)];[ (B(x,11.3,0,.14,.14,3.4,OR,'or',.02)) for x in(-15.9,-13.1)];B(-14.5,11.3,2.0,3.1,.16,1.5,'#14161f',bevel=.03);moulure(K,-14.5,11.20,1.98,3.14,1.54,0,.05);K.panneau(-14.5,11.205,2.08,2.9,1.34,'craie|'+mots.SCORE)
    [lanterne(K,x,-9.4,3.4) for x in(-15,-5,5,15)];hedge(K,-24,-10.2,24,-10.2,.7);[palmier(K,-19+i*6.2,-13-(i%2)*1.5,1.2,i+30) for i in range(7)];flowers(K,-22,22,-9.9,-9.,130,4);hills(K,64,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,44,22),3.6),((14,50,27),4.4),((36,30,20),3.),((-48,8,24),3.4),((6,-48,24),3.6),((-26,-44,20),3.)))];return K
