from eng import *
from shots1 import silh
S=[];MM=skia.BlendMode
def shot(cue,look=.35):
    def d(f):S.append((cue,f,look));return f
    return d
CR=0xFFC8102E;K="kagurabachi/"
def fish(c,x,y,s,t,col=CR,rot=0,p=1.,wob=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s);w=14*wob*math.sin(t*5)
    b=path([(120,0),(60,-46),(-20,-44),(-90,-8),(-90,8),(-20,44),(60,46)],True);tl_=path([(-85,0),(-170,-60+w),(-215,-50+w*1.5),(-150,w),(-220,60+w*1.5),(-165,62+w)],True)
    for q in(tl_,b):
        c.drawPath(q,P(col,p*.92));ln(c,q,p,0xFF1A1A1A,5,t)
    ln(c,[(20,-46),(-10,-88+w*.4),(-60,-40)],p,0xFF1A1A1A,5,t);c.drawCircle(78,-10,8,P(0xFF1A1A1A,p));ln(c,[(40,-34),(28,0),(40,34)],p,0xFF1A1A1A,4,t);c.restore()
def ink(c,t,x0,y0,x1,y1,p,w=60,col=0xFF101012):
    """Brush slash."""
    n=26;A=[];B=[];L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L,(x1-x0)/L
    for i in range(n+1):
        u=i/n*p;h=w*math.sin(math.pi*min(1,u*1.02))**.7*(.8+.2*math.sin(i*2.7));cv=70*math.sin(math.pi*u);x,y=lerp(x0,x1,u)+nx*cv,lerp(y0,y1,u)+ny*cv;A.append((x+nx*h,y+ny*h));B.append((x-nx*h*.7,y-ny*h*.7))
    c.drawPath(path(A+B[::-1],True),P(col))
    for i in range(18):u,v,s,r=PT[i];q=u*p;c.drawCircle(lerp(x0,x1,q)+nx*(70+v*160),lerp(y0,y1,q)+ny*(70+v*160),2+9*s*s,P(col))
# ---------- 3 KAGURABACHI
@shot("Chihiro's father is hopeless")
def _(c,t,d):
    bg(c,0xFFF4F3EF)
    for i in range(3):r=(t*180+i*220)%660;c.drawOval(skia.Rect(960-r*1.6,640-r*.5,960+r*1.6,640+r*.5),P(0xFF1A1A1A,.25*(1-r/660),stroke=3))
    fish(c,lerp(300,1500,io(t/max(d,3))),560+40*math.sin(t*1.2),1.5,t,rot=6*math.sin(t*1.2),p=seg(t,.1,.7));txt(c,"KAGURABACHI",960,960,120,"big",0xFF1A1A1A,seg(t,.6,1.2),track=14)
@shot("He also makes the deadliest swords")
def _(c,t,d):cover(c,K+"intro2.webp",t/d,(1.02,1.25),(.5,.5),(.48,.54));glow(c,940,600,620,0xFFFF9A3A,.35+.25*noise(t*9));parts(c,"ember",t,90,0xFFFFB25A);tag(c,"Kagurabachi, 2027 anime",t)
def blades(c,t,q,n=6,col=0xFF1A1A1A):
    for i in range(n):
        x=460+i*200;p=out(seg(q,i*.12,i*.12+.3))
        if p>0:c.drawPath(path([(x-7,860),(x-9,300),(x+2,lerp(860,170,p)),(x+10,300),(x+7,860)],True,False) if p>.8 else path([(x-7,860),(x-7,lerp(860,300,p)),(x+7,lerp(860,300,p)),(x+7,860)],True,False),P(col));c.drawRect(skia.Rect(x-34,860,x+34,872),P(col,p));c.drawRect(skia.Rect(x-8,872,x+8,980),P(CR,p))
@shot("Six of them ended a war")
def _(c,t,d):bg(c,0xFFF4F3EF);blades(c,t,seg(t,0,1.4))
@shot("Then sorcerers kill him")
def _(c,t,d):
    k=seg(t,1.5,1.62)
    if t<1.5:bg(c,0xFFF4F3EF);blades(c,t,1);[silh(c,560+i*400,600+(1-out(seg(t,.1,.6)))*500,1.6,0xFF101012) for i in range(3)]
    elif t<1.66:bg(c,CR)
    else:
        bg(c,INK);[c.drawRect(skia.Rect(460+i*200-34,860,460+i*200+34,864),P(IVORY,.25*(1-seg(t,1.7,2.6)))) for i in range(6)];fish(c,960,520,.7,t,p=seg(t,2,2.6),wob=.5)
@shot("They missed the seventh",.5)
def _(c,t,d):bg(c,INK);c.save();q=io(seg(t,0,1.2));cover(c,K+"kv_tall.webp",t/d,(1.12,1.0),(.45,.5),(.45,.56),a=q);c.restore();ln(c,[(560,760),(760,700)],0,IVORY,3,t);glow(c,560,820,500,0xFFFFFFFF,.18*seg(t,1.2,2));tag(c,"Kagurabachi, 2027 key visual",t)
@shot("That's where the story starts")
def _(c,t,d):cover(c,K+"intro1.webp",t/d,(1.12,1.0),(.52,.45),(.5,.5));parts(c,"dust",t,50,0xFFFFE0A0);tag(c,"Kagurabachi, 2027 anime",t)
@shot("Now when that chapter came out")
def _(c,t,d):bg(c,0xFFF4F3EF);month(c,"SEPTEMBER 2023",610,320,700,0xFF1A1A1A,seg(t,0,.7),30,4,None,0,t=t);q=io(seg(t,.4,1.4));dot(c,lerp(200,560,q),lerp(700,268,q),18,t)
@shot("the internet decided this was the next")
def _(c,t,d):
    back_(c,K+"al211496_cover.png",.45,t);card(c,K+"al211496_cover.png",t,960,540,840,ry=lerp(12,-4,t/d),b=16,frame=0xFFFFFFFF)
    for i,(u,v,s,r) in enumerate(PT[:42]):
        a=t-u*2.2
        if a>0:
            x=(330 if i%2 else 1590)+(v-.5)*430;y=1000-a*(260+240*s);z=.4+.7*r;c.save();c.translate(x+20*math.sin(a*3+i),y);c.scale(z*back(seg(a,0,.3)),z*back(seg(a,0,.3)));c.drawPath(path([(0,52),(-58,-4),(-44,-48),(-12,-46),(0,-20),(12,-46),(44,-48),(58,-4)],True),P(CR,1-seg(y,300,60)));c.restore()
    txt(c,"1 CHAPTER",960,1030,130,"big",IVORY,seg(t,1.7,2.2),kind="slam",sh=14)
@shot("It was a bit")
def _(c,t,d):
    bg(c,CR);R_=["PEAK FICTION","BIG FOUR","EDIT #4,812","CLASSIC SINCE 1987","GOAT","POSTER","SEASON 40","HISTORY"]
    for i,s in enumerate(R_):
        a=t-.1-i*.22
        if a>0:u,v,_a,r=PT[i+9];c.save();c.translate(330+(i%4)*420,330+(i//4)*400);c.rotate(-10+20*r);k=back(seg(a,0,.22));c.scale(k,k);c.drawRoundRect(skia.Rect(-195,-120,195,120),6,6,P(IVORY if i%2 else INK));txt(c,s,0,20,50 if len(s)<13 else 32,"wide",INK if i%2 else IVORY,1);c.restore()
    if int(t*6)%7==3:
        for i in range(8):u,v,s,r=PT[int(t*30)%300+i];c.drawRect(skia.Rect(u*W,v*H,u*W+300*s,v*H+30*r+6),P(IVORY,.8,mode=MM.kDifference))
@shot("Then the joke had a problem",.5)
def _(c,t,d):
    q=seg(t,1.4,1.7);bg(c,INK)
    for i in range(8):u,v,_a,r=PT[i+9];c.save();c.translate(330+(i%4)*420,330+(i//4)*400+900*seg(t,.6,1.5)**2);c.rotate(-10+20*r+40*seg(t,.6,1.5));c.drawRoundRect(skia.Rect(-230,-130,230,130),6,6,P(IVORY,.25));c.restore()
    txt(c,"IT WAS ACTUALLY GOOD",960,590,150,"big",IVORY,seg(t,1.5,2.1),kind="fade")
@shot("A year later it won")
def _(c,t,d):
    cover(c,K+"kv.webp",t/d,(1.0,1.06),(.5,.5));tint(c,INK,.72);txt(c,"2024",960,330,90,"wide",CR,seg(t,.1,.5),track=12);txt(c,"No. 1",960,640,330,"big",IVORY,seg(t,.8,1.2),kind="slam");txt(c,"NEXT MANGA AWARDS, PRINT",960,780,66,"wide",IVORY,seg(t,1.3,1.9))
@shot("Today there are more than five")
def _(c,t,d):bg(c,INK);v=5.5*out(seg(t,.4,2));f=font("big",420);s=f"{v:.1f}M+";c.drawString(s,960-f.measureText(s)/2,690,f,P(IVORY));txt(c,"copies",960,800,64,"ui",CR,seg(t,1.8,2.2),kind="fade");fish(c,(200+t*230)%2300-150,900,.55,t,wob=1)
@shot("What gets me is how little")
def _(c,t,d):cover(c,K+"intro3.webp",t/d,(1.05,1.4),(.5,.5),(.38,.46));glow(c,1500,800,700,0xFFFFB45A,.14+.05*noise(t*3))
@shot("He wants six swords back")
def _(c,t,d):cover(c,K+"kv.webp",t/d,(1.3,1.02),(.5,.42),(.5,.5));tag(c,"Kagurabachi, 2027 key visual",t)
@shot("But a page can cheat")
def _(c,t,d):bg(c,0xFFF4F3EF);[ln(c,box(*b,2),1,0xFF1A1A1A,8,t) for b in((250,100,900,880),(1190,100,480,420),(1190,560,480,420))];ink(c,0,330,880,1080,190,1 if t>.7 else 0,54);c.drawRect(skia.Rect(1194,104,1666,516),P(0xFF101012,1. if t>1.7 else 0.))
@shot("Animation has to show you the whole swing")
def _(c,t,d):
    bg(c,0xFFF4F3EF);u=t-.9;p=(seg(u,0,.7)*.18 if u<.7 else .18+.82*out(seg(u,.7,1.05)));c.save();k=1+.12*seg(u,.7,1.05)-.04*seg(u,1.1,2);c.translate(960,540);c.scale(k,k);c.rotate(-3*seg(u,.7,1.05));c.translate(-960,-540)
    if u>-.3:ink(c,t,170,980,1760,120,max(.02,p),88)
    c.restore()
    if .78<u<.86:c.drawPaint(skia.Paint(Color=0xFFFFFFFF,BlendMode=MM.kDifference))
    q=seg(u,1.2,2.2)
    if q>0:fish(c,1100,700+30*math.sin(t),.9,t,rot=-20,p=q)
@shot("Fans have been directing this fight")
def _(c,t,d):
    bg(c,0xFFF4F3EF)
    for i in range(12):
        x,y=60+(i%4)*460,40+(i//4)*345;a=t-.08*i;u,v,s,r=PT[i+40];c.save();c.clipRect(skia.Rect(x,y,x+420,y+310));c.drawRect(skia.Rect(x,y,x+420,y+310),P(INK if i%3==1 else 0xFFFFFFFF));ink(c,t,x+40+300*u,y+20+260*(i%2),x+380-300*u,y+290-260*(i%2),out(((a*.8+r)%1.3)/.5),26,CR if i%3==1 else 0xFF101012);c.restore();ln(c,box(x,y,420,310,2),seg(a,0,.3),0xFF1A1A1A,6,t)
@shot("and the studio Cypic has to beat")
def _(c,t,d):cover(c,K+"kv.webp",t/d,(1.05,1.22),(.5,.5),(.5,.46));txt(c,"CYPIC",330,960,150,"big",IVORY,seg(t,.3,.8),sh=14);tag(c,"Kagurabachi, 2027 key visual",t,1380)
@shot("Saturday April third")
def _(c,t,d):
    bg(c,0xFFF4F3EF);month(c,"APRIL 2027",240,300,700,0xFF1A1A1A,seg(t,0,.6),30,3,None,0,t=t);x,y=240+5.5*100,350;q=io(seg(t,.3,1.2));fish(c,lerp(1700,x,q),lerp(800,y,q),lerp(1.1,.28,q),t,rot=180-150*0+20*(1-q));txt(c,"APRIL",1440,480,170,"big",0xFF1A1A1A,seg(t,.5,.9));txt(c,"3",1440,840,400,"big",CR,seg(t,1.0,1.3),kind="slam")
@shot("No pressure",.12)
def _(c,t,d):bg(c,0xFFF4F3EF);c.save();c.translate(960,540);s=2.4;c.scale(s,s);w=10*math.sin(t*3);b=path([(0,-90),(70,-40),(78,30),(0,90),(-78,30),(-70,-40)],True);[ln(c,[(a*70,0),(a*135,-34+w*a),(a*125,40+w*a)],1,0xFF1A1A1A,4,t) for a in(-1,1)];c.drawPath(b,P(CR));ln(c,b,1,0xFF1A1A1A,4,t);k=.1 if 1.0<t%2.2<1.12 else 1;[c.drawOval(skia.Rect(a*34-13,-22-13*k,a*34+13,-22+13*k),P(0xFF1A1A1A)) for a in(-1,1)];c.drawOval(skia.Rect(-13,32,13,32+16+4*math.sin(t*6)),P(0xFF1A1A1A));c.restore()
# ---------- 4 CHAINSAW MAN
C="chainsaw/";OR=0xFFFF5A1F;CON=0xFF1B1B1D
def spoiler(c,t,d,s1,s2):
    bg(c,CON);
    for i in range(-2,14):c.drawPath(path([(i*180+t*60%180,0),(i*180+90+t*60%180,0),(i*180+30+t*60%180,90),(i*180-60+t*60%180,90)],True,False),P(0xFFFFC21A));c.drawPath(path([(i*180-t*60%180,990),(i*180+90-t*60%180,990),(i*180+30-t*60%180,1080),(i*180-60-t*60%180,1080)],True,False),P(0xFFFFC21A))
    txt(c,"SPOILER",960,560,280,"big",IVORY,seg(t,0,.35),kind="slam");txt(c,s1,960,680,72,"wide",0xFFFFC21A,seg(t,.4,.9));c.drawRoundRect(skia.Rect(460,780,1460,804),12,12,P(IVORY,.2));c.drawRoundRect(skia.Rect(460,780,460+1000*(1-t/max(d,.1)),804),12,12,P(0xFFFFC21A));txt(c,s2,960,880,46,"ui",IVORY,seg(t,.7,1.2),kind="fade")
@shot("Summer twenty twenty-seven The whole world")
def _(c,t,d):cover(c,C+"portal3.jpg",t/d,(2.6,1.05),(.49,.44),(.5,.42),shake=2,t=t);txt(c,"SUMMER 2027",960,1010,130,"big",INK,seg(t,.2,.7),kind="slam");tag(c,"Assassins Arc, 2027 key visual",t,60,80)
@shot("The target is a teenager")
def _(c,t,d):cover(c,C+"portal3.jpg",t/d,(1.7,2.1),(.5,.78),(.5,.82),shake=6,t=t);tag(c,"Assassins Arc, 2027 key visual",t)
@shot("Heads up")
def _(c,t,d):spoiler(c,t,d,"HOW CHAINSAW MAN BEGINS","about half a minute")
@shot("Denji grows up poor")
def _(c,t,d):
    bg(c,CON);glow(c,960,300,900,0xFF6A5A48,.4)
    for i in range(9):
        a=t-.15-i*.28
        if a>0:u,v,s,r=PT[i+60];k=lerp(1.5,1,out(a/.2));c.save();c.translate(560+u*800,330+v*460);c.rotate(-18+36*r);c.scale(k,k);c.drawRect(skia.Rect(-210,-140,210,140),P(0xFFE8E0CE));[c.drawRect(skia.Rect(-180,-100+j*34,180-60*(j%2),-94+j*34),P(0xFF9C937F)) for j in range(4)];txt(c,"DEBT",0,110,110,"big",0xFFB3261E,seg(a,.12,.25),kind="slam");c.restore()
def poch(c,x,y,s,t,p=1.,heart=0):
    c.save();c.translate(x,y);c.scale(s,s);b=path([(-150,40),(-165,-60),(-90,-140),(40,-150),(140,-100),(165,0),(140,90),(-110,100)],True);c.drawPath(b,P(0xFFE8772E,seg(p,.5,.9)));ln(c,b,seg(p,0,.5),IVORY,7,t)
    bl=path([(100,-120),(300,-190),(330,-160),(320,-120),(130,-50)],True);c.drawPath(bl,P(0xFFB9BEC6,seg(p,.5,.9)));ln(c,bl,seg(p,.3,.7),IVORY,6,t)
    for i in range(7):x0=130+i*28+((t*90)%28 if p>=1 else 0);ln(c,[(x0,-131-i*10),(x0+8,-150-i*10),(x0+18,-137-i*10)],seg(p,.6,.9),IVORY,5,t)
    ln(c,[(-120,100),(-125,150)],seg(p,.4,.6),IVORY,8,t);ln(c,[(-50,100),(-50,155)],seg(p,.4,.6),IVORY,8,t);ln(c,[(50,100),(50,155)],seg(p,.4,.6),IVORY,8,t);ln(c,[(115,95),(120,150)],seg(p,.4,.6),IVORY,8,t);ln(c,[(-165,-20),(-215,-60+18*math.sin(t*9)),(-235,-20)],seg(p,.4,.7),IVORY,7,t)
    [c.drawCircle(a,-30,13,P(IVORY,seg(p,.7,.9))) for a in(20,95)];ln(c,[(35,20),(60,34),(88,18)],seg(p,.8,1),IVORY,6,t);c.restore()
@shot("His only friend is Pochita")
def _(c,t,d):bg(c,CON);glow(c,960,560,700,OR,.22);poch(c,930,600+8*abs(math.sin(t*4)),1.9,t,io(seg(t,0,1.6)));txt(c,"POCHITA",960,1050,110,"big",OR,seg(t,.5,1),track=10)
@shot("Most nights they go to bed hungry")
def _(c,t,d):
    bg(c,0xFF131315);a=8*math.sin(t*1.4);c.save();c.translate(960,0);c.rotate(a);ln(c,[(0,-20),(0,260)],1,0xFF8D8A84,5,t);glow(c,0,300,620,0xFFFFC46A,.5+.06*noise(t*11));c.drawCircle(0,300,34,P(0xFFFFE2A6));c.restore();b=ell(960,800,330,64);ln(c,b,seg(t,.1,.8),IVORY,7,t);ln(c,ell(960,795,210,36),seg(t,.4,1),IVORY,5,t);ln(c,[(200,880),(1720,880)],1,0xFF55524C,5,t);c.drawCircle(1010,792,5,P(IVORY,.7))
@shot("Then the people he works for")
def _(c,t,d):
    bg(c,INK if t<d-.0 else INK);W3=[("KILLED",.55),("CUT UP",1.35),("THROWN AWAY",2.1)];cur=None
    for i,(s,a) in enumerate(W3):
        if t>=a:cur=(i,s,a)
    if cur:
        i,s,a=cur;u=t-a
        if u<.07:bg(c,0xFFB3261E)
        z=330 if i<2 else 250;sp=seg(u,.25,.6)*(26+60*u) if i else 0;sh=max(0,1-u*5)*18
        for k in(0,1):c.save();c.translate(noise(t*40)*sh,noise(t*44,2)*sh);c.clipPath(path([(0,0),(W,0),(W,470),(0,600)] if k==0 else [(0,600),(W,470),(W,H),(0,H)],True,False),doAntiAlias=True);c.translate(sp*(1 if k else -1),sp*.35*(1 if k else -1));txt(c,s,960,640,z,"big",IVORY,1);c.restore()
@shot("And Pochita gives Denji",.6)
def _(c,t,d):
    bg(c,0xFF070708);b=.5+.5*max(0,math.sin(t*math.tau*1.05))**6;q=io(seg(t,.4,2.4));glow(c,960,640,420+90*b,0xFFE0322B,.42*q*b+.14*q);ln(c,[(960,-20),(958,300),(964,520)],q,0xFFB3261E,9,t);h=path([(960,760),(850,650),(866,570),(930,560),(960,610),(990,560),(1054,570),(1070,650)],True);c.save();k=1+.05*b;c.translate(960,650);c.scale(k,k);c.translate(-960,-650);c.drawPath(h,P(0xFFE0322B,seg(t,1.4,2.6)));ln(c,h,seg(t,.8,2.2),0xFFFF8A7A,6,t);c.restore()
@shot("He only asks for one thing back")
def _(c,t,d):bg(c,0xFF070708);b=.5+.5*max(0,math.sin(t*math.tau*.95))**6;glow(c,960,470,620+60*b,0xFFE07A4B,.3+.12*b);poch(c,960,470,1.15,t,1);txt(c,"Show me your dream.",960,850,100,"serif",IVORY,seg(t,max(.8,d-2.3),max(1.6,d-1.1)),kind="fade")
@shot("And the dream is bread")
def _(c,t,d):
    bg(c,0xFFFFE3B8);glow(c,960,540,900,0xFFFFFFFF,.4);c.save();c.translate(960,560);c.rotate(-5+2*math.sin(t));b=path([(-300,300),(-310,-120),(-370,-230),(-230,-330),(0,-345),(230,-330),(370,-230),(310,-120),(300,300)],True);c.drawPath(b,P(0xFFE2A55A));ln(c,b,seg(t,0,.7),0xFF6A3A14,12,t);i=path([(-245,250),(-255,-110),(-300,-210),(-190,-280),(0,-290),(190,-280),(300,-210),(255,-110),(245,250)],True);c.drawPath(i,P(0xFFFBE0A8));q=out(seg(t,.7,1.5))
    j=path([(-200*q,130*q),(-215*q,-120*q),(-90*q,-215*q),(80*q,-205*q),(215*q,-130*q),(205*q,120*q),(60*q,170*q),(-70*q,150*q)],True);c.drawPath(j,P(0xFFC2183A));c.drawPath(path([(-150*q,-60*q),(-60*q,-150*q),(40*q,-150*q),(-60*q,-110*q)],True),P(0xFFFFB9C6,.7))
    for x,s in((-120,1.),(30,1.5),(150,.8)):L=q*out(seg(t,1.4,3.6))*190*s;c.drawRoundRect(skia.Rect(x-22,100,x+22,160+L),22,22,P(0xFFC2183A));c.drawCircle(x,158+L,28*q,P(0xFFC2183A))
    c.restore()
@shot("I will never get tired")
def _(c,t,d):cover(c,C+"portal1.jpg",t/d,(1.0,1.3),(.5,.45),(.5,.36));parts(c,"dust",t,40);tag(c,"Chainsaw Man, Season 1",t)
@shot("So here's his problem now")
def _(c,t,d):
    cover(c,C+"portal1.jpg",t/d,(1.6,2.2),(.52,.42),(.53,.41),shake=3,t=t);tint(c,INK,.25);q=out(seg(t,.8,1.6));r=lerp(700,210,q);b=.5+.5*max(0,math.sin(t*math.tau*1.4))**6
    for k in(1,.66,.33):c.drawCircle(960,540,r*k,P(OR,q,stroke=5))
    for a in range(4):an=a*math.pi/2+t*.4;c.drawLine(960+math.cos(an)*r*.8,540+math.sin(an)*r*.8,960+math.cos(an)*r*1.35,540+math.sin(an)*r*1.35,P(OR,q,stroke=7))
    glow(c,960,540,240,RED,.5*b*q);tag(c,"Chainsaw Man, Season 1",t)
LAND=[[(150,260),(300,190),(480,200),(560,300),(470,390),(420,480),(330,430),(220,380)],[(480,540),(600,560),(640,680),(560,880),(500,760),(460,620)],[(880,250),(1000,200),(1060,280),(1000,360),(900,350)],[(900,430),(1060,420),(1140,540),(1060,760),(980,780),(930,600),(870,510)],[(1080,240),(1300,170),(1560,200),(1680,300),(1560,420),(1460,540),(1340,500),(1220,430),(1110,350)],[(1500,700),(1640,680),(1700,780),(1600,850),(1490,800)]]
@shot("Assassins are flying in")
def _(c,t,d):
    bg(c,0xFF16181A);grid(c,IVORY,.06,90);J=(1625,395)
    for b in LAND:p_=path(b,True);c.drawPath(p_,P(0xFF2C3034));ln(c,p_,1,0xFF6B7178,4,t)
    for i,(x,y) in enumerate([(330,300),(560,700),(960,280),(1010,600),(1290,300),(1600,760)]):
        q=io(seg(t,.2+i*.2,1.4+i*.2));mx,my=(x+J[0])/2,min(y,J[1])-170;pts=[((1-u)**2*x+2*u*(1-u)*mx+u*u*J[0],(1-u)**2*y+2*u*(1-u)*my+u*u*J[1]) for u in[k/20 for k in range(21)]];ln(c,pts,q,OR,6,t,rough=0);c.drawCircle(x,y,9,P(OR));m=pts[min(20,int(q*20))];c.drawCircle(*m,10,P(IVORY))
    dot(c,*J,18+8*seg(t,1.4,2),t);txt(c,"TOKYO",1625,330,64,"big",IVORY,seg(t,.3,.7))
@shot("One of them is called Santa Claus")
def _(c,t,d):
    bg(c,0xFF2A2B2E);c.save();persp(c,960,560,-6+t,4,-1.5,1.);c.drawRect(skia.Rect(-520,-470,520,470),P(0xFFF3EEE2));txt(c,"CAST",-450,-350,84,"big",INK,1,"l")
    for i in range(6):
        y=-240+i*120
        if i==3:
            q=out(seg(t,.7,1.15));c.drawRect(skia.Rect(-460,y-66,-460+920*q,y+26),P(0xFFFFE04A));txt(c,"SANTA CLAUS",-440,y,72,"big",INK,1,"l")
        else:c.drawRect(skia.Rect(-440,y-40,-440+[380,520,300,0,460,350][i],y-10),P(0xFFB9B3A5))
    c.restore()
@shot("That's on the official cast list")
def _(c,t,d):bg(c,0xFFFFE04A);txt(c,"SANTA CLAUS",960,600,300,"big",INK,1);[ln(c,[(1560+i*110,760),(1600+i*110,820),(1680+i*110,700)],seg(t,.9+i*.35,1.15+i*.35),0xFF1C7C3C,18,t) for i in range(2)];txt(c,"(yes, really)",960,780,70,"hand",INK,seg(t,.4,1),kind="type")
@shot("Public Safety has to keep him alive")
def _(c,t,d):cover(c,C+"portal3.jpg",t/d,(1.55,1.55),(.2,.8),(.8,.78),shake=2,t=t);tag(c,"Assassins Arc, 2027 key visual",t)
@shot("Tatsuya Yoshihara is directing")
def _(c,t,d):
    q=t/d;cover(c,C+"portal2.jpg",q,(1.0,1.18),(.5,.3),(.5,.42));tint(c,INK,.35);txt(c,"TATSUYA YOSHIHARA",960,900,150,"big",IVORY,seg(t,.1,.7),sh=16);txt(c,"director, MAPPA",960,975,52,"ui",OR,seg(t,.6,1.1),kind="fade");tag(c,"Chainsaw Man – The Movie: Reze Arc",t,60,80)
@shot("and he also made the Reze Arc film")
def _(c,t,d):strip(c,"chainsaw_reze_movie/al171627_banner.jpg",t/d,t,h=660,a=.32,b=.55);tag(c,"Chainsaw Man – The Movie: Reze Arc",t);txt(c,"WATCH THIS FIRST",960,150,110,"big",IVORY,seg(t,max(.5,d-2),max(1,d-1.4)),kind="slam",sh=10)
@shot("Everybody in this arc wants")
def _(c,t,d):cover(c,C+"assassins_teaser.jpg",t/d,(1.02,1.3),(.5,.62),(.5,.66));tint(c,INK,.1+.25*t/d);b=max(0,math.sin(t*math.tau*1.05))**6;glow(c,960,620,500,RED,.3*b)
@shot("Hardly anyone asks",.6)
def _(c,t,d):cover(c,C+"portal3.jpg",t/d,(2.7,2.45),(.5,.79),(.5,.77));tint(c,INK,.25)
@shot("TV series Summer")
def _(c,t,d):
    bg(c,0xFF38393C);[c.drawCircle(u*W,v*H,30+120*s,P(0xFF2F3033,.35,blur=30)) for u,v,s,r in PT[:50]];card(c,C+"assassins_teaser.jpg",t,560,540,980,rz=-2.5,ry=0,b=0);txt(c,"SUMMER",1370,460,230,"big",IVORY,seg(t,.3,.7),kind="slam",sh=12);txt(c,"2027",1370,720,230,"big",OR,seg(t,.5,.9),kind="slam",sh=12);txt(c,"no exact day yet",1370,820,60,"ui",IVORY,seg(t,1.2,1.7),kind="fade")
# ---------- 5 DAN DA DAN
D="dandadan/";YE=0xFFFFD60A;MG=0xFFFF2E88;TQ=0xFF14C8B8
def halft(c,col,t,s=46):
    p=P(col,.5)
    for y in range(-1,H//s+2):
        for x in range(-1,W//s+2):c.drawCircle(x*s+(y%2)*s/2+(t*20)%s,y*s,4+9*(y*s/H),p)
@shot("Okay same summer")
def _(c,t,d):cover(c,D+"s3_kv.webp",out(t/.7),(3.2,1.02),(.52,.24),(.5,.5),shake=5,t=t,ease=lambda x:x);parts(c,"speed",t,60,INK,.8);tag(c,"DAN DA DAN Season 3, July 2027",t)
@shot("Momo believes in ghosts")
def _(c,t,d):bg(c,YE);halft(c,0xFFFF9E00,t);k=back(seg(t,0,.3));c.save();c.translate((1-k)*-600,0);card(c,D+"s3_kv.webp",t*2,700,560,860,rz=-7,crop=(.13,.42,.56,.72),b=20,frame=0xFFFFFFFF);c.restore();txt(c,"GHOSTS",1500,430,190,"big",INK,seg(t,.4,.7),kind="slam");ln(c,[(1300,560),(1390,660),(1640,440+80)],seg(t,.7,.9),TQ,26,t);txt(c,"ALIENS",1500,840,190,"big",INK,seg(t,1.2,1.5),kind="slam");ln(c,[(1280,770),(1720,770)],seg(t,1.6,1.8),MG,26,t)
@shot("Okarun believes in aliens")
def _(c,t,d):bg(c,MG);halft(c,0xFFB3105A,t);k=back(seg(t,0,.3));c.save();c.translate((1-k)*600,0);card(c,D+"s3_kv.webp",t*2,1240,560,860,rz=6,crop=(.55,.5,.93,.8),b=20,frame=0xFFFFFFFF);c.restore();txt(c,"ALIENS",400,430,190,"big",IVORY,seg(t,.4,.7),kind="slam");ln(c,[(200,560),(290,660),(540,520)],seg(t,.7,.9),TQ,26,t);txt(c,"GHOSTS",400,840,190,"big",IVORY,seg(t,1.2,1.5),kind="slam");ln(c,[(180,770),(620,770)],seg(t,1.6,1.8),INK,26,t)
@shot("So they each go and prove")
def _(c,t,d):
    bg(c,TQ);halft(c,0xFF0B8F86,t);c.save();persp(c,960,540,4*math.sin(t),0,-3);c.drawRect(skia.Rect(-560,-360,560,360),P(0xFFFFFFFF));txt(c,"THE BET",0,-210,130,"big",INK,1);[(ln(c,box(-440,-120+i*190,120,120,6),1,INK,10,t),txt(c,s,-260,-15+i*190,130,"big",INK,1,"l")) for i,s in enumerate(("GHOSTS","ALIENS"))];c.restore()
@shot("and they're both right",.15)
def _(c,t,d):
    f=int(t*12)%2 if t<.5 else 0;bg(c,INK if f else YE);txt(c,"BOTH RIGHT",960,680,360,"big",YE if f else INK,1,kind="slam");parts(c,"speed",t,40,MG,.9)
@shot("and it's a disaster")
def _(c,t,d):strip(c,D+"al171018_banner.jpg",out(t/d),t,h=760,a=.05,b=.5,rz=-3);tag(c,"DAN DA DAN, Season 1",t)
@shot("He gets cursed by a granny")
def _(c,t,d):
    bg(c,0xFF2B1650);parts(c,"hspeed",t,70,YE);ln(c,[(-20,860),(1940,860)],1,IVORY,8,t);h=abs(math.sin(t*14))*26
    x=1250;y=790-h;c.save();c.translate(x,y);[ln(c,q,1,IVORY,10,t) for q in([(0,-20),(-30,-150),(30,-220)],[(0,-20),(70*math.sin(t*22),60)],[(0,-20),(-70*math.sin(t*22),60)],[(0,-140),(90,-110+40*math.sin(t*22))])];c.drawCircle(50,-260,46,P(IVORY));c.drawCircle(15,-300,26,P(MG));c.drawCircle(68,-264,7,P(INK));ln(c,[(50,-236),(72,-230),(90,-240)],1,INK,6,t);c.restore()
    q=lerp(700,480,seg(t,.3,2));b=path([(q-200,800),(q-190,720),(q-90,700),(q-40,630),(q+110,630),(q+170,710),(q+230,730),(q+235,800)],True);c.drawPath(b,P(TQ));ln(c,b,1,IVORY,8,t);[c.drawCircle(a,805,38,P(INK)) or c.drawCircle(a,805,38,P(IVORY,1,stroke=8)) for a in(q-110,q+140)]
@shot("she gets abducted",.12)
def _(c,t,d):
    bg(c,0xFF140A2A);y=250+12*math.sin(t*6);c.drawPath(path([(860,y+30),(1060,y+30),(1400,1100),(520,1100)],True,False),P(0xFFB9FF5A,.45+.1*noise(t*9)));c.drawOval(skia.Rect(620,y-60,1300,y+70),P(0xFFB7BCC8));c.drawOval(skia.Rect(800,y-150,1120,y+20),P(TQ,.85));ln(c,ell(960,y+5,340,65),1,IVORY,8,t)
    k=850-out(t/1.2)*380;c.save();c.translate(960,k);c.rotate(30*math.sin(t*4));[ln(c,q,1,INK,11,t) for q in([(0,-60),(0,50)],[(0,50),(-45,120)],[(0,50),(50,115)],[(0,-30),(-70,-80)],[(0,-30),(70,-90)])];c.drawCircle(0,-95,38,P(INK));c.restore()
@shot("then there's a crab",.1)
def _(c,t,d):bg(c,YE);k=back(seg(t,0,.25))*(1+.03*math.sin(t*14));c.save();c.translate(960,560);c.scale(1.7*k,1.7*k);b=ell(0,0,190,120);c.drawPath(b,P(0xFFFF4D2E));ln(c,b,1,INK,9,t);[ln(c,[(s*150,50+i*22),(s*250,20+i*50),(s*270,90+i*52)],1,INK,9,t) for s in(-1,1) for i in range(3)];[(ln(c,[(s*150,-60),(s*250,-150)],1,INK,10,t),ln(c,[(s*250,-150),(s*230,-240),(s*290,-200),(s*330,-250),(s*320,-150),(s*250,-150)],1,INK,10,t)) for s in(-1,1)];[(c.drawCircle(s*55,-140,24,P(IVORY)),c.drawCircle(s*55+6*math.sin(t*9),-140,10,P(INK)),ln(c,[(s*50,-100),(s*55,-120)],1,INK,8,t)) for s in(-1,1)];c.restore()
@shot("there's a haunted house",.1)
def _(c,t,d):bg(c,0xFF2B1650);c.drawCircle(1450,260,120,P(YE));k=back(seg(t,0,.25));c.save();c.translate(960,900);c.scale(k,k);c.rotate(2*math.sin(t*9));b=path([(-330,0),(-330,-380),(-420,-370),(-120,-620),(-60,-560),(-60,-690),(60,-690),(60,-540),(420,-370),(330,-380),(330,0)],True,False);c.drawPath(b,P(INK));ln(c,b,1,IVORY,10,t);[c.drawPath(box(x,-300,120,130,4),P(YE if int(t*9+x)%5 else MG)) for x in(-240,120)];c.drawPath(path([(-60,0),(-60,-170),(0,-210),(60,-170),(60,0)],True),P(MG));c.restore()
@shot("and season two finishes with")
def _(c,t,d):strip(c,D+"al185660_banner.jpg",t/d,t,h=700,a=.62,b=.9,rz=2);parts(c,"speed",t,40,YE,.7);tag(c,"DAN DA DAN, Season 2",t)
@shot("and the robot is a Buddha",.15)
def _(c,t,d):
    bg(c,0xFFFFB300);q=seg(t,.75,1.0)
    for i in range(24):an=i/24*math.tau+t*.4;c.drawPath(path([(960,540),(960+1500*math.cos(an),540+1500*math.sin(an)),(960+1500*math.cos(an+.13),540+1500*math.sin(an+.13))],True,False),P(0xFFFFD95A,q))
    sh=16*max(0,1-(t-1)*3) if t>1 else 0;c.save();c.translate(noise(t*40)*sh,noise(t*37,2)*sh);txt(c,"BUDDHA",960,770,620,"big",0xFFB3261E,q,kind="slam",sh=20);c.restore()
@shot("And somehow it's a love story",.7)
def _(c,t,d):
    bg(c,0xFFFAF6EC);q=seg(t,.1,1)
    for s,x in((1,820),(-1,1100)):
        y=560+3*math.sin(t*2+x);[ln(c,p_,q,INK,9,t) for p_ in([(x,y),(x,y+170)],[(x,y+170),(x-40,y+280)],[(x,y+170),(x+40,y+280)],[(x,y+40),(x+s*70,y+110)],[(x,y+40),(x-s*60,y+120)])];ln(c,ell(x,y-60,56),q,INK,9,t);[c.drawCircle(x+s*(14+i*24),y-64,5,P(INK,q)) for i in range(2)];c.drawCircle(x+s*4,y-38,10,P(MG,.45*seg(t,1.2,1.8)))
@shot("Two awkward kids who'd rather")
def _(c,t,d):
    bg(c,0xFFFAF6EC);card(c,D+"al171018_cover.jpg",t,960,540,lerp(600,520,t/d),b=10,frame=0xFFFFFFFF);q=t/d
    for i in range(70):
        u,v,s,r=PT[i+100];an=u*math.tau;R=lerp(1300,470+r*420,io(q));x,y=960+R*math.cos(an)*1.15,540+R*math.sin(an)*.72;ln(c,[(x-60*s,y+20*math.sin(t*9+i)),(x-20,y-50*r),(x+15,y+45*s),(x+60*r,y-20*math.sin(t*8+i))],1,[INK,MG,TQ,0xFFFFB300][i%4],8,t*2)
    tag(c,"DAN DA DAN, Season 1",t)
@shot("Season three has a new director")
def _(c,t,d):cover(c,D+"s3_kv.webp",t/d,(1.6,1.15),(.5,.5),(.5,.52),shake=2,t=t);txt(c,"TETSUYA WAKANO",960,1040,120,"big",IVORY,seg(t,1.1,1.6),kind="slam",sh=16)
@shot("a mysterious girl called Vamola")
def _(c,t,d):cover(c,D+"s3_kv.webp",t/d,(2.9,2.5),(.52,.5),(.51,.5),rot=lerp(-5,2,t/d));txt(c,"VAMOLA",330,990,170,"big",YE,seg(t,.8,1.2),kind="slam",sh=16)
@shot("and the Slit-Mouthed Woman")
def _(c,t,d):cover(c,D+"s3_kv.webp",out(t/.35),(1.1,2.0),(.5,.3),(.5,.21),shake=4,t=t,ease=lambda x:x);glow(c,960,500,700,YE,.12+.1*noise(t*8));tag(c,"DAN DA DAN Season 3, July 2027",t)
@shot("Science SARU July")
def _(c,t,d):bg(c,YE);halft(c,0xFFFF9E00,t);u=max(0,t-1.0);h=abs(math.sin(u*7))*260*math.exp(-u*2.4) if u>0 else 700*(1-t);txt(c,"SCIENCE SARU",960,240,100,"wide",INK,seg(t,0,.4));txt(c,"JULY",960,900,480,"big",MG,seg(t,.75,1.05),kind="slam");dot(c,1370,470-h,42,t)
@shot("Sleep in June",.15)
def _(c,t,d):bg(c,0xFF2B1650);c.save();c.translate(960,560);c.rotate(3*math.sin(t*1.2));b=box(-270,-290,540,560,26);c.drawPath(b,P(IVORY));c.drawPath(box(-270,-290,540,130,26),P(MG));txt(c,"JUNE",0,-190,100,"big",IVORY,1);[ln(c,[(s*110-45,-20),(s*110,8),(s*110+45,-20)],1,INK,9,t) for s in(-1,1)];o=30+34*io(seg(t,.2,.9))*(1-seg(t,1.4,1.8));c.drawOval(skia.Rect(-34,110-o,34,110+o),P(INK));c.restore();[txt(c,"z",1290+i*70+10*math.sin(t*2+i),420-i*95,90+i*40,"hand",YE,seg(t,.3+i*.3,.6+i*.3),kind="pop") for i in range(3)]
# ---------- 6 NO DATE YET
GR=0xFFB9BDC4;DG=0xFF23262B
@shot("After that the calendar goes blank")
def _(c,t,d):
    bg(c,0xFFD9DBDF);c.save();c.translate(960,540);k=1+.05*t;c.scale(k,k);c.translate(-960,-540)
    for i in range(28):x,y=330+(i%7)*180,180+(i//7)*180;ln(c,box(x+6,y+6,168,168,6),seg(t,i*.02,.4+i*.02),0xFF8A9099,4,t)
    a=t*1.1;dot(c,960+430*math.sin(a),540+240*math.sin(a*1.7),18,t);c.restore()
@shot("Four shows are coming")
def _(c,t,d):
    bg(c,DG)
    for i in range(4):
        c.save();persp(c,390+i*380,540+12*math.sin(t*1.5+i),25*math.sin(t*1.1+i*.7),0,0,back(seg(t,i*.1,.4+i*.1)));c.drawRoundRect(skia.Rect(-150,-220,150,220),14,14,P(0xFF3A3F47));c.drawRoundRect(skia.Rect(-150,-220,150,220),14,14,P(GR,1,stroke=4));txt(c,"?",0,70,220,"big",GR,1);c.restore()
@shot("Asta was born with no magic")
def _(c,t,d):cover(c,"blackclover/visual2.jpg",t/d,(1.02,1.22),(.5,.36),(.48,.4));parts(c,"ember",t,50,0xFFFF4A3A);tag(c,"Black Clover, 2026 season",t)
@shot("A hundred and eighty-three episodes")
def _(c,t,d):cover(c,"blackclover/visual1.jpg",t/d,(1.7,1.3),(.42,.47),(.4,.48),shake=5,t=t);n=int(183*out(seg(t,.1,1.4)));f=font("big",300);s=str(n);c.drawString(s,100,900,f,P(0xFF000000,.6,blur=14));c.drawString(s,100,900,f,P(IVORY));txt(c,"EPISODES",105,1000,74,"wide",0xFFFF4A3A,seg(t,1,1.4),"l",sh=10);tag(c,"Black Clover, 2026 season",t,60,80)
@shot("Black Clover has announced its final season")
def _(c,t,d):
    bg(c,0xFF140F10);glow(c,960,540,800,0xFF7A1A1A,.35);q=io(seg(t,.8,2.2));c.save();c.translate(960,560);c.scale(1.15,1.15);w=300
    c.drawPath(box(0,-330,w,560,8),P(0xFFE9DFC8));[ln(c,[(40,-250+i*60),(260,-250+i*60)],1,0xFFB9AD93,4,t) for i in range(8)]
    c.save();k=math.cos(math.pi*(1-q));c.scale(k if abs(k)>.02 else .02,1);cl_=0xFF2A2224 if k>0 else 0xFFE9DFC8;c.drawPath(box(0,-330,w,560,8),P(cl_));ln(c,box(0,-330,w,560,8),1,0xFFB3261E,6,t)
    if k>0:
        for a in range(5):an=a/5*math.tau-1.57;c.drawCircle(w/2+44*math.cos(an),-70+44*math.sin(an),34,P(0xFFB3261E))
    c.restore();c.restore();txt(c,"FINAL SEASON",480,500,130,"big",IVORY,seg(t,1.2,1.8));txt(c,"no year yet",480,590,56,"ui",0xFFFF6A5A,seg(t,2.2,2.8),kind="fade")
@shot("The manga ended in May")
def _(c,t,d):strip(c,"blackclover/al97940_banner.jpg",t/d,t,h=640,a=.4,b=.55);tag(c,"Black Clover, first series",t);txt(c,"NO YEAR YET",960,985,100,"big",IVORY,seg(t,max(.4,d-1.8),max(.8,d-1.3)),kind="slam",sh=8)
@shot("Blue Lock shut three hundred strikers")
def _(c,t,d):
    bg(c,0xFF050B1A);k=seg(t,1.2,max(3.2,d-.4))
    for i in range(300):
        x,y=225+(i%25)*61,180+(i//25)*61;on=i==162 or (i*37%300)/300>k;c.drawCircle(x,y,15,P(0xFF2F8BFF if on else 0xFF16233F));
        if i==162 and k>=1:glow(c,x,y,170,0xFF2F8BFF,.8)
    txt(c,"300",1810,1010,120,"big",0xFF2F8BFF,seg(t,.1,.5),"r")
@shot("Next up is the Neo Egoist League")
def _(c,t,d):cover(c,"bluelock/nel_visual.png",t/d,(1.0,1.35),(.5,.55),(.5,.22));parts(c,"dust",t,60,0xFF7FC4FF);tag(c,"Blue Lock: Neo Egoist League key visual",t)
@shot("The official site says it's in production")
def _(c,t,d):bg(c,0xFF050B1A);grid(c,0xFF2F8BFF,.1,90);txt(c,"STATUS: IN PRODUCTION",330,560,110,"wide",IVORY,seg(t,.5,1.7),"l",kind="type");n=len("STATUS: IN PRODUCTION");w=tw("STATUS: IN PRODUCTION"[:int(round(n*seg(t,.5,1.7)))],"wide",110);c.drawRect(skia.Rect(345+w,475,400+w,565),P(0xFF2F8BFF,1. if int(t*2.4)%2==0 else 0.))
@shot("Then there's Rudo")
def _(c,t,d):cover(c,"gachiakuta/kv.jpg",t/d,(1.25,1.02),(.5,.5),(.5,.45),shake=3,t=t);tag(c,"Gachiakuta, Season 1",t,60,80);txt(c,"RUDO",250,980,190,"big",IVORY,seg(t,.3,.7),kind="slam",sh=16)
@shot("They threw him off the edge")
def _(c,t,d):cover(c,"gachiakuta/scene2.jpg",t/d,(1.7,1.05),(.5,.12),(.5,.75),shake=5,t=t,rot=lerp(-7,0,out(t/d)));parts(c,"hspeed",t,0);y=lerp(-100,900,(t/d)**1.6);c.save();c.translate(960,y);c.rotate(t*150);c.scale(.6,.6);[ln(c,q,1,INK,20,t) for q in([(0,-60),(0,50)],[(0,50),(-55,110)],[(0,50),(60,100)],[(0,-30),(-80,-70)],[(0,-30),(80,-80)])];c.drawCircle(0,-95,40,P(INK));c.restore();tag(c,"Gachiakuta, Season 1",t)
@shot("and he turned rubbish into a weapon")
def _(c,t,d):strip(c,"gachiakuta/al178025_banner.jpg",t/d,t,h=760,a=.12,b=.6,rz=-2);tag(c,"Gachiakuta, Season 1",t)
@shot("He still has to get back up there")
def _(c,t,d):cover(c,"gachiakuta/scene1.jpg",t/d,(1.35,1.35),(.5,.9),(.5,.08));glow(c,960,0,900,0xFFFFE0A8,.35*t/d);tag(c,"Gachiakuta, Season 1",t)
@shot("date not announced")
def _(c,t,d):bg(c,0xFFB53A22);k=lerp(1.4,1,out(t/.3));c.save();c.translate(960,540);c.scale(k,k);c.translate(-960,-540);card(c,"gachiakuta/al204436_banner.jpg",t,900,540,880,rz=-2,b=0);c.restore();txt(c,"2027",1690,960,200,"big",YE,seg(t,.3,.6),kind="slam",sh=16);tag(c,"Gachiakuta Season 2 art",t)
@shot("And Blue Box")
def _(c,t,d):cover(c,"bluebox/2nd_5.jpg",t/d,(1.0,1.12),(.5,.2),(.5,.33));glow(c,1500,120,800,0xFFFFFFFF,.35+.06*noise(t));txt(c,"BLUE BOX",1500,960,190,"big",0xFF1668A8,seg(t,.3,.9));tag(c,"Blue Box, Season 2",t,60,80)
@shot("A school gym early in the morning")
def _(c,t,d):
    grad(c,0xFFDDF1FB,0xFFFFE9C9);L=lerp(-300,500,t/d);c.drawPath(path([(L,0),(L+420,0),(L+1100,1080),(L+300,1080)],True,False),P(0xFFFFFFFF,.55));ln(c,[(80,820),(1840,820)],seg(t,0,.6),0xFF2A5F86,7,t);ln(c,box(620,180,680,640,4),seg(t,.1,1),0xFF2A5F86,7,t);ln(c,[(960,180),(960,820)],seg(t,.4,1),0xFF2A5F86,6,t);[ln(c,box(660+i*330,240,270,200,4),seg(t,.4,1.1),0xFF2A5F86,5,t) for i in range(2)]
    def shoe(x,col):b=path([(x-80,890),(x-84,830),(x-40,815),(x-10,845),(x+60,858),(x+86,890)],True);q=seg(t,.9,1.4);c.drawPath(b,P(col,q));ln(c,b,q,0xFF2A5F86,6,t);ln(c,[(x-90,898),(x+92,898)],q,0xFF2A5F86,8,t)
    shoe(480,0xFFFFFFFF);shoe(560,0xFFFFFFFF)
    if t>1.6:shoe(1380,0xFF8FD0F2);shoe(1460,0xFF8FD0F2)
@shot("Season three was announced right after")
def _(c,t,d):cover(c,"bluebox/s3_og.jpg",t/d,(1.35,1.6),(.42,.4),(.44,.42));parts(c,"dust",t,50);txt(c,"SEASON 3",430,900,150,"big",IVORY,seg(t,.3,.8),sh=16);txt(c,"no year given",430,975,54,"ui",IVORY,seg(t,1.4,2),kind="fade",sh=6);tag(c,"Blue Box, Season 2 art",t,60,80)
@shot("It's the softest show here")
def _(c,t,d):
    bg(c,0xFFDDF1FB);u=d*.62;h=seg(t,u-.25,u);k=0 if t<u else math.exp(-(t-u)*3);c.save();c.translate(960,560);c.rotate(-7*k*math.cos((t-u)*20) if t>=u else 0);c.translate(-960,-560);txt(c,"BLUE BOX",960,660,330,"big",0xFF2F9AD6,seg(t,0,.5));c.restore()
    x,y=(lerp(2000,1330,h),lerp(100,420,h)) if t<u else (1330+(t-u)*260,420-420*(t-u)+900*(t-u)**2);c.save();c.translate(x,y);c.rotate(200+t*200*(t>u));c.drawCircle(0,0,26,P(0xFFE0322B));b=path([(-20,-16),(-70,-90),(70,-90),(20,-16)],True,False);c.drawPath(b,P(0xFFFFFFFF));ln(c,b,1,0xFF2A5F86,5,t);c.restore()
