"""SALON : salon chaleureux, 7.4 m de large. Canape contre le mur du fond (0,1.75, assise z=.46, on s'y assoit a y=1.55 en regardant vers -y), table basse en (0,.35), fauteuil a gauche (-2.35,.5) tourne vers la droite,
bibliotheque au fond a droite (x=2.6), porte d'entree a gauche du fond (x=-2.75), tele sur un meuble contre le mur droit (3.4,-.4). Camera depuis y=-3.6 vers +y, sous z=2.8."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
SKY=(1.,.96,.90);SPP=16
SPOTS=[(-1.2,.2,0),(1.3,.2,0),(-2.6,1.6,0)]
def build():
    K=Kit();B=K.box;r=random.Random(5);room(K,7.4,5.6,3.,'#a8713f','#7a5a52','#d9bfa2',win=[(1.05,1.15,1.15,1.35)],tlo='lambris',tup='losanges');curtains(K,1.05,1.15,1.15,1.35,2.78,'#5f7f78','rayures')
    door(On(K,(-2.75,2.80,0),0),0,0,.95,2.05,'#5f7f78');cadre(K,-2.75,2.60,1.42,.0,.0,'postit') if False else None;K.panneau(-2.75,2.668,1.48,.26,.26,'postit|clés !',rot=.06);B(-2.75,2.0,.0,.85,.50,.018,'#6a5a4a','cloth',.005);K.panneau(-2.75,2.0,.021,.72,.34,'texte|BIENVENUE|#e9dfca|#6a5a4a',plat=True);chaussures(K,-3.35,2.45,.1,'#3f6f8f');chaussures(K,-3.35,2.10,-.05,'#b5463c')
    canape(K,0,1.85,0,2.3,'#6f8f86');coussin(K,-.72,1.78,.62,'#d3a24f','pois',.15);coussin(K,.74,1.78,.62,'#b9604a','losanges',-.18);coussin(K,-.36,1.80,.60,'#e9dfca','rayures',-.1,.34);B(.98,1.62,.56,.34,.72,.05,'#b9604a','plaid',.02);B(.98,1.38,.20,.34,.06,.42,'#b9604a','plaid',.02)
    [cadre(K,x,2.785,z,w,h,a,0,b) for x,z,w,h,a,b in((-1.30,1.62,.50,.70,'affiche|voyage','#5a4a44'),(-.62,1.98,.34,.42,'photo|1','#d3ae68'),(-.62,1.58,.34,.26,'dessin|0','#e9dfca'),(-.12,1.62,.44,.56,'photo|2','#8a5f3c'))]
    # table basse
    table(K,0,.35,1.25,.66,.36,'#a8713f');B(0,.35,.10,1.05,.50,.03,'#946235','wood',.01);livres(K,-.36,.42,.36,3,.2,4);tasse(K,.10,.24,.36,'#5f8a8a');tasse(K,.32,.44,.36,'#e9dfca');K.panneau(.36,.26,.364,.24,.32,'journal|LE SOIR',-.4,plat=True) if False else K.panneau(-.02,.50,.364,.30,.24,'journal|LE SOIR',.3,plat=True);B(.50,.30,.36,.17,.05,.025,'#33304a',bevel=.008,rz=.5);plante(K,-.10,.16,.36,.26,'herbes',4);livres(K,.25,.35,.13,4,.1,14)
    B(0,.35,.004,3.1,2.05,.012,'#2f5f63',bevel=.004);K.panneau(0,.35,.018,3.05,2.0,'tapis|1',plat=True)
    _f=fauteuil(K,-2.35,.55,PI/2+.25,'#c98a3f');coussin(K,-2.52,.52,.46,'#6f8f86','cloth',PI/2+.25,.34);lampadaire(K,-3.05,1.35,1.55,'#f0d9a8',10.);B(-3.10,-.45,0,.55,.45,.46,'#8a5f3c','wood',.03);plante(K,-3.10,-.45,.46,.9,'large',2,'#e9dfca')
    # bibliotheque
    B(2.75,2.72,0,1.50,.04,2.30,'#6a4a33','wood',.01);[B(2.75+q*.75,2.56,0,.05,.34,2.34,'#7a5638','wood',.01) for q in(-1,0,1)];C=('#b5463c','#3f6f8f','#d9a24a','#5f8a5a','#75558a','#e9dfca','#8a5a4a')
    for j in range(6):
        z=.06+j*.385;B(2.75,2.56,z,1.50,.34,.035,'#7a5638','wood',.008)
        if j==5:break
        for s in(0,1):
            q=2.03+s*.75;fin=q+.66
            if (j,s) in((1,1),(3,0)):
                [K.lathe(q+.14,2.52,z+.035,[(.05,0),(.09,.07),(.05,.17),(.055,.20)],('#cf6f55','#5f8a8a')[s],n=20),plante(K,q+.46,2.52,z+.035,.36,('herbes','tombante')[s],j)];continue
            if (j,s)==(2,1):cadre(K,q+.18,2.50,z+.05,.20,.24,'photo|0',0,'#d3ae68',.018);q+=.36
            if j==0:B(q+.32,2.52,z+.035,.60,.26,.28,'#c9a878','cloth',.02);B(q+.32,2.38,z+.15,.16,.02,.05,'#6a4a33',bevel=.01);continue
            while q<fin-.05:
                w=r.uniform(.026,.055);h=r.uniform(.20,.31)
                if r.random()<.10:q+=.03;continue
                B(q+w/2,2.53,z+.035,w,.19,h,r.choice(C),bevel=.005);B(q+w/2,2.432,z+.035+h*.68,w*.7,.004,.02,'#f0dfb4',bevel=0);q+=w+.003
    # tele et mur droit
    B(3.42,-.35,0,.46,1.60,.44,'#8a5f3c','wood',.02);[B(3.185,-.35+q*.52,.08,.015,.48,.30,'#946235','wood',.008) for q in(-1,0,1)];tele(K,3.42,-.35,.44,1.25,-PI/2,em=.35);K.lamp((3.0,-.35,.95),1.6,(.55,.8,1.));plante(K,3.45,.75,0,1.25,'palmier',3,'#b9694a');cadre(K,3.67,.72,1.70,.50,.68,'affiche|film',-PI/2);horloge(K,3.67,-.35,2.05,.19,-PI/2,'#5a4a44')
    cadre(K,-3.67,.35,1.42,.95,.60,'carte',PI/2);cadre(K,-3.67,-.75,1.50,.42,.55,'photo|3',PI/2,'#d3ae68');pateres(K,-3.67,1.95,1.70,.9,PI/2);radiateur(K,1.05,2.62,1.0,.60,0);chat(K,.30,1.40,.46,.35,'#8d8a90');corbeille(K,1.75,2.40,'#a8713f',False);guirlande(K,(1.98,2.38,2.44),(3.55,2.38,2.44),9,.08);prise(K,1.75,2.785,.32);interrupteur(K,-2.02,2.785,1.12)
    B(2.05,.95,0,.36,.30,.30,'#c9a878','wood',.03);[K.ball(2.05+a,.95+b,.33,.08,c,sub=2) for a,b,c in((-.08,.03,'#b5463c'),(.07,-.02,'#5f8a8a'),(0,.08,'#d9a24a'))]
    hanging(K,0,.35,2.28,3.,'#d3a24f',22.);K.lamp((0,-1.5,2.5),20);K.lamp((2.4,1.2,2.4),7)
    B(0,7,-.3,18,8,.3,'#8fae5a','gazon',0);[house(K,-5+i*6.2,10+(i%2),0,5.6,4,2+i%2,seed=i+5,balcony=False) for i in range(3)];tree(K,2.6,6.6,.95,4);return K
