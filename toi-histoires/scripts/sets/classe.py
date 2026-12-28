"""CLASSE : salle de classe, 9 m de large. Tableau vert au fond (x=0, y=3.2), bureau du prof en (2.5,2.35), le prof se tient en (-1.2,2.4).
6 tables doubles : x=-2.5,0,2.5 ; y=-.2 et 1.0. Les eleves sont assis derriere en (x-.34 ou x+.34, y+.50), assise z .32, table z .62, tournes vers la camera (pi).
Camera depuis y=-3.8 vers +y, sous z=3.1. Le texte du tableau : CRAIE ci-dessous (copie ce fichier dans l'histoire pour l'ecrire toi-meme)."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
CRAIE='Mardi 12 octobre/Écris ta plus belle histoire'
SKY=(1.,.98,.95);SPP=16
SPOTS=[(x+q*.34,y+.50,0) for y in(-.2,1.0) for x in(-2.5,0,2.5) for q in(-1,1)]
def build():
    K=Kit();B=K.box;r=random.Random(9);room(K,9.,6.6,3.3,'#b98a58','#6f8f86','#e6d8b8',win=[(-3.55,1.2,1.1,1.45),(3.55,1.2,1.1,1.45)],tlo='lambris',tup='crepi')
    B(0,3.27,1.05,4.7,.06,1.54,'#a8713f','wood',.03);K.panneau(0,3.236,1.12,4.5,1.38,'craie|'+CRAIE);B(0,3.20,1.02,4.5,.12,.05,'#a8713f','wood',.012);[B(-1.6+i*.42,3.18,1.07,.10,.03,.025,c,bevel=.005) for i,c in enumerate(('#f6f1e6','#f0cf7a','#e39a9a','#8fb7cf'))];B(1.3,3.18,1.07,.20,.07,.06,'#5b86a8','cloth',.015)
    horloge(K,2.72,3.26,2.70,.21);B(-2.62,3.30,1.1,.30,.05,.0,'#ffffff') if False else None
    # frise de l'alphabet au-dessus du tableau
    for i,q in enumerate('ABCDEFGHIJKLMNOP'):K.panneau(-2.25+i*.30,3.290,2.72,.25,.25,f'texte|{q}|#f6f1e6|{("#b5463c","#3f6f8f","#c98a3f","#5f8a5a")[i%4]}')
    # bureau du prof
    table(K,2.5,2.35,1.5,.7,.64,'#a8713f');B(2.5,2.02,.12,1.36,.03,.46,'#946235','wood',.01);livres(K,2.05,2.35,.64,4,.1,2);K.lathe(2.95,2.35,.64,[(.05,0),(.075,.05),(.05,.10)],'#7fa078',n=18);K.ball(2.95,2.35,.80,.07,'#c4473a',sub=3);feu=K.tube([(2.95,2.35,.86),(2.965,2.35,.90)],.007,'#6a4a33',5);tasse(K,2.72,2.22,.64,'#3f6f8f');K.panneau(2.42,2.25,.643,.30,.22,'emploi',.2,plat=True);K.cyl(3.12,2.20,.64,.045,.12,'#b9604a',n=16);[K.tube([(3.12,2.20,.70),(3.12+a,2.20+b,.88)],.008,c,5) for a,b,c in((-.02,0,'#d9a24a'),(.025,.01,'#5f8a5a'),(0,-.02,'#3f6f8f'))];O=chair(K,2.5,2.92,0,'#8a5f3c')
    K.ball(1.98+.0,2.55,.64+.18,.13,'#6f9fb0',sub=4);K.cyl(1.98,2.55,.64,.07,.03,'#8a5f3c',n=18);[K.ball(1.98+a,2.55-.09,.82+b,.04,'#8fae6a',sub=2,sq=(1.2,.6,1)) for a,b in((-.04,.05),(.05,-.02))]
    # tables des eleves : chacune differente
    k=0
    for y in(-.2,1.0):
        for x in(-2.5,0,2.5):
            table(K,x,y,1.5,.58,.62,'#c99a62','#5a6f86');B(x,y+.02,.44,1.36,.46,.03,'#a8713f','wood',.01);[chair(K,x+q*.34,y+.50,0,('#5f86a8','#c98a3f','#7f9a6a')[(k+(q>0))%3]) for q in(-1,1)]
            for q in(-1,1):
                k+=1;X=x+q*.34;a=r.uniform(-.25,.25);K.panneau(X-.04,y-.03,.624,.22,.27,('liste|dictée/2 fautes','dessin|2','liste|3+4=7/6+5=11','dessin|0')[k%4],a,plat=True);B(X+.17,y+.02,.62,.045,.18,.045,('#b5463c','#5f8a8a','#d9a24a','#75558a')[k%4],bevel=.015,rz=a);K.tube([(X+.08,y-.14,.632),(X+.02,y+.02,.632)],.006,('#d9a24a','#3f6f8f')[k%2],5)
                if k%3==0:livres(K,X-.20,y+.13,.62,2,.1,k)
                if k%2==0:sac_a_dos(K,x+q*.86,y+.42,0,r.uniform(-.5,.5),('#b9604a','#5f7f86','#7f9a6a','#75618f')[k//2%4])
    # murs
    cadre(K,-4.47,1.55,1.40,1.35,.85,'carte',PI/2);cadre(K,-4.47,.30,1.45,.60,.84,'affiche|animaux',PI/2,None);[cadre(K,-4.47,-.75+(-i%3)*-.0-i%3*.42,1.95-(i//3)*.42,.36,.27,f'dessin|{i}',PI/2,None,rot=(.05,-.04,.03)[i%3]) for i in range(6)]
    cadre(K,4.47,1.60,1.45,.95,.72,'emploi',-PI/2,'#a8713f');cadre(K,4.47,.55,1.40,.62,.86,'affiche|espace',-PI/2,None);cadre(K,4.47,-.35,1.40,.62,.86,'affiche|fruits',-PI/2,None,rot=-.02);shelf(K,-4.3,1.2,.62,1.5,7,3,'livres',PI/2) if False else None
    B(-4.22,-1.0,0,.40,1.9,.82,'#a8713f','wood',.02);[B(-4.02,-1.0+q*.47,.08,.015,.43,.66,'#946235','wood',.01) for q in(-1.5,-.5,.5,1.5)];plante(K,-4.22,-.35,.82,.8,'large',5);livres(K,-4.22,-.95,.82,5,.2,31);bocal(K,-4.22,-1.45,.82,'etiquette|CRAIES|#5f8a5a',.08,.18)
    pateres(K,4.46,-1.55,1.65,1.1,-PI/2);radiateur(K,-3.55,3.22,.95,.62);radiateur(K,3.55,3.22,.95,.62);corbeille(K,1.55,2.95,'#5f7f86');plante(K,-2.85,3.12,0,1.0,'palmier',4) if False else plante(K,-4.15,2.75,0,1.1,'palmier',4);prise(K,-2.75,3.29,.3)
    [B(x,-.2,3.14,1.5,.22,.10,'#fbf6ea',bevel=.02,em=1.1) for x in(-2.5,0,2.5)];[K.lamp((x,-.2,2.95),22,(1,.90,.74)) for x in(-2.5,0,2.5)];K.lamp((0,-2.4,2.8),18)
    B(0,7.4,-.3,20,8,.3,'#8fae5a','gazon',0);[tree(K,x,6.6,1.,i) for i,x in enumerate((-4.6,-2.6,2.7,4.9))];[house(K,x,11,0,6,4,2,seed=i+3,balcony=False) for i,x in enumerate((-4,4))];return K
