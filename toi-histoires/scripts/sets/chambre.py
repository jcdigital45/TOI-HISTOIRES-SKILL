"""CHAMBRE : chambre d'enfant ou d'ado, 6.6 m de large. Lit a gauche (tete au mur du fond, x=-2.1, dessus du matelas z=.50), bureau avec ordinateur a droite (x=1.9,y=2.1),
fenetre au milieu, etageres, tapis en (.2,-.3). Porte et armoire sur les cotes. Camera depuis y=-3.4 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
SKY=(.95,.96,1.);SPP=16
SPOTS=[(.2,-.3,0),(1.9,1.35,0),(-.9,.4,0)]
def build():
    K=Kit();B=K.box;r=random.Random(3);room(K,6.6,5.2,3.,'#b98556','#4a6585','#a9bccb',win=[(.25,1.15,1.35,1.30)],tlo='lambris',tup='etoiles');curtains(K,.25,1.15,1.35,1.30,2.58,'#d99a55','rayures')
    # lit defait, coussins, livres dessous
    B(-2.1,1.35,.0,1.5,2.35,.26,'#a8713f','wood',.03);B(-2.1,2.48,0,1.56,.10,.95,'#a8713f','wood',.04);B(-2.1,.18,0,1.56,.09,.50,'#a8713f','wood',.04);B(-2.1,1.33,.24,1.40,2.2,.22,'#f3ecdd',bevel=.08);B(-2.1,1.02,.34,1.48,1.62,.17,'#5f86a8','plaid',.07);B(-2.1,1.72,.46,1.49,.30,.07,'#f3ecdd','cloth',.03);B(-2.32,2.16,.42,.80,.42,.18,'#e9dfca','cloth',.08,rz=.08);B(-1.72,2.12,.44,.52,.38,.16,'#d99a55','pois',.07,rz=-.25);[B(-1.38+.02*i,.25+i*.22,.10,.05,.22,.34-.05*(i%2),'#5f86a8','plaid',.03) for i in range(6)]
    [B(-2.1+q*.46,2.42,.56,.40,.03,.28,'#946235','wood',.012) for q in(-1,0,1)];B(-2.45,.10,.03,.62,.16,.17,'#d3a24f','wood',.015)
    K.ball(-2.45,1.92,.62,.10,'#c98a4a',sub=3);K.ball(-2.45,1.86,.76,.080,'#c98a4a',sub=3);[K.ball(-2.45+q*.06,1.87,.83,.030,'#a86f38',sub=2) for q in(-1,1)];K.ball(-2.45,1.785,.745,.030,'#e9cf9f',sub=2);[K.ball(-2.45+q*.028,1.787,.785,.009,'#2a2340',sub=1) for q in(-1,1)];[K.ball(-2.45+q*.10,1.86,.60,.040,'#c98a4a',sub=2) for q in(-1,1)]
    # table de nuit
    B(-1.0,2.25,0,.48,.46,.48,'#b98250','wood',.03);[(B(-1.0,2.01,.08+i*.21,.40,.02,.16,'#a8713f','wood',.01),K.ball(-1.0,1.995,.16+i*.21,.018,'#d3ae68',sub=2)) for i in range(2)];desk_lamp(K,-1.10,2.30,.48,'#b9604a',9.);tasse(K,-.86,2.14,.48,'#5f8a8a');livres(K,-.88,2.34,.48,2,.2,5)
    # bureau vivant
    table(K,1.9,2.1,1.7,.75,.66,'#b98250');B(2.45,2.08,.06,.50,.62,.54,'#a8713f','wood',.02);[(B(2.45,1.765,.10+i*.17,.44,.015,.145,'#b98250','wood',.008),K.ball(2.45,1.752,.17+i*.17,.015,'#d3ae68',sub=2)) for i in range(3)]
    B(1.9,2.26,.66,.30,.18,.02,'#33304a',bevel=.01);B(1.9,2.29,.68,.05,.05,.12,'#33304a',bevel=.01);B(1.9,2.28,.76,.86,.06,.52,'#33304a',bevel=.02);B(1.9,2.245,.79,.80,.012,.45,'#7fc3da',bevel=0,em=.55);[B(1.66+i*.05,2.236,.86+i*.045,.24-.03*i,.004,.018,'#e9f3f3',bevel=0,em=.7) for i in range(5)];B(1.86,1.94,.66,.52,.18,.025,'#4a4668',bevel=.01);[B(1.64+j*.048,1.89+i*.045,.683,.038,.034,.010,'#8d8aa0',bevel=.004) for i in range(3) for j in range(10)];B(2.26,1.94,.66,.08,.12,.03,'#4a4668',bevel=.012)
    K.cyl(1.22,2.2,.66,.055,.15,'#c98a3f',n=18,bevel=.01);[K.tube([(1.22+q*.02,2.2+w*.01,.72),(1.22+q*.045,2.2+w*.03,.92-.02*w)],.009,c,6) for q,w,c in((-1,0,'#b5463c'),(0,1,'#5f8a5a'),(1,0,'#d9a24a'),(-.4,-1,'#3f6f8f'))];h=livres(K,2.55,2.22,.66,5,.1,11);plante(K,2.55,2.22,h,.36,'cactus');K.panneau(1.36,1.93,.663,.20,.28,'liste|exo 3/lire p. 12/dessin',.25,plat=True);tasse(K,1.48,2.18,.66,'#cf6f55')
    K.lamp((1.9,1.9,1.05),2.4,(.55,.85,1.));O=On(K,(1.85,1.25,0),PI);[O.tube([(0,0,.05),(math.cos(a)*.26,math.sin(a)*.26,.03)],.020,'#33304a',6) for a in np.linspace(0,2*PI,6)[:-1]];O.cyl(0,0,.05,.035,.24,'#8d98ad',n=12);O.box(0,0,.27,.50,.48,.09,'#b9604a','cloth',.04);O.box(0,.23,.36,.46,.08,.62,'#b9604a','cloth',.04);O.box(.16,.26,.62,.30,.10,.42,'#d3a24f','cloth',.04,rz=.05)
    # mur du fond : etageres, photos, guirlande
    B(1.9,2.45,1.62,1.55,.26,.04,'#a8713f','wood',.01);shelf(K,1.9,2.45,2.05,1.55,6,2,'livres');q=1.22
    for w,hh,c in((.05,.24,'#b5463c'),(.045,.21,'#3f6f8f'),(.06,.26,'#d9a24a'),(.04,.20,'#75558a'),(.055,.25,'#5f8a5a'),(.05,.22,'#e9dfca')):B(q,2.46,1.66,w,.17,hh,c,bevel=.006);q+=w+.006
    K.ball(1.82,2.44,1.80,.12,'#6f9fb0',sub=4);K.cyl(1.82,2.44,1.66,.07,.025,'#a8713f',n=18);K.tube([(1.82+math.cos(a)*.145,2.44,1.80+math.sin(a)*.145) for a in np.linspace(-1.9,1.3,12)],.009,'#d3ae68',6);[K.ball(1.82+math.cos(a)*.10,2.44-.075,1.80+math.sin(a)*.07,.035,'#8fae6a',sub=2,sq=(1.2,.5,1)) for a in(.5,2.6,4.4)];B(2.18,2.44,1.66,.13,.13,.13,'#b9604a',bevel=.02);B(2.32,2.44,1.66,.13,.13,.13,'#d9a24a',bevel=.02);B(2.25,2.44,1.79,.13,.13,.13,'#5f8a8a',bevel=.02);plante(K,2.55,2.45,1.66,.42,'tombante',2,'#e9dfca')
    shelf(K,-2.1,2.45,1.95,1.5,6,5,'jouets','' and 0 or 0.,'#a8713f');guirlande(K,(-3.2,2.55,1.86),(-.85,2.55,1.86),14,.14);[cadre(K,-2.62+i*.42,2.585,1.30,.26,.32,f'photo|{i}',0,None if i==1 else '#e9dfca',.02,rot=(.05,-.06,.03)[i]) for i in range(3)];cadre(K,-.86,2.585,1.45,.34,.26,'dessin|1',0,None,rot=.06)
    # murs de cote
    cadre(K,-3.27,-.15,1.30,.80,1.10,'affiche|espace',PI/2,'#d3ae68');cadre(K,-3.27,-1.15,1.45,.55,.75,'affiche|animaux',PI/2,None,rot=.03);cadre(K,3.27,.30,1.55,1.15,.72,'carte',-PI/2);cadre(K,3.27,-.95,1.40,.55,.76,'affiche|concert',-PI/2,None,rot=-.03)
    # commode, jouets par terre
    B(2.95,.1,0,.60,1.5,1.05,'#e2d3b4','wood',.03);[(B(2.64,-.22+i*.66,.10+j*.31,.02,.60,.27,('#d3a24f','#7f9a6a','#b9604a')[(i+j)%3],'wood',.012),K.ball(2.62,-.22+i*.66,.235+j*.31,.022,'#f3ecdd',sub=2)) for i in range(2) for j in range(3)];K.ball(2.95,.52,1.05+.15,.15,'#c98a3f',sub=4);B(2.95,-.30,1.05,.34,.44,.24,'#a8713f','wood',.02);[K.ball(2.95+a,-.30+b,1.30,.07,c,sub=2) for a,b,c in((-.06,-.10,'#b5463c'),(.05,.0,'#5f8a8a'),(-.03,.12,'#d9a24a'))];K.panneau(2.77,-.30,1.10,.28,.13,'texte|JOUETS|#5a3a20|#f0dfb4',-PI/2);bocal(K,2.92,.12,1.05,'etiquette|BILLES|#3f6f8f',.08,.17,'#bcd3d6')
    B(.2,-.3,.004,2.6,1.75,.012,'#4a4f7a',bevel=.004);K.panneau(.2,-.3,.018,2.55,1.70,'tapis|2',plat=True);sac_a_dos(K,1.28,.98,0,.5,'#b9604a');chaussures(K,-1.05,.30,.5,'#3f6f8f');corbeille(K,.98,2.30,'#7d8f96');livres(K,-.95,1.35,0,3,.6,21);[B(-.62+a,.95+b,0,.10,.10,.10,c,bevel=.012,rz=z) for a,b,c,z in((0,0,'#b5463c',.3),(.16,.05,'#d9a24a',-.4),(.05,.17,'#5f8a8a',.9))];radiateur(K,.25,2.44,1.05,.58,0);prise(K,1.02,2.585,.35);interrupteur(K,3.285,-1.55,1.15,-PI/2)
    hanging(K,.2,.2,2.35,3.,'#d3a24f',20.);K.lamp((0,-1.4,2.5),18);B(0,7,-.3,18,8,.3,'#8fae5a','gazon',0);[house(K,-6+i*6.2,9.5+(i%2),0,5.6,4,3 if i%2 else 2,seed=i+2,balcony=False) for i in range(3)];tree(K,1.8,6.4,.9,2);return K
