"""RUE : rue commercante de petite ville. Route le long de x (y de -2.5 a 2.5), trottoir et maisons derriere a y=5, cote parc devant (y<-3).
On se tient sur la route (z=0) ou sur le trottoir (y 2.9 a 4.6, z=.12). Passage pieton en x=0. Boulangerie x=-3.4, librairie x=8.6, fleuriste x=20. Terrasse de cafe en x=-1.6. Camera en general depuis y=-6 vers +y."""
import math,random
from engine.kit import Kit
from .parts import *
from .objets import *
SKY=(.62,.74,1.);SPP=16
SPOTS=[(-6+i*1.3,3.6+(i%2)*.5,.12) for i in range(10)]
def build():
    K=Kit();grass_ground(K);road(K,-42,42,0,5.);K.box(0,3.85,0,84,2.4,.12,'#cbb9a2','dalles',0);K.box(0,-3.35,0,84,1.2,.12,'#cbb9a2','dalles',0)
    x=-24.;T=('crepi','brick','crepi','crepi','brick','crepi','crepi','crepi','brick')
    for i,(w,f,sh,nm,v) in enumerate(((6.2,2,None,None,'pain'),(5.4,3,None,None,'pain'),(6.6,2,'#4f7a74','CORDONNIER','divers'),(5.8,3,'#a8483c','BOULANGERIE','pain'),(6.4,2,'#6f5a86','CAFÉ DU COIN','divers'),(5.6,3,None,None,'pain'),(6.2,2,'#48749a','LIBRAIRIE','livres'),(6.,3,None,None,'pain'),(6,2,'#54805a','FLEURISTE','fleurs'))):house(K,x+w/2,5.05,0,w-.06,4.6,f,seed=i+1,shop=sh,balcony=f==3,name=nm,vitrine=v,tex=T[i],wall='#b56a4e' if T[i]=='brick' else None);gouttiere(K,x+.10,4.96,.1,2.75*f+.1);x+=w
    drapeau(K,-2.0,4.95,2.95,'texte|PAIN|#6a3a20|#f0dfb4');drapeau(K,11.2,4.95,2.95,'vitrine|livres')
    for i,xx in enumerate((-16.5,-9.2,-3.9,5.6,12.6)):lamp_post(K,xx,2.95)
    for i,xx in enumerate((-13,-5.6,9.2,16)):K.cyl(xx,3.35,.11,.46,.04,'#6a5242',n=22);K.tube([(xx+.50*math.cos(a),3.35+.50*math.sin(a),.14) for a in np.linspace(0,2*PI,30)],.022,'#4a4458',6);tree(K,xx,3.35,.92,i+3,h=2.15)
    [bollard(K,-20+i*2.1,2.82) for i in range(20) if i%4!=1 and abs(-20+i*2.1)>1.5]
    for i in range(4):bunting(K,(-17+i*9,2.95,4.2),(-9.5+i*9,5.0,5.2),.55,20,i)
    # trottoir vivant
    passage_pieton(K,0,0,4.9,2.6);panneau_route(K,1.65,2.92,.12);panneau_route(K,-11.4,2.92,.12,0,'stop');terrasse(K,-.2,4.05,.12,'#6f5a86',True,1);terrasse(K,2.55,4.10,.12,'#6f5a86',True,2);velo(K,-7.2,4.55,.06,'#4f8a80',.12);velo(K,7.4,3.15,.10,'#c4603f',.12);poubelle(K,-3.2,3.05,.12);poubelle(K,10.6,3.0,.12);boite_lettres(K,4.6,4.55,.12);jardiniere(K,-8.6,4.55,.12,1.3,2);jardiniere(K,5.9,4.60,.12,1.1,5);jardiniere(K,13.6,4.5,.12,1.4,7);bench(K,-10.6,4.45,0.,'#a8713f');bench(K,7.9,-3.45,PI,'#a8713f');K.tube([(0,0,-1),(0,0,-1.1)],.01,'#ffffff',4)
    [cageot_(K,xx,4.55,c) for xx,c in((-5.2,'#c98a3f'),(-4.7,'#b5463c'))];O=On(K,(-1.55,3.35,.12),.25);[O.box(0,q*.12,0,.52,.03,.84,'#5a4a44','wood',.01,rx=0) for q in(-1,1)];K.panneau(-1.55+.03,3.35-.145,.18,.46,.70,'ardoise|MENU/soupe 4 €/tarte 3 €/café 1 €',.25);chat(K,3.6,4.72,.12,-.3,'#6a6672')
    # route : voitures garees, marques, plaques
    voiture(K,-6.6,1.72,0,'#b5563f',.02);voiture(K,7.0,1.72,0,'#5f86a0',.02);voiture(K,15.2,1.72,PI,'#d3b06a',.02);voiture(K,-15.,1.72,PI,'#6f8f78',.02);plaque_egout(K,2.9,-.9,.02);plaque_egout(K,-9.5,.7,.02);r=random.Random(4);[K.add([(a:=r.uniform(-14,14),b:=r.uniform(2.75,4.7),.128),(a+.07,b+.02,.13),(a+.03,b+.08,.14)],[[0,1,2]],r.choice(('#c98a3f','#b5663f','#8fa05a'))) for _ in range(90)]
    # cote parc
    hedge(K,-22,-5.6,-3.6,-5.6,.95);hedge(K,3.6,-5.6,22,-5.6,.95);[tree(K,-17+i*6.3,-9.4-(i%2)*1.6,1.25,i+20) for i in range(7)];[house(K,-20+i*10.5,-19,PI,7,5,2,seed=i+4,balcony=False) for i in range(5)];jardiniere(K,-3.,-3.5,.12,1.3,9);poubelle(K,5.6,-3.4,.12)
    for sg in(-1,1):house(K,sg*33,0,-sg*PI/2,9,6,3,seed=5+sg,balcony=True);tree(K,sg*27,3.4,1.2,9);tree(K,sg*27,-4.6,1.3,8)
    grass(K,-14,14,-9,-4.1,700,3);flowers(K,-12,12,-8.5,-4.3,150)
    far_town(K,40,16);hills(K,62,12);[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-22,40,24),3.2),((8,48,29),4.2),((32,34,22),2.8),((-46,8,25),3.2),((10,-46,26),3.6),((-20,-44,22),3.)))]
    return K
def cageot_(K,x,y,c):
    from .boutique import cageot
    cageot(K,x,y,.42,c,0,16,.07,'2 € / kg','FRUITS');K.box(x,y,.12,.46,.40,.30,'#946a42','wood',.015)
