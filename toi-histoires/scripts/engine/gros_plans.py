"""Très gros plans dessinés, dans le vrai lieu rendu flou : une montre en or, un téléphone, une carte. Une main, un objet, une seule information.
Chaque appel rend une image finie : return s.montre('salon','toi',t,T,W,H,texte='10')"""
import math,cairo,numpy as np,cv2
from .toon import Pen,draw_hand,hx,lt,dk,mixc,INK
from .moves import E3,out,back
from . import fx as FX
OR=(.90,.68,.22);OR2=(1.,.88,.52);OR3=(.62,.40,.10);NUIT=(.07,.08,.16);CREME=(.99,.965,.90)
def rr(c,x,y,w,h,r):c.new_path();c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.arc(x+w-r,y+r,r,1.5*math.pi,0);c.arc(x+w-r,y+h-r,r,0,.5*math.pi);c.arc(x+r,y+h-r,r,.5*math.pi,math.pi);c.close_path()
def fo(c,col,lw=9,g=None):
    """remplit puis trace le contour d'encre"""
    c.set_source(g) if g is not None else c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
def metal(x0,y0,x1,y1):
    g=cairo.LinearGradient(x0,y0,x1,y1);[g.add_color_stop_rgb(q,*v) for q,v in((0,OR2),(.22,OR),(.45,OR3),(.60,OR),(.78,OR2),(1,OR3))];return g
def mot(c,t,x,y,T,col,gras=1,larg=None,cale='c'):
    c.select_font_face('sans-serif',0,gras);c.set_font_size(T);e=c.text_extents(t)
    if larg and e.x_advance>larg:T*=larg/e.x_advance;c.set_font_size(T);e=c.text_extents(t)
    c.move_to(x-(e.x_advance/2 if cale=='c' else 0),y+T*.36);c.set_source_rgb(*col);c.show_text(t);return T
def coupe(c,t,T,larg):
    c.select_font_face('sans-serif',0,1);c.set_font_size(T);L=[''];
    for w in t.split():
        q=(L[-1]+' '+w).strip()
        if c.text_extents(q).x_advance>larg and L[-1]:L.append(w)
        else:L[-1]=q
    return L
class GrosPlans:
    def _fond(s,place,light,W,H,cam=None):
        """le lieu, sans personne, très flou"""
        k=(place,str(light),W,H,str(cam))
        if s.cache.get('fond_k')!=k:
            w,h=W//2//2*2,H//2//2*2;im=s.scene(place,cam or ((0,-3.2,1.55),(0,1.5,1.35),46),light,[],W=w,H=h);im=cv2.GaussianBlur(im,(0,0),w/52);im=np.clip(im.astype('f4')*np.array([1.06,.99,.92],'f4')*.92,0,255).astype(np.uint8);s.cache['fond']=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC);s.cache['fond_k']=k
        s.tetes=[];return s.cache['fond'].copy()
    def _toile(s,W,H,t,T,avance=.07,penche=-.05):
        """feuille transparente en 1920 x 1080 ; elle grossit doucement pendant le plan"""
        p=Pen(W,H,9);c=p.c;z=1+avance*E3(t/max(T,.01));c.scale(W/1920,H/1080);c.translate(960,540);c.rotate(penche);c.scale(z,z);c.translate(-960,-540);return p,c
    def _pose(s,im,p):
        A=p.array().astype('f4');b=cv2.GaussianBlur(A[...,3],(0,0),im.shape[1]/70);b=cv2.warpAffine(b,np.float32([[1,0,im.shape[1]//110],[0,1,im.shape[0]//45]]),(b.shape[1],b.shape[0]))/255;im=im.astype('f4')*(1-.34*b[...,None])           # ombre douce sous l'objet
        return np.clip(im*(1-A[...,3:]/255)+A[...,2::-1],0,255).astype(np.uint8)
    def _manche(s,c,P,x0,x1,y0,y1):
        """bras horizontal qui entre par la gauche : manche, manchette de chemise, boutons dorés"""
        col=P.sk if P.short else P.col;c.new_path();c.move_to(x0,y0-46);c.curve_to(x0+(x1-x0)*.5,y0-30,x1-60,y0-14,x1,y0);c.curve_to(x1+20,y0+(y1-y0)*.3,x1+20,y0+(y1-y0)*.7,x1,y1);c.curve_to(x1-60,y1+18,x0+(x1-x0)*.5,y1+44,x0,y1+60);c.close_path();q=c.copy_path()
        if not P.short:
            u=x1+44;c.new_path();c.move_to(x1-30,y0+8);c.line_to(u,y0+18);c.curve_to(u+16,y0+90,u+16,y1-90,u,y1-16);c.line_to(x1-30,y1-6);c.close_path();fo(c,P.inn if P.cou=='roule' else (1,1,1))
        c.new_path();c.append_path(q);fo(c,col);c.save();c.append_path(q);c.clip();c.rectangle(x0,y0+(y1-y0)*.66,x1-x0+60,500);c.set_source_rgba(*dk(col,.55),.32);c.fill();c.rectangle(x0,y0+36,x1-x0-60,34);c.set_source_rgba(*lt(col,.6),.40);c.fill()
        for i in range(3):c.move_to(x1-150-i*150,y0-20);c.curve_to(x1-190-i*150,y0+90,x1-170-i*150,y1-120,x1-120-i*150,y1+30);c.set_source_rgba(*dk(col,.6),.35);c.set_line_width(7);c.stroke()
        c.restore()
        if not P.short:
            for i in range(3):c.new_path();c.arc(x1-52-i*66,y1-62,21,0,7);fo(c,OR,6,metal(x1-75-i*66,y1-84,x1-30-i*66,y1-40))
    def _doigt(s,p,P,x,y,t,t0,ang=-2.25,S=3000):
        """un index vient toucher (x,y) à l'instant t0, puis se retire"""
        k=1-out((t-t0+.20)/.20) if t<t0 else .62*out((t-t0-.12)/.26);d=np.array([math.cos(ang),math.sin(ang)]);lon=2.62*.060*S;q=np.array([x,y])-d*(lon+k*620);c=p.c;lw=p.lw;p.lw=9
        for w,co in((196,INK),(180,P.sk)):c.new_path();c.move_to(*(q-d*20));c.line_to(*(q-d*700));c.set_line_width(w);c.set_source_rgb(*co);c.stroke()
        draw_hand(p,*q,ang,S,'point',-1,P.sk)
        if not P.short:
            for w,co in((330,INK),(312,P.col)):c.new_path();c.set_line_cap(cairo.LINE_CAP_BUTT);c.move_to(*(q-d*150));c.line_to(*(q-d*900));c.set_line_width(w);c.set_source_rgb(*co);c.stroke()
            c.new_path();c.move_to(*(q-d*150));c.line_to(*(q-d*176));c.set_line_width(330);c.set_source_rgb(*INK);c.stroke();c.new_path();c.move_to(*(q-d*142));c.line_to(*(q-d*166));c.set_line_width(300);c.set_source_rgb(*((1,1,1) if P.cou!='roule' else P.inn));c.stroke();c.set_line_cap(cairo.LINE_CAP_ROUND)
        p.lw=lw
    def montre(s,place,nom,t,T,W,H,texte=None,sous='',doigt=None,apres=None,heure=(10,9),light='maison_jour',cam=None,alerte=False):
        """la montre en or de `nom`. texte : grand nombre sur le cadran (sinon des aiguilles, heure=(h,min)) ; doigt : seconde où un index la touche ; apres : le texte qui remplace alors le premier ; alerte : cadran rouge"""
        im=s._fond(place,light,W,H,cam);P=s.T[nom];p,c=s._toile(W,H,t,T);cx,cy,R=985,535,262;touche=doigt is not None and t>=doigt
        p.lw=9;draw_hand(p,1395,545,.05,3300,'rest',1,P.sk,None,338);c.new_path();c.move_to(560,352);c.curve_to(860,372,1100,372,1350,384);c.line_to(1350,706);c.curve_to(1100,714,860,716,560,738);c.close_path();c.set_source_rgb(*P.sk);c.fill()
        for y0,y1,y2 in((352,372,382),(738,714,708)):c.move_to(560,y0);c.curve_to(860,y1,1100,y1,1345,y2);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
        g=cairo.LinearGradient(0,350,0,740);g.add_color_stop_rgba(.55,*dk(P.sk,.3),0);g.add_color_stop_rgba(1,*dk(P.sk,.4),.42);c.rectangle(560,372,680,336);c.set_source(g);c.fill()
        s._manche(c,P,-260,600,330,760)
        rr(c,cx+R-14,cy-34,58,68,14);fo(c,OR,8,metal(0,cy-34,0,cy+34));c.new_path();c.arc(cx,cy,R,0,7);fo(c,OR,11,metal(cx-R*.7,cy-R*.7,cx+R*.7,cy+R*.7));c.new_path();c.arc(cx,cy,R*.83,0,7);co=(.72,.07,.13) if alerte else NUIT;g=cairo.RadialGradient(cx-60,cy-90,20,cx,cy,R*.9);g.add_color_stop_rgb(0,*lt(co,.28));g.add_color_stop_rgb(1,*co);fo(c,co,8,g)
        for i in range(60 if texte is None else 12):
            q=i/(60 if texte is None else 12)*2*math.pi;b=texte is not None or i%5==0;r0=R*(.68 if b else .75);c.move_to(cx+math.sin(q)*r0,cy-math.cos(q)*r0);c.line_to(cx+math.sin(q)*R*.78,cy-math.cos(q)*R*.78);c.set_line_width(9 if b else 3);c.set_source_rgb(*(OR2 if b else (.8,.8,.88)));c.stroke()
        if texte is not None:
            v=apres if touche and apres is not None else texte;z=1+.20*math.exp(-9*(t-doigt))*math.cos((t-doigt)*22) if touche else 1;mot(c,str(v),cx,cy-(18 if sous else 0),200*z,CREME,larg=R*1.22)
            if sous:mot(c,sous,cx,cy+104,44,OR2,larg=R*.95)
        else:
            h,m=heure;m=m+t/60
            for a,l,w,co in(((h%12+m/60)/12,.40,20,CREME),(m/60,.60,14,CREME),(((t*1.)//.2*.2)%60/60,.66,6,(.95,.25,.2))):a*=2*math.pi;c.move_to(cx-math.sin(a)*22,cy+math.cos(a)*22);c.line_to(cx+math.sin(a)*R*l,cy-math.cos(a)*R*l);c.set_line_width(w);c.set_source_rgb(*co);c.stroke()
            c.new_path();c.arc(cx,cy,17,0,7);c.set_source_rgb(*OR);c.fill()
        c.save();c.arc(cx,cy,R*.83,0,7);c.clip();c.move_to(cx-R*.75,cy-R*.1);c.line_to(cx-R*.05,cy-R);c.line_to(cx+R*.18,cy-R);c.line_to(cx-R*.75,cy+R*.22);c.close_path();c.set_source_rgba(1,1,1,.13);c.fill();c.restore();c.new_path()
        if doigt is not None:s._doigt(p,P,cx+120,cy+170,t,doigt)
        im=s._pose(im,p)
        if touche:im=FX.pop(im,cx,cy,t-doigt,430)
        return im
    def ecran(s,place,nom,t,T,W,H,contact='',messages=(),bouton=None,doigt=None,apres=None,heure='8:00',light='maison_jour',cam=None):
        """le téléphone tenu par `nom`. messages=[(seconde,'lui' ou 'moi','texte')], OU bouton='ACTIVER' : grand bouton d'une application inventée, touché à la seconde `doigt`, qui devient `apres`"""
        im=s._fond(place,light,W,H,cam);P=s.T[nom];p,c=s._toile(W,H,t,T,.06,-.06);p.lw=9;X,Y,w,h=640,60,640,1120;touche=doigt is not None and t>=doigt
        for i in range(4):                                                                 # doigts derriere, a droite
            y=430+i*128
            for q,co in((118,INK),(100,P.sk)):c.new_path();c.move_to(X+w-60,y+20);c.line_to(X+w+54,y);c.set_line_width(q);c.set_source_rgb(*co);c.stroke()
        rr(c,X,Y,w,h,92);fo(c,OR,12,metal(X,Y,X+w,Y+h*.6));rr(c,X+20,Y+20,w-40,h-40,76);c.set_source_rgb(.05,.05,.09);c.fill();rr(c,X+34,Y+34,w-68,h-68,64);g=cairo.LinearGradient(0,Y,0,Y+h);g.add_color_stop_rgb(0,*((.10,.12,.27) if bouton else (.97,.96,.94)));g.add_color_stop_rgb(1,*((.30,.12,.36) if bouton else (.90,.88,.90)));c.set_source(g);c.fill();c.save();rr(c,X+34,Y+34,w-68,h-68,64);c.clip()
        if bouton is None:
            c.rectangle(X,Y,w,196);c.set_source_rgb(*NUIT);c.fill();mot(c,heure,X+120,Y+66,30,(1,1,1));c.new_path();c.arc(X+122,Y+136,38,0,7);c.set_source(metal(X+84,Y+98,X+160,Y+174));c.fill();mot(c,(contact or '?')[0],X+122,Y+136,46,NUIT);mot(c,contact,X+182,Y+136,46,CREME,larg=w-270,cale='g');y=Y+250
            for t0,de,tx in messages:
                L=coupe(c,tx,50,w-190);bw=max(c.text_extents(q).x_advance for q in L)+64;bh=len(L)*62+40
                if t<t0:
                    if t>t0-.45:rr(c,X+62,y,150,84,40);c.set_source_rgb(1,1,1);c.fill();[(c.arc(X+100+i*36,y+42-7*math.sin((t-t0)*14+i),10,0,7),c.set_source_rgb(.6,.6,.68),c.fill()) for i in range(3)]
                    break
                z=back((t-t0)/.22,1.6);m=de=='moi';bx=X+w-62-bw if m else X+62;c.save();c.translate(bx+(bw if m else 0),y+bh);c.scale(z,z);c.translate(-(bx+(bw if m else 0)),-(y+bh));rr(c,bx,y,bw,bh,34);c.set_source_rgb(*((.12,.42,.92) if m else (1,1,1)));c.fill_preserve();c.set_source_rgba(*INK,.20);c.set_line_width(4);c.stroke();[mot(c,q,bx+32,y+51+i*62,50,(1,1,1) if m else (.09,.06,.18),cale='g') for i,q in enumerate(L)];c.restore();y+=bh+26
        else:
            mot(c,contact,X+w/2,Y+170,58,OR2,larg=w-130);z=.93 if doigt is not None and abs(t-doigt)<.07 else 1;bx,by,br=X+w/2,Y+530,196*z;co=(.10,.60,.34) if touche else (.80,.10,.16);c.new_path();c.arc(bx,by,br+26,0,7);c.set_source(metal(bx-br,by-br,bx+br,by+br));c.fill();c.new_path();c.arc(bx,by,br,0,7);g=cairo.RadialGradient(bx-60,by-80,10,bx,by,br);g.add_color_stop_rgb(0,*lt(co,.35));g.add_color_stop_rgb(1,*co);fo(c,co,8,g);mot(c,str(apres if touche and apres else bouton),bx,by,92,(1,1,1),larg=br*1.7)
        c.restore();c.move_to(X+70,Y+640);c.line_to(X+430,Y+34);c.line_to(X+520,Y+34);c.line_to(X+70,Y+800);c.close_path();c.set_source_rgba(1,1,1,.07);c.fill()
        for q,co in((168,INK),(150,P.sk)):c.new_path();c.move_to(X-150,Y+1130);c.curve_to(X-90,Y+960,X-40,Y+860,X+62,Y+770);c.set_line_width(q*.86);c.set_source_rgb(*co);c.stroke()          # pouce devant, a gauche
        c.save();c.translate(X+66,Y+764);c.rotate(-.75);c.scale(34,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*lt(P.sk,.7),.95);c.fill_preserve();c.set_source_rgba(*INK,.35);c.set_line_width(4);c.stroke()
        if doigt is not None:s._doigt(p,P,X+w/2+20,Y+545,t,doigt,-2.5)
        im=s._pose(im,p)
        if touche:im=FX.pop(im,960,590,t-doigt,430)
        return im
    def carte(s,place,nom,t,T,W,H,titre='',lignes=(),noire=True,light='maison_jour',cam=None):
        """une carte dorée (invitation, diplôme, carte de visite) tenue par `nom`. titre : 1 à 3 mots ; lignes : 1 à 3 lignes courtes"""
        im=s._fond(place,light,W,H,cam);P=s.T[nom];p,c=s._toile(W,H,t,T,.07,-.035);p.lw=9;k=back(min(t/.30,1),1.3);c.translate(0,(1-k)*900);X,Y,w,h=400,190,1120,650;co=NUIT if noire else CREME;enc=CREME if noire else NUIT
        for i in range(3):
            for q,cc in((122,INK),(104,P.sk)):c.new_path();c.move_to(X+w-210+i*96,Y+h+190);c.line_to(X+w-250+i*96,Y+h-30);c.set_line_width(q);c.set_source_rgb(*cc);c.stroke()
        rr(c,X,Y,w,h,34);g=cairo.LinearGradient(X,Y,X+w,Y+h);g.add_color_stop_rgb(0,*lt(co,.12));g.add_color_stop_rgb(1,*co);fo(c,co,11,g)
        for o,l in((30,9),(50,3)):rr(c,X+o,Y+o,w-2*o,h-2*o,22);c.set_source(metal(X,Y,X+w,Y+h));c.set_line_width(l);c.stroke()
        mot(c,titre,960,Y+h*(.30 if lignes else .50),150,OR if noire else OR3,larg=w-190)
        if lignes:c.move_to(960-150,Y+h*.485);c.line_to(960+150,Y+h*.485);c.set_source_rgb(*OR);c.set_line_width(5);c.stroke();[mot(c,q,960,Y+h*.485+80+i*78,62,enc,larg=w-190) for i,q in enumerate(lignes)]
        c.save();rr(c,X,Y,w,h,34);c.clip();v=X-400+(t/max(T,.6))*1.4*w;c.move_to(v,Y+h);c.line_to(v+260,Y);c.line_to(v+400,Y);c.line_to(v+140,Y+h);c.close_path();c.set_source_rgba(1,.96,.80,.20);c.fill();c.restore()
        for q,cc in((140,INK),(122,P.sk)):c.new_path();c.move_to(X+w-40,Y+h+260);c.curve_to(X+w-20,Y+h+90,X+w-90,Y+h-10,X+w-170,Y+h-96);c.set_line_width(q);c.set_source_rgb(*cc);c.stroke()
        c.save();c.translate(X+w-168,Y+h-92);c.rotate(.8);c.scale(38,27);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*lt(P.sk,.7),.95);c.fill_preserve();c.set_source_rgba(*INK,.35);c.set_line_width(4);c.stroke();return s._pose(im,p)
