"""Animaux dessinés qui jouent comme des personnes : chien et chat de luxe (collier en or, noeud papillon).
Animal('rex','chien') se met dans people() à côté des autres. Mêmes visages (face), mêmes appels scene(...) et cadre(...).
Poses : assis_(t), quatre(t), trotte(phase), patte(t), couche(t), ordre(t) ; chacune accepte head=(yaw,pitch,roll)."""
import math,numpy as np
from .dessin import cairo
from .toon import Toon,V,nz,Rz,Rx,Ry,hx,lt,dk,mixc,INK,MOOD,face
from .corps import courbe,membre,enveloppe,trace
OR=(.90,.68,.22)
S=math.sin;C=math.cos
def assis_(t=0.,**k):b=S(t*2.);return {**dict(bete='assis',head=(.03*S(t*.9),.0,.03*S(t*.7)),queue=S(t*5.),squash=1+.008*b),**k}
def quatre(t=0.,**k):return {**dict(bete='quatre',head=(0,.0,.03*S(t*.8)),queue=S(t*7.),squash=1+.006*S(t*2.)),**k}
def trotte(ph,**k):return {**dict(bete='quatre',pas=ph*2*math.pi,head=(0,.05,0),queue=S(ph*9.),squash=1+.02*S(ph*4*math.pi)),**k}
def patte(t=0.,cote=1,k=1.,**q):return {**assis_(t),'patte':(cote,k),**q}
def couche(t=0.,**k):return {**dict(bete='couche',head=(0,.0,.0),queue=.4*S(t*2.),squash=1+.008*S(t*1.8)),**k}
def ordre(t=0.,**k):return patte(t,1,.75+.06*S(t*6.),**k)
class Animal(Toon):
    """espece : 'chien' ou 'chat'. col : pelage ; ventre : museau et poitrine ; collier : couleur ; noeud : noeud papillon ou None. size 1 = grand chien (tête à 0,95 m) ; un chat : .72"""
    def __init__(s,name,espece='chien',size=1.,col=None,ventre='#fbf1de',collier='#8a1f38',noeud=True,lunettes=None,lash=False,chapeau=None,brow=1.):
        co=col or ('#c98a45' if espece=='chien' else '#8b90a8');super().__init__(name,size=size,hair=None,top='tshirt',top_col=co,skin=co,lash=lash,lunettes=lunettes,brow=brow,moustache='museau');s.espece=espece;s.ven=hx(ventre);s.cc=hx(collier);s.noeud=noeud;s.moustache=None
    @property
    def cadre(s):return s.size*.62      # taille a donner a s.cadre(...) et s.compteur(...)
    # squelette : avant = +y
    def os(s,q,pos,h):
        k=s.size;H=Rz(h);O=V(*pos) if len(pos)>2 else V(*pos,0);sq=q.get('squash',1.);w=lambda p:H@(np.asarray(p,float)*k*np.array([1,1,sq]))+O;B=q.get('bete','assis');chat=s.espece=='chat';J=dict(k=k,H=H,w=w,U=np.eye(3),kh=.235*k*q.get('tete',1.))
        if B=='assis':ch,hp,hd=(0,.10,.46),(0,-.15,.20),(0,.20,.86)
        elif B=='couche':ch,hp,hd=(0,.20,.20),(0,-.26,.18),(0,.36,.56)
        else:ch,hp,hd=(0,.24,.50),(0,-.28,.48),(0,.40,.90)
        J['ch'],J['hip'],J['head']=w(ch),w(hp),w(hd);J['pat']={}
        for sg,n in((-1,'G'),(1,'D')):
            if B=='assis':
                a,b,e=(sg*.10,.15,.42),(sg*.115,.13,.22),(sg*.115,.20,.045);pt=q.get('patte')
                if pt and pt[0]==sg:z=pt[1];a,b,e=(sg*.10,.18,.42),(sg*.13,.32,.30+.10*z),(sg*.10,.50,.20+.36*z)
                J['pat']['av'+n]=[w(a),w(b),w(e)];J['pat']['ar'+n]=[w((sg*.13,-.12,.22)),w((sg*.21,.04,.20)),w((sg*.20,.10,.045))]
            elif B=='couche':J['pat']['av'+n]=[w((sg*.11,.20,.20)),w((sg*.13,.30,.09)),w((sg*.12,.56,.045))];J['pat']['ar'+n]=[w((sg*.13,-.24,.20)),w((sg*.22,-.08,.16)),w((sg*.21,.02,.045))]
            else:
                f=q.get('pas');p1=0 if f is None else f+(0 if sg>0 else math.pi);p2=0 if f is None else p1+math.pi;m=lambda p:(0,0) if f is None else (.17*C(p),max(0,.12*-S(p)));(d1,z1),(d2,z2)=m(p1),m(p2)
                J['pat']['av'+n]=[w((sg*.095,.24,.44)),w((sg*.105,.22+d1*.4,.24+z1*.5)),w((sg*.10,.25+d1,.045+z1))];J['pat']['ar'+n]=[w((sg*.10,-.28,.42)),w((sg*.115,-.22+d2*.5,.26+z2*.5)),w((sg*.10,-.30+d2,.045+z2))]
        u=q.get('queue',0.);hq=np.asarray(hp,float)
        J['q']=[w(hq+v) for v in((0,-.08,.04),(.05*u,-.24,.10),(.13*u,-.32,.26),(.20*u,-.28,.42))] if not chat else [w(hq+v) for v in((0,-.08,.02),(.10,-.26,.02),(.16+.03*u,-.30,.26),(.10+.10*u,-.24,.46))]
        y,p,r=q.get('head',(0,0,0));J['Rh']=H@Rz(-y)@Rx(p)@Ry(r);return J
    def draw(s,p,Ca,q,f,pos,heading,only=None):
        J=s.os(q,pos,heading);M=Ca['M']
        def P(v):a=M[:,:3]@v+M[:,3];return np.array([a[0]/a[2],a[1]/a[2]])
        dep=lambda v:float(M[2,:3]@v+M[2,3]);d0=max(dep(J['ch']),.05);Sx=Ca['F']/d0;k=J['k'];Sk=Sx*k;p.lw=max(1.15*Ca['W']/1280,.0125*Sx*(k**.6));c=p.c;s.S=Sx;s.J=J;fw=M[2,:3].astype(float);rt=nz(np.cross(fw,(0,0,1)));up=np.cross(rt,fw);rv=lambda v:(float(v@rt),float(v@up),float(-(v@fw)))
        b,_,a=rv(nz(J['H']@V(0,1,0)));yaw=math.atan2(b,a);back=math.cos(yaw)<-.30;HR=J['kh']*Sx*d0/max(dep(J['head']),.05);hc=P(J['head']);s.ecran=(float(hc[0]),float(hc[1]),float(HR))
        T=dict(back=back)
        if only=='arms':return T
        hby,_,hba=rv(J['Rh']@V(0,1,0));hy=math.atan2(hby,hba);h_=abs(hy);tg=h_ if h_<.55 else .55+.16*(h_-.55) if h_<2. else np.interp(h_,[2.,2.6,3.2],[.782,2.5,3.2]);dl=(tg-h_)*(1 if hy>0 else -1);J['Rh']=Rz(dl)@J['Rh'];hy+=dl;s._tourne=hy
        rx=lambda az,el:J['Rh']@V(S(az)*C(el),C(az)*C(el),S(el));T.update(P=P,S=Sx,Sk=Sk,HR=HR,hc=hc,rv=rv,rx=rx,hyaw=hy,hback=math.cos(hy)<-.25,J=J,f=f,q=q,yaw=yaw)
        co,ve=s.sk,s.ven;ch,hp=P(J['ch']),P(J['hip']);lo=lambda A,g,col,dec=None:membre(p,courbe(*[P(v) for v in A]),g,col,Sk,dec,(True,True),.8,.45)
        def queue():Q=[P(v) for v in J['q']];n=[(0,.085),(.5,.080),(1,.050)] if s.espece=='chien' else [(0,.060),(1,.052)];u=np.linspace(0,1,24)[:,None];B=(1-u)**3*Q[0]+3*(1-u)**2*u*Q[1]+3*(1-u)*u*u*Q[2]+u**3*Q[3];m=membre(p,B,n,co,Sk,None,(True,True),.6,.5);membre(p,B[17:],[(0,.055),(1,.044)],ve,Sk,None,(False,True),.4,0)
        def pied(v,av):
            e=P(v);z=.062 if av else .072;p.ell(*(e+[0,.004*Sk]),z*Sk*(1.15 if abs(S(yaw))<.7 else 1.45),z*Sk*.80,ve);[p.line([e+[o*Sk,.012*Sk],e+[o*1.1*Sk,.044*Sk]],p.lw*.6) for o in((-.022,.022) if abs(S(yaw))<.8 else ())]
        L=sorted(J['pat'],key=lambda n:-dep(J['pat'][n][1]));loin=[n for n in L if dep(J['pat'][n][1])>dep((J['ch']+J['hip'])/2)+.02*k];pres=[n for n in L if n not in loin];pr=q.get('patte');A=q.get('bete')=='assis' or q.get('bete')=='couche'
        def jambe(n):
            X=J['pat'][n];av=n.startswith('av')
            if av or not A:lo(X,[(0,.130),(.5,.098),(1,.082)] if av else [(0,.17),(.45,.105),(1,.080)],co)
            else:
                m=P((X[0]+X[1])/2);p.ell(*m,(.155 if abs(S(yaw))>.5 else .105)*Sk,.150*Sk,co);c.save();c.arc(*m,.10*Sk,2.2,4.2);c.set_source_rgba(*lt(co,.5),.4);c.set_line_width(.02*Sk);c.stroke();c.restore()
            pied(X[2],av)
        if not back:queue()
        [jambe(n) for n in loin]
        # buste : poire souple de la croupe au poitrail
        rh,rc=(.205,.175) if A else (.165,.185);E=enveloppe([(*hp,rh*Sk),(*((ch+hp)/2),(rh+rc)/2*.96*Sk),(*ch,rc*Sk)],64);nq=P((J['ch']*.42+J['head']*.58)-J['H']@V(0,.01*k,0));N_=enveloppe([(*ch,rc*.80*Sk),(*nq,.085*Sk)],48);lw=p.lw;trace(c,N_);c.set_source_rgb(*p.ink);c.set_line_width(lw*1.1);c.stroke();trace(c,E);c.stroke();trace(c,N_);c.set_source_rgb(*co);c.fill();trace(c,E);c.fill_preserve();c.save();c.clip()
        if not back:
            v=J['H']@V(0,1,0);o=P(J['ch']+v*.10*k-V(0,0,.05*k));c.save();c.translate(*o);c.scale(.115*Sk*max(.45,abs(C(yaw))),.200*Sk);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*ve);c.fill()
        x1=max(v[0] for v in E);x0=min(v[0] for v in E);g=cairo.LinearGradient(x0,0,x1,0);g.add_color_stop_rgba(0,*lt(co,.5),.28);g.add_color_stop_rgba(.4,*co,0);g.add_color_stop_rgba(.62,*dk(co,.4),0);g.add_color_stop_rgba(1,*dk(co,.55),.48);c.set_source(g);c.paint();c.restore();c.new_path()
        if s.espece=='chat':
            m=(ch+hp)/2;d=hp-ch;u=nz(d);n=np.array([-u[1],u[0]]);[p.line([m+u*i*.085*Sk+n*sg*.17*Sk,m+u*i*.085*Sk+n*sg*.085*Sk],.020*Sk,dk(co,.45),.8,False) for i in(-1,0,1) for sg in((-1,1) if back else (1 if n[0]*(-1 if b>0 else 1)>0 else -1,))]
        [jambe(n) for n in pres if not(pr and n==('avD' if pr[0]>0 else 'avG'))]
        if back:queue()
        if pr and back:pr=None
        ax=nz(hc-ch);nn=np.array([-ax[1],ax[0]])
        q0=ch+(nq-ch)*.66;w=.112*Sk;L_=[q0-nn*w,q0-ax*.030*Sk,q0+nn*w];p.line(L_,.060*Sk+p.lw,p.ink);p.line(L_,.060*Sk-p.lw*.3,s.cc);p.line([v+ax*.016*Sk for v in L_],.008*Sk,OR);p.line([v-ax*.016*Sk for v in L_],.008*Sk,OR)
        if not back:
            m=q0-ax*.040*Sk+rt@(J['H']@V(0,1,0))*np.array([.10*Sk,0])
            if s.noeud:
                [p.poly([m,m+np.array([sg*.105*Sk,-.062*Sk]),m+np.array([sg*.120*Sk,0]),m+np.array([sg*.105*Sk,.062*Sk])],s.cc,.9) for sg in(-1,1)];p.ell(*m,.026*Sk,.030*Sk,OR,.8)
            else:p.ell(*(m+[0,.030*Sk]),.034*Sk,.034*Sk,OR,.8)
        if pr:jambe('avD' if pr[0]>0 else 'avG')
        s.oreille(p,T,True);s.head_(p,T);s.oreille(p,T,False);return T
    def oreille(s,p,T,derriere):
        """chat : pointues, derriere la tete ; chien : tombantes, devant (celle du fond passe derriere)"""
        R,(x,y)=T['HR'],T['hc'];rv,rx=T['rv'],T['rx'];q=T['q'];hy=T['hyaw']
        if s.espece=='chat':
            if not derriere:return
            for sg in sorted((-1,1),key=lambda z:z*(1 if S(hy)>0 else -1)):
                a=-math.pi/2+sg*.60*(.45+.55*abs(C(hy)))-.10*S(hy);d=np.array([C(a),S(a)]);n=np.array([-d[1],d[0]]);b=a+sg*.10;t_=np.array([x,y])+np.array([C(b),S(b)])*R*1.50;B=np.array([x,y])+d*R*.86;l,r_=B-n*.40*R,B+n*.40*R;p.poly([l,l+(t_-l)*.55-n*.05*R,t_,r_+(t_-r_)*.55+n*.05*R,r_],s.sk,1.)
                if not T['hback']:o=B+(t_-B)*.80;p.poly([B-n*.20*R,o,B+n*.20*R],(1.,.70,.74),0)
            return
        for sg in(-1,1):
            r,u,d=rv(rx(sg*1.30,.42))
            if d<-.70 or (d<.16)!=derriere:continue
            sw=q.get('queue',0.)*.03*R;h=1 if r>0 else -1;X,Y=x+r*R*.96,y-u*R;p.poly([(X-h*.10*R,Y-.10*R),(X+h*.26*R,Y-.02*R),(X+h*.44*R+sw,Y+.52*R),(X+h*.26*R+sw,Y+.90*R),(X+h*.02*R+sw,Y+.66*R),(X-h*.06*R,Y+.25*R)],dk(s.sk,.30),1.,smooth=True,deco=lambda c:(c.move_to(X+h*.10*R,Y+.05*R),c.curve_to(X+h*.24*R,Y+.3*R,X+h*.28*R,Y+.5*R,X+h*.20*R+sw,Y+.75*R),c.set_line_width(.05*R),c.set_source_rgba(*lt(s.sk,.3),.35),c.stroke()))
    def museau(s,p,at,R,f):
        """museau clair, truffe et moustaches, dessinés entre les yeux et la bouche"""
        c=p.c;ch=s.espece=='chat';w,h=(.33,.235) if ch else (.44,.33)
        def m():
            c.save();c.scale(w*R,h*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*s.ven);c.fill_preserve();c.set_source_rgba(*INK,.55);c.set_line_width(R*.022);c.stroke()
        def n():
            a,b=(.075,.055) if ch else (.125,.090);c.save();c.scale(a*R,b*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*((.92,.45,.52) if ch else (.13,.08,.16)));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(R*.024);c.stroke();c.save();c.translate(-.035*R,-.025*R);c.scale(.035*R,.018*R);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,1,1,.75);c.fill()
        at(0,-.40,m);at(0,-.24,n)
        if ch:[at(sg*.34,-.36,lambda:[(c.move_to(sg*.02*R,o*.05*R),c.line_to(sg*.34*R,o*.11*R),c.set_line_width(R*.018),c.set_source_rgba(*INK,.75),c.stroke()) for o in(-1,0,1)]) for sg in(-1,1)]
