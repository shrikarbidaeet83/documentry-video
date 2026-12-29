from eng import *
from shots1 import sofa,hat,silh,FOUR
from shots2 import spoiler
import shots2
S=[];MM=skia.BlendMode
def shot(cue,look=.35):
    def d(f):S.append((cue,f,look));return f
    return d
YE=0xFFFFC65A;CU=0xFFD98A3D;DK=0xFF1A120C
# ---------- 7 OCTOBER
def wall(c,t,lit,z=1.):
    for i in range(12):
        x=(i%4-1.5)*400;y=(i//4-1)*300;on=i==9;c.save();persp(c,960,540,-18+10*io(t/6),8,0,z);c.translate(x,y);c.drawRoundRect(skia.Rect(-180,-130,180,130),14,14,P(0xFFF4EDDD if on and lit>0 else 0xFF17181C,1 if not on else max(lit,.0)))
        if on and lit<1:c.drawRoundRect(skia.Rect(-180,-130,180,130),14,14,P(0xFF17181C,1-lit))
        c.drawRoundRect(skia.Rect(-180,-130,180,130),14,14,P(0xFF34363D,1,stroke=3));txt(c,MON[i],0,42,120,"big",RED if on and lit>.3 else 0xFF3E4149,1);c.restore()
@shot("And then October",.35)
def _(c,t,d):
    on=d-1.75;bg(c,0xFF060608);l=seg(t,on,on+.15);u=max(0,t-on);z=.95+.02*t+.55*io(seg(u,.1,1.6));c.save();k=io(seg(u,.1,1.6));c.translate(-230*k,-330*k);wall(c,t,l,z);c.restore()
    if u>0:glow(c,960,560,1100,0xFFFFD9A0,.55*math.exp(-u*1.6)+.12);c.drawRect(skia.Rect(0,556,W,564),P(0xFFFFE9C8,math.exp(-u*3)));parts(c,"dust",t,70,YE,seg(u,0,1))
G="dungeon/"
@shot("A dragon swallows Laios's sister")
def _(c,t,d):cover(c,G+"s1_vis3.webp",t/d,(1.0,2.0),(.6,.2),(.66,.2),shake=2,t=t);glow(c,960,560,600,0xFFFF7A2A,.2+.12*noise(t*7));parts(c,"ember",t,50,YE);tag(c,"Delicious in Dungeon, Season 1",t);txt(c,"DELICIOUS IN DUNGEON",960,1000,0.1,"big",IVORY,0)
@shot("He's broke he's out of food")
def _(c,t,d):
    bg(c,0xFFE7D3AC);grad(c,0xFFF0E0BD,0xFFC9A66B,rad=True);txt(c,"MENU",960,240,150,"serif",0xFF4A2A12,1)
    for i,s in enumerate(("Bread","Rice","Meat","Anything")):
        y=390+i*140;txt(c,s,520,y,90,"serif",0xFF4A2A12,seg(t,.1+i*.08,.4+i*.08),"l");ln(c,[(900,y-20),(1250,y-20)],seg(t,.3,.6),0xFF9C7B45,3,t);txt(c,"0 G",1400,y,90,"serif",0xFFB3261E,seg(t,.4+i*.2,.6+i*.2),"r");ln(c,[(490,y-34),(900,y-46),(1430,y-28)],seg(t,.9+i*.35,1.15+i*.35),0xFFB3261E,11,t)
@shot("and he has to reach her before")
def _(c,t,d):cover(c,G+"s1_vis1.webp",t/d,(1.0,1.9),(.5,.68),(.49,.795),rot=t*2.2);tag(c,"Delicious in Dungeon, Season 1",t)
@shot("So he starts cooking the monsters")
def _(c,t,d):cover(c,G+"s1_vis2.webp",t/d,(1.3,1.02),(.5,.52),(.5,.3));glow(c,960,820,700,0xFFFF8A2A,.2+.08*noise(t*6));parts(c,"ember",t,70,YE);tag(c,"Delicious in Dungeon, Season 1",t)
@shot("Spoiler for the end of season one")
def _(c,t,d):spoiler(c,t,d,"DELICIOUS IN DUNGEON, SEASON 1 ENDING","about fifteen seconds")
@shot("They do bring Falin back")
def _(c,t,d):cover(c,G+"s1_vis4.webp",t/d,(1.0,1.5),(.5,.35),(.5,.2));parts(c,"ember",t,40,RED);tag(c,"Delicious in Dungeon, Season 1",t)
@shot("and she ends up part dragon")
def _(c,t,d):cover(c,G+"s2_vis1.webp",t/d,(1.55,1.5),(.3,.42),(.72,.4));parts(c,"dust",t,50);tag(c,"Delicious in Dungeon, Season 2 key visual",t)
@shot("So the new plan")
def _(c,t,d):
    bg(c,DK);glow(c,960,620,800,CU,.35);txt(c,"THE PLAN",960,200,90,"wide",CU,seg(t,0,.4),track=12);u=t-max(.8,d-2.3);p_=ell(960,640,430,120);c.drawPath(p_,P(0xFF3B2A1C));ln(c,p_,1,IVORY,8,t);ln(c,ell(960,630,300,78),1,IVORY,5,t);[ln(c,[(400+i*26,420),(400+i*26,560)],1,IVORY,7,t) for i in range(3)];ln(c,[(400,560),(426,610),(452,560)],1,IVORY,7,t);ln(c,[(426,610),(426,860)],1,IVORY,9,t);ln(c,[(1500,860),(1500,430),(1545,520),(1540,630),(1500,640)],1,IVORY,8,t)
    b=path([(740,620),(790,540),(900,500),(960,440),(1010,500),(1120,530),(1200,600),(1120,650),(960,670),(820,660)],True);c.drawPath(b,P(0xFFB3401E));ln(c,b,1,IVORY,7,t);[ln(c,[(850+i*70,590+10*math.sin(t+i)),(880+i*70,565),(905+i*70,592)],1,0xFFFFB07A,5,t) for i in range(4)];[ln(c,[(820+i*140,430-20*math.sin(t*2+i)),(835+i*140,390),(815+i*140,350),(832+i*140,310)],1,IVORY,5,t,a=.5) for i in range(3)]
    txt(c,"EAT THE DRAGON",960,960,170,"big",IVORY,seg(u,0,.5),kind="slam",sh=10)
@shot("It's the stupidest plan of the year")
def _(c,t,d):cover(c,G+"s1_vis2.webp",t/d,(1.3,1.5),(.45,.3),(.42,.33));glow(c,1100,900,800,0xFFFF8A2A,.22+.08*noise(t*6));tag(c,"Delicious in Dungeon, Season 1",t)
def poster(c,t,n,a,b,col,crop=None,sub="date not announced"):
    back_(c,n,.45,t);card(c,n,t,560,540,900,ry=lerp(18,3,out(t/1.2)),b=10,crop=crop);txt(c,a,1370,360,84,"wide",IVORY,seg(t,.1,.6));txt(c,"OCTOBER",1370,640,250,"big",col,seg(t,.3,.7),kind="slam",sh=14);txt(c,b,1370,770,60,"ui",IVORY,seg(t,.8,1.3),kind="fade")
@shot("Studio Trigger on Netflix")
def _(c,t,d):poster(c,t,G+"s2_vis1.webp","SEASON 2","Studio Trigger, on Netflix",CU)
Y="spy/";GN=0xFF2F5D50;CRM=0xFFF4E3C8;PK=0xFFF29BB0
@shot("Across the street a man is lying")
def _(c,t,d):bg(c,CRM);grad(c,0xFFF9EBD2,0xFFE3C79C);ln(c,[(0,960),(1920,960)],1,GN,8,t);card(c,Y+"al140960_cover.jpg",t,lerp(760,900,t/d),520,860,ry=lerp(-12,8,t/d),b=26,frame=0xFFFFFFFF);tag(c,"SPY x FAMILY, Season 1",t)
@shot("He's a spy she's an assassin")
def _(c,t,d):
    bg(c,GN)
    for i,(s,n,x) in enumerate((("HE IS A","SPY",560),("SHE IS AN","ASSASSIN",1360))):
        q=back(seg(t,i*.75,.35+i*.75));c.save();c.translate(x,540+(1-q)*700);c.rotate(-3+6*i);c.drawRect(skia.Rect(-330,-380,330,380),P(CRM));c.drawRect(skia.Rect(-330,-420,-80,-380),P(CRM));txt(c,s,-280,-250,70,"wide",INK,1,"l");[c.drawRect(skia.Rect(-280,130+j*60,280-90*(j%2),165+j*60),P(INK)) for j in range(3)];txt(c,n,0,60,210 if i==0 else 150,"big",0xFFB3261E,1);k=1-io(seg(t,.45+i*.75,.8+i*.75));c.drawRect(skia.Rect(-290,-130,-290+580*k,90),P(INK));c.restore()
@shot("and the only one who knows")
def _(c,t,d):
    bg(c,PK);
    for i in range(9):r=(t*230+i*150)%1350;c.drawCircle(960,520,r,P(0xFFFFFFFF,.55*(1-r/1350),stroke=9))
    card(c,Y+"al177937_cover.jpg",t,960,540,900,b=16,frame=0xFFFFFFFF,crop=(0,.12,1,.72),ry=5*math.sin(t));tag(c,"SPY x FAMILY, Season 3",t)
@shot("She's also failing maths")
def _(c,t,d):
    bg(c,CRM);c.save();c.translate(960,560);c.rotate(-4);c.drawRect(skia.Rect(-420,-500,420,500),P(0xFFFFFFFF));ln(c,box(-420,-500,840,1000,2),1,GN,6,t);txt(c,"MATHS TEST",-370,-380,90,"big",GN,1,"l");[txt(c,s,-350,-220+i*150,84,"hand",INK,1,"l") for i,s in enumerate(("7 + 5 = 75","9 - 4 = peanut","3 x 3 = ?","8 / 2 = Bond"))];[ln(c,[(230+j*60*(1),-270+i*150),(290-j*60*1+0,-210+i*150)],seg(t,.3+i*.12,.45+i*.12),RED,12,t) for i in range(4) for j in(0,1)];q=seg(t,.9,1.1);c.save();c.rotate(12);txt(c,"F",250,460,300,"big",RED,q,kind="slam");c.restore();c.restore()
@shot("The family was meant to be a cover")
def _(c,t,d):strip(c,Y+"al140960_banner.jpg",t/d,t,h=640,a=.72,b=.28);tag(c,"SPY x FAMILY, Season 1",t);txt(c,"COVER STORY",960,150,110,"big",IVORY,seg(t,.8,1.3),kind="slam",sh=10)
@shot("Three seasons in I don't think Loid")
def _(c,t,d):
    bg(c,CRM);q=seg(t,0,1.2);c.save();c.translate(960,540);k=lerp(1.0,1.12,t/d);c.scale(k,k);c.translate(-960,-540);[ln(c,p_,q,GN,9,t) for p_ in(box(460,200,1000,680,4),[(960,200),(960,560)],[(460,560),(820,560)],[(1080,560),(1460,560)])];w=lerp(170,14,io(seg(t,1.2,d-.5)));c.drawRect(skia.Rect(960-w,872,960+w,890),P(CRM));ln(c,[(960-w,880),(960-w,880-w*1.0)],1,RED,10,t);[txt(c,s,x,y,54,"hand",GN,seg(t,.7,1.2)) for s,x,y in(("Anya",700,390),("Yor",1210,390),("Loid",960,740))];c.restore();txt(c,"way out",960,970,56,"hand",RED,seg(t,1,1.5))
@shot("That's the real danger in this show")
def _(c,t,d):strip(c,Y+"al177937_banner.jpg",t/d,t,h=620,a=.38,b=.56);tag(c,"SPY x FAMILY, Season 3",t);txt(c,"SPY x FAMILY  SEASON 4",960,150,92,"big",IVORY,seg(t,max(.4,d-3),max(.9,d-2.4)),sh=10);txt(c,"OCTOBER",960,1010,130,"big",PK,seg(t,max(.6,d-2.6),max(1,d-2.1)),kind="slam",sh=10)
J="jjk/";BR=0xFFC01823
@shot("Now lock the door",.6)
def _(c,t,d):
    q=io(seg(t,.7,1.1));bg(c,0xFF2B2320 if q<1 else INK);tint(c,INK,.75*q);b=box(860,420,200,300,18);c.drawPath(b,P(0xFF4A3B33));ln(c,b,1,IVORY,7,t);c.save();c.translate(960,530);c.rotate(90*q);c.drawCircle(0,0,46,P(0xFF8D7A5E));ln(c,ell(0,0,46),1,IVORY,6,t);c.drawRoundRect(skia.Rect(-12,-60,12,60),8,8,P(IVORY));c.restore();c.drawCircle(960,640,14,P(INK));c.drawRect(skia.Rect(954,640,966,685),P(INK));ln(c,[(560,0),(560,1080)],1,0xFF6B5A4E,6,t)
@shot("Big spoilers for seasons two")
def _(c,t,d):spoiler(c,t,d,"JUJUTSU KAISEN, SEASONS 2 AND 3","behind? jump ahead thirty seconds")
@shot("Gojo the strongest sorcerer alive")
def _(c,t,d):
    bg(c,INK);glow(c,960,520,700,0xFF3C6BFF,.4*(1-seg(t,1.6,2.8)));q=io(seg(t,1.2,2.6));a=t*22;s=lerp(1.9,1,q)
    R1,R2=math.radians(a+30),math.radians(24+6*math.sin(t));h=200*s
    def pj(x,y,z):
        x,z=x*math.cos(R1)+z*math.sin(R1),-x*math.sin(R1)+z*math.cos(R1);y,z=y*math.cos(R2)-z*math.sin(R2),y*math.sin(R2)+z*math.cos(R2);k=1500/(1500-z);return 960+x*k,480+y*k,z
    FC=[]
    for ax in range(3):
        for sg in(-1,1):
            def pt(u,v,ax=ax,sg=sg):o=[0,0,0];o[ax]=sg*h;o[(ax+1)%3]=u*h;o[(ax+2)%3]=v*h;return pj(*o)
            FC.append((pt(0,0)[2],pt))
    for z,pt in sorted(FC,key=lambda f:f[0]):
        b=path([pt(u,v)[:2] for u,v in((-1,-1),(1,-1),(1,1),(-1,1))],True,False);c.drawPath(b,P(0xFF1B1D24,.25+.7*q));ln(c,b,1,IVORY,6,t)
        for u,v in((-.5,-.5),(.5,-.5),(0,0),(-.5,.5),(.5,.5)):
            o=.12*(1-.85*(math.sin(t*2+u*7+v*3+z*.01)>.93));e=path([pt(u-.22,v)[:2],pt(u,v-o)[:2],pt(u+.22,v)[:2],pt(u,v+o)[:2]],True);c.drawPath(e,P(BR,.95));X,Y_,_z=pt(u,v);c.drawCircle(X,Y_,10,P(INK))
    txt(c,"SEALED",960,1010,140,"big",IVORY,seg(t,2.2,2.6),kind="slam")
@shot("The man who planned it")
def _(c,t,d):
    grad(c,0xFF4A0A10,0xFF0A0507);q=io(seg(t,.5,max(1.5,d-1)));silh(c,960,480,2.0,0xFF08080A);silh(c,lerp(1700,960,q),480,2.0,BR,.75*(1-.4*q))
    if q>.97:ln(c,[(915,235),(960,228),(1005,236)],seg(t,d-1,d-.5),IVORY,6,t);[ln(c,[(925+i*16,222),(927+i*16,246)],seg(t,d-.9,d-.4),IVORY,4,t) for i in range(5)]
JP=[[(1290,150),(1400,120),(1480,190),(1420,290),(1310,300),(1250,230)],[(1240,330),(1300,360),(1290,470),(1240,560),(1130,640),(1000,690),(860,720),(720,760),(690,720),(820,650),(960,610),(1080,520),(1150,420)],[(840,770),(930,760),(960,810),(880,850),(820,820)],[(600,790),(690,790),(710,880),(650,970),(580,930),(570,850)]]
@shot("And he's turned Japan into a game")
def _(c,t,d):
    bg(c,0xFF0C0506);c.save();c.translate(-10,0);[(c.drawPath(path(b,True),P(0xFF2A1013)),ln(c,path(b,True),seg(t,0,.7),IVORY,6,t)) for b in JP]
    for i,(x,y) in enumerate(((1360,210),(1230,460),(1080,560),(890,680),(640,870))):
        u=t-.6-i*.28
        if u>0:h=max(0,1-u*6);c.drawArc(skia.Rect(x-80,y-80-h*300,x+80,y+80-h*300),180,180,True,P(BR,.65));c.drawArc(skia.Rect(x-80,y-80-h*300,x+80,y+80-h*300),180,180,True,P(IVORY,1,stroke=4));r=80+u*200;c.drawOval(skia.Rect(x-r,y-r*.3,x+r,y+r*.3),P(BR,max(0,.7-u),stroke=6))
    c.restore()
@shot("Go nineteen days without a point")
def _(c,t,d):
    q=seg(t,.7,max(1.4,d-1.1));n=int(round(19*(1-q)));bg(c,INK if n else BR);f=font("big",760);s=str(n);pu=1+.05*math.exp(-((q*19)%1)*5)*(0<q<1);c.save();c.translate(960,540);c.scale(pu,pu);c.drawString(s,-f.measureText(s)/2,270,f,P(IVORY if n else INK));c.restore();txt(c,"DAYS",1560,810,110,"wide",BR if n else INK,1)
@shot("Yuji never wanted to play")
def _(c,t,d):back_(c,J+"al172463_cover.jpg",.45,t);parts(c,"hspeed",t,30,BR,.6);card(c,J+"al172463_cover.jpg",t,960,540,lerp(860,1000,t/d),b=8,frame=INK,crop=(0,.28,1,.86),ry=lerp(-8,6,t/d));tag(c,"JUJUTSU KAISEN, Season 3",t)
@shot("Part one stopped in March")
def _(c,t,d):strip(c,J+"al172463_banner.jpg",t/d,t,h=860,a=.44,b=.53);txt(c,"PART ONE",330,900,130,"big",IVORY,seg(t,.1,.5),kind="slam",sh=10);ln(c,[(130,850),(330,840),(540,856)],seg(t,.7,1),INK,16,t);tag(c,"JUJUTSU KAISEN, Season 3",t)
@shot("Part two is the rest of the bill")
def _(c,t,d):poster(c,t,J+"al209895_cover.jpg","SEASON 4","part two, MAPPA",BR);[c.drawCircle(u*W,v*H if v>.5 else 0,(20+160*s)*seg(t,.3+r,2+r),P(0xFF000000,.35,blur=20)) for u,v,s,r in PT[:16]]
@shot("It's from MAPPA who also have")
def _(c,t,d):
    bg(c,0xFFE9E3D6);txt(c,"MAPPA, 2027",960,170,110,"big",INK,seg(t,0,.4))
    for i in range(12):x=330+(i%6)*220;y=290+(i//6)*220;b=box(x,y,190,180,8);ln(c,b,1,INK,5,t);txt(c,MON[i],x+95,y+115,70,"big",INK,1)
    ln(c,[(320,530),(540,480),(760,520),(770,660),(540,715),(330,690),(305,560),(420,490)],seg(t,.9,1.5),0xFFFF5A1F,13,t);ln(c,[(970,520),(1100,495),(1190,540),(1185,690),(1080,715),(975,680),(960,560),(1040,500)],seg(t,1.7,2.2),BR,13,t);txt(c,"Chainsaw Man",1420,560,0.1,"hand",INK,0)
    u=out(seg(t,max(1.5,d-2.4),max(2,d-1.8)));c.save();c.translate(lerp(2300,1560,u),880);b=path([(-120,-90),(-105,100),(105,100),(120,-90)],True,False);c.drawPath(b,P(0xFFFFFFFF));ln(c,b,1,INK,9,t);ln(c,[(118,-50),(190,-40),(185,50),(108,55)],1,INK,9,t);c.drawOval(skia.Rect(-112,-104,112,-74),P(0xFF5A3418));[ln(c,[(-50+i*50,-130),(-35+i*50,-170-10*math.sin(t*3+i)),(-55+i*50,-215)],1,INK,5,t,a=.5) for i in range(3)];c.restore();txt(c,"feed them",1080,920,120,"hand",BR,seg(t,max(1.8,d-1.8),max(2.4,d-1)),kind="type")
# ---------- FRIEREN
DU=0xFF1E2B45;PL=0xFFDFE8F2;GO=0xFFE2B65B
def hill(c,t,sky=(0xFF31456B,0xFFB9A9B8),y=760,col=0xFF17233A):
    grad(c,*sky);b=path([(-60,y+40),(300,y-20),(700,y+20),(1100,y-30),(1500,y),(1980,y-50),(1980,1200),(-60,1200)],True);c.drawPath(b,P(col))
    for i,(u,v,s,r) in enumerate(PT[:220]):x=u*W;y0=y+30+v*300;h=14+30*s;c.drawLine(x,y0,x+math.sin(t*1.3+u*9)*9,y0-h,P(0xFF3A5276,.6,stroke=2.4))
def fig(c,x,y,s,t,col=0xFF0D1524,staff=True):
    c.save();c.translate(x,y);c.scale(s,s);w=5*math.sin(t*1.5);c.drawPath(path([(-30,0),(-20,-70),(-10,-100),(10,-100),(20,-70),(34+w,0)],True,False),P(col));c.drawCircle(0,-116,19,P(col));[c.drawPath(path([(a*14,-120),(a*34+w,-70),(a*30+w,-34),(a*18,-60)],True),P(col)) for a in(-1,1)]
    if staff:c.drawLine(44,-150,40,2,P(col,1,stroke=5));c.drawCircle(44,-156,10,P(RED))
    c.restore()
@shot("And then there's Frieren",.9)
def _(c,t,d):hill(c,t);k=1+.02*t;c.save();c.translate(960,740);c.scale(k,k);fig(c,0,0,.8,t);c.restore();[c.drawCircle(u*W,v*560,1+2*s,P(PL,.3+.4*r*abs(math.sin(t+r*9)))) for u,v,s,r in PT[:70]];parts(c,"petal",t,14,PL,.6)
def statue(c,t,p=1.,fl=0.,col=PL):
    q=p;[ln(c,z,q,col,7,t) for z in([(800,860),(1120,860)],[(830,860),(830,790),(1090,790),(1090,860)],[(900,790),(890,640),(880,520),(915,440),(1005,440),(1040,520),(1030,640),(1020,790)],[(880,520),(820,640),(850,700)],[(1040,520),(1090,600),(1080,690)],[(1080,690),(1084,420)],[(1058,470),(1108,470)],[(960,440),(958,790)])];ln(c,ell(960,385,46,54),q,col,7,t);ln(c,[(914,380),(930,330),(970,322),(1004,345),(1006,384)],q,col,7,t)
    for i in range(26):
        u,v,s,r=PT[i+30];g=out(seg(fl,i*.02,.5+i*.02))
        if g>0:x=640+u*640;h=(30+60*s)*g;ln(c,[(x,875),(x+4*math.sin(t+i),875-h)],1,0xFF7FA58B,4,t);[c.drawCircle(x+4*math.sin(t+i)+9*g*math.cos(a*1.256),875-h+9*g*math.sin(a*1.256),6*g,P(PL)) for a in range(5)]
@shot("A hero named Himmel saves the world")
def _(c,t,d):
    P4=[(0xFF6FA8C9,0xFFCFE3C8),(0xFF7FB2D9,0xFFEFE6B8),(0xFFC98A5A,0xFFE9C79A),(0xFF6B7C98,0xFFD5DCE6)];q=cl(t/d,0,.999)*4;i=int(q);f=io(seg(q%1,.7,1));a,b=P4[i],P4[min(3,i+1)];mix=lambda x,y:0xFF000000|sum(int(lerp((x>>k)&255,(y>>k)&255,f))<<k for k in(0,8,16));grad(c,mix(a[0],b[0]),mix(a[1],b[1]));tint(c,DU,.35);ln(c,[(0,880),(1920,880)],1,PL,5,t)
    if i==2:parts(c,"petal",t,50,0xFFF0A860)
    if i==3:parts(c,"snow",t,120,PL)
    if i==0:parts(c,"petal",t,40,0xFFFFD5E0)
    statue(c,t,io(seg(t,0,2)))
@shot("That's the first episode",.6)
def _(c,t,d):grad(c,0xFF6B7C98,0xFFD5DCE6);tint(c,DU,.35);ln(c,[(0,880),(1920,880)],1,PL,5,t);statue(c,t,1,seg(t,.3,d));parts(c,"snow",t,max(0,int(80*(1-t/d))),PL)
@shot("Frieren stands at his funeral",.5)
def _(c,t,d):
    bg(c,DU);parts(c,"rain",t,50,PL,.5);hill_=path([(-60,900),(500,860),(1400,870),(1980,900),(1980,1200),(-60,1200)],True);c.drawPath(hill_,P(0xFF0F1828))
    for i in range(9):silh(c,250+i*120+(130 if i>4 else 0)*2,760+6*(i%3),.55+.04*(i%2),0xFF0A111D)
    fig(c,960,880,1.15,t,0xFF2F4163,False)
@shot("She's an elf she's lived")
def _(c,t,d):
    bg(c,DU);[c.drawCircle(u*W,v*H,1+2*s,P(PL,.25*r)) for u,v,s,r in PT[:120]];q=io(seg(t,1.8,d-.6));k=60**q;X=1500;c.save();c.translate(960,540);c.scale(k,1);c.translate(-lerp(960,X,min(1,q*1.6)),0);x0,x1=140,1780;c.drawRect(skia.Rect(lerp(x0,x0,1),-3,lerp(x0,x1,out(seg(t,0,1.4))),3),P(PL));c.drawRect(skia.Rect(X-8.2/1,-34,X+8.2/1,34),P(GO,seg(t,1.5,2)));c.restore();txt(c,"1,000+ YEARS",960,350,130,"big",PL,seg(t,.2,.8),a=1-seg(q,.1,.4));txt(c,"ten years with Himmel",960,700,72,"serif",GO,seg(q,.5,1),kind="fade")
@shot("went by like a long weekend",.2)
def _(c,t,d):bg(c,DU);b=box(700,300,520,460,10);ln(c,b,1,PL,7,t);[(txt(c,s,830+i*260,480,110,"big",PL,1),ln(c,box(740+i*260,540,180,170,6),seg(t,.1,.6),PL,5,t)) for i,s in enumerate(("SAT","SUN"))];ln(c,[(960,300),(960,760)],1,PL,5,t);q=io(seg(t,.4,1.5));dot(c,lerp(830,1090,q),625,20,t)
@shot("Everyone's watching her",.4)
def _(c,t,d):
    bg(c,0xFF141D30);parts(c,"rain",t,90,PL,.8);b=path([(-60,1200),(100,760),(520,560),(800,470),(1120,470),(1400,560),(1820,760),(1980,1200)],True);c.drawPath(b,P(0xFF1F2A44))
    for i in range(7):x=300+i*220;ln(c,[(x,1080),(x+20*(i-3),820),(960+(x-960)*.45,600)],1,0xFF2C3A5C,5,t)
    u=t-1.2
    if u>0:y=lerp(300,760,min(1,(u*1.2)**2));c.drawCircle(960,y,9,P(PL,1 if u<.84 else 0));r=(u-.84)*160;r>0 and c.drawOval(skia.Rect(960-r,760-r*.3,960+r,760+r*.3),P(PL,max(0,.9-(u-.84)),stroke=4))
@shot("Then she is",.8)
def _(c,t,d):
    bg(c,0xFF141D30);parts(c,"rain",t,190,PL,1);glow(c,960,500,700,0xFF6F8FD0,.16)
    for i in range(12):
        u,v,s,r=PT[i+80];T=(t*.9+r*2)%2;x,y=200+u*1520,640+v*380;R=T*90;c.drawOval(skia.Rect(x-R,y-R*.3,x+R,y+R*.3),P(PL,.6*(1-T/2),stroke=3))
@shot("So why didn't she try to know him",.6)
def _(c,t,d):
    bg(c,0xFF141D30);glow(c,1150,560,560,0xFF8AA3D6,.16);c.drawPath(path([(-60,850),(1980,850),(1980,1200),(-60,1200)],True,False),P(0xFF0E1523));fig(c,820,850,3.0,0,0xFF3C5080,False);a=.5+.2*math.sin(t*1.3);b=path([(1060,850),(1075,640),(1095,545),(1145,520),(1195,545),(1215,640),(1230,850)],False);pt=P(PL,a*.55,stroke=4);pt.setPathEffect(skia.DashPathEffect.Make([16,18],t*6));c.drawPath(b,pt);c.drawOval(skia.Rect(1098,410,1192,515),pt);parts(c,"rain",t,60,PL,.6)
R_="frieren/"
@shot("The whole show comes after that question")
def _(c,t,d):strip(c,R_+"al182255_banner.jpg",t/d,t,h=660,a=.35,b=.62);parts(c,"dust",t,50,PL);tag(c,"Frieren, Season 2",t)
@shot("and this time she pays attention",.4)
def _(c,t,d):
    grad(c,0xFFE9EEF4,0xFFC8D4E4);D_=0xFF31456B;q=lambda i:io(seg(t,.2+i*.55,1.1+i*.55))
    def cell(i,x,y):c.save();c.translate(x,y)
    cell(0,560,330);[ln(c,[(-90*math.cos(a),-90*math.sin(a)),(90*math.cos(a),90*math.sin(a))],q(0),D_,6,t) for a in(0,1.047,2.094)];c.restore()
    cell(1,1360,330);[ln(c,z,q(1),D_,7,t) for z in(box(-110,-10,220,100,8),[(-110,30),(-55,48),(0,30),(55,48),(110,30)],[(0,-10),(0,-70)])];c.drawCircle(0,-90+3*math.sin(t*8),12,P(GO,seg(t,1.4,1.7)));c.restore()
    cell(2,560,760);[ln(c,z,q(2),D_,7,t) for z in(box(-130,-80,260,160,4),[(-130,-80),(0,20),(130,-80)])];c.drawCircle(0,20,18,P(RED,seg(t,2,2.3)));c.restore()
    cell(3,1360,760);[ln(c,z,q(3),D_,7,t) for z in([(-50,-90),(-120,-40),(-100,30),(-70,20),(-70,100),(70,100),(70,20),(100,30),(120,-40),(50,-90),(0,-60),(-50,-90)],[(0,-60),(0,100)])];c.restore()
@shot("To a spell that makes a field")
def _(c,t,d):
    grad(c,0xFF9CC7E6,0xFFE3F0E0);c.drawPath(path([(-60,720),(500,660),(1200,700),(1980,650),(1980,1200),(-60,1200)],True),P(0xFF7DAE7A));q=io(seg(t,.5,2.8))
    def fl(i0,i1):
        for i in range(i0,i1):
            u,v,s,r=PT[i];x,y=u*W,700+v*380;D_=abs(x-960)/960;g=back(seg(q,D_*.6,D_*.6+.35));z=(8+11*v)*g
            if g>0:[c.drawOval(skia.Rect(x+z*math.cos(a*1.256+r*6)-z*.6,y+z*.7*math.sin(a*1.256+r*6)-z*.5+4*math.sin(t*1.5+i),x+z*math.cos(a*1.256+r*6)+z*.6,y+z*.7*math.sin(a*1.256+r*6)+z*.5+4*math.sin(t*1.5+i)),P(0xFFFFFFFF if i%4 else 0xFFBFD3FF)) for a in range(5)];c.drawCircle(x,y+4*math.sin(t*1.5+i),z*.45,P(GO))
    fl(0,150);card(c,R_+"al154587_cover.jpg",t,960,500,lerp(760,800,t/d),b=10);fl(150,230);parts(c,"petal",t,50,0xFFFFFFFF);tag(c,"Frieren, Season 1",t,60,80)
@shot("Season three takes that patient")
def _(c,t,d):
    grad(c,0xFF18213A,0xFF4B4658);q=io(seg(t,.9,max(3,d-.8)))
    for i in range(11):
        u,v,s,r=PT[i+200];x=90+i*170;w=150;h=230+230*s;g=seg(q,i/13,i/13+.2);b=path([(x,900),(x,900-h),(x+w/2,900-h-90),(x+w,900-h),(x+w,900)],True,False);c.drawPath(b,P(0xFF232C46));c.save();c.clipRect(skia.Rect(x-10,900-(h+100)*g,x+w+10,910));c.drawPath(b,P(0xFFB98A2E));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(x+(t*260)%500-250,0),(x+(t*260)%500-130,60)],[0,0x66FFF0B8,0]),BlendMode=MM.kScreen));c.restore();ln(c,b,seg(t,i*.05,.8+i*.05),0xFFFFE2A0 if g>.5 else PL,6,t);[c.drawRect(skia.Rect(x+30+k*55,900-h+60+j*90,x+62+k*55,900-h+105+j*90),P(0xFFFFE9A8 if g>.5 else 0xFF11182B)) for k in(0,1) for j in range(int((h-60)//90))]
    ln(c,[(0,902),(1920,902)],1,PL,6,t);glow(c,960,700,1100,GO,.3*q);txt(c,"THE GOLDEN LAND",960,1015,96,"serif",GO,seg(t,max(1,d-2.8),max(2,d-1.8)),kind="fade")
@shot("A demon named Macht",.4)
def _(c,t,d):bg(c,0xFF08070A);glow(c,960,500,800,GO,.22);a=seg(t,.1,1);card(c,R_+"al209939_cover.jpg",t,960,540,lerp(940,1010,t/d),b=0,ry=lerp(7,-3,t/d));tint(c,0xFF08070A,.75*(1-a));tag(c,"Frieren, Season 3",t)
@shot("And an old mage Denken")
def _(c,t,d):
    grad(c,0xFF3A2F3E,0xFFE0A95A);c.drawCircle(1500,560,120,P(0xFFFFE2A0,.9));glow(c,1500,560,700,0xFFFFD98A,.5);c.drawPath(path([(-60,820),(700,790),(1980,760),(1980,1200),(-60,1200)],True),P(0xFF1E1822));x=lerp(560,860,t/d);h=5*abs(math.sin(t*3.2));c.drawPath(path([(x-30,850),(x+30,850),(x-420,1080),(x-620,1080)],True,False),P(0xFF000000,.3))
    c.save();c.translate(x,850-h);k=1.9;c.scale(k,k);c.drawPath(path([(-34,0),(-26,-80),(-14,-108),(14,-108),(26,-80),(36,0)],True,False),P(0xFF120D16));c.drawCircle(0,-126,20,P(0xFF120D16));c.drawPath(path([(6,-118),(26,-108),(14,-88),(0,-104)],True),P(0xFF120D16));c.drawLine(50+8*math.sin(t*3.2),-120,56,4,P(0xFF120D16,1,stroke=6));c.restore();txt(c,"DENKEN",430,300,130,"serif",0xFFFFE2A0,seg(t,.8,1.6),kind="fade")
@shot("October They haven't said which day",.6)
def _(c,t,d):grad(c,0xFF31456B,0xFFD9C3BE);month(c,"OCTOBER 2027",610,290,700,PL,io(seg(t,0,1.3)),31,4,None,0,t=t);q=io(seg(t,.8,2.6));dot(c,lerp(300,960,q),lerp(900,1000,q)-120*math.sin(math.pi*q),16,t if q<1 else 0);parts(c,"petal",t,24,PL,.8);txt(c,"FRIEREN  SEASON 3",960,140,70,"serif",PL,seg(t,.3,1.2),kind="fade")
# ---------- 8 ENDING
@shot("So One free evening in October")
def _(c,t,d):bg(c,0xFF101018);c.save();k=1+.015*t;c.translate(960,540);c.scale(k,k);c.translate(-960,-540);sofa(c,t,1);[card(c,n,t+i,[1385,1480,1575,1385][i] if 0 else 1355+i*84,550,140,b=3,crop=(cr[0],cr[1],cr[2],min(1,cr[1]+.6)),shadow=.3) if t>.6+i*.22 else None for i,(n,cr) in enumerate(FOUR)];c.restore()
@shot("I'd pick Frieren",.4)
def _(c,t,d):back_(c,R_+"al154587_cover.jpg",.4,t);q=out(seg(t,0,1));card(c,R_+"al154587_cover.jpg",t,960,540,lerp(560,960,q),b=10);parts(c,"petal",t,50,0xFFFFFFFF);tag(c,"Frieren, Season 1",t)
@shot("The fights will be just as good")
def _(c,t,d):bg(c,INK);[(c.save(),c.translate(0,0),card(c,FOUR[i][0],t+i,420+i*540,520,560,b=8,crop=(FOUR[i][1][0],FOUR[i][1][1],FOUR[i][1][2],FOUR[i][1][3]),rz=-3+3*i,ry=6-6*i),c.restore()) for i in range(3)];txt(c,"SUNDAY",960,1010,150,"big",YE,seg(t,.8,1.3),kind="slam",sh=10)
@shot("But think about how this year starts")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.02,1.2),(.5,.5),(.52,.46));tint(c,0xFFFFB45A,.12);parts(c,"dust",t,50);tag(c,"THE ONE PIECE, 2027",t)
@shot("And Frieren had ten years sitting",.4)
def _(c,t,d):
    bg(c,0xFF101018);q=io(t/d);c.save();k=lerp(1,1.55,q);c.translate(960,540);c.scale(k,k);c.translate(-lerp(960,745,q),-lerp(540,600,q));sofa(c,t,1,one=True);a=seg(t,max(1,d-2.2),d-1);glow(c,745,600,190,0xFFFFE0A8,.3*a);c.restore()
@shot("So maybe it doesn't matter which show")
def _(c,t,d):bg(c,0xFF101018);sofa(c,t,1,one=True)
@shot("Start with the one somebody is waiting",.3)
def _(c,t,d):bg(c,0xFF17120F);k=lerp(1,1.12,io(t/d));c.save();c.translate(960,540);c.scale(k,k);c.translate(-lerp(960,880,io(t/d)),-560);sofa(c,t,1,one=True,two=True,warm=1);c.restore();glow(c,900,500,900,0xFFFFB45A,.22*seg(t,1,2.5));parts(c,"dust",t,60,0xFFFFD9A0,seg(t,1,2))
T12=["THE ONE PIECE","KAGURABACHI","CHAINSAW MAN","DAN DA DAN","BLACK CLOVER","BLUE LOCK","GACHIAKUTA","BLUE BOX","DUNGEON","SPY x FAMILY","JUJUTSU KAISEN","FRIEREN"]
TC=[0xFF2F8BD0,CR_:=0xFFC8102E,0xFFFF5A1F,0xFFFFD60A,0xFF7A1A1A,0xFF1F5FD0,0xFFB53A22,0xFF7FC4EA,CU,GN,0xFF5A0D14,0xFF8FA6CE]
@shot("Right your turn")
def _(c,t,d):
    bg(c,PAPER);o=[7,2,9,4,11,0,5,10,1,8,3,6]
    for i,s in enumerate(T12):
        x,y=330+(i%4)*420,250+(i//4)*290;u=t-1.6-o.index(i)*.2*min(1.4,max(.5,(d-3)/3));f=max(0,u);c.save();c.translate(x+f*f*900,y-f*600+f*f*300);c.rotate(f*160*(1 if i%2 else -1));k=back(seg(t,i*.03,.35+i*.03));c.scale(k,k);c.drawRoundRect(skia.Rect(-190,-120,190,120),8,8,P(TC[i]));c.drawRect(skia.Rect(-190,-120,190,-82),P(INK,.25));z=62;z=min(z,62*340/tw(s,"big",62));txt(c,s,0,30,z,"big",INK if i in(3,7) else IVORY,1);c.restore()
@shot("Just one",.2)
def _(c,t,d):bg(c,PAPER);b=box(770,380,380,300,8);k=1+.04*math.sin(t*3);c.save();c.translate(960,530);c.scale(k,k);c.translate(-960,-530);c.drawPath(b,P(0xFFFFFFFF));ln(c,b,1,NAVY,9,t);txt(c,"1",960,640,260,"big",RED,seg(t,.05,.35),kind="slam");c.restore()
@shot("No top fives",.12)
def _(c,t,d):bg(c,PAPER);[(txt(c,f"{i+1}.",560,260+i*170,130,"hand",NAVY,seg(t,i*.06,.2+i*.06),"l"),ln(c,[(700,230+i*170),(1360,226+i*170)],seg(t,i*.06,.25+i*.06),NAVY,7,t)) for i in range(5)];ln(c,[(480+(k%2)*960+20*math.sin(k*3),180+k*62) for k in range(13)],seg(t,.6,1.3),RED,22,t)
@shot("Which one are you keeping",.3)
def _(c,t,d):bg(c,PAPER);b=box(250,190,520,700,8);c.drawPath(b,P(0xFFFFFFFF,.8));ln(c,b,1,NAVY,8,t);dot(c,510,540,24+6*math.sin(t*3),t);txt(c,"Which one",820,430,120,"hand",NAVY,seg(t,.1,.8),"l",kind="type");txt(c,"are you keeping?",820,550,120,"hand",NAVY,seg(t,.8,1.6),"l",kind="type")
