"""BOUTIQUE : epicerie de quartier, 8 m de large. Comptoir au milieu (y=.9, dessus z=.80) ; le commercant se tient derriere en (0,1.6), les clients devant en (x,-.1).
Rayons pleins au fond et sur les cotes, ardoises de prix, caisses de fruits. Camera depuis y=-3.6 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
SKY=(1.,.98,.95);SPP=16
SPOTS=[(-1.8,-.3,0),(0,-.4,0),(1.8,-.3,0)]
MARQUES=('CAFÉ','THÉ','RIZ','PÂTES','SUCRE','LAIT','MIEL','CACAO','SAVON','BISCUITS','SEL','SOUPE')
def goods(O,w,h,seed,rows=4):
    r=random.Random(seed);O.box(0,.19,0,w,.04,h,'#d9c39a','wood',.01);[O.box(q*(w/2-.03),0,0,.06,.42,h,'#7a5638','wood',.012) for q in(-1,1)];C=('#5f8a80','#d3a24f','#b5463c','#75618f','#48749a','#cf8a7a','#7f9a5a')
    for j in range(rows+1):
        z=.06+j*(h-.1)/rows;O.box(0,0,z-.02,w,.40,.035,'#946a42','wood',.008)
        if j==rows:break
        q=-w/2+.09
        while q<w/2-.16:
            t=r.uniform(.13,.23);k=int(r.randint(2,4));c=C[r.randrange(7)];hh=(h-.1)/rows*r.uniform(.50,.78);m=r.choice(MARQUES)
            for i in range(k):
                if q+t>w/2-.05:break
                if t>.165:
                    O.box(q+t/2,-.05+r.uniform(0,.03),z+.015,t-.012,.22,hh,c,bevel=.008);X,Y,Z=O.p(q+t/2,-.168,z+hh*.32);O.K.panneau(X,Y,Z,(t-.012)*.84,hh*.42,f'texte|{m}|{c}|#f3e6c8',O.y)
                else:O.cyl(q+t/2,-.05,z+.015,t*.42,hh*.86,c,n=16,bevel=.01);O.cyl(q+t/2,-.05,z+hh*.28,t*.43,hh*.34,'#f3e6c8',n=16);O.cyl(q+t/2,-.05,z+.015+hh*.86,t*.38,.018,'#c9a25a',n=16)
                q+=t
            X,Y,Z=O.p(q-t*k/2,-.206,z-.045);O.K.panneau(X,Y,Z,.15,.075,f'texte|{r.randint(1,9)},{r.choice(("50","20","90"))} €|#3a3344|#f0dfa8',O.y);q+=.035
def cageot(K,x,y,z,c,rx=0.,n=16,s=.07,prix='2 €',nom='POMMES'):
    [K.box(x,y+q*.21,z,.52,.025,.16,'#c9a06a','wood',.006) for q in(-1,1)];[K.box(x+q*.25,y,z,.025,.42,.18,'#b98a55','wood',.006) for q in(-1,1)];K.box(x,y,z,.50,.42,.02,'#a87c4c','wood',.004);r=random.Random(int(x*50+y*9));[K.ball(x-.17+(i%4)*.113+r.uniform(-.01,.01),y-.14+(i//4)*.095,z+.12+r.uniform(0,.045),s*r.uniform(.9,1.08),c,sub=3) for i in range(n)]
    K.tube([(x+.16,y-.20,z+.12),(x+.16,y-.20,z+.36)],.007,'#6a4a33',5);K.panneau(x+.10,y-.21,z+.32,.27,.19,f'texte|{prix}|#f2f1e4|#2f4a40')
def build():
    K=Kit();B=K.box;room(K,8.,5.8,3.3,'#ffffff','#5f7f78','#e6cfa2',ftex='ciment2',tlo='lambris',tup='crepi');[goods(On(K,(x,2.72,0),0),2.45,2.35,i+1) for i,x in enumerate((-2.6,0,2.6))];goods(On(K,(-3.72,-.2,0),PI/2),2.4,2.1,7);goods(On(K,(3.72,-.2,0),-PI/2),2.4,2.1,9)
    [enseigne(K,x,2.52,2.52,t,1.9,.36,0,'#f6ecd6',c) for x,t,c in((-2.6,'ÉPICERIE','#5f7f78'),(0,'MAISON','#a8483c'),(2.6,'BOISSONS','#48749a'))];horloge(K,1.30,2.80,2.78,.0001) if False else None
    B(0,.9,0,5.4,.66,.74,'#8a5f3c','wood',.03);B(0,.9,.74,5.6,.78,.06,'#c99a62','wood',.02);[(B(-2.25+i*.9,.555,.12,.80,.03,.52,'#5f7f78','wood',.015),B(-2.25+i*.9,.540,.20,.62,.012,.36,'#6f9088','wood',.01)) for i in range(6)];K.panneau(-.45+0,.530,.24,.60,.28,'texte|OUVERT|#f6ecd6|#a8483c');B(0,.52,.0,5.4,.05,.09,'#5a3f2a',bevel=0)
    [(K.cyl(-2.2+i*.34,.95,.80,.115,.28,'#cfe0e0',n=20,bevel=.01),K.cyl(-2.2+i*.34,.95,1.08,.120,.05,'#a8713f','wood',n=20,bevel=.012),[K.ball(-2.2+i*.34+.05*math.cos(k*2.4),.95+.05*math.sin(k*2.4),.85+.028*k,.040,('#cf7f8f','#d9a24a','#7f9a5a','#cf6f55')[(i+k)%4],sub=2) for k in range(7)],K.panneau(-2.2+i*.34,.832,.87,.13,.09,('etiquette|FRAISE|#b5463c','etiquette|MENTHE|#5f8a5a','etiquette|CITRON|#c98a3f','etiquette|COLA|#6a4a33')[i])) for i in range(4)]
    B(1.7,.95,.80,.50,.40,.22,'#4a4a5a',bevel=.03);B(1.7,.86,1.00,.42,.22,.05,'#5b5b6c',bevel=.015);[B(1.58+(i%4)*.07,.80+(i//4)*.055,1.05,.05,.038,.018,'#e9dfca',bevel=.005) for i in range(12)];B(1.7,1.05,1.02,.36,.04,.22,'#4a4a5a',bevel=.015);B(1.7,1.026,1.06,.30,.008,.13,'#9fd0c4',bevel=0,em=.4);B(1.7,.742,.86,.42,.012,.10,'#5b5b6c',bevel=.004)
    B(2.35,.95,.80,.40,.32,.06,'#b9b5ac',bevel=.02);K.lathe(2.35,.95,.86,[(.03,0),(.03,.06),(.20,.08),(.21,.10)],'#d9d5cc',n=24);planche(K,.95,.92,.80,.1);plante(K,-.62,1.02,.80,.42,'herbes',3);K.panneau(.32,.90,.803,.24,.32,'journal|LE MATIN',.1,plat=True);livres(K,.32,.90,.79,1,.1,3) if False else None;K.lathe(-.20,.78,.80,[(.09,0),(.12,.03),(.13,.09),(.12,.09)],'#b98250','wood',n=20);[K.ball(-.20+.05*math.cos(a),.78+.05*math.sin(a),.88,.035,c,sub=2) for a,c in((0,'#d9a24a'),(2,'#cf7f8f'),(4,'#7f9a5a'))]
    [cageot(K,*q) for q in((-2.75,-.95,.34,'#d9853f',0,16,.07,'3 € / kg','ORANGES'),(-2.17,-.95,.34,'#b5463c',0,16,.07,'2 € / kg','POMMES'),(-2.75,-1.42,.14,'#d9b04a',0,16,.065,'2 €','CITRONS'),(-2.17,-1.42,.14,'#7f9a4a',0,16,.068,'2 € / kg','POIRES'),(2.75,-.95,.34,'#b5563f',0,16,.06,'4 € / kg','TOMATES'),(2.17,-.95,.34,'#8a6a9a',0,16,.05,'3 € / kg','PRUNES'))];[B(x,-.95,0,1.12,.46,.34,'#946a42','wood',.02) for x in(-2.46,2.46)];B(-2.46,-1.42,0,1.12,.44,.14,'#946a42','wood',.02)
    [K.lathe(1.55+i*.30,-.55+.12*(i%2),0,[(.14,0),(.17,.06),(.17,.34),(.10,.42),(.12,.46)],'#d9c39a','cloth',n=18) for i in range(2)];B(-1.35,-.60,0,.36,.30,.40,'#b98250','wood',.02);[K.lathe(-1.46+i*.11,-.60,.24,[(.025,0),(.03,.30),(.035,.34),(0,.36)],'#d3a05c',n=10) for i in range(3)]
    bunting(K,(-3.9,1.4,3.15),(3.9,1.4,3.15),.30,26,2);[(K.tube([(x,.1,2.55),(x,.1,3.3)],.01,'#33304a',5),K.lathe(x,.1,2.40,[(.22,0),(.18,.09),(.06,.18),(.03,.22)],'#5f7f78',n=26),K.ball(x,.1,2.42,.07,'#ffe9bd',sub=3,em=1.5),K.lamp((x,.1,2.28),20)) for x in(-2.4,0,2.4)];K.lamp((0,1.9,2.9),14);K.lamp((0,-2.4,2.8),18);chat(K,-1.0,1.02,.80,.3,'#6a6672');return K
