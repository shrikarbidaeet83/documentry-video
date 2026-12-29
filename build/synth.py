"""Own score + sound effects, all synthesised (nothing sampled). 48 kHz."""
import numpy as np
from scipy.signal import fftconvolve,butter,sosfilt
SR=48000;rng=np.random.default_rng(5)
import functools
def memo(f):
    C={}
    @functools.wraps(f)
    def g(*a):
        k=tuple(tuple(x) if isinstance(x,list) else (round(x,1) if isinstance(x,float) and f.__name__=="piano" else x) for x in a)
        if k not in C:C[k]=f(*a)
        return C[k]
    return g
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**((n-69)/12)
def lp(x,f,o=2):return sosfilt(butter(o,min(f,23000),"low",fs=SR,output="sos"),x,axis=0)
def hp(x,f,o=2):return sosfilt(butter(o,f,"high",fs=SR,output="sos"),x,axis=0)
def bp(x,a,b):return hp(lp(x,b),a)
def ad(n,a=.005,d=.3):t=np.arange(n)/SR;return np.minimum(1,t/a)*np.exp(-t/d)
def _ir(d,f):
    n=int(d*SR);x=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/SR/(d/5))[:,None];x=lp(hp(x,180),f);return x/np.sqrt((x**2).sum(0))
IR={"hall":_ir(4.5,4200),"room":_ir(1.1,6000)}
def rev(x,k="hall",w=.35):
    if x.ndim==1:x=np.stack([x,x],1)
    y=np.stack([fftconvolve(x[:,i],IR[k][:,i])[:len(x)] for i in(0,1)],1);return x*(1-w*.5)+y*w*1.6
def add(b,x,t,g=1.,pan=0.):
    if x.ndim==1:x=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*1.2
    i=int(t*SR);
    if i<0:x=x[-i:];i=0
    n=min(len(x),len(b)-i)
    if n>0:b[i:i+n]+=x[:n]*g
# instruments
@memo
def piano(n,d=4.,v=.7):
    t=T(d);f=hz(n);y=sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*t+k)*np.exp(-t*(.7+.55*k)*(f/260)**.35)*(v**(k*.55))/k**1.25 for k in range(1,9) if f*k<9000)
    h=lp(rng.normal(0,1,len(t)),900)*np.exp(-t*70)*.25;return (y+h)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.1)*.3
@memo
def pad(ns,d,br=900,a=2.):
    t=T(d);o=np.zeros((len(t),2))
    for n in ns:
        for j in range(5):
            f=hz(n)*2**((j-2)*.07/12);ph=rng.random()*6.28;s=sum(np.sin(2*np.pi*f*k*t+ph*k+.3*np.sin(t*.7+j))/k for k in range(1,8) if f*k<4000);o[:,j%2]+=s;o[:,1-j%2]+=.35*s
    o=lp(o,br);e=np.minimum(1,t/a)*np.minimum(1,(d-t)/min(a,d/3));return o*e[:,None]*.05
@memo
def sub(n,d=1.2,dr=2.2):t=T(d);f=hz(n)*(1+1.1*np.exp(-t*34));y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,t/.003)*np.exp(-t*1.5/d)*np.minimum(1,(d-t)/.05);return np.tanh(y*dr)*.55
@memo
def kick():t=T(.45);return np.tanh(np.sin(2*np.pi*np.cumsum(46+150*np.exp(-t*42))/SR)*np.exp(-t*8)*2)*.7
@memo
def clap():t=T(.35);n=bp(rng.normal(0,1,len(t)),900,5200);return n*(np.exp(-t*16)+sum((t>x)*np.exp(-np.abs(t-x)*300) for x in(.0,.012,.024)))*.28
@memo
def hat(d=.05):t=T(max(.06,d*4));return hp(rng.normal(0,1,len(t)),7500)*np.exp(-t/d)*.12
@memo
def bell(n,d=.8):
    t=T(d);f=hz(n);s=np.sign(np.sin(2*np.pi*f*t))+np.sign(np.sin(2*np.pi*f*1.483*t));return np.tanh(bp(s,f*.8,5200)*1.2)*np.exp(-t*6)*np.minimum(1,t/.002)*.22
@memo
def pluck(n,d=1.4):t=T(d);f=hz(n);return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(3+2.2*k))/k for k in range(1,7))*np.minimum(1,t/.002)*.32
@memo
def taiko(p=1.):t=T(1.2);return (np.sin(2*np.pi*np.cumsum(58*p+70*np.exp(-t*30))/SR)*np.exp(-t*5)+lp(rng.normal(0,1,len(t)),500)*np.exp(-t*26)*.9)*.7
# ---- score cues: each returns a stereo array of length d
def B(d):return np.zeros((int(d*SR)+SR,2))
CH={"dark":[[38,45,53,57],[34,41,50,58],[36,43,51,55],[33,40,49,57]],"warm":[[48,55,64,67],[45,52,60,67],[41,48,57,64],[43,50,59,62]],"sad":[[45,52,60,64],[41,48,57,60],[36,48,55,64],[43,50,55,59]],"fri":[[50,57,62,66],[47,54,62,66],[43,50,59,66],[45,52,61,64]]}
def phonk(d,bpm=66,k="dark",tr=0,drums=True,start=4):
    """slowed, heavy: detuned pad, sub slides, washed cowbell line"""
    b=B(d);w=B(d);bt=60/bpm;bar=bt*4;ch=CH[k];mel=[0,3,7,3,10,7,3,2]
    for i in range(int(d/bar)+1):
        c=[n+tr for n in ch[(i//1)%4]];t0=i*bar;add(w,pad([n+12 for n in c[1:]],bar+1.6,750,1.2),t0,.9)
        if drums and t0+bar*.0>=start:
            for q,g in((0,1),(1.75,.75),(2.5,.9)):add(b,sub(c[0]-(0 if c[0]<37 else 12)+12,bt*1.1),t0+q*bt,.8*g)
            add(b,kick(),t0,.8);add(b,kick(),t0+2.5*bt,.7);add(w,clap(),t0+2*bt,.6)
            for q in range(8):add(b,hat(.03 if q%4!=3 else .11),t0+q*bt/2+(.02 if q%2 else 0),.45,.3)
        if t0>=start:
            for q in range(8):
                if (q*3+i*5)%7<4:add(w,bell(c[0]+36+mel[(q+i)%8]-(12 if c[0]>44 else 0),.9),t0+q*bt/2,.32,(-1)**q*.4)
    return b+rev(w,w=.6)
def wide(d,bpm=72,k="warm",tr=0,dens=1.,rise=True):
    b=B(d);w=B(d);bt=60/bpm;bar=bt*4;arp=[0,2,1,3,2,3,1,2]
    for i in range(int(d/bar)+1):
        c=[n+tr for n in CH[k][i%4]];t0=i*bar;p=min(1,.55+.45*t0/max(d,1)) if rise else .7;add(w,pad(c+[c[2]+12],bar+2,650+700*p,1.6),t0,.85)
        for q in range(8):
            if rng.random()<dens*(.55+.4*(q%2==0)):add(w,piano(c[arp[(q+i)%4]]+12+(12 if q in(3,6) else 0),3.2,.45+.25*rng.random()),t0+q*bt/2+rng.normal(0,.008),.5*p,rng.uniform(-.4,.4))
        add(b,sub(c[0]-12 if c[0]>40 else c[0],bar*.9,1.1),t0,.28*p)
    return b+rev(w,w=.5)
def sparse(d,k="fri",tr=0,bpm=52):
    w=B(d);bt=60/bpm;t0=0;i=0
    while t0<d:
        c=[n+tr for n in CH[k][i%4]];add(w,pad(c[1:3]+[c[3]+12],bt*4+3,520,2.4),t0,.55)
        for q,n in((0,c[0]+12),(1.5,c[2]+12),(2.5,c[3]+12),(3.25,c[1]+24)):
            if rng.random()<.82:add(w,piano(n,5.5,.35+.2*rng.random()),t0+q*bt+rng.normal(0,.02),.62,rng.uniform(-.3,.3))
        t0+=bt*4;i+=1
    return rev(w,w=.75)
def drums(d,bpm=150):
    b=B(d);w=B(d);bt=60/bpm;R=[40,40,43,40,45,43,40,38]
    for i in range(int(d/bt)+1):
        t0=i*bt;add(b,kick(),t0,.75 if i%2==0 else .45);i%2 and add(w,clap(),t0,.75)
        for q in(0,.5):add(b,hat(.03),t0+q*bt,.6,.3)
        if i%4==3:add(w,taiko(1.5),t0+bt*.5,.5,-.4);add(w,taiko(1.9),t0+bt*.75,.5,.4)
        add(b,lp(np.tanh(sub(R[i%8],bt*.9,3)*1.3),1400),t0,.55)
        if (i//8)%2 and i%8 in(0,3,6):add(w,pluck(R[i%8]+36),t0,.5,.3)
    return b+rev(w,"room",.35)
def jazz(d,bpm=112):
    b=B(d);w=B(d);bt=60/bpm;P_=[[45,52,55,60],[50,54,57,60],[43,50,54,59],[48,52,55,59]]
    for i in range(int(d/bt)+1):
        c=P_[(i//4)%4];t0=i*bt;add(b,pluck([c[0],c[0]+4,c[0]+7,c[0]+9][i%4]-12+12,.6),t0,.62)
        t=T(.16);br=bp(rng.normal(0,1,len(t)),2500,9000)*np.exp(-t*18)*.12;add(w,br,t0,.9);add(w,br,t0+bt*.66,.5)
        if i%4 in(1,3):[add(w,piano(n+12,1.1,.5),t0+bt*.66*(i%4==1),.3) for n in c[1:]]
        if i%2==1:add(w,hat(.05),t0,.35)
    return b+rev(w,"room",.35)
def tense(d,tr=0):
    b=B(d);w=B(d);bt=60/60
    for i in range(int(d/(bt*4))+1):add(w,pad([38+tr,45+tr,46+tr+(i%2)],bt*4+2,480,1.5),i*bt*4,1.)
    for i in range(int(d/bt)+1):
        g=.35+.5*min(1,i*bt/d);add(b,taiko(.8),i*bt,.55*g);i%2 and add(b,taiko(1.1),i*bt+bt*.5,.35*g)
        for q in range(4):add(w,hat(.02),i*bt+q*bt/4,.35*g,.5)
    return b+rev(w,w=.5)
# ---- effects
def whoosh(d=.6,lo=300,hi=5000,up=True):
    t=T(d);n=rng.normal(0,1,len(t));o=np.zeros_like(n);K=12
    for k in range(K):c=(k+.5)/K;e=np.exp(-((t/d-c)*K*.9)**2);f=lo*(hi/lo)**(c if up else 1-c);o+=bp(n,f*.7,f*1.5)*e
    return o*np.sin(np.pi*np.minimum(1,t/d))**1.3*.8
def hit(p=1.,d=2.2):t=T(d);return np.stack([(np.sin(2*np.pi*np.cumsum(38*p+90*np.exp(-t*22))/SR)*np.exp(-t*2.6)+lp(rng.normal(0,1,len(t)),1400)*np.exp(-t*15)*.6)*.85]*2,1)
@memo
def tick(f=2600):t=T(.05);return (np.sin(2*np.pi*f*t)*np.exp(-t*160)+hp(rng.normal(0,1,len(t)),3000)*np.exp(-t*300)*.5)*.4
@memo
def stamp():t=T(.3);return (np.sin(2*np.pi*np.cumsum(70+120*np.exp(-t*60))/SR)*np.exp(-t*16)+bp(rng.normal(0,1,len(t)),300,2500)*np.exp(-t*50))*.6
def pen(d=.35):t=T(d);return bp(rng.normal(0,1,len(t)),1800,6500)*(.6+.4*np.sin(2*np.pi*21*t))*np.sin(np.pi*t/d)*.16
def paper(d=.5):t=T(d);g=np.interp(t,np.linspace(0,d,24),rng.random(24)**2);return hp(rng.normal(0,1,len(t)),1500)*g*np.sin(np.pi*t/d)*.35
@memo
def steel(d=2.2):t=T(d);return sum(np.sin(2*np.pi*f*t+k)*np.exp(-t*(1.8+k*.9)) for k,f in enumerate((1870,2963,4217,5630,7411)))*np.minimum(1,t/.001)*.1+hp(rng.normal(0,1,len(t)),5000)*np.exp(-t*30)*.2
def drop():t=T(.5);return np.sin(2*np.pi*np.cumsum(520+900*np.exp(-((t-.05)/.03)**2)+500*t)/SR)*np.exp(-t*16)*.4
@memo
def heart():t=T(.9);h=lambda a,g:(t>=a)*np.sin(2*np.pi*48*(t-a)+2*np.exp(-np.maximum(0,t-a)*40))*np.exp(-np.maximum(0,t-a)*15)*g;return (h(0,1)+h(.24,.7))*.9
def beep():t=T(.16);return np.sin(2*np.pi*980*t)*np.minimum(1,np.minimum(t,.16-t)/.01)*.16
def pop(f=600):t=T(.12);return np.sin(2*np.pi*np.cumsum(f+700*t/.12)/SR)*np.exp(-t*32)*.4
def gong():t=T(4);return sum(np.sin(2*np.pi*f*t+3*np.exp(-t*3))*np.exp(-t*(.7+.25*k)) for k,f in enumerate((92,147,211,283,389,512)))*np.minimum(1,t/.01)*.16
def bed(kind,d):
    t=T(d);n=rng.normal(0,1,(len(t),2));e=np.minimum(1,np.minimum(t,d-t)/1.0)[:,None]
    if kind=="wind":return lp(hp(n,120),520)*(.6+.4*np.sin(t*.6)+.2*np.sin(t*1.7))[:,None]*e*.35
    if kind=="rain":return (bp(n,1500,8000)*.10+lp(n,500)*.12)*e
    if kind=="sea":return lp(n,900)*(.45+.4*np.sin(t*.9))[:,None]*e*.3
    if kind=="room":return lp(n,300)*e*.10
