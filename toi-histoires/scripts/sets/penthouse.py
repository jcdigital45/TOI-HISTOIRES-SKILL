"""PENTHOUSE : bureau du patron au dernier etage, la nuit, 9 m de large, 3.8 m de haut. Baie vitree au fond sur la ville illuminee, bureau de marbre noir en (0,1.5, dessus z=.72), fauteuil derriere en (0,2.25) : on s'y assoit tourne vers la camera, assise z .46.
Salon a gauche (canape en (-3.1,.2) tourne vers la droite), bar a droite (x=3.7). Camera depuis y=-3.8 vers +y. Lumiere conseillee : 'maison_nuit' ou 'maison_soir'."""
import math
from engine.kit import Kit
from .parts import *
from .objets import *
from .luxe import *
from . import mots
SKY=(.35,.45,.9);SPP=9
SPOTS=[(-1.3,-.2,0),(1.3,-.2,0),(0,-.9,0)]
def build():
    K=Kit();B=K.box;salle(K,9.,6.4,3.8,'#ffffff','marbre_noir','#2a2438','#8a7a92','flat',win=[(-3.1,.12,2.5,3.2),(0,.12,3.1,3.2),(3.1,.12,2.5,3.2)],rail=.20,plafond='#e9e2d6');K.panneau(0,9.5,-3.2,26,11.,'horizon|nuit',em=.85)
    [B(x,3.02,z,w,.03,.03,OR,'or',.006) for x,w in((-3.1,2.5),(0,3.1),(3.1,2.5)) for z in(.15,3.28)];[colonne(K,q,3.0,3.62,.13,'#ffffff','marbre') for q in(-1.72,1.72)]
    # bureau et fauteuil
    B(0,1.5,.66,2.5,1.0,.06,'#ffffff','marbre',.02);B(0,1.5,.635,2.4,.9,.025,OR,'or',.006);[(B(q*.95,1.5,0,.50,.84,.64,'#2a2438',bevel=.02),moulure(K,q*.95,1.07,.08,.40,.48,0,.02)) for q in(-1,1)];B(0,1.16,.20,1.4,.04,.42,'#2a2438',bevel=.01);moulure(K,0,1.13,.24,1.28,.34,0,.018);lampe(K,-.98,1.62,.72,1.1);B(.55,1.62,.72,.36,.26,.015,NUIT,bevel=.005);B(.55,1.76,.73,.36,.02,.26,NUIT,bevel=.01,rx=-.25);K.lathe(1.02,1.45,.72,[(.07,0),(.09,.02),(.02,.05)],OR,'or');K.ball(1.02,1.45,.84,.08,OR,'or',sub=3);livres(K,-.55,1.40,.72,3,.2,4);B(0,1.36,.72,.46,.32,.012,BORDEAUX,'velours',.004);K.tube([(.14,1.30,.742),(.17,1.45,.742)],.008,OR,7,'or')
    O=On(K,(0,2.32,0),0);[O.tube([(0,0,.09),(C_(a)*.32,S_(a)*.32,.03)],.022,OR,8,'or') for a in np.linspace(0,2*PI,6)[:-1]];O.cyl(0,0,.06,.035,.32,OR,'or',n=14);O.box(0,0,.36,.66,.60,.12,'#5a2a1e','velours',.05);O.box(0,.30,.44,.66,.14,1.05,'#5a2a1e','capitonne',.06);[O.box(q*.34,.02,.52,.08,.50,.10,'#5a2a1e','velours',.035) for q in(-1,1)]
    canape_l(K,-3.45,.15,PI/2,2.4,'#6e2238');[coussin_l(K,-3.55,.15+q,.62,c,PI/2,.4) for q,c in((-.72,OR),(.72,CREME))];tapis_l(K,-2.1,.15,2.1,2.8,'#d9cdb8','#6e2238');table_ronde(K,-2.05,.15,.46,.36);K.lathe(-2.15,.20,.36,[(.10,0),(.12,.02),(.13,.20),(.12,.20)],ARG,'argent',n=24);bouteille(K,-2.15,.20,.42,'#3a4a2a',1.1);[K.lathe(-1.92+i*.12,.05,.36,[(.03,0),(.006,.01),(.006,.09),(.03,.12),(.026,.21)],'#eef6f8',n=14) for i in range(2)]
    # bar
    B(3.72,.2,0,.55,2.3,1.02,'#2a2438',bevel=.02);B(3.68,.2,1.02,.72,2.42,.05,'#ffffff','marbre',.02);B(3.68,.2,1.005,.66,2.36,.018,OR,'or',.004);[moulure(K,3.435,.2+q*.74,.12,.62,.78,-PI/2,.02) for q in(-1,0,1)];[(etagere_or(K,4.30,.2,z,2.1,.24,-PI/2),[bouteille(K,4.28,-.62+i*.165,z+.035,c,1.15) for i,c in zip(range(10),('#8a5a2a','#3a4a2a','#c98a3f','#5a1f30','#dfe9ee')*2)]) for z in(1.55,2.05)];K.lamp((3.9,.2,2.6),5.,(1.,.72,.42));[(K.tube([(2.95,.2+q*.7,.03),(2.95,.2+q*.7,.66)],.026,OR,10,'or'),K.lathe(2.95,.2+q*.7,0,[(.20,0),(.19,.02),(.03,.05)],OR,'or'),K.cyl(2.95,.2+q*.7,.64,.20,.10,'#6e2238','velours',n=26,bevel=.03)) for q in(-1,1)]
    buste(K,-4.05,2.35,0,1.);topiaire(K,4.05,2.45,1.1,'double');tableau(K,-4.44,.15,1.45,1.5,1.2,3,PI/2);[applique(K,-4.44,.15+q*1.2,2.2,PI/2) for q in(-1,1)]
    lustre(K,0,.1,2.45,3.8,1.05,30.,2);[B(x,-.2,3.78,.05,4.4,.03,'#ffe3b0',bevel=0,em=1.3) for x in(-3.0,3.0)];K.lamp((0,-1.9,3.2),24);K.lamp((-2.8,-1.,3.),8);K.lamp((2.8,-1.,3.),8);return K
