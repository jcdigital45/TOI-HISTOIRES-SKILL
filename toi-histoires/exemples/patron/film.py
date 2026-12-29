"""EXEMPLE : « Le patron, c'est le chien ». Montre les animaux, les très gros plans (téléphone, montre, carte), un script à 3 voix. Reprends la méthode, pas l'histoire."""
from engine.studio import *
NOM='patron'
STYLE='blanc'
NARR=dict(voice='homme',speed=1.34);CHIEN=dict(voice='homme2',pitch=.80,speed=1.1,qui='chien');CHAT=dict(voice='femme2',pitch=1.12,speed=1.15,qui='chat')
LINES=[('n1',"Dans cette villa, le patron, c'est le chien.",NARR),
 ('n2',"Ce matin, il t'écrit.",{**NARR,'gap':.2}),
 ('n3',"Tu as 10 secondes.",{**NARR,'gap':1.15}),
 ('n4',"Tu cours.",{**NARR,'gap':.25}),
 ('n5',"Il te regarde. Longtemps.",{**NARR,'gap':.55}),
 ('d1',"Assis.",{**CHIEN,'gap':.55}),
 ('n6',"Alors, tu t'assieds.",{**NARR,'gap':.35}),
 ('d2',"Donne la patte.",{**CHIEN,'gap':.3}),
 ('n7',"Et le pire ? Tu la donnes.",{**NARR,'gap':.3}),
 ('n8',"Le chat, lui, a eu une promotion.",{**NARR,'gap':.45}),
 ('c1',"Tu es viré.",{**CHAT,'gap':.5})]

DROITE=math.pi*1.5;GAUCHE=math.pi/2
SOFA=(0,1.78,.46)                        # Rex sur le canapé, face à la caméra
class Histoire(Film):
    cuts=[('s1',1.70),('s2',3.90),('s3',4.92),('s4',6.08),('s5',6.98),('s6',7.70),('s7',8.55),('s8',9.86),('s9',10.95),('s10',12.30),('s11',13.72),('s12',15.05),('s13',16.0)];END=16.
    def people(s):
        return {**distribution(STYLE,'toi'),'rex':Animal('rex','chien',brow=1.1),'mou':Animal('mou','chat',size=.74,collier='#1d5a8a')}
    def chien(s,t,f,**q):return ('rex',assis_(t,**q),f,SOFA,math.pi)
    # 1  l'image étrange d'abord : un chien sur un canapé de velours, comme un président
    def s1(s,t,T,W,H):
        q=gestes(0,[(0,assis_(t))]);h=(0,0,0) if t<.75 else (.0,.06,.10);A=s.cadre(SOFA,s.T['rex'].cadre,'large',.10,.02,0,t/T);return s.scene('salon',A,'maison_jour',[('rex',{**q,'head':h},face('blase',blink=blink(t+2.0)),SOFA,math.pi)],W=W,H=H)
    # 2  très gros plan : le message
    def s2(s,t,T,W,H):return s.ecran('chambre','toi',t,T,W,H,'REX',[(.72,'lui','Dans mon bureau.'),(1.42,'lui','MAINTENANT.')])
    # 3  très gros plan : la montre compte
    def s3(s,t,T,W,H):return s.montre('chambre','toi',t,T,W,H,texte=str(10-int(max(0,t-.30)/.32)),sous='SECONDES',alerte=t>.62)
    # 4  il court : la caméra le suit
    def s4(s,t,T,W,H):
        x=-1.3+2.3*t/T;p=(x,-1.35,.012);im=s.scene('maison',s.cadre(p,.8,'pied',.30,.0,-.14,0),'maison_jour',[('toi',course(t*2.5),face('peur',mouth='grit',sweat=.3),p,DROITE)],W=W,H=H);X,Y=s.px((x,-1.35,.7));return FX.streaks(im,X-330,Y,-1,0,9,int(t*15),(200,520),260,a=.55,w=6)
    # 5 à 7  regard, silence, ordre
    def s5(s,t,T,W,H):return s.scene('salon',s.cadre(SOFA,s.T['rex'].cadre,'visage',.18,.02,.10,t/T),'maison_jour',[s.chien(t,face('blase',blink=blink(t+2.2),look=(0,.25)),head=(-.08,.05,.05))],W=W,H=H)
    def s6(s,t,T,W,H):
        p=(0,-1.0,.014);q=gestes(t,[(0,debout),(.30,lambda t:{**debout(t),'head':(-.12,.06,.05),'hL':dict(p=(-.10,.20,.86),hand='flat',dir=(.8,.4,.2)),'hR':dict(p=(.10,.20,.86),hand='flat',dir=(-.8,.4,.2))})]);return s.scene('salon',s.cadre(p,.8,'poitrine',-.35,.02,-.12,t/T),'maison_jour',[('toi',q,face('timide',look=(.3,-.1),sweat=.3+t*.3,blink=blink(t+2.35)),p,math.pi-.1)],W=W,H=H)
    def s7(s,t,T,W,H):
        m=s.mouth(s.now,'d1');return s.scene('salon',s.cadre(SOFA,s.T['rex'].cadre,'yeux',-.22,-.04,0,t/T),'maison_jour',[s.chien(t,face('blase',mouth='open' if m>.08 else 'flat',k=.35+.4*m),head=(.10,-.03*m,0))],W=W,H=H)
    # 8  il obéit : on voit les deux
    def s8(s,t,T,W,H):
        p=(-.30,-.80,.014);q=gestes(t,[(0,debout),(.50,au_sol)],.28);return s.scene('salon',((.95,-4.3,1.15),(.08,.2,.60),46),'maison_jour',[s.chien(t,face('blase',look=(-.1,.5)),head=(-.05,.10,0)),('toi',q,face('normal',blink=blink(t+1.9)) if t<.5 else face('triste',look=(.2,0)),p,math.pi+.1)],W=W,H=H)
    # 9  il tend la patte
    def s9(s,t,T,W,H):
        m=s.mouth(s.now,'d2');k=back(min(max(t-.12,0)/.25,1),1.6);return s.scene('salon',s.cadre(SOFA,s.T['rex'].cadre,'taille',.30,.03,-.06,t/T),'maison_jour',[('rex',patte(t,-1,k,head=(.10,.02-.05*m,.05)),face('fier',mouth='open' if m>.08 else 'smirk',k=.35+.4*m),SOFA,math.pi)],W=W,H=H)
    # 10  la poignée de main
    def s10(s,t,T,W,H):
        a,b=(-.52,-1.05,.014),(.52,-1.05,.014);y=.035*math.sin(t*17)*(t>.62);pt=(.02,-1.07,.60+y);return s.scene('salon',((-.15,-3.7,.95),(-.02,-1.05,.80),47),'maison_jour',[('rex',patte(t,-1,1+y*1.6,head=(-.25,0,.04)),face('fier',look=(-.5,0)),b,GAUCHE),('toi',{**debout(t),'hR':dict(world=pt,hand='hold',dir=(0,1,0)),'head':(.35,.08,0),'lean':.10},face('fatigue',look=(.5,.1),blink=blink(t+2.0)),a,DROITE)],W=W,H=H)
    # 11  la carte
    def s11(s,t,T,W,H):return s.carte('salon','toi',t,T,W,H,'DIRECTEUR',['Monsieur Moustache'])
    # 12  la chute
    def s12(s,t,T,W,H):
        m=s.mouth(s.now,'c1');p=(0,.45,.40);return s.scene('salon',s.cadre(p,s.T['mou'].cadre*1.22,'taille',.42,.03,-.17,t/T),'maison_jour',[s.chien(t,face('fier',look=(-.2,.2))),('mou',assis_(t,head=(-.06,-.03*m,.04)),face('malin',mouth='open' if m>.08 else 'smirk',k=.4+.4*m,blink=blink(t+2.45)),p,math.pi+.05)],W=W,H=H)
    def s13(s,t,T,W,H):
        p=(0,-1.0,.014);return s.scene('salon',s.cadre(p,.8,'yeux',.10,.0,0,t/T),'maison_jour',[('toi',debout(t),face('blase',mouth='flat',blink=min(1,max(0,1-abs(t-.45)/.09))),p,math.pi)],W=W,H=H)
    def miniature(s,W,H):
        a,b=(-.52,-1.05,.014),(.52,-1.05,.014);return s.scene('salon',((-.15,-3.1,.8),(-.1,-1.05,.74),36),'maison_jour',[('rex',patte(0,-1,1,head=(-.2,0,.1)),face('fier'),b,GAUCHE),('toi',{**debout(0),'hR':dict(world=(.02,-1.07,.6),hand='hold')},face('peur',sweat=.4),a,DROITE-.3)],W=W,H=H)

MUSIC=dict(gamme='joyeuse',sa=48,tempo=104,seed=NOM,motif=[(0,.5),(4,.5),(3,.5),(2,.5),(0,1),(-1,1)])
def music(M):
    M.bed('amusant',0,3.85,.5,.8);M.bed('tension',3.95,6.05,.5,.95);M.bed('mystere',6.1,7.6,.4,.6,False);M.bed('amusant',8.5,12.2,.5,.8);M.bed('victoire',12.35,13.7,.5,.7);M.stop(13.75,.9);M.motif('basson',15.05,1,.4,56,15.9,1)
def sound(A):
    A('pop-1',2.42,.35,.1);A('pop-1',3.12,.45,.1);[A('clock_tick',4.0+i*.31,.28) for i in range(3)];A.steps([4.98+i*.2 for i in range(6)],'dur',.20);A.whoosh(4.95,.4,300,1300,.35,.2);A.cloth(9.05);A('impactSoft_medium_001',9.18,.20);A.cloth(10.05);A.cloth(11.55);A('page_turn-1',12.34,.3);A('chime-1',12.55,.18);A('cat-1',13.76,.10)
