"""EXEMPLE : le grand choc en 4 plans (menace, souffle, choc, après). A copier dans une histoire : garde l ordre, change le lieu, l objet et les personnages."""
from engine.studio import *
NOM='choc';STYLE='blanc';LINES=[('n1','test')]
class Histoire(Film):
    cuts=[('menace',1.2),('souffle',2.0),('choc',2.42),('apres',4.2)];END=4.2
    def people(s):s.b=ballon(.55);return distribution(STYLE,'toi','ami')
    def menace(s,t,T,W,H):
        k=inn(t/T);p=(0,0);im=s.scene('terrain',((.55,-2.1,.5),(0,1.5,1.05),50,.04),'jour',[('toi',debout(t),face('blase'),p,0)],props=[s.b.at((0,9-6.5*k,1.2+.5*math.sin(3*k)),Rx(-6*t))],W=W,H=H);return FX.speedlines(im,*s.px((0,2.5,1.2)),.5*k,int(t*15))
    def souffle(s,t,T,W,H):return s.scene('terrain',s.cadre((0,0),.8,'yeux',.1,0,0,t/T,.2),'jour',[('toi',debout(t),face('blase',blink=blink(t+2.2)),(0,0),math.pi)],W=W,H=H)
    def coup(s,t,W,H,cam):
        d=max(0,t);x=-.55-1.5*min(d,1.2)*(d>.1);return s.scene('terrain',cam,'jour',[('toi',{**debout(t),'hL':dict(p=(-.40,.30,.95),hand='stop',dir=(-.8,.5,.3),z='top')},face('blase'),(.15,0),math.pi-.7),('ami',sursaute(d),face('surpris',mouth='shout',k=1),(1.5,1.1),math.pi+.2)],props=[s.b.at((x-.1,-.15,1.0+.9*d-.9*d*d),Ry(-5*d))],W=W,H=H)
    def choc(s,t,T,W,H):
        im=s.coup(t*.2,W,H,((-.3,-3.0,.7),(.1,0,.95),46,-.05));return FX.choc(im,*s.px((-.45,-.1,1.0)),t)
    def apres(s,t,T,W,H):
        a,b=((.4,-4.2,1.2),(.3,0,.95),50),((.4,-3.8,1.2),(.3,0,.95),50);sh=shake(t,.06);return s.coup(.08+t*.6,W,H,(lerp(np.array(a[0]),np.array(b[0]),t/T)+sh,a[1],50))
MUSIC={}
def music(M):pass
def sound(A):pass
