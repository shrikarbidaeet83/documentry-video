"""render.py first last : draws each shot (with its own way in) to build/shots/NNN.mp4. Resumable."""
import sys,os,json,subprocess,time;sys.path.insert(0,"build")
from eng import *;from cues import SH
import shots1
TL=json.load(open("build/timeline.json"));st=TL["start"]+[TL["end"]];FPS=30;os.makedirs("build/shots",exist_ok=True)
idx={cue:i for i,(cue,_,_) in enumerate(SH)}
CHG={"He's seventeen":("line",.7),"Chihiro's father is hopeless":("ink",1.0),"Summer twenty twenty-seven The whole world":("glass",.8),"Okay same summer":("tear",.55),"After that the calendar goes blank":("zoom",.8),"And then October":("eclipse",1.1),"A dragon swallows Laios's sister":("dive",.7),"Across the street a man is lying":("gallery",.9),"Now lock the door":("iris",.6),"And then there's Frieren":("fade",1.8),"So One free evening in October":("fade",1.1),
 "And an elf over a thousand years old":("fade",.45),"might never feel what kids felt":("fade",.5),"The whole show comes after that question":("fade",.9),"and this time she pays attention":("fade",.6),"To a spell that makes a field":("fade",.5),"Season three takes that patient":("fade",.6),"October They haven't said which day":("fade",.9),"That's the first episode":("fade",.5),"Start with the one somebody is waiting":("fade",.9),"And Frieren had ten years sitting":("fade",.6),"And somehow it's a love story":("cut",0),"Then she is":("fade",.5),"I'd pick Frieren":("fade",.5),"Right your turn":("push",.4)}
MIN=["cut","punch","cut","slide","cut","whip","cut","cut","up","punch","cut","cut"]
CALM={i for i,(c,_,_) in enumerate(SH) if idx["And then there's Frieren"]<=i<idx["Right your turn"]}
def how(i):
    c=SH[i][0]
    if i==0:return("cut",0)
    if c in CHG:return CHG[c]
    if i in CALM:return("cut",0)
    k=MIN[(i*5+i//7)%len(MIN)];d=st[i+1]-st[i];return(k,{"cut":0,"punch":.22,"slide":.34,"whip":.3,"up":.34}[k]) if d>1. else("cut",0)
def scene(c,i,t):
    c.save();SH[i][1](c,t,st[i+1]-st[i]);c.restoreToCount(1)
def frame(c,i,t,s2):
    k,T=how(i)
    if k=="cut" or t>=T or T==0:scene(c,i,t);return
    q=t/T
    if k=="punch":e=1+.09*(1-out(q));c.save();c.translate(W/2,H/2);c.scale(e,e);c.translate(-W/2,-H/2);SH[i][1](c,t,st[i+1]-st[i]);c.restoreToCount(1);return
    cc=s2.getCanvas();cc.save();SH[i-1][1](cc,st[i]-st[i-1]+t,st[i]-st[i-1]+T);cc.restoreToCount(1);old=s2.makeImageSnapshot()
    def nw(clip=None,dx=0,dy=0,sc=1.,a=1.):
        c.save()
        if clip is not None:c.clipPath(clip,doAntiAlias=True)
        c.translate(W/2+dx,H/2+dy);c.scale(sc,sc);c.translate(-W/2,-H/2);SH[i][1](c,t,st[i+1]-st[i]);c.restoreToCount(1)
    def od(dx=0,dy=0,sc=1.,a=1.):c.save();c.translate(W/2+dx,H/2+dy);c.scale(sc,sc);c.translate(-W/2,-H/2);c.drawImage(old,0,0,LIN,skia.Paint(Alphaf=cl(a)));c.restore()
    e=io(q)
    if k=="fade":nw();od(a=1-e)
    elif k in("slide","whip","push"):
        sg=1 if i%2 else -1;e=out(q) if k!="whip" else io(q);c.clear(INK)
        for b in range(4 if k=="whip" else 1):
            o=b*46*math.sin(math.pi*q);a=1 if b==0 else .35;od(-sg*e*W*(1 if k!="slide" else .35)+o*sg,a=a)
        nw(dx=sg*(1-e)*W)
    elif k=="up":e=out(q);c.clear(INK);od(0,-e*H*.4);nw(dy=(1-e)*H)
    elif k=="line":
        od();x=lerp(-80,W+80,e);p_=path([(-90,-20)]+[(x+30*math.sin(y/90+t*8),y) for y in range(-20,H+60,60)]+[(-90,H+60)],True,False);nw(p_);c.drawPath(path([(x+30*math.sin(y/90+t*8),y) for y in range(-20,H+60,60)]),P(NAVY,1,stroke=12))
    elif k=="ink":
        od();b=skia.Path()
        for u,v,s,r in PT[:26]:R=out(seg(q,s*.35,.55+s*.45))*lerp(260,760,r);R>0 and b.addPath(path([(u*W+R*(1+.13*math.sin(a*5+r*9))*math.cos(a/14*math.tau),v*H+R*(1+.13*math.sin(a*5+r*9))*math.sin(a/14*math.tau)) for a in range(14)],True))
        b.setFillType(skia.PathFillType.kWinding);c.drawPath(b,P(INK,1,stroke=46*(1-q)+1));nw(b)
        if q>.93:nw()
    elif k=="glass":
        nw();
        if q<.18:
            od(1.02);[c.drawLine(960,540,960+1300*math.cos(a*.7+.3*math.sin(a*3)),540+1300*math.sin(a*.7+.3*math.sin(a*3)),P(0xFFFFFFFF,.9,stroke=3)) for a in range(9)]
        else:
            g=(q-.18)/.82
            for a in range(9):
                a0,a1=[(z*.7+.3*math.sin(z*3)) for z in(a,a+1)];
                if a==8:a1=math.tau+0*.7
                m=(a0+a1)/2;tri=path([(960,540),(960+1700*math.cos(a0),540+1700*math.sin(a0)),(960+1700*math.cos(m),540+1700*math.sin(m)),(960+1700*math.cos(a1),540+1700*math.sin(a1))],True,False);c.save();c.translate(math.cos(m)*g*500,math.sin(m)*g*300+g*g*2600*(1+.2*(a%3)));c.rotate((a%2*2-1)*g*28,960+500*math.cos(m),540+300*math.sin(m));c.clipPath(tri,doAntiAlias=True);c.drawImage(old,0,0);c.drawPath(tri,P(0xFFFFFFFF,.8,stroke=5));c.restore()
    elif k=="tear":
        g=out(q);nw();zz=[(960+70*math.sin(j*2.3)+40*math.sin(j*5.1),j*60-30) for j in range(20)]
        for sg in(-1,1):
            pp=path(zz+[(960+sg*2200,H+60),(960+sg*2200,-60)],True,False);c.save();c.translate(sg*g*1250,0);c.rotate(sg*g*9,960,1080);c.drawPath(pp,P(0xFF000000,.5,blur=22));c.clipPath(pp,doAntiAlias=True);c.drawImage(old,0,0);c.drawPath(path(zz,False,False),P(0xFFFFFFFF,1,stroke=22));c.restore()
    elif k in("zoom","dive"):
        if q<.5:g=(q*2)**2;[od(sc=1+g*(2.2+j*.25),a=1 if j==0 else .3) for j in range(3)]
        else:g=out(q*2-1);nw(sc=lerp(.55 if k=="zoom" else 1.6,1,g))
        tint(c,INK if k=="zoom" else 0xFFFFE9C8,(1-abs(q*2-1))**2*.75)
    elif k in("eclipse","iris"):
        if q<.55:od();R=lerp(1250,0,io(q/.55));b=skia.Path();b.addRect(skia.Rect(0,0,W,H));b.addCircle(960,540,R);b.setFillType(skia.PathFillType.kEvenOdd);c.drawPath(b,P(0xFF000000));k=="eclipse" and c.drawCircle(960,540,R,P(0xFFFFE9C8,1,stroke=6,blur=6))
        else:c.clear(0xFF000000);b=skia.Path();b.addCircle(960,540,lerp(0,1250,io((q-.55)/.45)));nw(b)
    elif k=="gallery":
        c.clear(0xFF15100C);g=io(q);z=1-.34*math.sin(math.pi*q);c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2-g*(W+260),-H/2);c.drawImage(old,0,0,LIN);c.drawRect(skia.Rect(-20,-20,W+20,H+20),P(0xFFB98A2E,1,stroke=40));c.restore();c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2+(1-g)*(W+260),-H/2);c.clipRect(skia.Rect(0,0,W,H));SH[i][1](c,t,st[i+1]-st[i]);c.restoreToCount(1)
        if q<.97:c.save();c.translate(W/2,H/2);c.scale(z,z);c.translate(-W/2+(1-g)*(W+260),-H/2);c.drawRect(skia.Rect(-20,-20,W+20,H+20),P(0xFFB98A2E,1,stroke=40));c.restore()
def surf(x):return skia.Surface.MakeRenderTarget(x,skia.Budgeted.kNo,skia.ImageInfo.MakeN32Premul(W,H),4)
if __name__=="__main__":
    w,x,s=gpu();s2=surf(x);c=s.getCanvas();a,b=int(sys.argv[1]),min(len(SH),int(sys.argv[2]));T0=time.time();N=0
    for i in range(a,b):
        f=f"build/shots/{i:03}.mp4";n=round((st[i+1]-st[i])*FPS)
        if os.path.exists(f):continue
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1920x1080","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p","-c:v","libx264","-preset","veryfast","-crf","15","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",f+".tmp.mp4"],stdin=subprocess.PIPE)
        for k in range(n):
            t=k/FPS;c.save();frame(c,i,t,s2);c.restoreToCount(1);finish(c,st[i]+t);p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        p.stdin.close();assert p.wait()==0;os.replace(f+".tmp.mp4",f);N+=n;x.freeGpuResources() if i%12==0 else None;print(i,SH[i][0][:36],how(i)[0],n,"frames",round((time.time()-T0)/N*1000),"ms/frame",flush=True)
