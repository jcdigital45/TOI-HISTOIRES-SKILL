"""RUE : avenue de prestige. Route le long de x (y de -2.5 a 2.5), trottoir et immeubles de pierre derriere a y=5, jardin a la francaise devant (y<-3).
On se tient sur la route (z=0) ou sur le trottoir (y 2.9 a 4.6, z=.12). Passage pieton en x=0. Boutiques : couture x=-11.2, chocolatier x=-3.7, joaillerie x=3.8, grand hotel et tapis rouge x=11.3, maroquinerie x=18.8. Voitures de sport garees. Camera en general depuis y=-6 vers +y."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
SKY=(.62,.74,1.);SPP=9
SPOTS=[(-6+i*1.3,3.6+(i%2)*.5,.12) for i in range(10)]
def build():
    K=Kit();grass_ground(K,130,'#86b25a');road(K,-46,46,0,5.,'#77747f',True,True);[K.box(0,y,0,92,w,.12,'#efe2c8','pierre',0) for y,w in((3.85,2.4),(-3.35,1.2))]
    x=-22.4;L=[(None,None),*mots.RUE[:1],*mots.RUE[1:3],mots.RUE[3],mots.RUE[4],mots.RUE[5]];S=(None,'#1b1d2b','#4a2418','#22335a','#6e2238','#1f5a4c','#2a2438')
    for i,((n,v),st) in enumerate(zip(L,S)):immeuble(K,x+3.7,5.05,0,7.4,5.,(5,4,5,4,5,4,5)[i],st,n,v or 'bijoux','#ffffff',i+2);x+=7.5
    # hotel : tapis rouge, cordons, marquise
    K.box(11.35,3.75,.118,1.5,2.5,.016,'#b3202e','velours',.004);cordon(K,10.4,2.95,10.4,4.5,1);cordon(K,12.3,2.95,12.3,4.5,1);K.box(11.35,4.2,3.02,3.0,1.6,.14,'#17202c',bevel=.03);K.box(11.35,3.39,3.0,3.04,.03,.18,OR,'or',.01);[K.lamp((11.35+q,3.9,2.7),7.,(1.,.76,.5)) for q in(-.8,.8)];[K.ball(11.35-1.3+i*.29,3.7,3.0,.035,'#ffe3a4',sub=2,em=1.6) for i in range(10)]
    for xx in(-16,-8.5,-.95,6.5,14.0):lanterne(K,xx,3.02,3.4)
    for i,xx in enumerate((-14.95,-7.45,1.1,7.7,15.1)):K.box(xx,3.15,.10,.95,.95,.10,'#ffffff','marbre',.02);K.box(xx,3.15,.17,.80,.80,.04,'#4a3628',bevel=0);tree(K,xx,3.15,.86,i+3,h=2.5)
    for xx,g in((-7.1,'double'),(-.35,'double'),(.45,'cone'),(7.2,'cone'),(-14.6,'cone'),(-7.8,'cone'),(15.4,'double'),(22.2,'double')):
        topiaire(K,xx,4.45,1.05,g)
    [bench(K,xx,3.55,0.,'#6a3626') for xx in(-5.9,9.0)];passage_pieton(K,0,0,4.9,2.6);[K.lathe(xx,2.82,.1,[(.07,0),(.07,.60),(.09,.64),(.06,.72),(0,.78)],NUIT,n=16) for xx in(-2.3,-1.7,2.3,2.9,8.6,13.6)];[K.lathe(xx,2.82,.66,[(.075,0),(.075,.05)],OR,'or',n=16) for xx in(-2.3,-1.7,2.3,2.9,8.6,13.6)]
    sportive(K,-6.6,1.72,0,'#c4202e',.02);sportive(K,6.7,1.72,0,'#e9b52a',.02);berline(K,12.6,1.72,PI,'#1b1d2b',.02);sportive(K,-15.,1.72,PI,'#1f5f9a',.02);berline(K,20.5,1.72,PI,'#e9e6df',.02)
    # jardin a la francaise
    hedge(K,-22,-4.7,-3.2,-4.7,.62);hedge(K,3.2,-4.7,22,-4.7,.62);K.box(0,-9,-.02,3.,10.,.04,'#efe2c8','pierre',0);fontaine(K,0,-11.5,1.15);[topiaire(K,sg*(2.1),y,1.3,'cone') for sg in(-1,1) for y in(-5.6,-8.)];[tree(K,-17+i*5.6,-13.4-(i%2)*1.6,1.25,i+20) for i in range(7) if i!=3];flowers(K,-12,-2.4,-8.5,-5.6,160);flowers(K,2.4,12,-8.5,-5.6,160)
    [immeuble(K,-20+i*10.,-21,PI,9.,5,5,None,None,seed=i+4) for i in range(5)];[immeuble(K,sg*36,0,-sg*PI/2,12,6,5,None,None,seed=5+sg) for sg in(-1,1)];[cloud(K,*q,s,i) for i,(q,s) in enumerate((((-22,40,27),3.2),((8,48,32),4.2),((32,34,25),2.8),((-46,8,28),3.2),((10,-46,29),3.6),((-20,-44,25),3.)))]
    return K
