"""Drawing engine: everything is a pure function of time, 1920x1080."""
import skia,math,random,os,functools
import numpy as np
W,H=1920,1080;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RED=0xFFE0322B;IVORY=0xFFF2EAD8;INK=0xFF0D0D10;PAPER=0xFFEFE0BF;NAVY=0xFF1D2A44
cl=lambda x,a=0.,b=1.:max(a,min(b,x));seg=lambda t,a,b:cl((t-a)/(b-a)) if b>a else float(t>=a)
out=lambda x:1-(1-cl(x))**3;io=lambda x:(lambda x:x*x*(3-2*x))(cl(x));lerp=lambda a,b,p:a+(b-a)*p
def back(x):x=cl(x);return 1+2.4*(x-1)**3+1.4*(x-1)**2
def spring(t,f=2.2,z=5):return 1-math.exp(-z*t)*math.cos(2*math.pi*f*t) if t>0 else 0.
noise=lambda t,s=0:math.sin(t*1.7+s)*.5+math.sin(t*2.9+s*2.3)*.3+math.sin(t*.63+s*5.1)*.2
def alpha(col,a):return (int(((col>>24)&255)*cl(a))<<24)|(col&0xFFFFFF)
def P(col,a=1.,stroke=0,blur=0,mode=None):
    p=skia.Paint(AntiAlias=True,Color=alpha(col,a))
    if stroke:p.setStyle(skia.Paint.kStroke_Style);p.setStrokeWidth(stroke);p.setStrokeCap(skia.Paint.kRound_Cap);p.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if mode is not None:p.setBlendMode(mode)
    return p
LIN=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear);CUB=skia.SamplingOptions(skia.CubicResampler.Mitchell())
@functools.lru_cache(40)
def img(n):
    from PIL import Image
    f=f"{ROOT}/assets/{n}";i=Image.open(f).convert("RGBA")
    if max(i.size)>2600:i.thumbnail((2200,2900),Image.LANCZOS)
    return skia.Image.fromarray(np.array(i),colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
@functools.lru_cache(40)
def soft(n):
    from PIL import Image,ImageFilter
    i=Image.open(f"{ROOT}/assets/{n}").convert("RGB");s=max(480/i.width,270/i.height);i=i.resize((int(i.width*s)+1,int(i.height*s)+1));i=i.crop(((i.width-480)//2,(i.height-270)//2,(i.width+480)//2,(i.height+270)//2)).filter(ImageFilter.GaussianBlur(16)).convert("RGBA")
    return skia.Image.fromarray(np.array(i),colorType=skia.kRGBA_8888_ColorType)
TF={}
def face(f,w=None):
    k=(f,w)
    if k not in TF:
        t=skia.Typeface.MakeFromFile(f"{ROOT}/build/fonts/{f}.ttf")
        if w:
            try:
                VP=skia.FontArguments.VariationPosition;C=VP.Coordinate;tag=int.from_bytes(b"wght","big")
                a=skia.FontArguments();a.setVariationDesignPosition(VP(skia.FontArguments.VariationPosition.Coordinates([C(tag,w)])));t=t.makeClone(a) or t
            except Exception:pass
        TF[k]=t
    return TF[k]
F={"big":("Anton-Regular",None),"wide":("Archivo-Variable",800),"ui":("Inter-Variable",600),"serif":("PlayfairDisplay-Variable",600),"hand":("CaveatBrush-Regular",None)}
def font(f,s):x=skia.Font(face(*F[f]),s);x.setSubpixel(True);x.setEdging(skia.Font.Edging.kAntiAlias);return x
def tw(s,f,z):return font(f,z).measureText(s)
def bg(c,col):c.drawPaint(skia.Paint(Color=col))
def grad(c,a,b,ang=90,rad=False,cx=.5,cy=.5,r=1100):
    if rad:s=skia.GradientShader.MakeRadial((W*cx,H*cy),r,[a,b])
    else:
        x,y=math.cos(math.radians(ang)),math.sin(math.radians(ang));s=skia.GradientShader.MakeLinear([(W/2-x*W/2,H/2-y*H/2),(W/2+x*W/2,H/2+y*H/2)],[a,b])
    c.drawPaint(skia.Paint(Shader=s))
def glow(c,x,y,r,col,a=1):
    c.drawCircle(x,y,r,skia.Paint(Shader=skia.GradientShader.MakeRadial((x,y),r,[alpha(col,a),alpha(col,0)]),BlendMode=skia.BlendMode.kScreen))
def vig(c,a=.55):c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((W/2,H/2),1250,[0,alpha(0xFF000000,a*.04),alpha(0xFF000000,a*.16),alpha(0xFF000000,a*.42),alpha(0xFF000000,a)],[.2,.4,.58,.78,1])))
def tint(c,col,a):c.drawPaint(skia.Paint(Color=alpha(col,a)))
def cover(c,n,p,z=(1.,1.12),f=(.5,.5),g=None,shake=0,t=0,rot=0,a=1.,flt=None,ease=io):
    """Camera move on artwork: zoom z0->z1, focus f->g (fractions of the picture)."""
    i=img(n);iw,ih=i.width(),i.height();q=ease(p);k=max(W/iw,H/ih)*lerp(z[0],z[1],q);g=g or f
    x,y=lerp(f[0],g[0],q),lerp(f[1],g[1],q);hw,hh=W/2/k/iw,H/2/k/ih
    x=cl(x,hw,1-hw) if hw<.5 else .5;y=cl(y,hh,1-hh) if hh<.5 else .5
    c.save();c.translate(W/2+noise(t*4,1)*shake,H/2+noise(t*4.6,3)*shake)
    if shake:c.scale(1+shake/500,1+shake/500)
    c.rotate(rot);c.scale(k,k);c.translate(-x*iw,-y*ih);pt=skia.Paint(AntiAlias=True,Alphaf=a)
    if flt:pt.setColorFilter(flt)
    c.drawImage(i,0,0,CUB if k>1 else LIN,pt);c.restore()
def back_(c,n,dark=.55,t=0):
    i=soft(n);c.save();s=1.12+.03*math.sin(t*.4);c.translate(W/2+18*math.sin(t*.3),H/2);c.scale(4*s,4*s);c.drawImage(i,-240,-135,LIN);c.restore();tint(c,INK,dark)
def persp(c,cx,cy,ry=0,rx=0,rz=0,s=1.):
    m=skia.M44();e=skia.M44();e.setRC(3,2,-1/1800.)
    r1=skia.M44.Rotate(skia.V3(0,1,0),math.radians(ry));r2=skia.M44.Rotate(skia.V3(1,0,0),math.radians(rx));r3=skia.M44.Rotate(skia.V3(0,0,1),math.radians(rz))
    m=skia.M44.Translate(cx,cy)
    for k in(e,r1,r2,r3,skia.M44.Scale(s,s,1)):m=skia.M44(m,k)
    c.concat(m)
def card(c,n,t,cx=W/2,cy=H/2,h=820,ry=0,rx=0,rz=0,frame=0xFFF7F2E8,b=14,crop=None,s=1.,shadow=.5):
    """Framed picture floating in 3D."""
    i=img(n);iw,ih=i.width(),i.height();x0,y0,x1,y1=crop or (0,0,1,1);src=skia.Rect(x0*iw,y0*ih,x1*iw,y1*ih);w=h*src.width()/src.height()
    c.save();persp(c,cx,cy,ry+2.2*math.sin(t*.9),rx+1.4*math.cos(t*.7),rz,s)
    c.drawRoundRect(skia.Rect(-w/2-b+14,-h/2-b+26,w/2+b+14,h/2+b+26),8,8,P(0xFF000000,shadow,blur=26))
    if b:c.drawRoundRect(skia.Rect(-w/2-b,-h/2-b,w/2+b,h/2+b),6,6,P(frame))
    r=skia.Rect(-w/2,-h/2,w/2,h/2);c.drawImageRect(i,src,r,CUB if h>src.height() else LIN,skia.Paint(AntiAlias=True))
    sh=((t*.33)%1.6-.3)*w*1.6-w/2;c.clipRect(r,True)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(sh-160,0),(sh+160,90)],[0,0x30FFFFFF,0]),BlendMode=skia.BlendMode.kScreen));c.restore()
def strip(c,n,p,t,y=H/2,h=560,a=.3,b=.7,rz=0):
    """Wide banner as a cinematic band gliding sideways over its own soft light."""
    back_(c,n,.5,t);i=img(n);k=h/i.height();w=i.width()*k;x=W/2-lerp(a,b,io(p))*w;x=cl(x,W-w,0) if w>W else (W-w)/2
    c.save();c.translate(W/2,y);c.rotate(rz);c.translate(-W/2,-h/2);c.drawRect(skia.Rect(-80,10,W+80,h+30),P(0xFF000000,.5,blur=24));c.drawImageRect(i,skia.Rect(x,0,x+w,h),CUB);c.drawRect(skia.Rect(-80,-4,W+80,0),P(IVORY,.9));c.drawRect(skia.Rect(-80,h,W+80,h+4),P(IVORY,.9));c.restore()
def path(pts,closed=False,smooth=True):
    b=skia.Path();b.moveTo(*pts[0])
    if not smooth:[b.lineTo(*q) for q in pts[1:]]
    else:
        n=len(pts);g=(lambda i:pts[i%n]) if closed else (lambda i:pts[int(cl(i,0,n-1))])
        for i in range(n if closed else n-1):
            p0,p1,p2,p3=g(i-1),g(i),g(i+1),g(i+2);b.cubicTo(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6,p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6,*p2)
    if closed:b.close()
    return b
def ln(c,b,p=1.,col=INK,w=7,t=0,a=1.,fill=None,rough=1.3):
    """Hand-drawn line that draws itself; gently 'boils' like drawn animation."""
    if isinstance(b,list):b=path(b)
    if p<=0:return
    if fill is not None:c.drawPath(b,P(fill,a*seg(p,.6,1)))
    pt=P(col,a,stroke=w);fx=[]
    if p<1:
        L=0;m=skia.PathMeasure(b,False)
        while True:
            L=max(L,m.getLength())
            if not m.nextContour():break
        fx.append(skia.DashPathEffect.Make([L*p+.01,L*2+10],0))
    if rough:
        d=skia.DiscretePathEffect.Make(26,rough,abs(int(t*8))+3);fx.append(d)
    if fx:pt.setPathEffect(fx[0] if len(fx)==1 else skia.PathEffect.MakeCompose(fx[1],fx[0]))
    c.drawPath(b,pt)
def ell(x,y,rx,ry=None):b=skia.Path();ry=ry or rx;b.addOval(skia.Rect(x-rx,y-ry,x+rx,y+ry));return b
def box(x,y,w,h,r=4):b=skia.Path();b.addRoundRect(skia.Rect(x,y,x+w,y+h),r,r);return b
def txt(c,s,x,y,z=120,f="big",col=IVORY,p=1.,al="c",kind="rise",t=0,a=1.,track=0,sh=0):
    """Kinetic text. kind: rise (masked words), pop, type, fade, slam"""
    if p<=0:return
    F_=font(f,z);sp=F_.measureText(" ")+track*2;ws=s.split(" ");wd=[F_.measureText(w)+track*max(0,len(w)-1) for w in ws];tot=sum(wd)+sp*(len(ws)-1);X=x-tot/2 if al=="c" else x-tot if al=="r" else x
    if kind=="type":
        s=s[:max(0,int(round(len(s)*p)))];c.drawString(s,X,y,F_,P(col,a));return
    n=len(ws)
    for i,w in enumerate(ws):
        q=cl(p*(1+.35*(n-1))-.35*i);
        if q<=0:X+=wd[i]+sp;continue
        c.save();pa=a
        if kind=="rise":c.clipRect(skia.Rect(X-20,y-z*1.12,X+wd[i]+20,y+z*.32));c.translate(0,(1-out(q))*z*1.15)
        elif kind=="fade":pa*=io(q)
        else:
            k=back(q) if kind=="pop" else lerp(2.6,1,out(q));pa*=seg(q,0,.25);c.translate(X+wd[i]/2,y-z*.36);c.scale(max(.01,k),max(.01,k));c.translate(-X-wd[i]/2,-y+z*.36)
        def put(pt,dx=0,dy=0):
            if track:
                u=X
                for ch in w:c.drawString(ch,u+dx,y+dy,F_,pt);u+=F_.measureText(ch)+track
            else:c.drawString(w,X+dx,y+dy,F_,pt)
        if sh:put(P(0xFF000000,.55*pa,blur=sh),0,6)
        put(P(col,pa));c.restore();X+=wd[i]+sp
def tag(c,s,t,x=70,y=H-64,a=1.):
    """Small honest label: which season the art is from."""
    p=out(seg(t,.15,.6));z=27;w=tw(s,"ui",z);c.save();c.translate((1-p)*-60,0);c.drawRoundRect(skia.Rect(x-18,y-38,x+w+18,y+13),8,8,P(INK,.72*p*a));c.drawString(s,x,y,font("ui",z),P(IVORY,p*a));c.restore()
def dot(c,x,y,r=16,t=0,a=1.):
    c.drawCircle(x,y,r*(2.1+.5*math.sin(t*5)),P(RED,.22*a));c.drawCircle(x,y,r,P(RED,a))
_R=random.Random(7);PT=[(_R.random(),_R.random(),_R.random(),_R.random()) for _ in range(400)]
def parts(c,kind,t,n=60,col=IVORY,a=1.):
    for i,(u,v,s,r) in enumerate(PT[:n]):
        if kind=="petal":
            x=((u+t*(.03+.05*s))%1.15-.07)*W;y=((v+t*(.05+.05*r))%1.15-.07)*H+25*math.sin(t*1.5+r*9);c.save();c.translate(x,y);c.rotate(t*70*(r-.4)+s*360);z=7+17*s;c.scale(1,.35+.6*abs(math.sin(t*1.8+r*7)));c.drawPath(path([(-z,0),(0,-z*.6),(z,0),(0,z*.5)],True),P(col,a*(.4+.6*s)));c.restore()
        elif kind=="ember":
            x=(u+.02*math.sin(t*2+r*9))*W;y=(1.1-(v+t*(.12+.25*s))%1.2)*H;c.drawCircle(x,y,1.5+3.5*s,P(col,a*(.35+.65*abs(math.sin(t*4+r*20))),blur=1.2))
        elif kind=="dust":
            x=((u+t*.012*(r+.4))%1)*W;y=((v-t*.01*(s+.3))%1)*H;c.drawCircle(x,y,1+3*s,P(col,a*(.15+.4*r)*(.6+.4*math.sin(t*1.3+r*11)),blur=1))
        elif kind=="rain":
            x=((u-t*.12)%1.1)*W;y=((v+t*(1.5+s))%1.2-.1)*H;L=30+50*s;c.drawLine(x,y,x-L*.13,y+L,P(col,a*(.15+.3*s),stroke=1.6))
        elif kind=="snow":
            x=((u+.03*math.sin(t+r*9)-t*.01)%1)*W;y=((v+t*(.05+.08*s))%1.1-.05)*H;c.drawCircle(x,y,2+4*s,P(col,a*(.4+.5*r)))
        elif kind=="speed":
            an=u*math.tau;q=(v+t*(2.5+s))%1;r0=lerp(420,1300,q);L=120+220*s;c.drawLine(W/2+math.cos(an)*r0,H/2+math.sin(an)*r0*.7,W/2+math.cos(an)*(r0+L),H/2+math.sin(an)*(r0+L)*.7,P(col,a*(.3+.7*r),stroke=2+7*s))
        elif kind=="hspeed":
            x=((u-t*(2+2*s))%1.3-.15)*W;c.drawLine(x,v*H,x+200+300*s,v*H,P(col,a*(.25+.6*r),stroke=2+6*s))
MON=["JAN","FEB","MAR","APR","MAY","JUN","JUL","AUG","SEP","OCT","NOV","DEC"]
def month(c,name,x,y,w,col=INK,p=1.,days=31,first=0,hit=None,ph=0,t=0,fillto=0,rough=1.2):
    """One hand-drawn calendar month; hit=day gets the red dot."""
    cw=w/7;txt(c,name,x,y-24,w*.16,"big",col,p,"l")
    for d in range(days):
        q=seg(p,.15+d*.018,.3+d*.018+.1)
        if q<=0:continue
        k=d+first;X=x+(k%7)*cw;Y=y+(k//7)*cw;c.drawRoundRect(skia.Rect(X+4,Y+4,X+cw-4,Y+cw-4),6,6,P(col,.75*q,stroke=2.5))
        if d<fillto:c.drawRoundRect(skia.Rect(X+9,Y+9,X+cw-9,Y+cw-9),4,4,P(RED,.85))
        c.drawString(str(d+1),X+13,Y+15+cw*.2,font("ui",cw*.22),P(col,.8*q))
        if hit==d+1 and ph>0:
            s=lerp(5,1,out(seg(ph,0,.5)));c.drawCircle(X+cw/2,Y+cw/2,cw*.3*s,P(RED,seg(ph,0,.3)))
            if ph>.5:c.drawCircle(X+cw/2,Y+cw/2,cw*(.3+seg(ph,.5,1)*.8),P(RED,1-seg(ph,.5,1),stroke=5))
def when(c,small,big,t,x=W/2,y=600,col=IVORY,z=300,al="c",f="big"):
    txt(c,small,x,y-z*1.02,z*.2,"wide",col,seg(t,.05,.5),al,track=5);txt(c,big,x,y,z,f,col,seg(t,.12,.65),al,kind="slam",sh=10)
def grid(c,col,a=.12,s=80,ox=0,oy=0):
    p=P(col,a,stroke=1.5)
    for x in range(-1,W//s+2):c.drawLine(x*s+ox%s,0,x*s+ox%s,H,p)
    for y in range(-1,H//s+2):c.drawLine(0,y*s+oy%s,W,y*s+oy%s,p)
_G=None
def finish(c,t,g=.06,v=.35):
    global _G
    if _G is None:
        r=np.random.default_rng(1);_G=[]
        for _ in range(4):
            n=np.clip(r.normal(128,46,(540,960)),0,255).astype(np.uint8);_G.append(skia.Image.fromarray(np.dstack([n,n,n,np.full_like(n,255)]),colorType=skia.kRGBA_8888_ColorType))
    if v:vig(c,v)
    c.save();c.scale(2,2);c.drawImage(_G[int(t*12)%4],0,0,skia.SamplingOptions(),skia.Paint(Alphaf=g,BlendMode=skia.BlendMode.kOverlay));c.restore()

def gpu():
    """Hidden window + GPU canvas."""
    import glfw
    os.environ.setdefault("SHIM_MCCOMPAT","0x800000001")
    assert glfw.init();glfw.window_hint(glfw.VISIBLE,glfw.FALSE);w=glfw.create_window(64,64,"r",None,None);assert w;glfw.make_context_current(w)
    x=skia.GrDirectContext.MakeGL();assert x
    s=skia.Surface.MakeRenderTarget(x,skia.Budgeted.kNo,skia.ImageInfo.MakeN32Premul(W,H),4) if hasattr(skia,"Budgeted") else skia.Surface.MakeRenderTarget(x,skia.SkBudgeted.kNo,skia.ImageInfo.MakeN32Premul(W,H))
    return w,x,s
