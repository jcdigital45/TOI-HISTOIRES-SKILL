"""Body language. Each function returns a pose for Toon.draw; mix with blend(a,b,k) or change parts with {**pose,'lean':.2}.
Hands: p = own right, forward, up from the ground (metres, person of size 1), or from='chest'/'head' to measure from there."""
import math,numpy as np
from .toon import V, face as _face
S=math.sin;C=math.cos
def E3(x):x=min(max(x,0.),1.);return x*x*(3-2*x)
def out(x,p=3):return 1-(1-min(max(x,0.),1.))**p
def inn(x,p=3):return min(max(x,0.),1.)**p
def back(x,s=1.9):x=min(max(x,0.),1.)-1;return x*x*((s+1)*x+s)+1
def bounce(x,n=2.5,d=5.):return 1-math.exp(-d*max(x,0))*C(max(x,0)*n*2*math.pi)
def key(t,ks):
    """[(time,value,ease)] ; value: number, vector or None"""
    if t<=ks[0][0]:return np.asarray(ks[0][1],float)
    for a,b in zip(ks,ks[1:]):
        if t<=b[0]:f=(b[2] if len(b)>2 else E3)((t-a[0])/(b[0]-a[0]));return np.asarray(a[1],float)*(1-f)+np.asarray(b[1],float)*f
    return np.asarray(ks[-1][1],float)
def noise(t,s=0.,f=1.):return S(t*f*6.1+s*1.7)*.5+S(t*f*9.7+s*3.1)*.3+S(t*f*15.3+s*5.3)*.2
DEF=dict(hip=(0,0,0),lean=0.,side=0.,twist=0.,head=(0,0,0),headoff=(0,0,0),squash=1.,roll=0.,tilt=0.)
RH=dict(R=(.243,.085,.636),L=(-.243,.085,.636));FT=dict(R=(.105,0,0),L=(-.105,0,0))
def blend(a,b,k):
    """pose between a and b"""
    if k<=0:return a
    if k>=1:return b
    o={}
    for q in set(a)|set(b):
        x,y=a.get(q,DEF.get(q)),b.get(q,DEF.get(q))
        if q in('hR','hL','fR','fL'):
            x,y=x or {},y or {};d=dict(y if k>.5 else x)
            if q[0]=='h' and x.get('from')==y.get('from') and 'world' not in x and 'world' not in y:d['p']=tuple(V(*(x.get('p') or RH[q[1]]))*(1-k)+V(*(y.get('p') or RH[q[1]]))*k) if not (x.get('from') and not(x.get('p') and y.get('p'))) else d.get('p')
            if q[0]=='f':d['p']=tuple(V(*x.get('p',FT[q[1]]))*(1-k)+V(*y.get('p',FT[q[1]]))*k)
            if q[0]=='f':
                for cle,defaut in [('pitch',0.),('toe',.42 if q=='fR' else -.42)]:
                    d[cle]=(1-k)*x.get(cle,defaut)+k*y.get(cle,defaut)
            else:
                for cle in ('dir','pole','world'):
                    if cle in x and cle in y:
                        d[cle]=tuple((1-k)*V(*x[cle])+k*V(*y[cle]))
                if 'epaule' in x or 'epaule' in y:
                    d['epaule']=tuple((1-k)*V(*x.get('epaule',(0,0,0)))+k*V(*y.get('epaule',(0,0,0))))
                if 'big' in x or 'big' in y:
                    d['big']=(1-k)*x.get('big',1.12)+k*y.get('big',1.12)
            o[q]=d
        elif isinstance(x,(int,float)) and y is None:o[q]=x*(1-k)
        elif isinstance(y,(int,float)) and x is None:o[q]=y*k
        elif x is None or y is None or callable(x) or isinstance(x,str):o[q]=y if k>.5 else x
        else:o[q]=x*(1-k)+y*k if not isinstance(x,(tuple,list)) and not isinstance(y,(tuple,list)) else tuple(V(*x)*(1-k)+V(*y)*k)
    return {q:v for q,v in o.items() if v is not None}
def debout(t=0.,s=0.):
    """debout, calme : respire, change d'appui de temps en temps, presque immobile"""
    b=S(t*1.9+s);u=(t+s*1.7)/3.4;n=math.floor(u);v=lambda k:S(k*2.4+s*1.3+.9);w=.5*(v(n)*(1-E3((u-n)/.16))+v(n+1)*E3((u-n)/.16));q=dict(hip=(.022*w,0,-.012-.002*b),side=-.035*w,twist=.05*w,squash=1+.004*b,head=(.05*w,.008*b,.05*w),string=.12*b)
    for z,sg in(('L',-1),('R',1)):q['f'+z]=dict(p=(sg*.112,.022*sg,0),toe=(.42+.10*sg)*sg);q['h'+z]=dict(p=(sg*(.243+.002*b)+.012*w,.085,.636+.003*b))
    return q
def gestes(t,etapes,d=.30):
    """joue des poses l'une apres l'autre : passage rapide (d secondes), puis la pose est TENUE.
    etapes=[(moment, pose ou fonction du temps), ...]. C'est le jeu de base : un geste, une pause, un geste."""
    val=lambda p:p(t) if callable(p) else p;q=val(etapes[0][1])
    for t0,p in etapes[1:]:
        if t<t0-.10:break
        if t<t0:q={**q,'squash':q.get('squash',1.)-.018*S((t-t0+.10)/.10*math.pi)};break       # petite preparation
        k=(t-t0)/d;q=blend(q,val(p),back(k,1.2) if k<1 else 1)
    return q
def _locomotion(ph,k,bras,rapide):
    """Le pied porteur recule localement de la distance parcourue par le corps."""
    pas=(.64 if rapide else .37)*k
    appui=.34 if rapide else .56
    a=math.tau*ph
    def pied(signe):
        u=(ph+(.5 if signe>0 else 0))%1.
        v=max(0.,(u-appui)/(1-appui))
        y=pas*(appui-2*u+2*E3(v))
        leve=S(math.pi*v)**2
        z=(.19 if rapide else .082)*leve*k
        angle=(.77 if rapide else .39)*leve*C(math.pi*v)*k
        return dict(p=(signe*(.072 if rapide else .086),y,z),toe=signe*.115,pitch=angle)
    swing=C(a-.18)
    poids=S(a-.17)
    def main(signe):
        avant=signe*swing
        if rapide:
            return dict(p=(signe*.235,.12+.226*avant,.945+.115*avant),hand='fist',
                        pole=(signe*.35,-1,-.47))
        return dict(p=(signe*.251-.014*poids,.054+.165*avant*k*bras,
                       .618+.047*avant**2+.024*avant),pole=(signe*.36,-1,-.30),
                    dir=(signe*.055,.17+.34*avant*bras,-1))
    bas=-.032-.052*S(2*a-.43) if rapide else -.032-.017*C(2*a-.68)
    return dict(hip=(-.023*poids,0,bas),lean=(.24 if rapide else .052)*k,
                twist=(.20 if rapide else .108)*k*swing,bassin=-.078*k*swing,
                side=.024*poids,head=(.033*swing,-.012+.01*C(2*a-.58),-.018*poids),
                fL=pied(-1),fR=pied(1),hL=main(-1),hR=main(1),string=.27*S(2*a-.75))

def marche(ph,k=1.,arm=1.):
    """Un cycle de deux pas. Utiliser trajet pour la position associée."""
    return _locomotion(ph,k,arm,False)

def course(ph,k=1.):
    return _locomotion(ph,k,1.,True)

def trajet(personne, phase, origine=(0,0,0), cap=0., *, k=1., rapide=False, bras=1.):
    """Pose et position, avec phase continue depuis le départ même entre deux plans."""
    if not all(math.isfinite(v) for v in (phase,cap,k,bras)) or not 0<k<=1.35:
        raise ValueError("Phase, cap et bras finis, longueur de pas entre 0 (exclu) et 1,35.")
    o=tuple(origine)
    if len(o)==2:o+=(0.,)
    distance=(1.28 if rapide else .74)*k*personne.size*phase
    position=_coords(o,3,'origine')+V(-S(cap),C(cap),0.)*distance
    return _locomotion(phase,k,bras,rapide),tuple(position)

def assis(t=0.,z=.32,table=None):
    """sits on something z high, knees forward. mez = height of a table to rest the hands on (then also set 'desk':1)"""
    if table:q=assis(t,z);q.update(desk=1,hL=dict(p=(-.17,.36,table+.04),hand='flat',dir=(.7,.6,0)),hR=dict(p=(.17,.36,table+.04),hand='flat',dir=(-.7,.6,0)));return q
    b=S(t*2.);d=z+.06-.62;return dict(hip=(0,0,d),lean=.05+.01*b,fL=dict(p=(-.10,.27,0)),fR=dict(p=(.10,.27,0)),hL=dict(p=(-.15,.25,z+.20),hand='flat'),hR=dict(p=(.15,.25,z+.20),hand='flat'),squash=1+.006*b,jupe=.6)
def au_sol(t=0.):
    """sits on the ground, legs out"""
    b=S(t*2.);return dict(hip=(0,0,-.52),lean=-.08,fL=dict(p=(-.19,.50,.07),pitch=-.95,toe=-.30),fR=dict(p=(.17,.46,.07),pitch=-.95,toe=.30),hL=dict(p=(-.30,-.02,.15),hand='flat'),hR=dict(p=(.30,-.02,.15),hand='flat'),squash=1+.006*b)
def allonge(t=0.):
    """lies on the back (head toward the back of the heading)"""
    return dict(tilt=-1.53,pivot=(0,0,.12),squash=1+.008*S(t*1.6),head=(1.0,0,0),hL=dict(p=(-.26,.10,.72)),hR=dict(p=(.26,.10,.72)))
def pointe(d=(0,1,0),side='R',t=0.,k=1.):
    """points along d (own axes)"""
    d=V(*d);d=d/np.linalg.norm(d);sg=1 if side=='R' else -1;q=debout(t);p=V(sg*.20,0,1.02)+d*.36*k;q['h'+side]=dict(p=tuple(p),hand='point',dir=tuple(d));q['lean']=.05*d[1];return q
def salue(t=0.,side='R'):
    """waves"""
    sg=1 if side=='R' else -1;q=debout(t);a=S(t*10.5)*.30*(t<1.3 or 0);x=S(t*10.5)*(t<1.3 or 0);q['h'+side]=dict(p=(sg*(.40+.04*x),.12,1.30),hand='open',dir=(sg*.2+a*.6,0,1));q['side']=-.04*sg;return q
def mains_hanches(t=0.):
    """hands on hips"""
    q=debout(t);[q.update({'h'+k:dict(p=(sg*.235,.05,.74),hand='fist',dir=(-sg,.2,-.2),pole=(sg,-.3,.1))}) for k,sg in(('L',-1),('R',1))];return q
def bras_croises(t=0.):
    """arms folded"""
    q=debout(t);q['hL']=dict(p=(.05,.21,.90),hand='rest',dir=(1,.1,.15),pole=(-1,.2,-.6),z='top');q['hR']=dict(p=(-.07,.23,.87),hand='rest',dir=(-1,.1,.15),pole=(1,.2,-.6),z='top');q['lean']=-.05;return q
def pense(t=0.):
    """hand on chin"""
    q=debout(t);q['hR']=dict(p=(.07,.30,1.04+.008*S(t*3)),hand='fist',dir=(-.3,.1,1),z='top');q['hL']=dict(p=(.10,.22,.84),hand='rest',dir=(1,0,.1));q['head']=(.12,-.05,.08);return q
def parle(t=0.,k=1.,s=0.):
    """parle : une main se leve, reste, puis change. Un geste toutes les 1,3 s environ, jamais d'agitation"""
    D=lambda **h:{**debout(t,s),**h};G=[D(hR=dict(p=(.27,.24,.90),hand='open',dir=(.45,.3,1.)),head=(.03,.02,.04)),D(hR=dict(p=(.25,.26,.84),hand='flat',dir=(.7,.5,.4)),hL=dict(p=(-.25,.26,.84),hand='flat',dir=(-.7,.5,.4)),head=(-.04,.03,-.05)),D(hL=dict(p=(-.26,.24,.92),hand='open',dir=(-.4,.3,1.)),head=(.05,-.02,-.03)),D(head=(-.03,-.04,.03))]
    u=t/1.3+s;n=math.floor(u);q=blend(G[(n*3+int(s*7))%4],G[(n*3+3+int(s*7))%4],back(min((u-n)*1.3/.28,1),1.1));return blend(debout(t,s),q,k)
def saute_joie(t=0.):
    """jumps with joy"""
    h=abs(S(t*5.2));q=debout(t);q.update(hip=(0,0,.26*h-.05*(1-h)),squash=1+.10*(h-.4),hL=dict(p=(-.34,.05,1.42+.26*h),hand='open',dir=(-.3,0,1)),hR=dict(p=(.34,.05,1.42+.26*h),hand='open',dir=(.3,0,1)),fL=dict(p=(-.11,-.05*h,.24*h),pitch=.5*h),fR=dict(p=(.11,.06*h,.20*h),pitch=.5*h));return q
def tremble(t=0.):
    """shakes with fear"""
    j=.006*S(t*62);return dict(hip=(j,0,-.05),lean=-.10,head=(0,.05,j*3),headoff=(j,0,-.02),hL=dict(p=(-.13,.27,1.02),hand='fist',dir=(.3,.2,1),z='top'),hR=dict(p=(.13,.27,1.02),hand='fist',dir=(-.3,.2,1),z='top'),fL=dict(p=(-.06,.04,0),toe=.3),fR=dict(p=(.06,.04,0),toe=.3),squash=.97)
def sursaute(t):
    """a start: small jump back, then frozen"""
    k=out(t/.12,2);h=max(0,S(min(t/.28,1)*math.pi))*.14;return dict(hip=(0,-.05*k,h-.02),lean=-.20*k,squash=1+.14*math.exp(-9*t)*C(t*30),head=(0,.08*k,0),hL=dict(p=(-.36,.18,1.10),hand='stop',dir=(-.5,.2,1)),hR=dict(p=(.36,.18,1.10),hand='stop',dir=(.5,.2,1)),fL=dict(p=(-.15,.06,h)),fR=dict(p=(.15,-.04,h)))
def pousse(t=0.,k=1.):
    """pushes something in front with all strength"""
    j=.010*noise(t,2,2.4)*k;return dict(hip=(j,-.10,-.14),lean=.55,head=(0,.30,0),hL=dict(p=(-.17,.50,.92+j),hand='stop',dir=(0,.4,1),z='top'),hR=dict(p=(.17,.50,.92-j),hand='stop',dir=(0,.4,1),z='top'),fL=dict(p=(-.11,-.62,0),pitch=.55),fR=dict(p=(.11,-.16,0)),squash=1+j)
def tire(t=0.,k=1.):
    """pulls a rope toward itself, leaning back"""
    j=.012*noise(t,3,2.4)*k;return dict(hip=(j,-.10,-.16),lean=-.42,head=(0,-.12,0),hL=dict(p=(-.05,.42,.86+j),hand='fist',dir=(0,1,0),z='top'),hR=dict(p=(.06,.30,.86-j),hand='fist',dir=(0,1,0),z='top'),fL=dict(p=(-.13,.34,0),pitch=-.35),fR=dict(p=(.13,.02,0)))
def souleve(k,t=0.,z=1.62):
    """lifts from the ground (k=0) to over the head (k=1)"""
    j=.010*noise(t,2,2.2);h=key(k,[(0,.16),(.45,.80),(1,z)]);b=key(k,[(0,-.36),(.45,-.10),(1,0.)]);l=key(k,[(0,.95),(.45,.20),(1,-.04)]);y=key(k,[(0,.34),(.45,.30),(1,.03)]);return dict(hip=(0,-.10*(1-k),float(b)),lean=float(l),head=(0,float(-.25*(1-k))-.1*k,0),hL=dict(p=(-.26,float(y),float(h)+j),hand='flat',dir=(.35,.2,.9 if k>.5 else -.2),z='top'),hR=dict(p=(.26,float(y),float(h)-j),hand='flat',dir=(-.35,.2,.9 if k>.5 else -.2),z='top'),fL=dict(p=(-.17,0,0)),fR=dict(p=(.17,0,0)))
def tient(p=(.0,.30,.86),t=0.,two=True,hand='hold'):
    """holds something in front at p"""
    q=debout(t);x,y,z=p;q['hR']=dict(p=(x+(.09 if two else 0),y,z),hand=hand,dir=(-.5,.3,.5) if two else(0,.4,1),z='top')
    if two:q['hL']=dict(p=(x-.09,y,z),hand=hand,dir=(.5,.3,.5),z='top')
    return q
def telephone(t=0.):
    """looks at a phone in the right hand"""
    q=debout(t);q.update(hR=dict(p=(.06,.30,.93),hand='hold',dir=(-.25,.2,1),z='top'),hL=dict(p=(-.20,.12,.72)),head=(-.05,-.20,.04));return q
def ecrit(t=0.,z=.62):
    """writes at a table z high (use with baitha)"""
    q=assis(t);q.update(lean=.24,head=(0,-.22,.05),hR=dict(p=(.10+.03*S(t*9),.34,z+.05),hand='hold',dir=(-.4,.7,-.2),z='top'),hL=dict(p=(-.16,.34,z+.03),hand='flat',dir=(.7,.6,0),z='top'));return q
def dort(t=0.):
    """dozes sitting, head sinking"""
    n=S(t*1.4);return {**assis(t),'lean':.18+.05*n,'head':(.05,-.42-.08*n,.14),'headoff':(.02,.05,-.03)}
def frappe(k,t=0.):
    """punch: k 0 wind-up .. 1 full stretch"""
    f=inn(k,2.2);return dict(hip=(0,-.06+.18*f,-.06),lean=-.12+.42*f,twist=-.55+1.05*f,head=(.3*(1-f),.05,0),hR=dict(p=(float(.26-.22*f),float(-.12+.78*f),float(1.0+.06*f)),hand='fist',dir=(0,1,.05),big=1.12+.5*f,z='top' if f>.3 else None),hL=dict(p=(-.18,.22-.1*f,1.02),hand='fist',dir=(.2,.3,1)),fL=dict(p=(-.13,.24,0)),fR=dict(p=(.13,-.26,0),pitch=.4*f))
def vole(t,spin=0.):
    """thrown through the air"""
    return dict(tilt=-.7,roll=spin,pivot=(0,0,.9),lean=-.35,head=(0,.25,0),hL=dict(p=(-.42,.30,1.25+.05*S(t*20)),hand='open',dir=(-.6,.6,.6)),hR=dict(p=(.42,.30,1.20-.05*S(t*20)),hand='open',dir=(.6,.6,.6)),fL=dict(p=(-.18,.42,.30),pitch=-.6),fR=dict(p=(.18,.36,.20),pitch=-.6))
def danse(t=0.):
    """little victory dance"""
    a=t*7.;return dict(hip=(.07*S(a),0,-.05-.03*abs(S(a))),side=.16*S(a),twist=.25*C(a),head=(.1*S(a),0,-.18*S(a)),squash=1-.04*abs(S(a)),hL=dict(p=(-.33,.12,1.12+.22*S(a)),hand='fist',dir=(0,0,1)),hR=dict(p=(.33,.12,1.12-.22*S(a)),hand='fist',dir=(0,0,1)),fL=dict(p=(-.15,0,.05*max(0,S(a)))),fR=dict(p=(.15,0,.05*max(0,-S(a)))),string=S(a*2))
def desespoir(t=0.):
    """hands on the head in despair"""
    q=debout(t);[q.update({'h'+k:dict(p=(sg*.26,.12,.16),**{'from':'head'},hand='flat',dir=(-sg*.6,.1,.9),z='top',pole=(sg,-.2,.3))}) for k,sg in(('L',-1),('R',1))];q['head']=(.05*S(t*9),.0,.04*S(t*9));return q
def mains_jointes(t=0.):
    q=debout(t);q.update(lean=.12,head=(0,-.14,0),hL=dict(p=(-.022,.28,.98),hand='flat',dir=(.12,.1,1),z='top'),hR=dict(p=(.022,.28,.98),hand='flat',dir=(-.12,.1,1),z='top'));return q
def applaudit(t=0.):
    k=abs(S(t*11));q=debout(t);q.update(hL=dict(p=(-.03-.11*k,.30,.98),hand='flat',dir=(.2,.4,1),z='top'),hR=dict(p=(.03+.11*k,.30,.98),hand='flat',dir=(-.2,.4,1),z='top'));return q


def _coords(v, n, nom):
    x = np.asarray(v, float)
    if x.shape != (n,) or not np.isfinite(x).all():
        raise ValueError(f"{nom} attend {n} coordonnées finies.")
    return x


def reaction(t, regard, humeur='surpris', *, debut=0., retard=.16, duree=.30,
             hesitation=0., pose=None, avant='normal', intensite=1., retour=None):
    """Jouer une réaction en secondes. Rend (pose, visage), sans état entre les images.
    Regard à l'écran (+x droite, +y bas). Départ des yeux à debut. Retarder la
    réponse du visage, puis relâcher le jeu à retour, si précisé."""
    if (not all(math.isfinite(x) for x in (t, debut, retard, duree, hesitation, intensite))
            or duree <= 0 or min(retard, hesitation) < 0 or not 0 <= intensite <= 1):
        raise ValueError("Durée positive, délais positifs ou nuls et intensité entre 0 et 1 requis.")
    cible = np.clip(_coords(regard, 2, 'regard'), -1., 1.)
    q = dict(debout(t) if pose is None else pose)
    a = _face(avant) if isinstance(avant, str) else {**_face(), **avant}
    b = _face(humeur) if isinstance(humeur, str) else {**_face(), **humeur}
    u = t - debut
    attente = retard + hesitation
    if retour is not None and (not math.isfinite(retour) or retour < debut + attente + duree - 1e-9):
        raise ValueError("Le retour doit suivre la fin de la réaction.")
    if u <= 0 or intensite == 0:
        return q, a
    # Les pupilles partent seules. La tête suit, puis l'expression et le buste.
    rel = (t - retour) / duree if retour is not None else 0.
    if rel >= 1:
        return q, a
    v = (u - attente) / duree
    yeux = E3(u / min(.09, duree * .30)) * (1 - E3(rel / .45))
    tete = E3((u - min(.095, retard)) / (.78 * duree)) * (1 - E3((rel - .12) / .78))
    jeu = E3(v) * (1 - E3(rel))
    corps = E3((v - .28) / .72) * (1 - E3((rel - .25) / .75))
    doute = (E3((u - retard) / hesitation) * (1 - E3(v)) if hesitation else 0.)
    x, y = cible
    recul = b['mouth'] in ('o', 'wavy', 'shout')
    elan = -.09 if recul else .045
    # Le lacet local positif tourne à droite du personnage, donc à gauche de l'écran.
    delta = V(-.33*x*tete, -.20*y*tete + (.04 if recul else -.035)*corps,
              .08*doute - .045*x*jeu)
    q['head'] = tuple(V(*q.get('head', (0,0,0))) + intensite * delta)
    q['lean'] = q.get('lean', 0.) + elan * corps * intensite
    q['twist'] = q.get('twist', 0.) + .09*x*corps*intensite
    f = dict(b if jeu >= .5 else a)
    depart = V(*a.get('look', (0,0)))
    f['look'] = tuple(depart + (cible * (1 - .35*tete) - depart) * yeux)
    # Formes dessinées par paliers, hauteurs et inclinaisons continues.
    for cle in ('brow', 'brow2'):
        ra, rb = V(*a.get(cle, a['brow'])), V(*b.get(cle, b['brow']))
        hausse = V(.095, -.16) * doute if cle == 'brow2' else V(0,0)
        f[cle] = tuple(ra + ((rb - ra)*jeu + hausse)*intensite)
    for cle, base in (('blush',.45), ('eye',1.), ('pupil',1.), ('k',1.), ('rouge',0.),
                      ('stretch',0.), ('blink',0.)):
        if cle in a or cle in b:
            f[cle] = a.get(cle, base)*(1-jeu) + b.get(cle, base)*jeu
    return q, f


def _bras(personne, pose, pos, cap, cote):
    if cote not in ('R', 'L'):
        raise ValueError("Choisir la main 'R' ou 'L'.")
    j = personne.bones(pose, pos, cap)
    return j, j['a' + cote]


def ancre(personne, pose, pos, cap, cote, decal=(0,0,0), *, manche=0.):
    """Position 3D réelle du poignet, ou d'un point de manche vers le coude (0 à 1).
    Le décalage suit les axes locaux et la taille de la personne."""
    if not 0 <= manche <= 1:
        raise ValueError("La fraction de manche doit être comprise entre 0 et 1.")
    j, (_, coude, poignet) = _bras(personne, pose, pos, cap, cote)
    return poignet + manche * (coude - poignet) + j['k'] * (j['H'] @ _coords(decal, 3, 'decal'))


def contact(personne, pose, pos, cap, cote, cible, k, main='hold', arc=.04, *, strict=True):
    """Amener le poignet à cible (XYZ du décor), puis maintenir la prise.
    k progresse de 0 à 1, arc est en mètres. Appliquer après les gestes du corps."""
    but = _coords(cible, 3, 'cible')
    if not math.isfinite(k) or not math.isfinite(arc):
        raise ValueError("La progression et la hauteur de l’arc doivent être finies.")
    j, (_, _, depart) = _bras(personne, pose, pos, cap, cote)
    if k <= 0:
        return dict(pose)
    u = E3(k)
    point = depart + u*(but - depart) + V(0,0, 4*arc*u*(1-u))
    # Inverser la transformation complète de Toon.bones, y compris pivot et squash.
    origine = j['w']((0,0,0))
    local = j['H'].T @ (point - origine) / j['k']
    sq = pose.get('squash', 1.)
    local *= V(math.sqrt(sq), math.sqrt(sq), 1./sq)
    cle = 'h' + cote
    h = dict(pose.get(cle) or {})
    h.pop('world', None)
    h.pop('from', None)
    h['p'] = tuple(local)
    if u >= .92 and main is not None:
        h['hand'] = main
    q = {**pose, cle:h}
    if strict:
        ecart = np.linalg.norm(ancre(personne, q, pos, cap, cote) - point)
        if ecart > .002:
            raise ValueError(f"Main {cote} de {personne.name} à {100*ecart:.1f} cm de la prise. "
                             "Rapprocher les acteurs ou réduire l’arc.")
    return q
