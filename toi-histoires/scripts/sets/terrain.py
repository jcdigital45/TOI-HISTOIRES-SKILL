"""MAIDAN: big sunny ground beside a town: green field with white lines, red running track in front (y -4..-8), goal at x=9, stand with benches at the back left,
fence, trees and houses behind. Everyone can stand anywhere at z=0. Good for sport, races, picnics, fights, flying. Camera usually looks toward +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
SKY=(.62,.76,1.);SPP=16
SPOTS=[(-9+i*.62,9.75+.72*(i%3),.42+.36*(i%3)) for i in range(18)]
def build():
    K=Kit();B=K.box;grass_ground(K,140,'#7f9f52')
    for i in range(12):
        if i%2:B(-22+i*4,1.5,.0,4,17,.006,'#8dad5e','gazon',0)
    for x0,y0,x1,y1 in((-14,-3,14,-3),(-14,8,14,8),(-14,-3,-14,8),(14,-3,14,8),(0,-3,0,8)):B((x0+x1)/2,(y0+y1)/2,.004,max(.11,abs(x1-x0)),max(.11,abs(y1-y0)),.008,'#ffffff',bevel=0)
    K.quads([(math.cos(a)*r,2.5+math.sin(a)*r,.013) for a in np.linspace(0,2*PI,49)[:-1] for r in(2.0,2.11)],[(2*i,2*i+1,(2*i+3)%96,(2*i+2)%96) for i in range(48)],'#ffffff')
    B(0,-6.1,.0,90,4.6,.014,'#b9583c','bitume',0);[B(0,-8.35+i*.92,.012,90,.06,.008,'#ffffff',bevel=0) for i in range(6)];B(0,-3.72,0,90,.16,.09,'#ffffff',bevel=.02);B(0,-8.55,0,90,.16,.09,'#ffffff',bevel=.02);[B(-3.2,-6.1+(j-7.5)*.29,.021,.26 if False else .27,.27,.004,'#ffffff' if (j)%2 else '#2a2340',bevel=0) for j in range(16)];[B(-2.93,-6.1+(j-7.5)*.29,.021,.27,.27,.004,'#2a2340' if (j)%2 else '#ffffff',bevel=0) for j in range(16)]
    for sg in(-1,1):
        X=sg*13.9;[K.cyl(X,2.5+q*1.7,0,.06,2.1,'#ffffff',n=14) for q in(-1,1)];K.tube([(X,.8,2.08),(X,4.2,2.08)],.06,'#ffffff',10);[K.tube([(X,.8+i*.34,2.05),(X+sg*1.0,.8+i*.34,.02)],.010,'#f1f1f8',4) for i in range(11)];[K.tube([(X+sg*i*.2,.8,2.05-i*.40),(X+sg*i*.2,4.2,2.05-i*.40)],.010,'#f1f1f8',4) for i in range(1,5)]
    for i in range(3):B(-4,9.7+i*.72,0,11.5,.74,.40+i*.36,'#c9bfb0','concrete',.03);B(-4,9.62+i*.72,.40+i*.36,11.3,.40,.05,('#d99a55','#5f8a80','#b9604a')[i],'wood',.015)
    [K.cyl(-9.4+i*3.6,12.1,0,.07,3.2,'#4a6a8a',n=12) for i in range(4)];O=On(K,(-4,12.2,0),0);awning(O,0,3.3,11.8,2.6,'#c9743f');B(-4,12.3,0,11.8,.12,3.1,'#e2cfa4','brick',.02);[K.panneau(-4+q,12.225,1.95,2.3,.72,a) for q,a in((-3.9,'texte|ALLEZ LES VERTS|#f6ecd6|#54805a'),(0,'texte|STADE MUNICIPAL|#f6ecd6|#8a3a2f'),(3.9,'texte|BUVETTE|#f6ecd6|#48749a'))]
    fence(K,3.,9.6,22,9.6,'#ffffff',.95);fence(K,-24,9.6,-10.4,9.6,'#ffffff',.95);[tree(K,x,12.2+(i%2)*1.6,1.25,i+4) for i,x in enumerate((-20,-15.4,4.6,8.6,12.8,17.2,21.6))];[house(K,-24+i*8.2,18.5,0,6.6,5,2,seed=i+1,balcony=False) for i in range(7)];hedge(K,3.4,10.5,22,10.5,.8)
    [K.cyl(x,-3.2,0,.05,4.4,'#ffffff',n=12) for x in(-12,-4,4,12)];[bunting(K,(-12+i*8,-3.2,4.3),(-4+i*8,-3.2,4.3),.6,18,i) for i in range(3)] if False else None;[K.cyl(x,9.2,0,.07,5.2,'#8d98ad',n=12) for x in(-11,3)];[B(x,9.1,5.1,1.3,.22,.55,'#4a4668',bevel=.03) for x in(-11,3)];bunting(K,(-11,9.2,4.4),(3,9.2,4.4),.7,30,1)
    # panneaux publicitaires autour du terrain, buvette, bancs de touche, materiel
    for i,(t,e,f) in enumerate((('BOULANGERIE DU PORT','#f6ecd6','#8a3a2f'),('JUS FRAIS','#3a3344','#e3b65a'),('GARAGE MARTIN','#f6ecd6','#48749a'),('RADIO SOLEIL','#f6ecd6','#6f5a86'))):x=5.2+i*3.6;K.box(x,9.20,.08,3.3,.07,.72,'#e9dfca',bevel=.01);K.panneau(x,9.160,.12,3.2,.64,f'texte|{t}|{e}|{f}')
    for i,(t,e,f) in enumerate((('LE MATIN','#3a3344','#f0dfb4'),('SPORT PLUS','#f6ecd6','#54805a'))):x=-13.2-i*3.6;K.box(x,9.20,.08,3.3,.07,.72,'#e9dfca',bevel=.01);K.panneau(x,9.160,.12,3.2,.64,f'texte|{t}|{e}|{f}')
    for sg in(-1,1):K.box(sg*3.2,8.95,.0,2.6,.10,1.35,'#d8d5cc',bevel=.02) if False else None;bench(K,sg*2.6-.7,8.75,0,'#a8713f')
    [K.lathe(-1.2+i*.32,8.5+.1*(i%2),0,[(.15,0),(.15,.02),(.02,.02),(.09,.03),(.015,.34),(0,.35)],'#d9853f',n=16) for i in range(4)];sac_a_dos(K,3.1,8.85,0,.3,'#48749a');sac_a_dos(K,-2.3,8.80,0,-.4,'#b9604a');[bouteille(K,1.75+i*.12,8.70,.41,'#8fb7cf',.8) for i in range(3)];B(11.4,11.6,0,2.2,1.5,2.3,'#c9b48a','wood',.03);B(11.4,10.83,.95,1.8,.05,.85,'#4a4048',bevel=.01);K.panneau(11.4,10.80,.98,1.74,.79,'vitrine|divers');awning(On(K,(11.4,10.85,0),0),0,2.25,2.3,.8,'#a8483c');enseigne(K,11.4,10.78,2.36,'BUVETTE',2.1,.42);poubelle(K,9.9,10.75);[tree(K,x,-8.9-0*x,0.01,1) for x in ()]
    B(-13.2,11.3,0,.16,.16,3.2,'#5a4a44','wood',.02);B(-15.8,11.3,0,.16,.16,3.2,'#5a4a44','wood',.02);B(-14.5,11.3,2.0,3.2,.16,1.5,'#2f3a34',bevel=.03);K.panneau(-14.5,11.21,2.08,3.0,1.34,'craie|LOCAUX  2 - 1  VISITEURS/67e minute')
    fence(K,-24,-10.2,24,-10.2,'#ffffff',.95);[tree(K,-19+i*6.2,-13-(i%2)*1.5,1.3,i+30) for i in range(7)];grass(K,-13,13,-2.6,9,900,3);flowers(K,-22,22,10,11.4,120);flowers(K,-20,20,-9.9,-9.,90,4)
    far_town(K,42,18);hills(K,64,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-20,44,22),3.6),((14,50,27),4.4),((36,30,20),3.),((-48,8,24),3.4),((6,-48,24),3.6),((-26,-44,20),3.)))];return K
