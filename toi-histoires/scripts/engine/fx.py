"""Drawn effects over the picture: streaks, sparks, ink impact frames, chalk drawings, motion blur."""
import numpy as np,cv2,cairo,math
def ctx(W,H,k=1.):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H);c=cairo.Context(s);c.scale(W/1920,W/1920);c.set_line_cap(cairo.LINE_CAP_ROUND);c.set_line_join(cairo.LINE_JOIN_ROUND);return s,c
def over(im,s,a=1.,add=False,blur=0):
    H,W=im.shape[:2];q=np.ndarray((H,W,4),np.uint8,s.get_data()).astype('f4')
    if blur:q=cv2.GaussianBlur(q,(0,0),blur*W/1920)
    al=q[...,3:]*(a/255);col=q[...,2::-1]*a;o=im.astype('f4');o=o+col if add else o*(1-al)+col;return np.clip(o,0,255).astype(np.uint8)
def taper(c,pts,w,col,a=1.):
    """brush stroke, thick in the middle"""
    p=np.asarray(pts,float);t=np.gradient(p,axis=0);n=np.stack([-t[:,1],t[:,0]],1);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;u=np.linspace(0,1,len(p));k=(np.sin(np.pi*u**.7)*w/2)[:,None];q=np.r_[p+n*k,(p-n*k)[::-1]];c.move_to(*q[0]);[c.line_to(*v) for v in q[1:]];c.close_path();c.set_source_rgba(*col,a);c.fill()
def streaks(im,cx,cy,dx,dy,n,seed,ln=(300,1100),sp=260,col=(1,.97,.9),a=.8,w=5,curve=.12):
    H,W=im.shape[:2];s,c=ctx(W,H);r=np.random.default_rng(seed);d=np.array([dx,dy],float);d/=np.linalg.norm(d);nn=np.array([-d[1],d[0]])
    for _ in range(n):
        o=np.array([cx,cy])+nn*r.normal()*sp+d*r.uniform(-120,60);L=r.uniform(*ln);u=np.linspace(0,1,14)[:,None];b=r.normal()*curve*L;taper(c,o+d*u*L+nn*(b*u*u),w*r.uniform(.3,1.2),col,a*r.uniform(.35,1))
    return over(im,s)
def spark(c,x,y,r,a=1.,rot=0.,col=(1,1,.94)):
    for k,(L,w) in enumerate(((1,.10),(1,.10),(.5,.07),(.5,.07))):
        th=rot+k*math.pi/2+(math.pi/4 if k>1 else 0);d=np.array([math.cos(th),math.sin(th)])*r*L;n=np.array([-d[1],d[0]])/np.linalg.norm(d)*r*w;c.move_to(x+d[0],y+d[1]);c.line_to(x+n[0],y+n[1]);c.line_to(x-d[0],y-d[1]);c.line_to(x-n[0],y-n[1]);c.close_path();c.set_source_rgba(*col,a);c.fill()
def sparkle(im,x,y,r,a=1.,rot=0.,glow=(1.,.82,.35)):
    H,W=im.shape[:2]
    if a<=.01:return im
    s,c=ctx(W,H);g=cairo.RadialGradient(x,y,0,x,y,r*1.3);g.add_color_stop_rgba(0,*glow,.75*a);g.add_color_stop_rgba(1,*glow,0);c.set_source(g);c.arc(x,y,r*1.3,0,7);c.fill();spark(c,x,y,r,a,rot);return over(im,s)
def burst(c,x,y,n,seed,r0,r1,w,col,jag=.35):
    r=np.random.default_rng(seed);a=np.sort(r.uniform(0,2*np.pi,n))
    for t in a:
        q0=r0*r.uniform(.6,1.5);q1=r1*r.uniform(.5,1.1);ww=w*r.uniform(.2,1.5);d=np.array([math.cos(t),math.sin(t)]);m=np.array([-d[1],d[0]]);p=np.array([x,y]);k=r.uniform(-jag,jag)*ww
        c.move_to(*(p+d*q0));c.line_to(*(p+d*q1+m*ww));c.line_to(*(p+d*(q1*1.02)+m*k));c.line_to(*(p+d*q1-m*ww));c.close_path();c.set_source_rgb(*col);c.fill()
CREAM=(.945,.890,.745);NAVY=(.105,.095,.185);RUST=(.78,.20,.12)
def impact(W,H,masks,x,y,seed,inv=False,extra=None):
    """two-colour ink frame. masks: list of (mask 0..1 float, 'hero'|'other')"""
    bg,fg=(NAVY,CREAM) if inv else (CREAM,NAVY);s,c=ctx(W,H);c.set_source_rgb(*bg);c.paint();burst(c,x,y,70,seed,150,1500,34,fg);burst(c,x,y,26,seed+5,60,900,60,RUST if not inv else CREAM)
    im=np.ndarray((H,W,4),np.uint8,s.get_data())[...,2::-1].astype('f4').copy()
    for m,k in masks:
        col=np.array(CREAM if (k=='hero')!=inv else NAVY)*255;ed=np.array(NAVY if (k=='hero')!=inv else CREAM)*255;q=max(3,int(W/1920*13));dil=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q)));im=im*(1-dil[...,None])+ed*dil[...,None];im=im*(1-m[...,None])+col*m[...,None]
    im=im.clip(0,255).astype(np.uint8);s,c=ctx(W,H)
    burst(c,x,y,13,seed+9,0,190,26,CREAM if not inv else RUST);burst(c,x,y,11,seed+11,0,95,20,NAVY)
    return over(im,s)
def choc(im,x,y,t,seed=1):
    """le grand choc de l'histoire : t = secondes depuis le contact. Negatif, puis encre noir et blanc avec rayons, puis l'image revient. x,y viennent de s.px(point)"""
    if t<0 or t>=.42:return im
    if t<.08:return 255-im
    if t>=.34:return flash(im,1-(t-.34)/.08)
    H,W=im.shape[:2];k=W/1920;g=cv2.GaussianBlur(cv2.cvtColor(im,cv2.COLOR_RGB2GRAY),(0,0),max(1.,2.2*k));m=(g>np.percentile(g,46)).astype('f4');m=cv2.GaussianBlur(m,(0,0),max(.6,.9*k))[...,None]
    o=(np.array(NAVY)*255*(1-m)+np.array((1.,.98,.93))*255*m).astype(np.uint8);s,c=ctx(W,H);burst(c,x,y,64,seed+int(t*30)//2,430,1700,30,NAVY);burst(c,x,y,30,seed+7+int(t*30)//2,760,1900,24,(1.,.98,.93));return over(o,s)
def lineblur(im,ang,n):
    n=int(n)
    if n<3:return im
    n|=1;K=np.zeros((n,n),'f4');c=n//2;cv2.line(K,(int(round(c-math.cos(ang)*c)),int(round(c-math.sin(ang)*c))),(int(round(c+math.cos(ang)*c)),int(round(c+math.sin(ang)*c))),1.,1);K/=K.sum();return cv2.filter2D(im,-1,K,borderType=cv2.BORDER_REFLECT)
def zoomblur(im,x,y,k,n=9):
    if k<.004:return im
    H,W=im.shape[:2];o=np.zeros(im.shape,'f4')
    for i in range(n):s=1+k*(i/(n-1)-.5)*2;M=np.float32([[s,0,x*(1-s)],[0,s,y*(1-s)]]);o+=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype('f4')
    return (o/n).astype(np.uint8)
def bgblur(im,dep,ang,n,near,far):
    """blur only what is further than near"""
    H,W=im.shape[:2];z=1/np.maximum(dep,1e-4);m=np.clip((z-near)/(far-near),0,1).astype('f4');m=cv2.erode(m,np.ones((3,3)));h,w=H//2,W//2;q=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype('f4');mm=cv2.resize(m,(w,h));a=lineblur(q*mm[...,None],ang,n/2);b=lineblur(mm,ang,n/2);bl=cv2.resize(a/np.maximum(b,.02)[...,None],(W,H));return np.clip(im*(1-m[...,None])+bl*m[...,None],0,255).astype(np.uint8)
def chalk(c,strokes,prog,seed=0,w=6.,col=(.97,.95,.88),dust=None):
    """strokes drawn one after another as prog goes 0..1; hand wobble boils on threes"""
    r=np.random.default_rng(seed);L=[np.linalg.norm(np.diff(np.asarray(p,float),axis=0),axis=1).sum() for p in strokes];T=sum(L);done=prog*T
    for p,l in zip(strokes,L):
        if done<=0:break
        p=np.asarray(p,float);seg=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];n=max(3,int(l/9));e=min(l,done);u=np.linspace(0,e,max(2,int(n*e/l)));q=np.stack([np.interp(u,seg,p[:,0]),np.interp(u,seg,p[:,1])],1);q+=r.normal(size=q.shape)*.75;done-=l
        for ww,a in((w*1.9,.10),(w,.90)):
            c.set_source_rgba(*col,a);c.set_line_width(ww);c.move_to(*q[0]);[c.line_to(*v) for v in q[1:]];c.stroke()
        for v in q[::2]:       # grain bites out of the line, and dust falls
            if r.random()<.30:c.arc(v[0]+r.normal()*w*1.3,v[1]+r.normal()*w*1.3+r.exponential(5),r.uniform(.5,1.8),0,7);c.set_source_rgba(*col,r.uniform(.2,.7));c.fill()
        if done<=0 and prog<1:
            for _ in range(10):c.arc(q[-1][0]+r.normal()*13,q[-1][1]+r.normal()*13+4,r.uniform(.8,2.6),0,7);c.set_source_rgba(*col,r.uniform(.3,.9));c.fill()
def circle(x,y,r,a0=-1.6,sq=1.,n=40):a=np.linspace(a0,a0+2*np.pi+.12,n);return np.stack([x+np.cos(a)*r,y+np.sin(a)*r*sq],1)
def smooth(p,n=30):
    p=np.asarray(p,float);u=np.linspace(0,len(p)-1,n);i=np.clip(u.astype(int),0,len(p)-2);f=(u-i)[:,None];g=np.gradient(p,axis=0);return (2*f**3-3*f**2+1)*p[i]+(f**3-2*f**2+f)*g[i]+(-2*f**3+3*f**2)*p[i+1]+(f**3-f**2)*g[i+1]
def pop(im,x,y,t,r=260,seed=1,col=(1,.95,.55),n=14):
    """cartoon pop: a ring of short bold strokes flying out, t = seconds after it"""
    if not 0<=t<.30:return im
    H,W=im.shape[:2];s,c=ctx(W,H);k=1-(1-t/.30)**3;R=np.random.default_rng(seed)
    for i in range(n):
        a=i/n*2*math.pi+R.uniform(-.08,.08);r0=r*(1.02+.55*k);r1=r0+r*(.42*(1-k)+.04)*R.uniform(.7,1.2);d=np.array([math.cos(a),math.sin(a)]);p,q=np.array([x,y])+d*r0,np.array([x,y])+d*r1
        for w,co in((20*(1-k)+8,(.135,.02,.40)),(11*(1-k)+2.5,col)):c.move_to(*p);c.line_to(*q);c.set_line_width(w);c.set_source_rgb(*co);c.stroke()
    return over(im,s)
def speedlines(im,x,y,a=.6,seed=1,n=60,r0=520,col=(1,1,1)):
    """lines rushing toward a point, for shocks and fast zooms"""
    H,W=im.shape[:2];s,c=ctx(W,H);R=np.random.default_rng(seed)
    for i in range(n):th=R.uniform(0,6.283);q=r0*R.uniform(1.,1.5);w=R.uniform(.004,.018);d=lambda t,r:(x+math.cos(t)*r,y+math.sin(t)*r*.72);c.move_to(*d(th,q));c.line_to(*d(th-w,1900));c.line_to(*d(th+w,1900));c.close_path();c.set_source_rgba(*col,a*R.uniform(.4,1.));c.fill()
    return over(im,s)
def whip(im,k,ang=0.,amount=.12):
    """smear for a whip pan; k 0..1 through the move"""
    return lineblur(im,ang,im.shape[1]*amount*math.sin(math.pi*min(max(k,0.),1.)))
def flash(im,k):return cv2.addWeighted(im,1-.55*k,np.full_like(im,255),.55*k,0) if k>.01 else im
def big_text(im,x,y,text,size=200,col=(1,.80,.12),rot=-.06):
    """bold number or one word drawn as part of a graphic (a stopwatch, a price tag). Not for captions."""
    H,W=im.shape[:2];s,c=ctx(W,H);c.select_font_face('sans-serif',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD);c.set_font_size(size);e=c.text_extents(text);c.translate(x,y);c.rotate(rot);c.move_to(-e.x_advance/2,size*.35);c.text_path(text);c.set_source_rgb(.135,.02,.40);c.set_line_width(size*.16);c.stroke_preserve();c.set_source_rgb(*col);c.fill();return over(im,s)

def etiquette(im,x,y,texte,k=1.,col='#241a4a',encre=(1,1,1),t=9.,sens=0):
    """petit compteur qui flotte au-dessus d'une tete (taille, note, argent, jours...). x,y : bas du compteur (s.px). t : secondes depuis le dernier changement (il rebondit)"""
    H,W=im.shape[:2];s,c=ctx(W,H);z=1+.28*math.exp(-7*max(t,0))*math.cos(t*20)*(t<1);T=46*k*z;c.select_font_face('sans-serif',0,1);c.set_font_size(T);e=c.text_extents(texte);w,h=e.x_advance+T*.85,T*1.42;X,Y,r=x-w/2,y-h,h*.34;C=[int(col[i:i+2],16)/255 for i in(1,3,5)]
    def boite(o):a,b,ww,hh,q=X-o,Y-o,w+2*o,h+2*o,r+o;c.new_path();c.arc(a+q,b+q,q,math.pi,1.5*math.pi);c.arc(a+ww-q,b+q,q,1.5*math.pi,0);c.arc(a+ww-q,b+hh-q,q,0,.5*math.pi);c.arc(a+q,b+hh-q,q,.5*math.pi,math.pi);c.close_path()
    c.save();c.translate(0,T*.10);boite(T*.09);c.set_source_rgba(0,0,0,.28);c.fill();c.restore();boite(T*.09);c.set_source_rgb(1,1,1);c.fill();boite(0);c.set_source_rgb(*C);c.fill();c.move_to(X+(w-e.x_advance)/2,Y+h/2+T*.36);c.set_source_rgb(*encre);c.show_text(texte);return over(im,s)
def carton(im,titre,sous='',t=0.,T=1.6):
    """carte de lieu ou de temps en haut a gauche : 'LUNDI 8 H' / 'la cuisine'. Glisse, reste, repart"""
    if not 0<=t<T:return im
    H,W=im.shape[:2];s,c=ctx(W,H);k=1-(1-min(t/.22,1))**3;k*=1-max(0,min((t-T+.18)/.18,1))**2;c.select_font_face('sans-serif',0,1);c.set_font_size(54);w=c.text_extents(titre).x_advance;c.set_font_size(36);w=max(w,c.text_extents(sous).x_advance)+64;h=132 if sous else 88;c.translate(56-(1-k)*(w+80),52);c.rectangle(7,8,w,h);c.set_source_rgba(0,0,0,.30);c.fill();c.rectangle(0,0,w,h);c.set_source_rgb(.99,.96,.90);c.fill();c.rectangle(0,0,12,h);c.set_source_rgb(1.,.55,.10);c.fill();c.set_source_rgb(.10,.05,.22);c.set_font_size(54);c.move_to(38,64);c.show_text(titre);c.set_font_size(36);c.move_to(38,110);c.show_text(sous);return over(im,s)
def pouvoir(im,k=1.,col=(.25,.55,1.),x=None,y=None):
    """le signe visuel du pouvoir : le monde prend une couleur, une lumière part de (x,y). k 0..1. Garde la MÊME couleur dans toute l'histoire"""
    if k<=.01:return im
    H,W=im.shape[:2];f=im.astype('f4');g=f@np.array([.30,.59,.11],'f4');c=np.array(col,'f4');t=g[...,None]*(.35+c*.95);o=f*(1-.62*k)+t*.62*k
    if x is not None:yy,xx=np.mgrid[0:H,0:W].astype('f4');d=np.hypot(xx-x*W/1920,yy-y*W/1920)/(W*.42);o+=(np.exp(-d*d*3)*70*k)[...,None]*(.4+c*.6)
    return np.clip(o,0,255).astype(np.uint8)
def souvenir(im,k=1.):
    """un souvenir : couleurs pâles et dorées, bords clairs et doux"""
    H,W=im.shape[:2];f=im.astype('f4');g=(f@np.array([.30,.59,.11],'f4'))[...,None];o=(f*.42+g*.58)*np.array([1.08,.98,.80],'f4')+10;yy,xx=np.mgrid[0:H,0:W].astype('f4');v=np.clip((np.hypot((xx/W-.5)*1.05,(yy/H-.5)*1.05)-.38)/.30,0,1)[...,None];b=cv2.GaussianBlur(o,(0,0),W/160);o=(o*(1-v)+b*v)*(1-.55*v)+np.array([255,244,216],'f4')*.55*v;return np.clip(f*(1-k)+o*k,0,255).astype(np.uint8)
