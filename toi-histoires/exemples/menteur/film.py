"""EXEMPLE : « J'arrive ! » - petite histoire complète, et modèle pour les suivantes. Reprends la méthode, pas l'histoire.
Ordre : LINES -> `histoire.py voix` -> cuts d'après les temps affichés -> plans -> `image`, `bande`, `planche` -> son -> rendu."""
from engine.studio import *
NOM='jarrive'
STYLE='blanc'                               # 'blanc' (par défaut), 'africain' ou 'varie'
NARR=dict(voice='homme',speed=1.36);TOI=dict(voice='femme2',pitch=1.22,speed=1.3);MAMAN=dict(voice='femme');AMI=dict(voice='homme2',pitch=1.16);PAPA=dict(voice='homme2',pitch=1.12)
LINES=[('n1',"Et si, à chaque faux « j'arrive », tu rapetissais ?",NARR),
 ('n2',"Ce matin, ta mère t'appelle.",{**NARR,'gap':.18}),('m1',"À table !",MAMAN),('t1',"J'arrive !",TOI),
 ('n3',"Sauf que tu ne bouges pas.",{**NARR,'gap':.22}),
 ('n4',"Ton meilleur ami t'attend au match.",{**NARR,'gap':.3}),('a1',"T'es où ?",AMI),('t2',"J'arrive, je suis en route !",TOI),
 ('n5',"Au troisième, un ballon te dépasse.",{**NARR,'gap':.45}),
 ('n6',"Il ne reste qu'une solution : tenir parole.",{**NARR,'gap':.3}),
 ('t3',"Maman ! Je suis là, pour de vrai !",{**TOI,'gap':.35}),
 ('n7',"Mais au fait, où est papa ?",{**NARR,'gap':.7}),('p1',"J'arrive !",{**PAPA,'gap':.3})]

DROITE=math.pi*1.5                       # orientation : regarde vers la droite de l'image
LIT=(-1.75,.80,.575)
def cm(g):n=round(160*g);return f'{n//100} m {n%100:02d}' if n>=100 else f'{n} cm'
class Histoire(Film):
    cuts=[('s1',1.84),('s2',3.74),('s3',5.70),('s4',7.72),('s5',9.12),('s6',10.86),('s7',11.86),('s8',12.70),('s9',14.62),('s10',15.80),('s11',17.2)];END=17.4
    def people(s):
        s.ballon=ballon(.17)
        return distribution(STYLE,'toi','maman','ami','papa','amie','voisin')
    def taille(s,g):s.T['toi'].size=float(g)      # l'élément qui change : la taille du héros, écrite au-dessus de sa tête
    # 1  accroche : l'image la plus étrange. Il reste figé, seuls la tête et les yeux bougent
    def s1(s,t,T,W,H):
        s.taille(.13);p=(.36,-.40,.045);q=gestes(t,[(0,{**debout(t),'head':(-.10,.02,0)}),(.55,lambda t:{**debout(t),'head':(-.62,.32,0)}),(1.25,lambda t:{**debout(t),'head':(.02,.04,0),'hR':dict(p=(.30,.24,.88),hand='open',dir=(.5,.3,.8)),'hL':dict(p=(-.30,.24,.88),hand='open',dir=(-.5,.3,.8))})]);f=face('blase',blink=blink(t+2.35)) if t<.55 else face('surpris',look=(-.5,-.6)) if t<1.25 else face('timide')
        im=s.scene('chambre',s.cadre(p,.13,'pied',-.28,-.02,.16,t/T),'maison_jour',[('toi',q,f,p,math.pi+.15)],props=[s.ballon.at((-.04,-.20,.19),Rz(.4))],W=W,H=H);return s.compteur(im,p,.13,cm(.13),col='#d6322f')
    # 2  le quotidien : carte de lieu, un geste
    def s2(s,t,T,W,H):
        m=s.mouth(s.now,'m1');p=(.35,1.15);q=gestes(t,[(0,mains_hanches),(.98,lambda t:{**debout(t),'hR':dict(p=(.34,.18,1.14),hand='flat',dir=(-.3,.2,1),z='top'),'head':(.42,.04,.05)})])
        im=s.scene('maison',s.cadre(p,1,'taille',.32,.05,.14,t/T),'maison_jour',[('maman',q,face('normal',blink=blink(t+2.1)) if t<.98 else face('content',mouth='shout' if m>.08 else 'smile',k=.4+.5*m),p,math.pi+.12)],W=W,H=H);return FX.carton(im,'SAMEDI 12 H','la cuisine',t,1.7)
    def lit(s,t,f,g,**q):return ('toi',{**au_sol(t),'lean':.02,'hR':dict(p=(.13,.33,-.17),**{'from':'chest'},hand='hold',dir=(-.25,.2,1),z='top',over=objet('telephone')),'head':(0,-.12,.03),**q},f,LIT,math.pi+.5)
    def vue(s,g,plan,k,**q):return s.cadre((LIT[0],LIT[1],LIT[2]-.52*g),g,plan,k=k,**{'cote':.42,'haut':.05,**q})
    # 3  premier mensonge : il répond sans lever les yeux, puis il rapetisse
    def s3(s,t,T,W,H):
        t0=1.36;g=.8-.30*back(min(max(t-t0,0)/.22,1),2.2);m=s.mouth(s.now,'t1');s.taille(g);f=face('blase',look=(0,.7),mouth='open' if m>.10 else 'smirk',k=m,blink=blink(t+1.5)) if t<t0 else face('surpris',look=(0,.5))
        im=s.scene('chambre',s.vue(.8,'taille',t/T,decal=-.10),'maison_jour',[s.lit(t,f,g,head=(.10,.02 if t<.15 else -.12,.03))],W=W,H=H);im=FX.pop(im,*s.px((LIT[0],LIT[1],1.0)),t-t0,330);return s.compteur(im,(LIT[0],LIT[1],LIT[2]-.52*g),g,cm(g if t>t0+.3 else .5 if t>t0 else .8),t-t0 if t>t0 else 9,col='#d6322f' if t>t0 else '#241a4a')
    # 4  l'ami attend : du monde derrière, chacun fait une petite chose
    def s4(s,t,T,W,H):
        m=s.mouth(s.now,'a1');p=(0,.2);q=gestes(t,[(0,bras_croises),(.62,lambda t:{**bras_croises(t),'head':(-.45,0,0)}),(1.28,lambda t:{**debout(t),'hR':dict(p=(.335,.06,-.07),**{'from':'head'},hand='hold',dir=(-.2,.1,1),z='top',over=objet('telephone',col='#e5533d')),'lean':.05})])
        return s.scene('terrain',s.cadre(p,.86,'taille',-.25,-.02,-.12,t/T),'jour',[('voisin',mains_hanches(t),face('normal',blink=blink(t+.9)),(1.75,1.7),math.pi+.3),('amie',{**debout(t,3.),'head':(-.3,-.1,0)},face('blase',look=(-.5,.2)),(1.02,1.25),math.pi+.35),('ami',q,face('blase',blink=blink(t+1.9)) if t<1.28 else face('colere',mouth='talk' if m>.08 else 'frown',k=m),p,math.pi-.12)],props=[s.ballon.at((-.62,-.05,.17),Rz(.3))],W=W,H=H)
    # 5  deuxième mensonge : gros plan sur le visage
    def s5(s,t,T,W,H):
        g=.5;s.taille(g);m=s.mouth(s.now,'t2');f=face('fier',mouth='open' if m>.10 else 'smirk',k=m,look=(.45 if t>.5 else 0,.1),blink=blink(t+2.2))
        im=s.scene('chambre',s.vue(g,'visage',t/T,cote=.30,decal=.12),'maison_jour',[s.lit(t,f,g,head=(.22,.02,.07))],W=W,H=H);return s.compteur(im,(LIT[0],LIT[1],LIT[2]-.52*g),g,cm(g),col='#d6322f')
    # 6  le ballon est plus grand que lui : le ballon au premier plan
    def s6(s,t,T,W,H):
        s.taille(.13);p=(.30,-.42,.045);q=gestes(t,[(0,lambda t:{**debout(t),'head':(.1,-.05,0)}),(.62,lambda t:{**sursaute(max(t-.62,0)),'head':(-.55,.35,0)})]);f=face('normal',blink=blink(t+2.3)) if t<.62 else face('peur',look=(-.5,-.6),sweat=t*.3)
        im=s.scene('chambre',(lerp((.68,-1.52,.21),(.55,-1.30,.18),t/T),(.12,-.32,.17),44,.02),'maison_jour',[('toi',q,f,p,math.pi+.1)],props=[s.ballon.at((-.10,-.36,.19),Rz(.4+.06*t)@Ry(.05*t))],W=W,H=H);return s.compteur(im,p,.13,cm(.13),t if t<1 else 9,col='#d6322f')
    # 7  il décide : très gros plan, presque rien ne bouge
    def s7(s,t,T,W,H):
        s.taille(.13);p=(.30,-.42,.045);f=face('peur',mouth='flat',blink=min(1,max(0,1-abs(t-.38)/.10))) if t<.38 else face('colere',mouth='flat',look=(.2,0));return s.scene('chambre',s.cadre(p,.13,'yeux',.12,.02,0.,t/T),'maison_jour',[('toi',{**debout(t),'head':(.06,.10 if t<.38 else -.04,.03)},f,p,math.pi)],W=W,H=H)
    # 8  il court pour de vrai : la caméra le suit, le décor défile
    def s8(s,t,T,W,H):
        s.taille(.13);x=-1.55+1.05*t/T;p=(x,-.95,.012);im=s.scene('maison',s.cadre(p,.13,'pied',1.05,.02,-.14,0),'maison_jour',[('toi',course(t*2.4),face('colere',mouth='grit'),p,DROITE)],W=W,H=H);return s.compteur(im,p,.13,cm(.13),col='#d6322f')
    # 9  il tient parole : il appelle d'en bas, puis il regrandit
    def s9(s,t,T,W,H):
        m=s.mouth(s.now,'t3');t0=1.48;g=.13+.67*back(min(max(t-t0,0)/.26,1),1.8);s.taille(g);p=(.42,-.55,.012);k=E3((t-t0+.34)/.30);f=face('content',mouth='shout' if m>.08 else 'smile',k=.4+.6*m) if t<t0 else face('rire');q=salue(t) if t<t0 else debout(t)
        A,B=s.cadre(p,.13,'large',-.30,-.03,.14),s.cadre((.85,-.2),.8,'pied',-.12,.04,0.)
        im=s.scene('maison',(lerp(A[0],B[0],k),lerp(A[1],B[1],k),lerp(A[2],B[2],k)),'maison_jour',[('maman',gestes(t,[(0,debout),(.55,lambda t:{**debout(t),'head':(-.35,-.45,0),'lean':.10})]),face('normal') if t<.6 else face('surpris',look=(-.4,.6)),(1.45,.35),math.pi+.35),('toi',q,f,p,math.pi+.12)],W=W,H=H);im=FX.pop(im,*s.px((p[0],p[1],.9)),t-t0,430,2);return s.compteur(im,p,g,cm(.8 if t>t0 else .13),t-t0 if t>t0 else 9,col='#1f8a4c' if t>t0 else '#d6322f')
    # 10  la chute : ils se regardent, un silence
    def s10(s,t,T,W,H):
        s.taille(.8);a=gestes(t,[(0,lambda t:{**debout(t),'head':(-.30,-.10,0)}),(.62,lambda t:{**debout(t),'head':(.42,0,0)})],.22);b=gestes(t,[(0,lambda t:{**debout(t,2.),'head':(.30,.15,0)}),(.74,lambda t:{**debout(t,2.),'head':(-.42,0,0)})],.22)
        return s.scene('maison',s.cadre((.62,.1),.92,'taille',.0,.02,0.,t/T),'maison_jour',[('maman',a,face('normal',look=(-.5 if t<.62 else .5,0),blink=blink(t+2.05)),(1.0,.35),math.pi+.1),('toi',b,face('normal',look=(.5 if t<.74 else -.5,0),mouth='o' if t>.74 else 'line',k=.35),(.22,-.05),math.pi-.1)],W=W,H=H)
    def s11(s,t,T,W,H):
        s.T['papa'].size=.15;m=s.mouth(s.now,'p1');p=(-1.0,-.14,.625);im=s.scene('maison',s.cadre(p,.15,'pied',.12,.10,.12,t/T),'maison_jour',[('papa',gestes(t,[(0,debout),(.12,salue)]),face('timide',mouth='open' if m>.08 else 'smile',k=m,sweat=.2),p,math.pi-.05)],W=W,H=H);return s.compteur(im,p,.15,'17 cm',t,col='#d6322f')
    # miniature : pose faite exprès, le haut à gauche reste libre pour le texte
    def miniature(s,W,H):
        s.taille(.13);return s.scene('chambre',((.42,-1.12,.12),(.17,-.32,.185),44,-.04),'maison_jour',[('toi',{**course(.62),'head':(.15,.08,-.06)},face('peur',mouth='shout',k=1.,sweat=.3),(.41,-.52,.045),DROITE-.75)],props=[s.ballon.at((.06,-.20,.19),Ry(.5))],W=W,H=H)

MUSIC=dict(gamme='joyeuse',sa=50,tempo=112,seed=NOM,motif=[(0,.5),(2,.5),(4,.5),(2,.5),(5,1),(4,1)])
def music(M):
    M.bed('tension',0,1.8,.4,.8);M.bed('amusant',1.86,5.0,.45,.7);M.bed('amusant',5.7,9.0,.5,.8);M.bed('mystere',9.15,11.8,.5,.8,False);M.bed('combat',11.86,14.1,.45,.8);M.bed('victoire',14.2,14.7,.6,.8);M.motif('flute',14.8,1,.4,56,15.8,1);M.bed('amusant',15.85,17.2,.7,.8)
    for t in(5.10,14.18):M.hit(t,.45)
def sound(A):
    A.amb('crowd-1',5.70,7.70,.03,0,200,2400);A.amb('bird-1',5.70,7.70,.05,.4);A.sub(.55,70,45,.7,.25,.3);A('dishes-1',1.95,.14,.3);A('pop-1',5.10,.6,0,.7);A.slide(5.12,700,320,.3,.08);A.cloth(6.98)
    A('pop-1',9.14,.4,0,.55);A('impactSoft_medium_001',9.72,.25);A.steps([11.9+i*.21 for i in range(4)],'bois',.16);A.whoosh(11.86,.3,300,1200,.35,.2);A('pop-1',14.18,.8,0,.45);A('chime-1',14.28,.2);A('ding-1',15.95,.14)
