"""Drawing helpers on top of build/eng.py: art-filled letters, light rays, name cards, 3D slabs, blurred transitions."""
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","build"))
from eng import *
import functools
YEL=0xFFFFC93C;WHITE=0xFFFFFFFF;BLK=0xFF000000
@functools.lru_cache(64)
def tpath(s,f,z,track=0):
    F_=font(f,z);p=skia.Path();x=0
    for g,w in zip(F_.textToGlyphs(s),F_.getWidths(F_.textToGlyphs(s))):
        q=F_.getPath(g)
        if q:p.addPath(q,x,0)
        x+=w+track
    return p,x-track
def arttext(c,s,x,y,z,pics,t,f="big",edge=IVORY,ew=6,track=6,glowc=None):
    """Letters are windows: each shows moving artwork."""
    p,w=tpath(s,f,z,track);c.save();c.translate(x-w/2,y)
    c.save();c.translate(0,14);c.drawPath(p,P(BLK,.55,blur=22));c.restore()
    if glowc:c.drawPath(p,P(glowc,.7,blur=30,mode=skia.BlendMode.kScreen))
    c.save();c.clipPath(p,True);b=p.getBounds();n=len(pics);cw=b.width()/n
    for i,(q,fx,fy) in enumerate(pics):
        I=img(q);h=b.height()*1.02;k=max(cw*1.12/I.width(),h/I.height())*(1.12+.06*math.sin(t*.9+i));ww,hh=I.width()*k,I.height()*k
        X=b.left()+cw*(i+.5)-ww*(fx+.03*math.sin(t*.7+i*2));Y=b.top()+h/2-hh*(fy+.02*math.cos(t*.8+i))
        X=cl(X,b.left()+cw*(i+1)-ww,b.left()+cw*i) if ww>cw else X;Y=cl(Y,b.top()+h-hh,b.top())
        c.save();c.clipRect(skia.Rect(b.left()+cw*i-1,b.top()-9,b.left()+cw*(i+1)+1,b.bottom()+9));c.drawImageRect(I,skia.Rect(X,Y,X+ww,Y+hh),LIN);c.restore()
    c.restore();c.drawPath(p,P(edge,1,stroke=ew));c.restore()
def rays(c,x,y,col,t,n=16,a=.22,sp=.12):
    for i in range(n):
        g=i/n*math.tau+t*sp;w=math.pi/n*.95;R=2300;p=skia.Path();p.moveTo(x,y);p.lineTo(x+R*math.cos(g),y+R*math.sin(g));p.lineTo(x+R*math.cos(g+w),y+R*math.sin(g+w));p.close()
        c.drawPath(p,skia.Paint(AntiAlias=True,BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial((x,y),1500,[alpha(col,a),alpha(col,0)])))
def dots(c,col,t,a=.35,s=34):
    """comic halftone, bigger towards the lower right"""
    pt=P(col,a)
    for j in range(H//s+2):
        for i in range(W//s+2):
            q=(i*s/W+j*s/H)-1.15+.06*math.sin(t+i*.2)
            if q>0:c.drawCircle(i*s+(j%2)*s/2,j*s,cl(q)*s*.52,pt)
def slab(c,x,y,w,h,col,a=1.,sk=-.22):
    p=skia.Path();d=h*sk;p.moveTo(x-d,y);p.lineTo(x+w-d,y);p.lineTo(x+w+d*0,y+h);p.lineTo(x,y+h);p.close();c.drawPath(p,P(col,a))
def namecard(c,t,name,date,by,col=RED,x=90,y=800,z=150,out_=None):
    """Big show name, date and studio: readable within half a second."""
    k=1 if out_ is None else 1-seg(t,out_,out_+.3)
    if t<=0 or k<=0:return
    w=tw(name,"big",z)+110;w2=tw(date,"big",z*.62)+80;q=out(seg(t,0,.4));q2=back(seg(t,.16,.55));q3=out(seg(t,.3,.7))
    c.save();c.translate(-(1-k)*1700,0)
    c.save();c.clipRect(skia.Rect(0,y-z*2.2,x-40+(w+80)*q,H));slab(c,x-30+12,y-z*1.08+14,w,z*1.32,BLK,.5);slab(c,x-30,y-z*1.08,w,z*1.32,INK);c.drawString(name,x+26,y,font("big",z),P(IVORY));c.restore()
    if q2>0:
        c.save();c.translate(x+w2/2,y+z*.72);c.scale(max(.01,q2),max(.01,q2));c.rotate(-2);slab(c,-w2/2,-z*.42,w2,z*.84,col);c.drawString(date,-w2/2+44,z*.28,font("big",z*.62),P(WHITE));c.restore()
    if q3>0:c.drawString(by,x+w2+46+(1-q3)*60,y+z*.86,font("wide",46),P(BLK,.6*q3,blur=8));c.drawString(by,x+w2+46+(1-q3)*60,y+z*.86,font("wide",46),P(IVORY,q3))
    c.restore()
def punch(c,s,t,y=985,z=108,col=YEL,x=W/2):
    """Big outlined caption, only for the joke word."""
    if t<=0:return
    k=back(seg(t,0,.22))*(1+.012*math.sin(t*9));c.save();c.translate(x,y);c.scale(max(.01,k),max(.01,k));c.rotate(-1.5);c.skew(-.12,0);p,w=tpath(s,"big",z,3);c.translate(-w/2,0);c.drawPath(p,P(BLK,.6,stroke=26,blur=10));c.drawPath(p,P(INK,1,stroke=20));c.drawPath(p,P(col));c.restore()
def rr(c,x,y,w,h,r,col,a=1.,sh=0):
    if sh:c.drawRoundRect(skia.Rect(x,y+sh*.6,x+w,y+h+sh*.6),r,r,P(BLK,.45*a,blur=sh))
    c.drawRoundRect(skia.Rect(x,y,x+w,y+h),r,r,P(col,a))
def s_(c,s,x,y,z,col=INK,f="ui",a=1.,al="l"):
    w=tw(s,f,z);c.drawString(s,x-(w/2 if al=="c" else w if al=="r" else 0),y,font(f,z),P(col,a))
def pic(c,n,x,y,w,h,r=0,f=(.5,.5),z=1.,a=1.):
    """picture cropped to fill a box"""
    I=img(n);k=max(w/I.width(),h/I.height())*z;ww,hh=I.width()*k,I.height()*k;X=cl(x+w/2-ww*f[0],x+w-ww,x);Y=cl(y+h/2-hh*f[1],y+h-hh,y)
    c.save();c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(x,y,x+w,y+h),r,r),True);c.drawImageRect(I,skia.Rect(X,Y,X+ww,Y+hh),LIN,skia.Paint(Alphaf=a));c.restore()
def heart(x,y,r):
    p=skia.Path();p.moveTo(x,y+r);p.cubicTo(x-r*1.9,y-r*.25,x-r*.95,y-r*1.45,x,y-r*.5);p.cubicTo(x+r*.95,y-r*1.45,x+r*1.9,y-r*.25,x,y+r);p.close();return p
def leaves(c,t,n=26,a=1.):
    for u,v,s,r in PT[:n]:
        x=((u+t*(.05+.07*s))%1.2-.1)*W;y=((v+t*(.09+.08*r))%1.2-.1)*H+30*math.sin(t*1.6+r*9);z=16+26*s;c.save();c.translate(x,y);c.rotate(t*80*(r-.4)+s*360);c.scale(1,.3+.7*abs(math.sin(t*1.7+r*7)))
        p=skia.Path()
        for k in range(10):
            g=k/10*math.tau;q=z*(1 if k%2==0 else .5);(p.lineTo if k else p.moveTo)(q*math.cos(g),q*math.sin(g))
        p.close();c.drawPath(p,P((0xFFE8542F,0xFFF29F38,0xFFC7352A)[int(r*3)%3],a*(.5+.5*s),blur=0 if s<.75 else 3));c.restore()
def drawim(c,im,dx=0,dy=0,sc=1.,a=1.,bx=0,by=0,rot=0):
    p=skia.Paint(Alphaf=cl(a),AntiAlias=True)
    if bx>.4 or by>.4:p.setImageFilter(skia.ImageFilters.Blur(max(.01,bx),max(.01,by),skia.TileMode.kClamp))
    c.save();c.translate(W/2+dx,H/2+dy);c.rotate(rot);c.scale(sc,sc);c.translate(-W/2,-H/2);c.drawImage(im,0,0,LIN,p);c.restore()
def transition(c,A,B,q,kind):
    """A -> B, q 0..1. All are camera moves with motion blur, so no hard cuts."""
    e=q*q*q*(q*(6*q-15)+10);v=math.sin(math.pi*q);bg(c,INK)
    if kind in("left","right","up","down"):
        s={"left":(-1,0),"right":(1,0),"up":(0,-1),"down":(0,1)}[kind];dx,dy=s[0]*W*e,s[1]*H*e;bx,by=abs(s[0])*70*v,abs(s[1])*45*v
        drawim(c,A,dx,dy,1.02,1,bx,by);drawim(c,B,dx-s[0]*W,dy-s[1]*H,1.02,1,bx,by)
    elif kind=="zoom": # fly through the picture
        drawim(c,B,0,0,.72+.28*out(q),1,10*(1-q),10*(1-q));drawim(c,A,0,0,1+2.6*e,1-seg(q,.3,.75),14*q,14*q)
    elif kind=="pull": # camera falls back, new scene arrives from in front
        drawim(c,A,0,0,1-.35*e,1,12*q,12*q);tint(c,INK,.5*q);drawim(c,B,0,0,1.9-.9*out(q),seg(q,.25,.7),16*(1-q),16*(1-q))
    elif kind=="spin":
        drawim(c,A,0,0,1+.7*e,1,18*v,18*v,38*e);drawim(c,B,0,0,1.7-.7*e,seg(q,.35,.65),18*v,18*v,-38*(1-e))
    elif kind=="iris":
        drawim(c,A,0,0,1+.08*e);R=1250*e;c.save();c.drawCircle(W/2,H/2,R+46,P(YEL));c.drawCircle(W/2,H/2,R+22,P(RED));p=skia.Path();p.addCircle(W/2,H/2,max(1,R));c.clipPath(p,True);drawim(c,B,0,0,1.25-.25*e);c.restore()
