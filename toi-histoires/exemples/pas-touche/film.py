"""Pas touche ! Ouverture de 27 s. Recaler les rendez-vous après la commande voix.
Les mains, les regards et les sons utilisent l'horloge du film à travers les coupes.
"""
from engine.studio import *

NOM = 'pas-touche'
STYLE = 'blanc'
NARR = dict(qui='narrateur', voice='homme')
ELLE = dict(qui='soeur', voice='femme', pitch=1.12)
LUI = dict(qui='toi', voice='homme2', pitch=1.06)
LINES = [
    ('n1', 'Tu connais ce regard.', dict(NARR, jeu='suspense', at=.12)),
    ('n2', 'Ton dernier cookie est foutu.', dict(NARR, jeu='action', at=1.95)),
    ('s1', 'Pas touche !', dict(ELLE, jeu='action', at=4.28, plan='ordre')),
    ('n3', 'Même toi, tu lèves les mains.', dict(NARR, jeu='action', at=5.55)),
    ('n4', 'Ah. C’était pas à toi qu’elle parlait.', dict(NARR, jeu='suspense', at=9.05)),
    ('n5', 'Regarde bien sa cuillère.', dict(NARR, jeu='suspense', at=12.12)),
    ('s2', 'Marcel ! Attends mon signal !', dict(ELLE, jeu='action', at=17.35, plan='rappel')),
    ('f1', 'Tu connais Marcel ?', dict(LUI, jeu='emotion', at=19.58, plan='question')),
    ('s3', 'C’est toi qui me l’as présenté.', dict(ELLE, jeu='action', at=21.90, plan='reponse')),
    ('n6', 'Tu te souviens de ta rentrée en sixième ?', dict(NARR, jeu='suspense', at=24.04)),
]
COUPS = (14.5, 15.5)
PRISE = 3.5
A, B, CAP = (-.24, -2.2, .012), (.31, -2.23, .012), math.pi
COOKIE, CUILLERE = objet('cookie'), objet('cuillere')


DISTANCE=.192


def pas_de_cote(u):
    """La petite repart avec le biscuit. Pied libre, puis pied d’appui."""
    v=E3((u-4.08)/.65)
    gauche=E3((u-4.04)/.38)
    droite=E3((u-4.42)/.36)
    return (B[0]+DISTANCE*v,*B[1:]),v,gauche,droite


def gardes(u):
    # Marcel, tout à gauche, part au premier coup. Les cinq autres attendent le second.
    for i, x in enumerate((-2.4, -1.44, -.48, .48, 1.44, 2.4)):
        signal = COUPS[0 if i == 0 else 1]
        haut = E3((u - 8.1 - .025*i)/.25) * (1 - E3((u-signal+.20)/.20))
        pas = E3((u - signal + .20)/.20)
        q = debout(u, i*.48)
        for cote, signe in [('R',1),('L',-1)]:
            q['h'+cote] = dict(p=(signe*(.28+.026*haut),.11,.645+.58*haut),
                               hand='stop' if haut>.45 else 'rest',
                               dir=(signe*.035,.2,2*haut-1))
        q['fL'] = dict(p=(-.12+.065*pas,.08*pas,.28*pas*(1-pas)),toe=-.18)
        q['head'] = (.13*np.sign(x), -.04-.16*E3((u-16.45)/.35)*(i==0), 0)
        yield ('garde', q, face('timide' if i==0 and u>16.45 else 'normal'),
               (x,-.92,.012), CAP-.075*x)


class Histoire(Film):
    END = 27.
    cuts = [('regard',1.9), ('prise',3.85), ('ordre',5.4), ('mains',7.5),
            ('bruit',8.8), ('revelation',11.), ('doute',12.),
            ('signal',14.), ('erreur',16.15), ('marcel',17.3),
            ('rappel',19.4), ('question',21.), ('croque',21.85),
            ('reponse',24.), ('souvenir',END)]

    def people(s):
        return distribution(STYLE,'toi','soeur','garde')

    def duo(s,u):
        # Le héros tient d'abord le biscuit. La petite attire sa manche puis garde le biscuit.
        a,fa = reaction(u,(.9,.7),'surpris',debut=4.31,avant='blase')
        if u>=7.5:
            a,fa = reaction(u,(-.95,-.65),'peur',debut=7.65,avant='surpris',hesitation=.15)
        if u>=11:
            a,fa = reaction(u,(.95,.55),'pense',debut=11.05,avant=fa)
        if u>=24:
            a,fa = reaction(u,(.03,-.15),'timide',debut=24.22,avant=fa,hesitation=.26)
        if 2.45<u<4.68:
            penche=E3((u-2.45)/.46)*(1-E3((u-4.31)/.37))
            a['head']=tuple(V(*a['head'])+V(-.18,-.22,-.08)*penche)
            fa['look']=tuple(V(*fa.get('look',(0,0)))+V(.74,.79)*penche)
        if 4.82<u<7.5:
            fa.update(mouth='open',k=.67+.22*math.cos((u-4.82)*5.2),
                      sweat=1.+.8*E3((u-4.82)/1.7))
        for cote,signe in [('R',1),('L',-1)]:
            h=E3((u-4.53-.06*signe)/.46)*(1-E3((u-11.52-.04*signe)/.44))
            arc=math.sin(math.pi*h)
            # Dégager le coude, puis tourner le poignet vers la caméra.
            a['h'+cote] = dict(epaule=(.021*h,.023*h,.044*h),
                                p=(signe*(.24+.194*h+.052*arc),.16+.118*arc,.71+.55*h+.012*h*math.sin(5*u+signe)),
                                hand='stop' if h>.62 else 'rest',
                                pole=(signe*(.55+.44*h),-.9,-.54-h),
                                dir=(signe*(.16+.84*arc+.063*h*math.sin(5*u)),.3,2*h-1),flip=signe,
                                z='top' if h>.56 else 'mid')
        if u<PRISE:
            a['hL'].update(hand='hold',over=COOKIE,dir=(0,.3,1),flip=1,objet_flip=1,z='top')
        elif u<4.05:
            r=E3((u-PRISE)/.55)
            a['hL'].update(hand='rest',dir=(math.sin(math.pi*r)-.16*r,.3,1-2*r),
                            p=(-.24+.072*math.sin(math.pi*r),.16,.71-.056*math.sin(math.pi*r)))
        b,fb = reaction(u,(-.82,.56),'malin',debut=.31)
        if u>=3.78:
            q2,f2 = reaction(u,(-.50,-.86),'colere',debut=3.88,avant=fb,retard=.11)
            b,fb = blend(b,q2,E3((u-3.78)/.4)),f2
        place,v,g,d=pas_de_cote(u)
        for cle,avance in [('fL',g),('fR',d)]:
            x,y,z=b[cle]['p']
            b[cle]['p']=(x+DISTANCE*(v-avance)/s.T['soeur'].size,y,z+.056*math.sin(math.pi*avance)**2)
        b['side']=b.get('side',0.)-.10*math.sin(2*math.pi*v)
        b['string']+=.42*math.sin(2*math.pi*v)
        if u>=11:
            b,fb = reaction(u,(-.85,-.50),'fier',debut=11.55,avant=fb)
        if u>=16:
            b,fb = reaction(u,(-1.,-.3),'colere',debut=16.2,avant=fb,hesitation=.12)
        if u>=19.40:
            b,fb = reaction(u,(-.85,-.68),'fier',debut=19.5,avant=fb)
        croque = E3((u-21)/.32)*(1-E3((u-21.42)/.32))
        b['hR'] = dict(p=(.24-.16*croque,.20+.10*croque,.72+.33*croque),
                       hand='hold', dir=(.20,.30,1), z='top')
        if u<3.32:
            b['hR'].update(hand='open' if u>2.95 else 'rest',dir=(.21+.59*math.sin(math.pi*E3((u-2.57)/.67)),.20,2*E3((u-2.57)/.67)-1))
        if u>=PRISE:
            b['hR'].update(over=COOKIE, dir=(0,.3,1))
            # Conserver la taille du biscuit au passage puis détacher les deux mains.
            b['hR']['objet_echelle'] = s.T['toi'].size/s.T['soeur'].size
            b['hR']['objet_flip'] = 1
        if 5.14<u<7.46:
            # Il vérifie si sa sœur le regarde encore. Elle suit sa main.
            doute=E3((u-5.14)/.35)*(1-E3((u-6.25)/.34))
            a['head']=tuple(V(*a['head'])+V(.18,.22,.09)*doute)
            fa['look']=tuple(V(*fa['look'])+V(-1.33,-.93)*doute)
            b['head']=tuple(V(*b['head'])+V(.09,.035,-.12)*doute)
            fb['brow2']=(fb['brow'][0]+.22*doute,fb['brow'][1]-.64*doute)
        if 21.17<u<21.47:
            fb.update(eyes='happy',mouth='open',k=.7)
        # Les deux mains pincent les deux bords du biscuit, à 9 cm de distance.
        # Le poignet du frère se retire sans entraîner le biscuit.
        support = a if u<PRISE else dict(a,hL=dict(p=(-.24,.16,.71)))
        prise = ancre(s.T['toi'],support,A,CAP,'L')
        ecart = V(.045,0,0)
        cible = prise + 2*ecart
        k = min((u-2.96)/.44,(4.10-u)/.45)
        b = contact(s.T['soeur'], b,place,CAP,'R',cible,k)
        if u<PRISE:
            a['hL'].update(objet_monde=prise+ecart,objet_angle=-math.pi/2)
        else:
            point=ancre(s.T['soeur'],b,place,CAP,'R')
            b['hR'].update(objet_monde=point-ecart,objet_angle=-math.pi/2)
        leve = E3((u-12.28)/.5)*(1-E3((u-18.98)/.36))
        coup = sum(E3((u-t+.20)/.20)*(1-E3((u-t)/.32)) for t in COUPS)
        b['hL'] = dict(p=(-.32-.11*leve,.12,.72+.49*leve-.23*coup),
                       hand='hold',dir=(-.55,.2,.14+.85*leve-.93*coup),over=CUILLERE,z='top')
        for f,ident in ((fa,'f1'),(fb,'s1'),(fb,'s2'),(fb,'s3')):
            m = s.mouth(u,ident)
            if m>.08:
                f.update(mouth='talk',k=m)
        return [('toi',a,fa,A,CAP), ('soeur',b,fb,place,CAP)]

    def prise_vue(s,W,H,cam,qui='duo'):
        enfants = s.duo(s.now)
        if qui=='tous':
            acteurs = enfants + list(gardes(s.now))
        elif qui=='marcel':
            acteurs = [next(gardes(s.now))]
        else:
            acteurs = [p for p in enfants if qui in ('duo',p[0])]
        return s.scene('villa',cam,'jour',acteurs,W=W,H=H)

    def portrait(s,W,H,nom,cote,progression,plan='visage'):
        p = A if nom=='toi' else pas_de_cote(s.now)[0]
        cam = s.cadre(p,s.T[nom].size,plan,cote,k=progression,avance=.05)
        if nom=='soeur':
            cam = (cam[0]+[0,0,.043],cam[1]+[0,0,.043],*cam[2:])
        return s.prise_vue(W,H,cam,nom)

    def regard(s,t,T,W,H): return s.portrait(W,H,'soeur',-.2,t/T)
    def prise(s,t,T,W,H): return s.prise_vue(W,H,((.03,-3.32,.87),(0,-2.3,.556),35))
    def ordre(s,t,T,W,H): return s.portrait(W,H,'soeur',.24,t/T,'poitrine')
    def mains(s,t,T,W,H): return s.prise_vue(W,H,((-.04,-4.24,1.1),(.08,-2.2,.88),54))
    def bruit(s,t,T,W,H): return s.portrait(W,H,'toi',-.21,t/T)
    def revelation(s,t,T,W,H): return s.prise_vue(W,H,((0,-6.7,1.95),(0,-1.,.94),57),'tous')
    def doute(s,t,T,W,H): return s.portrait(W,H,'toi',.26,t/T)
    def signal(s,t,T,W,H): return s.prise_vue(W,H,((.842,-3.73,.88),(.642,-2.2,.75),42),'soeur')
    def erreur(s,t,T,W,H): return s.prise_vue(W,H,((0,-6.68,2.72),(0,-1.,.91),58),'tous')
    def marcel(s,t,T,W,H):
        cam = s.cadre((-2.4,-.92,.012),s.T['garde'].size,'poitrine',-.21,k=t/T)
        return s.prise_vue(W,H,cam,'marcel')
    def rappel(s,t,T,W,H): return s.portrait(W,H,'soeur',-.16,t/T,'poitrine')
    def question(s,t,T,W,H): return s.portrait(W,H,'toi',-.22,t/T)
    def croque(s,t,T,W,H): return s.portrait(W,H,'soeur',.0,t/T,'poitrine')
    def reponse(s,t,T,W,H): return s.portrait(W,H,'soeur',.2,t/T)
    def souvenir(s,t,T,W,H): return s.portrait(W,H,'toi',.05,t/T)


MUSIC = dict(gamme='legere',tempo=120,seed=NOM,motif=[(0,.5),(2,.5),(4,1),(1,1)])


def music(M):
    M.motif('pizz',.14,rep=2)
    M.bourdon(3.25,4.12)
    M.motif('basson',8.82,oct=0)
    M.motif('pizz',11.23)
    M.motif('clarinette',18.92)
    M.motif('boite',23.98,beat=.66)


def sound(A):
    A.cloth(3.39,.26)
    A.cloth(4.69,.25,-.23)
    A.cloth(7.64,.38,-.73)
    A.cloth(8.19,.35,.63)
    A.sub(8.80,dur=.43,g=.25)
    A.cloth(12.48,.20,.18)
    for t in COUPS:
        A.ring(t,1320,.29,15,.21,.35)
    A.steps([COUPS[0]],'dur',.29,-.85)
    for pan in (-.52,-.18,.18,.52,.85):
        A.steps([COUPS[1]],'dur',.23,pan)
    A('eat-1',21.34,.22,.30,cut=.38)
