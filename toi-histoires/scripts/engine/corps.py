"""Anatomie dessinee : manches, jambes, buste, chaussures et oreilles aux formes humaines (largeurs variables, plis, profil).
Tout est vu de n'importe quel cote : les largeurs de face et de profil sont melangees selon l'angle."""
import math,numpy as np
from .dessin import cairo
from .toon import V,nz,dk,lt,mixc,hx,SKIN,draw_hand
A2=lambda q:np.asarray(q,float)
def courbe(a,b,e,k=.35,n=26):
    """ligne du milieu d'un membre : a -> b (coude, genou) -> e, arrondie, n points a distance egale"""
    a,b,e=A2(a),A2(b),A2(e);p=b+(a-b)*k;q=b+(e-b)*k;P=np.array([a+(p-a)*t for t in np.linspace(0,1,8)[:-1]]+[(1-t)**2*p+2*t*(1-t)*b+t*t*q for t in np.linspace(0,1,16)]+[q+(e-q)*t for t in np.linspace(0,1,8)[1:]])
    u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];v=np.linspace(0,u[-1],n);return np.stack([np.interp(v,u,P[:,i]) for i in(0,1)],1)
def ruban(P,ks,Sk,dec=None):
    """bords gauche et droit autour de la ligne P. ks=[(position 0..1, largeur en m)], dec=[(position, decalage lateral en m)]"""
    n=len(P);v=np.linspace(0,1,n);xs=[k[0] for k in ks];w=np.interp(v,xs,[k[1] for k in ks]);w=np.convolve(np.r_[w[0],w[0],w,w[-1],w[-1]],[.1,.2,.4,.2,.1],'valid')*Sk/2
    t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;N=np.stack([-t[:,1],t[:,0]],1)
    if dec:P=P+N*(np.interp(v,[d[0] for d in dec],[d[1] for d in dec])*Sk)[:,None]
    return P+N*w[:,None],P-N*w[:,None],P,N,w,t
def trace(c,q,close=True):c.new_path();c.move_to(*q[0]);[c.line_to(*v) for v in q[1:]];c.close_path() if close else None
def membre(p,P,ks,col,Sk,dec=None,rond=(True,False),ombre=1.,lum=1.):
    """membre plein : encre dehors, couleur dedans, ombre franche du cote droit, reflet doux. rond : bouts arrondis (debut, fin)"""
    c=p.c;l,r,P,N,w,t=ruban(P,ks,Sk,dec)
    def bout(i,sg):a0=math.atan2(*(N[i]*sg)[::-1]);return [P[i]+w[i]*np.array([math.cos(a0+x),math.sin(a0+x)]) for x in np.linspace(0,math.pi,9)[1:-1]]
    q=list(l)+(bout(-1,1)[::-1] if rond[1] else [P[-1]+t[-1]*w[-1]*.16])+list(r[::-1])+(bout(0,-1)[::-1] if rond[0] else [P[0]-t[0]*w[0]*.10])
    if rond[1]:q=list(l)+[P[-1]+w[-1]*(N[-1]*math.cos(x)+t[-1]*math.sin(x)) for x in np.linspace(0,math.pi,9)[1:-1]]+q[len(l)+7:]
    if rond[0]:q=q[:-7]+[P[0]+w[0]*(-N[0]*math.cos(x)-t[0]*math.sin(x)) for x in np.linspace(0,math.pi,9)[1:-1]]
    plie=[i for i in range(4,len(P)-4) if t[i-3]@t[i+3]<.15]              # coude ou genou tres plie : bout rond, jamais carre
    def rond_(e):[(c.new_sub_path(),c.arc(P[i][0],P[i][1],max(w[i]*1.0+e,.1),0,7)) for i in plie]
    trace(c,q);c.set_source_rgb(*p.ink);c.set_line_width(p.lw*1.1);c.fill_preserve();c.stroke();c.new_path();rond_(p.lw*.55);c.fill();trace(c,q);c.set_source_rgb(*col);c.fill();c.new_path();rond_(0);c.fill();c.save();trace(c,q);rond_(0);c.clip()
    sg=np.where(N[:,:1]>0,1.,-1.);sg=np.where(np.abs(N[:,:1])<.25,np.where(N[:,1:]>0,1.,-1.),sg);D=N*sg         # cote ombre : a droite, sinon dessous
    if ombre:trace(c,list(P+D*(w*.38)[:,None])+list((P+D*(w*1.3)[:,None])[::-1]));c.set_source_rgba(*dk(col,.55),.30*ombre);c.fill()
    if lum:trace(c,P[2:-3]-D[2:-3]*(w[2:-3]*.72)[:,None],False);c.set_line_width(max(w.mean()*.20,1));c.set_source_rgba(*lt(col,.6),.38*lum);c.stroke()
    c.restore();c.new_path();return dict(l=l,r=r,P=P,N=N,w=w,t=t,q=q,D=D)
def pli(p,a,b,cr,ep,col,al=.75):
    """pli de tissu : croissant effile de a vers b, courbure cr (px), epaisseur ep (px)"""
    c=p.c;a,b=A2(a),A2(b);d=nz(b-a);n=np.array([-d[1],d[0]]);m=(a+b)/2;c.new_path();c.move_to(*a);c.curve_to(*(a+(m-a)*.6+n*cr),*(m+(b-m)*.4+n*cr),*b);c.curve_to(*(m+(b-m)*.4+n*(cr+ep)),*(a+(m-a)*.6+n*(cr+ep)),*a);c.close_path();c.set_source_rgba(*dk(col,.72),al);c.fill()
def enveloppe(D,n=20):
    """contour convexe d'un groupe de disques (x,y,r)"""
    q=np.array([(x+r*math.cos(a),y+r*math.sin(a)) for x,y,r in D for a in np.linspace(0,2*math.pi,n,endpoint=False)]);q=q[np.lexsort((q[:,1],q[:,0]))];cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]);H=[]
    for S in(q,q[::-1]):
        h=[]
        for v in S:
            while len(h)>1 and cr(h[-2],h[-1],v)<=0:h.pop()
            h.append(v)
        H+=h[:-1]
    return H
OR_=(.90,.68,.22)
def soulier(s,p,T,sd):
    """Escarpin à talon avec détail doré."""
    c=p.c;J,Sk,k=T['J'],T['Sk'],T['J']['k'];e=J['l'+sd][2];f=nz(J['t'+sd]);u=nz(J['u'+sd]);r=np.cross(f,u);g=e-u*.085*k;at=lambda a,b,z:g+(f*a+r*b+u*z)*k;P=lambda a,z,b=0.:A2(T['P'](at(a,b,z)))
    dq=lambda a,z,R,b=0.:(*T['P'](at(a,b,z)),R*Sk);lw0=p.lw;p.lw=min(lw0,.0125*Sk);col=s.shc;vue=T['rv'](f);talon=s.soulier=='talon'
    if talon:
        for w,co in((.026*Sk+p.lw*1.6,p.ink),(.022*Sk,OR_)):p.line([P(-.052,.070),P(-.058,.0)],w,co,1,False)
        peau=enveloppe([dq(-.030,.098,.034),dq(.030,.080,.034),dq(.075,.052,.032)]);trace(c,peau);c.set_source_rgb(*s.sk);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.8);c.stroke();F=[dq(.062,.038,.036),dq(.112,.030,.036),dq(.160,.022,.018)];B=[dq(-.050,.088,.034),dq(-.040,.062,.030),dq(.065,.024,.022)]
        for D_ in(B,F):
            q=enveloppe(D_);trace(c,q);c.set_source_rgb(*p.ink);c.set_line_width(p.lw*2);c.stroke()
        for D_ in(B,F):q=enveloppe(D_);trace(c,q);c.set_source_rgb(*col);c.fill()
        b=P(.118,.046)-np.array([.010,.004])*Sk;p.ell(*b,.020*Sk,.009*Sk,lt(col,.75),0,-.2,.85)
    p.lw=lw0

def chaussure(s,p,T,sd):
    """Le talon, la semelle, la languette et les œillets restent dans le repère du pied."""
    if s.soulier=='talon':
        return soulier(s,p,T,sd)
    import cv2
    J=T['J']
    k=J['k']
    g=J['sol'+sd]
    f,u=J['t'+sd],J['u'+sd]
    d=np.cross(f,u)
    K=T['scale'](g+.04*k*f)
    avant,cote=T['rv'](f)[2],T['rv'](d)[2]
    sg=1 if cote>=0 else -1
    L=p.lw
    p.lw=min(L,K*.010)
    blanc=(1.,1.,1.)
    col=s.shc
    lapin=s.soulier=='lapin'
    cuir=s.soulier=='cuir'
    or_=OR_ if cuir else s.sh2
    def P(a,b,z):
        return T['P'](g+k*(a*f+b*d+z*u))
    def contour(points):
        return cv2.convexHull(np.asarray(points,np.float32)).reshape(-1,2)
    # Sections de la chaussure du talon jusqu’à la pointe relevée.
    profil=[(-.087,.022,.005),(-.078,.046,.001),(-.055,.066,0),
            (-.012,.068,0),(.054,.065,.002),(.115,.078,0),
            (.153,.076,.001),(.182,.062,.005),(.199,.038,.011),(.205,.012,.017)]
    def semelle(z0,z1,co,trait,largeur=1.):
        points=[P(a,b*w*largeur,z+dz) for a,w,dz in profil for b in (-1,1) for z in (z0,z1)]
        p.poly(contour(points),co,trait)
    semelle(0,.037,dk(or_,.08) if not cuir else dk(col,.7),1.02)
    semelle(.012,.048,lt(col,.87) if not cuir else lt(col,.18),.54,.98)
    if not cuir and abs(cote)>.43:
        for a in (-.056,-.03,.077,.106,.135):
            w=.067 if a<.08 else .077
            p.line([P(a,sg*w,.004),P(a+.004,sg*w,.015)],.0035*K,dk(or_,.53),.9,False)
    hauteurs=[.130,.145,.154,.148,.130,.097,.089,.080,.068,.055]
    if cuir:hauteurs=[z*.82 for z in hauteurs]
    points=[]
    for (a,w,dz),h in zip(profil,hauteurs):
        for b in (-1,1):
            points.extend((P(a,b*w*.97,.041+dz),P(a,b*w*.91,.041+dz+.55*(h-.041-dz)),
                           P(a,b*w*.60,h-.004),P(a,0,h)))
    q=contour(points)
    def details(c):
        if abs(cote)>.04:
            def bord(x,z,w=.066):return P(x,sg*w,z)
            p.poly([bord(-.088,.18),bord(.025,.16),bord(.012,.097),bord(.100,.064,.072),
                    bord(.225,.062,.083),bord(.223,.034,.081),bord(-.093,.030)],
                   mixc(col,dk(col,.76),.19 if not cuir else .56),0)
            if not lapin and not cuir:
                p.poly([bord(-.10,.168),bord(-.04,.155),bord(-.025,.089),
                        bord(.026,.046),bord(-.108,.043)],or_,.48)
                p.poly([bord(-.023,.050),bord(.019,.086),bord(.044,.116),
                        bord(.067,.106),bord(.051,.073),bord(.035,.050)],or_,.38)
                p.line([bord(-.065,.143),bord(-.054,.102),bord(-.037,.082)],.006*K,lt(or_,.8))
                for a in (.065,.078,.091,.104):
                    p.line([bord(a,.057,.074),bord(a+.005,.057,.074)],.003*K,dk(col,.6))
        if avant<-.08:
            p.poly([P(-.09,-.043,.147),P(-.09,.043,.147),P(-.09,.034,.074),
                    P(-.09,-.034,.074)],or_,.45)
            p.line([P(-.09,-.025,.11),P(-.09,.025,.11)],.009*K,lt(or_,.75))
        if avant>-.65:
            arc=[P(.146,.070,.059),P(.155,.052,.085),P(.158,0,.093),
                 P(.155,-.052,.085),P(.146,-.070,.059)]
            p.line(arc,K*.004,dk(col,.64),.74)
            p.line([P(.18,-.030,.076),P(.182,.002,.08),P(.18,.023,.078)],.007*K,blanc,.82)
    p.poly(q,col,.93,deco=details)
    if lapin and avant>-.40:
        for signe in (-1,1):
            a=P(.133,.030*signe,.107)
            b=P(.098+.022*signe,.049*signe,.193+sg*signe*.013)
            p.limb([a,b],.043*K,col,line=.67)
            p.line([a+.18*(b-a),b],.017*K,lt(or_,.3))
        p.ell(*P(.142,0,.092),.071*K,.062*K,col,.74)
        for signe in (-1,1):
            if signe*cote<-.64:continue
            p.ell(*P(.190,.029*signe,.104),.0065*K,.011*K,p.ink,0)
            p.ell(*P(.190,.041*signe,.087),.011*K,.007*K,lt(or_,.36),0)
        p.ell(*P(.202,0,.088),.011*K,.008*K,or_,.31)
    elif lapin:
        p.ell(*P(-.088,0,.082),.037*K,.037*K,col,.52)
    elif cuir and avant>-.36:
        mors=[P(.06,-.047,.096),P(.075,0,.108),P(.06,.047,.096)]
        p.line(mors,.018*K,p.ink)
        p.line(mors,.011*K,or_)
        p.ell(*mors[1],.014*K,.011*K,lt(or_,.38),.38)
    elif not cuir and T['rv'](u+.53*f)[2]>-.06:
        def lacet(a,sg):return P(a,sg*.039,.168-.47*a)
        languette=[lacet(.026,-1),lacet(.017,0),lacet(.026,1),
                   lacet(.125,1),lacet(.136,0),lacet(.125,-1)]
        p.poly(languette,mixc(col,or_,.18),.53,True)
        for x in (.044,.071,.098):
            a,b=lacet(x,-1),lacet(x,1)
            m=lacet(x+.006,0)+V(0,-.004*K)
            for v in (a,b):
                p.ell(*v,.009*K,.008*K,or_,.34)
            p.line([a,m,b],.017*K,dk(col,.77))
            p.line([a,m,b],.009*K,blanc)
        p.line([lacet(.116,-.62),lacet(.116,.62)],.009*K,or_)
    p.lw=L

class Corps:
    def leg(s,p,T,sd):
        J,P,Sk=T['J'],T['P'],T['Sk'];a,b,e=[P(v) for v in J['l'+sd]];kind=s.bottom;col=s.bot;W=s.wide**.5;c=p.c;fx=T['rv'](nz(J['t'+sd]))[0];up=nz(b-e)
        devant=T['rv'](J['t'+sd])[2]>-.12 and s.soulier!='talon'
        if not devant: chaussure(s,p,T,sd)
        L=np.linalg.norm(a-b)+np.linalg.norm(b-e);pl=1-np.linalg.norm(a-e)/max(L,1e-6)
        # decalage : cuisse vers l'avant, mollet vers l'arriere (profil) ; legere courbe vers l'exterieur (face)
        ex=fx*.020;ext=(1 if sd=='R' else -1)*(1-abs(fx))*.007*(-1 if T['back'] else 1)*(1);d0=nz(e-a);sN=1 if -d0[1]<0 else -1;dec=[(0,0),(.25,(ex+ext)*sN),(.5,ex*.5*sN),(.74,(-ex+ext)*sN),(1,0)]
        if kind in('short','jupe','robe','soiree'):
            M=membre(p,courbe(a,b,e+up*.0),[(0,.130*W),(.28,.122*W),(.47,.092),(.56,.090),(.72,.102),(.92,.068),(1,.066)],s.sk,Sk,dec,(True,False),.55,.3)
            if pl<.03 and not T['back']:q=M['P'][12];n=M['N'][12];pli(p,q-n*.022*Sk,q+n*.022*Sk,.008*Sk,.006*Sk,s.sk,.45)
            if 'chaussettes' in s.acc:i=19;membre(p,M['P'][i:],[(0,.104),(.25,.098),(1,.078)],(1,1,1),Sk,None,(False,False),.5,0);q,n,w=M['P'][i+1],M['N'][i+1],.045*Sk;p.line([q-n*w,q+n*w],.014*Sk,s.col if s.top=='maillot' else s.sh2)
            if kind=='short':
                Q=courbe(a,b,e)[:12];m=membre(p,Q,[(0,.180*W),(.5,.182*W),(1,.196*W)],col,Sk,None,(True,False),.8,.5);q,n=m['P'][-1],m['N'][-1];p.line([q-n*.092*Sk*W-m['t'][-1]*.018*Sk,q+m['t'][-1]*.0*Sk,q+n*.092*Sk*W-m['t'][-1]*.018*Sk],p.lw*.5,dk(col,.5),.7);pli(p,m['l'][9],m['P'][5],-.012*Sk,.008*Sk,col,.45)
            if devant: chaussure(s,p,T,sd)
            return
        am={'pyjama':1.12,'ample':1.28,'bouffant':1.25,'costume':.98}.get(kind,1.)*W;e2=e+up*(.016 if devant else .032)*T['scale'](J['l'+sd][2])
        M=membre(p,courbe(a,b,e2),[(0,.182*W),(.22,.172*am),(.48,.138*am),(.60,.140*am),(.80,.134*am),(.93,.140*am),(1,.132*am)],col,Sk,dec,(True,False),1.,.8);l,r,Q,N,w=M['l'],M['r'],M['P'],M['N'],M['w'];q=.01*Sk
        # plis : genou, bas du pantalon, aine
        pli(p,l[23],Q[22]+N[22]*w[22]*-.1,-1.1*q,.9*q,col,.6);pli(p,r[21],Q[21]+N[21]*w[21]*.25,1.1*q,.9*q,col,.5)
        if pl>.02:
            ins=1 if np.dot(nz(a-b)+nz(e-b),N[13])>0 else -1;E=l if ins>0 else r
            for i,o in((12,.10),(14,-.10)):pli(p,E[i],Q[i]+N[i]*ins*w[i]*o,.9*q*(1 if i==12 else -1),1.0*q,col,.7)
        else:pli(p,r[12],Q[13]+N[13]*w[13]*-.25,.8*q,.8*q,col,.5)
        if kind=='pyjama' and s.top=='pyjama':
            p.line([l[22],Q[23],r[22]],.013*Sk,s.tr)
        if kind=='jean':
            t=M['t'][-1];p.line([l[-1]-t*.030*Sk,Q[-1]-t*.018*Sk,r[-1]-t*.030*Sk],p.lw*.45,lt(col,.45),.85)
        if s.top=='maillot' or 'rayures' in s.acc:sg=1 if sd=='R' else -1;D=N*(1 if N[8][0]*sg>0 else -1);p.line((Q+D*(w*.72)[:,None])[1:-1:3],.024*Sk,s.tr,.95)
        if devant: chaussure(s,p,T,sd)
    def bassin(s,p,T):
        """relie les deux jambes : l'entrejambe"""
        J,P,Sk=T['J'],T['P'],T['Sk'];A,B=P(J['lL'][0]),P(J['lR'][0]);ax=T['ax'];ok=min(nz(P(J['l'+z][1])-P(J['l'+z][0]))@ax for z in 'LR')
        if ok<.75:return
        c=p.c;m=(A+B)/2;q=[A+ax*.02*Sk,A+(m-A)*.55+ax*.085*Sk,m+ax*.105*Sk,B+(m-B)*.55+ax*.085*Sk,B+ax*.02*Sk,B-ax*.07*Sk,A-ax*.07*Sk];p.path(q,False,True);c.set_source_rgb(*s.bot);c.fill();p.line([m+ax*.03*Sk,m+ax*.112*Sk],p.lw*.8,None,1.) if abs(math.cos(T['yaw']))>.5 else None
    def tor(s,T,bot=None,w=1.,dw=0.):
        """contour du haut : epaules tombantes, taille, hanches ; poitrine et dos de profil"""
        Sk,ch,hp,ax,nn,y=T['Sk'],T['ch'],T['hp'],T['ax'],T['nn'],T['yaw'];cs,sn=abs(math.cos(y)),abs(math.sin(y));dr=math.sin(y)>0;K=s.top
        lng={'hoodie':.050,'veste':.05,'costume':.10,'blazer':.09,'boubou':.30,'tunique':.27,'robe':.20,'pagne':.02,'tshirt':.04,'chemise':.045,'ecole':.0,'maillot':.045,'manteau':.34,'pull':.05}.get(K,.03) if bot is None else bot
        gala=s.bottom=='soiree';lng=-.045 if gala and bot is None else lng;t=ch-ax*.030*Sk;b=hp+ax*lng*Sk;fl=.22*max(0,lng-.05)+(.035 if K=='robe' and not gala else 0)-(.022 if gala else 0)+dw;fe=s.lash;serre=K in('hoodie','pull','maillot','veste')
        NV=[(.0,.100,.062,.075),(.055,.158,.080,.100),(.14,.186,.108,.122),(.32,.186 if fe else .192,.134 if not fe else .142,.116),(.62,(.164 if fe else .180),.120,.092),(.86,.194+fl*.7,.134+fl*.5,.116+fl*.5),(.945,.196+fl*.95,.134+fl*.7,.120+fl*.7),(1.,(.176 if serre else .194)+fl,(.118 if serre else .130)+fl*.75,(.106 if serre else .116)+fl*.75)]
        R,G=[],[]
        for v,f,av,ar in NV:
            o=t+(b-t)*v;kw=Sk*s.wide*w;d_,g_=(av,ar) if dr else (ar,av);R.append(o+nn*math.hypot(f*cs,d_*sn)*kw);G.append(o-nn*math.hypot(f*cs,g_*sn)*kw)
        e=lambda a,b_:math.hypot(a*cs,b_*sn)*Sk*s.wide*w;ws=e(.192,.125);wb=e(.190+fl,.126+fl*.7);return dict(t=t,b=b,ws=ws,wb=wb,wm=e(.17,.11),l=np.linalg.norm(hp-ch),pts=G+[b+ax*.016*Sk]+R[::-1],G=G,R=R)
    def ombre_buste(s,c,D,T,col):
        t,b=D['t'],D['b'];Sk,ax,nn=T['Sk'],T['ax'],T['nn'];g=cairo.LinearGradient(*(t-nn*D['ws']),*(t+nn*D['ws']));g.add_color_stop_rgba(0,*lt(col,.3),.30);g.add_color_stop_rgba(.4,*col,0);c.set_source(g);c.paint();sh=math.sin(T['yaw'])
        R=D['R'];m=[q-nn*(.075+.035*math.sin(i*1.05))*Sk*(1-.35*abs(sh)) for i,q in enumerate(R)];c.move_to(*m[0]);[c.curve_to(*(m[i]+(m[i+1]-m[i])*.4),*(m[i]+(m[i+1]-m[i])*.6),*m[i+1]) for i in range(len(m)-1)];[c.line_to(*(q+nn*.1*Sk)) for q in R[::-1]];c.close_path();c.set_source_rgba(*dk(col,.55),.30);c.fill()
        q=t+ax*.015*Sk;c.save();c.translate(*q);c.scale(.215*Sk,.085*Sk);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*dk(col,.6),.30);c.fill()                       # ombre de la tete
    def plis_buste(s,p,T,D,col):
        Sk,ax,nn=T['Sk'],T['ax'],T['nn'];G,R=D['G'],D['R'];q=.01*Sk;l=lambda a,b,v:A2(a)*(1-v)+A2(b)*v
        pli(p,l(G[2],G[3],.2),l(G[3],R[3],.24)+ax*.03*Sk,-1.2*q,1.0*q,col,.45);pli(p,l(R[2],R[3],.2),l(R[3],G[3],.24)+ax*.03*Sk,1.2*q,1.0*q,col,.5);pli(p,G[5],l(G[4],R[4],.26)+ax*.05*Sk,1.*q,1.*q,col,.45);pli(p,R[5],l(R[4],G[4],.30)+ax*.03*Sk,-1.*q,1.*q,col,.5);pli(p,l(R[4],R[5],.3),l(R[4],G[4],.18),-.8*q,.8*q,col,.4)
    def cotes(s,p,T,D,col):
        """bande elastique du bas"""
        Sk,ax,nn=T['Sk'],T['ax'],T['nn'];c=p.c;G,R=D['G'],D['R'];a,b=G[6],R[6];dn=ax*.02*Sk;c.move_to(*(a-nn*.05*Sk));c.curve_to(*(a+(b-a)*.3+dn),*(a+(b-a)*.7+dn),*(b+nn*.05*Sk));c.line_to(*(b+nn*.05*Sk+ax*.1*Sk));c.line_to(*(a-nn*.05*Sk+ax*.1*Sk));c.close_path();c.set_source_rgba(*dk(col,.4),.30);c.fill_preserve();c.set_source_rgb(*p.ink);c.set_line_width(p.lw*.65);c.stroke()
        for i in range(1,12):o=a+(b-a)*i/12;y=dn*.75*math.sin(i/12*math.pi);c.move_to(*(o+y+ax*.012*Sk));c.line_to(*(o+y+ax*.034*Sk))
        c.set_source_rgba(*dk(col,.7),.6);c.set_line_width(p.lw*.4);c.stroke()
    def arm(s,p,T,sd):
        J,P,Sk=T['J'],T['P'],T['Sk'];a,e,w=[P(v) for v in J['a'+sd]];g=J['g'+sd];sg=1 if sd=='R' else -1;col=s.col;d=nz(w-e);n=np.array([-d[1],d[0]]);sh=g.get('hand','rest');c=p.c;W=s.wide**.5;q_=.01*Sk;pres=False
        # La manche et la paume sont ancrées au même poignet, y compris en raccourci.
        proche=T['scale'](J['a'+sd][2])
        if np.linalg.norm(w-e)<.035*proche:
            d=nz(w-a) if np.linalg.norm(w-a)>.012*Sk else T['ax']
            n=np.array([-d[1],d[0]])
        if 'angle' in g:ang=g['angle']
        elif 'dir' in g:
            r,u,_=T['rv'](J['H']@V(*g['dir']))
            ang=math.atan2(-u,r) if math.hypot(r,u)>.03 else math.atan2(d[1],d[0])
        else:ang=math.atan2(d[1],d[0])
        fl=g.get('flip',sg if T['back'] else -sg);crs=(e-a)[0]*(w-e)[1]-(e-a)[1]*(w-e)[0];pl=1-np.linalg.norm(a-w)/max(np.linalg.norm(a-e)+np.linalg.norm(e-w),1e-6);D=s.tor(T);devant=T.get('devant',True)
        if devant:                                                     # ombre du bras sur le buste
            c.save();p.path(D['pts'],True,True);c.clip();Q=courbe(a,e,w)+np.array([.022,.020])*Sk;trace(c,Q,False);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_width(.135*Sk);c.set_source_rgba(*dk(s.col,.65),.24);c.stroke();c.restore();c.new_path()
        def main(wr):
            motif=g.get('over')
            if motif and 'objet_monde' in g:
                # Une prise à deux mains exige deux poignets et une seule ancre d'objet.
                point=g['objet_monde']
                origine=c.get_matrix()
                def objet(c,r):
                    c.set_matrix(origine)
                    c.translate(*P(point))
                    c.rotate(g.get('objet_angle',ang))
                    c.scale(1,g.get('objet_flip',fl))
                    motif(c,.060*T['scale'](point)*1.12*1.02*g.get('objet_echelle',1.))
            else:
                objet=motif
            draw_hand(p,*w,ang,proche*g.get('big',1.12)*1.02,sh,fl,s.sk,objet,
                      wr,g.get('objet_echelle',1.),g.get('objet_flip'))
        if s.short:
            M=membre(p,courbe(a,e,w),[(0,.100),(.25,.094),(.47,.074),(.62,.088),(.80,.074),(1,.062)],s.sk,Sk,None,(True,True),.55,.3);main(.062*Sk)
            Q=courbe(a,e,w)[:11];m=membre(p,Q,[(0,.132*W),(.4,.140*W),(1,.146*W)],col,Sk,None,(True,False),.9,.6);b_=m['P'][-1];N=m['N'][-1];t=m['t'][-1];lw=m['w'][-1]
            if s.pattern=='bande' or s.top=='maillot':p.line([b_-N*lw*.92-t*.030*Sk,b_-t*.018*Sk,b_+N*lw*.92-t*.030*Sk],.022*Sk,s.tr,1)
            else:p.line([b_-N*lw*.95-t*.022*Sk,b_-t*.010*Sk,b_+N*lw*.95-t*.022*Sk],p.lw*.5,dk(col,.6),.7)
            pli(p,m['l'][7],m['P'][4],-1.*q_,.8*q_,col,.45);pli(p,m['r'][8],m['P'][6],1.*q_,.8*q_,col,.45)
        else:
            serre=s.top in('hoodie','pull','veste','maillot');membre(p,np.linspace(w-d*.05*Sk,w+d*.004*Sk,6),[(0,.070),(1,.064)],s.sk,Sk,None,(False,True),.4,0);pres=T['rv'](J['a'+sd][2]-J['a'+sd][1])[2]>.07*J['k'] or np.linalg.norm(w-e)<.10*Sk;f=w-d*(.040 if serre else .025)*Sk;am={'boubou':1.12,'costume':.96,'blazer':.98}.get(s.top,1.)*W
            ks=[(0,.138*W),(.20,.138*am),(.46,.122*am),(.60,.126*am),(.80,.132*am),(.92,.137*am),(1,.106*am)] if serre else [(0,.138*W),(.2,.136*am),(.47,.120*am),(.7,.120*am),(1,(.120 if s.top!='boubou' else .165)*am)]
            court=pres and np.linalg.norm(f-a)<.27*Sk;m=membre(p,courbe(a,e,f),ks,col,Sk,None,(True,court),1.,.8);l,r,Q,N,lw=m['l'],m['r'],m['P'],m['N'],m['w'];t=m['t'][-1]
            if serre and not court:                                                  # poignet elastique
                k=[f-t*.006*Sk+t*x*Sk for x in(0,.012,.026,.038)];k=membre(p,np.array(k),[(0,.104),(1,.092)],mixc(col,dk(col,.5),.22),Sk,None,(False,False),.6,0);[p.line([k['P'][0]+k['N'][0]*o*.05*Sk+t*.006*Sk,k['P'][-1]+k['N'][-1]*o*.045*Sk-t*.004*Sk],p.lw*.38,dk(col,.7),.6,False) for o in(-.6,-.2,.2,.6)];pli(p,l[23],Q[21],-1.*q_,.8*q_,col,.5);pli(p,r[22],Q[20],1.*q_,.8*q_,col,.5)
            elif s.top in('costume','manteau','blazer') and not court:
                p.line([l[-1],Q[-1]+t*.01*Sk,r[-1]],.018*Sk,(1,1,1) if s.cou!='roule' else s.inn,1);b_=l if l[-1][0]>r[-1][0] else r;[p.ell(*(b_[-1]+(Q[-1]-b_[-1])*.22-t*(.022+.026*i)*Sk),.0085*Sk,.0085*Sk,OR_,.45) for i in(0,1)]          # boutons de manchette
            elif s.top in ('boubou','pyjama'):p.line([l[-1]-t*.03*Sk,Q[-1]-t*.016*Sk,r[-1]-t*.03*Sk],.018*Sk,s.tr,1)
            if pl>.015:                                                # plis du coude, du cote interieur
                ins=1 if np.dot(nz(a-e)+nz(w-e),N[12])>0 else -1;E=l if ins>0 else r
                for i,j,z in((10,10,1),(12,12,.2),(14,14,-1)):pli(p,E[i],Q[j]+N[j]*ins*lw[j]*(-.05 if i==12 else .15),.7*q_*z*ins,(1.1 if i==12 else .9)*q_,col,.65)
            else:pli(p,r[11],Q[12]-N[12]*lw[12]*.1,.7*q_,.8*q_,col,.45);pli(p,l[13],Q[14]+N[14]*lw[14]*.2,-.7*q_,.7*q_,col,.4)

        # l'epaule se fond dans le buste : aucun trait entre les deux en haut du bras
        if devant and np.linalg.norm(w-a)>(.36 if pres else .23)*Sk:
            c.save();p.path(D['pts'],True,True);c.clip();u=nz(e-a)
            if T.get('tete'):c.new_path();c.rectangle(-9e3,-9e3,2e4,2e4);c.new_sub_path();c.arc(*T['hc'],T['HR']+p.lw*.5,0,7);c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD);c.clip();c.set_fill_rule(cairo.FILL_RULE_WINDING)
            if s.top in('veste','costume','manteau','blazer') and not T['back']:                     # ne pas recouvrir la chemise
                nn,ax=T['nn'],T['ax'];m=D['t']+nn*math.sin(T['yaw'])*.13*Sk*s.wide;h=1 if (a-m)@nn>0 else -1;A=m+nn*h*(.176 if s.top in('costume','blazer') else .100)*Sk;B=A+ax*.3*Sk-nn*h*(.05 if s.top in('costume','blazer') else .008)*Sk;A=A-ax*.2*Sk;c.new_path();c.move_to(*A);c.line_to(*B);c.line_to(*(B+nn*h*2*Sk));c.line_to(*(A+nn*h*2*Sk));c.close_path();c.clip()
            o=a+u*.004*Sk;R=.092*Sk*W;gr=cairo.RadialGradient(*o,R*.96,*o,R*1.10);gr.add_color_stop_rgba(0,*col,1);gr.add_color_stop_rgba(1,*col,0);c.set_source(gr);c.arc(*o,R*1.12,0,7);c.fill();c.restore();c.new_path()
            dedans=np.array([-u[1],u[0]]);dedans=dedans if (T['ch']-a)@dedans>0 else -dedans
        if 'montre' in s.acc and sd=='L' and np.linalg.norm(w-e)>.050*Sk:q=w-d*min(.060*Sk,.57*np.linalg.norm(w-e));p.line([q-n*.040*Sk,q+n*.040*Sk],.030*Sk+p.lw,p.ink,1,False);p.line([q-n*.040*Sk,q+n*.040*Sk],.030*Sk,OR_,1,False);p.ell(*q,.027*Sk,.027*Sk,OR_,.7);p.ell(*q,.017*Sk,.017*Sk,(.99,.98,.94),.4)
        if 'bracelets' in s.acc:[p.line([w-d*(.02+.022*i)*Sk-n*.036*Sk,w-d*(.02+.022*i)*Sk+n*.036*Sk],.013*Sk,hx(('#ffcf3a','#e5383b','#ffcf3a')[i]),1,False) for i in range(3)]
        if not s.short:main(0.)
        g_=g.get('after');g_ and g_(p,w,ang,Sk)
    def oreilles(s,p,T):
        """oreilles des seconds roles (le heros garde sa tete ronde)"""
        R,(x,y)=T['HR'],T['hc']
        if 'boucles' in s.acc:                                          # boucles d'oreilles en or
            for sg in(-1,1):
                r,u,d=T['rv'](T['rx'](sg*1.50,-.36))
                if -.75<d<.45:h=1 if r>0 else -1;X,Y=x+r*R*1.07,y-u*R;p.ell(X,Y+.04*R,.045*R,.045*R,OR_,.6);p.ell(X,Y+.15*R,.058*R,.075*R,OR_,.7);p.ell(X-.015*R,Y+.13*R,.018*R,.024*R,(1,.97,.85),0)
        if s.hair in('meche','couettes','bob','long','afro',None) or s.chapeau in('casque','bonnet','turban'):return
        for sg in(-1,1):
            r,u,d=T['rv'](T['rx'](sg*1.52,-.10))
            if d>.35 or d<-.75:continue
            X,Y=x+r*R*1.03,y-u*R;h=1 if r>0 else -1;p.ell(X,Y,.115*R,.165*R,s.sk,1.,.18*h);p.line([(X+h*.03*R,Y-.08*R),(X+h*.055*R,Y-.01*R),(X-h*.0*R,Y+.05*R)],p.lw*.55,dk(s.sk,.6),.8)
