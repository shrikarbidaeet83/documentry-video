from eng import *
S=[]
def shot(cue,look=.35):
    def d(f):S.append((cue,f,look));return f
    return d
MM=skia.BlendMode
def sea(c,t,y=700,col=NAVY,amp=16,x1=W+40,p=1,w=7):
    ln(c,[(x,y+amp*math.sin(x/170+t*1.6)+amp*.4*math.sin(x/67-t*2.2)) for x in range(-60,x1,60)],p,col,w,t)
def boat(c,x,y,s,t,col=NAVY,sail=0xFFF7EFD9):
    c.save();c.translate(x,y+10*math.sin(t*1.6+x/170));c.rotate(4*math.sin(t*1.3));c.scale(s,s)
    ln(c,[(-120,0),(-95,52),(0,66),(95,52),(125,-8)],1,col,7,t);c.drawPath(path([(-120,0),(-95,52),(0,66),(95,52),(125,-8),(0,8)],True),P(0xFFB5723A));ln(c,[(-120,0),(-95,52),(0,66),(95,52),(125,-8),(0,8),(-120,0)],1,col,7,t)
    ln(c,skia.Path().addRect(skia.Rect(-3,-210,3,5)),1,col,5,t);b=path([(6,-200),(95,-120+6*math.sin(t*3)),(104,-30),(6,-24)],True);c.drawPath(b,P(sail));ln(c,b,1,col,6,t);hat(c,52,-108,.32,t);c.restore()
def hat(c,x,y,s,t,p=1.,col=NAVY,fill=True):
    c.save();c.translate(x,y);c.scale(s,s);cr=path([(-95,0),(-88,-78),(-40,-128),(40,-128),(88,-78),(95,0)]);br=ell(0,6,205,42)
    if fill and p>=1:c.drawPath(br,P(0xFFE9BE5A));c.drawPath(cr,P(0xFFE9BE5A));bd=path([(-96,-6),(-92,-42),(0,-34),(92,-42),(96,-6),(0,6)],True);c.drawPath(bd,P(RED))
    ln(c,br,seg(p,0,.55),col,8,t);ln(c,cr,seg(p,.35,.85),col,8,t);ln(c,[(-95,-38),(0,-30),(95,-38)],seg(p,.7,1),RED if not fill else col,7,t);c.restore()
def sofa(c,t,p=1,col=IVORY,one=False,two=False,warm=0.,tv=None):
    fl=.75+.12*noise(t*5);glow(c,1430,560,900,0xFF7FA8FF if not warm else 0xFFFFC37A,.32*fl)
    ln(c,[(300,800),(300,560),(350,505),(850,505),(900,560),(900,800)],seg(p,0,.6),col,7,t);ln(c,[(300,690),(900,690)],seg(p,.3,.7),col,7,t);ln(c,[(600,690),(600,520)],seg(p,.4,.8),col,5,t);ln(c,[(330,800),(330,850)],p,col,7,t);ln(c,[(870,800),(870,850)],p,col,7,t);ln(c,[(120,850),(1800,850)],seg(p,.1,.9),col,5,t)
    s=box(1290,430,380,240,14);c.drawPath(s,P(0xFFBFD4FF if not warm else 0xFFFFDFAE,.25*p*fl));ln(c,s,seg(p,.3,1),col,7,t);ln(c,[(1480,670),(1480,760),(1380,850)],seg(p,.5,1),col,6,t,);ln(c,[(1480,760),(1580,850)],seg(p,.5,1),col,6,t)
    def person(x,sc=1,q=1.):
        if q<=0:return
        c.save();c.translate(x,0);c.drawPath(path([(-78,690),(-84,560),(-40,500),(40,500),(84,560),(78,690)],True),P(0xFF1B1B22,q));ln(c,[(-78,690),(-84,560),(-40,500),(40,500),(84,560),(78,690)],q,col,7,t);h=ell(0,440,48,54);c.drawPath(h,P(0xFF1B1B22,q));ln(c,h,q,col,7,t);c.restore()
    if one:person(455)
    if two:
        q=out(seg(t,.6,1.5));c.save();c.translate((1-q)*-0,(1-q)*-60);person(745,1,q);c.restore()
def silh(c,x,y,s,col,a=1.):
    c.save();c.translate(x,y);c.scale(s,s);c.drawPath(path([(-90,300),(-95,60),(-60,-20),(-22,-40),(22,-40),(60,-20),(95,60),(90,300)],True),P(col,a));c.drawOval(skia.Rect(-46,-150,46,-32),P(col,a));c.restore()
FOUR=[("dungeon/s1_vis2.webp",(.12,.1,.88,.62)),("spy/al140960_cover.jpg",(.05,.02,.98,.62)),("jjk/al172463_cover.jpg",(.05,.3,.95,.95)),("frieren/al154587_cover.jpg",(.05,.2,.95,.8))]
# ---------- 1 COLD OPEN
@shot("October twenty twenty-seven")
def _(c,t,d):
    bg(c,INK);glow(c,W/2,430,900,0xFF8A2A22,.35);k=out(seg(t,0,.5));z=1+.05*t
    for q in range(14,-1,-1):
        c.save();persp(c,W/2+q*3,560+q*3,-22+14*io(seg(t,0,d)),12,0,z*lerp(1.5,1,k));top=q==0;c.drawRoundRect(skia.Rect(-330,-300,330,300),18,18,P(0xFFF4EDDD if top else 0xFF9C8F78))
        if top:c.drawRoundRect(skia.Rect(-330,-300,330,-190),18,18,P(RED));txt(c,"2027",0,-215,74,"wide",IVORY,1);txt(c,"OCTOBER",0,120,196,"big",INK,seg(t,.05,.35),kind="slam")
        c.restore()
    parts(c,"dust",t,60)
@shot("The adventurers who eat monsters")
def _(c,t,d):cover(c,"dungeon/s1_vis2.webp",t/d,(1.0,1.14),(.5,.3),(.5,.36));glow(c,960,800,700,0xFFFF8A2A,.18+.08*noise(t*6));parts(c,"ember",t,70,0xFFFFB25A)
@shot("A fake family with real secrets")
def _(c,t,d):strip(c,"spy/al140960_banner.jpg",t/d,t,h=640,a=.25,b=.75)
@shot("Sorcerers in a killing game")
def _(c,t,d):
    strip(c,"jjk/al172463_banner.jpg",t/d,t,h=900,a=.5,b=.53)
    if t<.07:c.drawPaint(skia.Paint(Color=0xFFFFFFFF,BlendMode=MM.kDifference))
    parts(c,"hspeed",t,26,INK,.5)
@shot("And an elf over a thousand years old")
def _(c,t,d):
    back_(c,"frieren/al154587_cover.jpg",.62,t);card(c,"frieren/al154587_cover.jpg",t,W/2,H/2,lerp(840,900,t/d),ry=lerp(-9,7,io(t/d)),b=10);parts(c,"petal",t,46,0xFFF6F1FF)
@shot("All four come back in the same month")
def _(c,t,d):
    bg(c,INK);glow(c,960,540,800,RED,.18);cx=[-1,1,-1,1];z=1+.04*t
    c.save();c.translate(960,540);c.scale(z,z);c.translate(-960,-540)
    for i,(n,cr) in enumerate(FOUR):
        q=out(seg(t,.12+i*.24,.42+i*.24))
        if q>0:c.save();c.translate((1-q)*(-1300 if i%2==0 else 1300),(1-q)*(-500 if i<2 else 500));card(c,n,t+i*2,[690,1230,690,1230][i],[320,320,790,790][i],400,crop=(cr[0],cr[1],cr[2],cr[1]+(cr[2]-cr[0])*.55),b=8,rz=[-2,1.5,1,-2][i]);c.restore()
    c.restore();q=seg(t,1.2,1.6);b=box(400,85,1120,930,16);ln(c,b,q,RED,12,t);txt(c,"OCT",1700,980,150,"big",RED,q,kind="slam")
@shot("And you've got one free evening")
def _(c,t,d):bg(c,0xFF101018);c.save();c.scale(1+.02*t,1+.02*t);sofa(c,t,out(seg(t,0,1.3)));c.restore()
@shot("So which one goes first",.2)
def _(c,t,d):
    bg(c,INK)
    for i,(n,cr) in enumerate(FOUR):
        x=270+i*460;c.save();c.translate(0,10*math.sin(t*1.5+i));card(c,n,t+i,x,720,430,ry=8-5*i,b=8,crop=(cr[0],cr[1],cr[2],min(1,cr[1]+.6)));tint_a=.35;c.restore()
    txt(c,"?",960,430,380,"big",RED,seg(t,.3,.7),kind="pop",sh=30)
@shot("My answer starts with a kid")
def _(c,t,d):
    bg(c,PAPER);hat(c,960,600,1.9,t,io(seg(t,.1,1.5)),fill=False);ln(c,[(1330,615),(1500,650),(1700,620),(1960,640)],seg(t,1.3,2.0),NAVY,8,t)
# ---------- 2 ONE PIECE
@shot("He's seventeen")
def _(c,t,d):
    bg(c,PAPER);grad(c,0xFFF6E8C6,0xFFDDBE86);c.drawCircle(1500,300,110,P(0xFFF1B24A,.8));sea(c,t,740);c.drawPath(path([(x,790+16*math.sin(x/150-t*1.4)) for x in range(-60,2000,60)]+[(2000,1200),(-60,1200)],True,False),P(0xFF2F7FB8,.85))
    boat(c,lerp(720,980,t/max(d,1)),735,1.25,t);sea(c,-t,900,0xFFF6E8C6,14,w=5)
    for i in range(3):x=(300+i*520+t*24)%2100-80;ln(c,[(x-70,210+i*60),(x-30,180+i*60),(x+25,195+i*60),(x+80,215+i*60)],1,NAVY,5,t)
    txt(c,"17",300,470,230,"big",RED,seg(t,.2,.6),kind="pop");
@shot("and he's decided he's going to be king")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.02,1.16),(.5,.5),(.53,.44));glow(c,150,80,1000,0xFFFFFFFF,.25+.06*noise(t*2));txt(c,"KING OF",430,790,120,"big",IVORY,seg(t,.7,1.1),sh=12);txt(c,"THE PIRATES",430,950,150,"big",0xFFFFD75E,seg(t,1.0,1.5),sh=12);tag(c,"THE ONE PIECE, 2027",t,1500,90)
@shot("No crew no map")
def _(c,t,d):
    bg(c,PAPER);grad(c,0xFFF2DDB0,0xFFD9B87C,rad=True)
    c.save();c.translate(960,540);c.rotate(-2+t);c.scale(1+.03*t,1+.03*t);c.translate(-960,-540);ln(c,box(330,190,1260,700,10),1,NAVY,8,t);ln(c,[(420,700),(560,560),(700,640),(860,480),(1040,560),(1200,420),(1420,520)],1,0xFF9C7B45,5,t)
    for x,y,r in((560,380,70),(1010,330,90),(1330,720,80)):ln(c,[(x+r*math.cos(a/9*math.tau)*(1+.2*math.sin(a*3)),y+r*.7*math.sin(a/9*math.tau)) for a in range(10)],1,0xFF9C7B45,5,t)
    for i,(s,y) in enumerate((("CREW",520),("MAP",730))):
        q=seg(t,.05+i*.55,.3+i*.55);txt(c,s,960,y,190,"big",NAVY,q,kind="pop");ln(c,[(690,y-60),(960,y-85),(1240,y-50)],seg(t,.3+i*.55,.55+i*.55),RED,18,t)
    c.restore()
@shot("and he can't swim",.15)
def _(c,t,d):
    grad(c,0xFF3E9BD0,0xFF0D3C66)
    for i,(u,v,s,r) in enumerate(PT[:34]):c.drawCircle(960+(u-.5)*560+12*math.sin(t*3+i),((v-t*.35)%1)*H,4+16*s,P(IVORY,.55,stroke=3))
    c.save();c.translate(960,430+t*70);c.rotate(-10+6*math.sin(t*2));hat(c,0,0,1.5,t,1,0xFF0B2238);c.restore();sea(c,t,180,IVORY,18)
@shot("You probably know him")
def _(c,t,d):
    q=out(seg(t,.2,.9));cover(c,"onepiece/tudum0.jpg",t/d,(1.18,1.32),(.52,.4),(.52,.46));tint(c,NAVY,.12);txt(c,"MONKEY D. LUFFY",110,930,128,"big",IVORY,seg(t,.8,1.4),"l",sh=14)
@shot("ate a strange fruit")
def _(c,t,d):
    bg(c,0xFFF3E4C2);b=path([(800,560),(820,420),(960,370),(1100,420),(1120,560),(1050,690),(870,690)],True)
    k=1-seg(t,1.3,1.7);c.save();c.translate(960,540);c.scale(max(.01,k),max(.01,k));c.rotate(6*math.sin(t*3));c.translate(-960,-540);c.drawPath(b,P(0xFF7A4BB0,seg(t,.2,.6)));ln(c,b,seg(t,0,.6),NAVY,9,t)
    for i in range(9):x,y=870+(i%3)*85,460+(i//3)*80;ln(c,[(x-20,y),(x,y-18),(x+18,y),(x+4,y+16),(x-8,y+4)],seg(t,.3+i*.04,.7+i*.04),NAVY,6,t)
    ln(c,[(960,370),(970,310),(1030,290),(1050,330)],seg(t,.3,.7),NAVY,9,t);c.restore()
    s=spring(t-1.5,2,3.2)
    if t>1.5:
        A=300+(1-min(s,1.4))*0;w=lerp(1400,520,s);y=540;ln(c,[(960-w/2,y),(960-w/4,y+90*(1-s)),(960,y-120*(1-s)),(960+w/4,y+90*(1-s)),(960+w/2,y)],1,RED,26,t,rough=0);txt(c,"RUBBER",960,760,170,"big",NAVY,seg(t,1.6,2),kind="pop",track=max(0,20*(1-s)))
@shot("the sea will drown him")
def _(c,t,d):
    bg(c,0xFFF3E4C2);y=lerp(1150,330,io(seg(t,0,1.6)));hat(c,960,560+20*math.sin(t*2),1.7,t,1)
    for k,a in((0,.55),(50,.65),(110,.8)):c.drawPath(path([(x,y+k+22*math.sin(x/160+t*2+k)) for x in range(-60,2000,60)]+[(2000,1300),(-60,1300)],True,False),P([0xFF6FB9DF,0xFF2F7FB8,0xFF174E7D][k//50 if k<110 else 2],a))
@shot("For a pirate that's a terrible deal")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.7,1.95),(.53,.5),(.53,.52));txt(c,"TERRIBLE DEAL",960,1000,140,"big",0xFFFFD75E,seg(t,1.0,1.4),kind="slam",sh=14)
def tl(c,t,marks,p,col=NAVY,y=620):
    ln(c,[(140,y),(960,y-6),(1780,y)],1,col,7,t)
    for x,s,q in marks:ln(c,[(x,y-26),(x,y+26)],q,col,7,t);txt(c,s,x,y+110,66,"big",col,q)
    dot(c,lerp(140,1780,p),y,18,t)
@shot("The manga began in July")
def _(c,t,d):bg(c,PAPER);q=io(seg(t,.3,1.3))*.2;c.save();c.translate(960,540);c.scale(1.1,1.1);c.translate(-960,-540);tl(c,t,[(468,"1997",seg(t,.9,1.3))],q);txt(c,"MANGA",468,540,80,"wide",RED,seg(t,1.2,1.6));c.restore()
@shot("The anime came two years later")
def _(c,t,d):strip(c,"onepiece/al21_banner.jpg",t/d,t,h=620,a=.3,b=.6);txt(c,"1999",150,180,150,"big",IVORY,seg(t,.2,.6),"l",kind="slam",sh=10);tag(c,"One Piece, 1999 TV series",t)
@shot("It's now at episode one thousand")
def _(c,t,d):
    bg(c,NAVY);n=int(1180*out(seg(t,.1,2.2)));grid(c,IVORY,.07,90,0,-t*400*(1-seg(t,1.6,2.3)));txt(c,"EPISODE",960,330,90,"wide",0xFFFFD75E,seg(t,0,.4),track=14);s=f"{n:,}";f=font("big",460);c.drawString(s,960-f.measureText(s)/2,790,f,P(IVORY));q=seg(t,2.2,2.6)
    if q>0:ln(c,[(560,850),(960,870),(1360,846)],q,RED,16,t)
@shot("I did the maths")
def _(c,t,d):
    bg(c,PAPER);n=int(59*io(seg(t,.9,4.0)));c.save();c.translate(0,lerp(20,-20,t/d));month(c,"MONTH ONE",190,330,680,NAVY,seg(t,0,.8),31,0,fillto=n,t=t);month(c,"MONTH TWO",1040,330,680,NAVY,seg(t,.1,.9),28,3,fillto=n-31,t=t);c.restore();txt(c,"8 HOURS A DAY",960,150,110,"big",RED,seg(t,.8,1.3),kind="pop")
@shot("No weekends",.15)
def _(c,t,d):
    bg(c,PAPER)
    for i,s in enumerate(("SAT","SUN")):
        x=760+i*400;h=math.sin(t*16+i*2)*14*(1-seg(t,.7,.9));q=seg(t,.7+i*.15,.85+i*.15);b=box(x-150+h,390-abs(h)*3,300,300,18);c.drawPath(b,P(RED,q));ln(c,b,1,NAVY,10,t);txt(c,s,x+h,585-abs(h)*3,130,"big",IVORY if q>.5 else NAVY,1)
@shot("And that show is still on the air")
def _(c,t,d):back_(c,"onepiece/al21_cover.jpg",.35,t);card(c,"onepiece/al21_cover.jpg",t,700,540,880,ry=lerp(16,4,out(t/1.2)),b=12);txt(c,"STILL",1440,480,170,"big",IVORY,seg(t,.3,.7),sh=10);txt(c,"ON AIR",1440,670,170,"big",RED,seg(t,.5,.9),sh=10);c.drawCircle(1440,770,16,P(RED,.5+.5*math.sin(t*6)));tag(c,"One Piece, 1999 TV series",t)
@shot("Meanwhile a different studio")
def _(c,t,d):
    bg(c,0xFFF6EFDF);c.save();q=io(seg(t,0,.8));c.clipPath(path([(0,0),(1060*q,0),(860*q,H),(0,H)],True,False),doAntiAlias=True);strip(c,"onepiece/al21_banner.jpg",t/d,t*3,h=H+20,a=.2,b=.75);tint(c,0xFFB08A50,.25);c.restore()
    ln(c,[(1060,0),(960,540),(860,H)],q,NAVY,12,t);z=out(seg(t,1.1,1.7));card(c,"onepiece/media0.jpg",t,1450,540+(1-z)*900,800,rz=3-2*z,ry=-6,b=12);txt(c,"PAGE ONE",300,980,120,"big",IVORY,seg(t,2,2.5),"l",sh=12)
@shot("Same kid same hat")
def _(c,t,d):
    bg(c,PAPER);q=io(seg(t,.2,.9));c.save();c.translate(lerp(0,-420,q),0);hat(c,960,600,1.4,t,1);c.restore();c.save();c.translate(lerp(0,420,q),0);hat(c,960,600,1.4,t,1);c.restore();txt(c,"1999",540,820,100,"big",NAVY,seg(t,.8,1.2));txt(c,"2027",1380,820,100,"big",RED,seg(t,.9,1.3))
@shot("Why would you do that",.7)
def _(c,t,d):bg(c,0xFFF6EFDF);ln(c,box(600,140,720,820,6),1,0xFFCBBFA4,4,t);ln(c,[(960,140),(962,550),(960,960)],1,0xFFDDD2B8,3,t);dot(c,960+3*noise(t),540,10+3*seg(t,.4,1),t)
@shot("The head of WIT Studio")
def _(c,t,d):
    bg(c,0xFF16202F);parts(c,"dust",t,50,0xFFFFE0A0);q=io(seg(t,.4,3.4));ln(c,[(330,640),(760,560),(1180,650),(1600,560)],q,0xFFFFD75E,7,t)
    txt(c,"GEORGE WADA",430,500,84,"big",IVORY,seg(t,.7,1.2));txt(c,"head of WIT STUDIO",430,760,44,"ui",0xFFFFD75E,seg(t,.3,.8),kind="fade");txt(c,"EIICHIRO ODA",1490,460,104,"big",IVORY,seg(t,2.6,3.2));txt(c,"creator of One Piece",1490,720,44,"ui",0xFFFFD75E,seg(t,3.2,3.7),kind="fade")
    x,y=lerp(330,1600,q),600;dot(c,1600,560,15,t,seg(q,.95,1))
@shot("The story had grown huge")
def _(c,t,d):
    bg(c,0xFF16202F);q=io(seg(t,1.6,2.8));w=lerp(760,1500,q);h=lerp(570,844,q);b=skia.Rect(960-w/2,540-h/2,960+w/2,540+h/2);c.save();c.clipRect(b);i=img("onepiece/al21_banner.jpg");k=h/i.height()*1.02;c.translate(960-i.width()*k*(.29+.02*t),540-h/2);c.scale(k,k);m=skia.ColorMatrix();c.drawImage(i,0,0,CUB,skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.55,.35,.1,0,.05,.3,.55,.1,0,.02,.25,.3,.35,0,-.02,0,0,0,1,0])));
    for y in range(int(540-h/2),int(540+h/2),6):pass
    c.restore();ln(c,box(960-w/2,540-h/2,w,h,4),1,IVORY,6,t);txt(c,"4:3" if q<.5 else "16:9",960,1040,64,"wide",0xFFFFD75E,1,track=6)
def kid(c,t,box_tv,warm):
    bg(c,0xFF12141E if not warm else 0xFF2A1A10);col=0xFFFFC37A if warm else 0xFF8FB4FF;f=.8+.15*noise(t*6);glow(c,1330,560,950,col,.5*f)
    ln(c,[(120,850),(1800,850)],1,IVORY,5,t)
    if box_tv:ln(c,box(1160,480,380,300,30),1,IVORY,8,t);c.drawPath(box(1190,510,270,240,30),P(col,.5*f));ln(c,box(1190,510,270,240,30),1,IVORY,6,t);[c.drawCircle(1500,560+i*60,12,P(IVORY)) for i in range(3)];ln(c,[(1350,480),(1280,380)],1,IVORY,6,t);ln(c,[(1350,480),(1430,370)],1,IVORY,6,t)
    else:ln(c,box(1130,450,470,290,8),1,IVORY,8,t);c.drawPath(box(1145,465,440,260,4),P(col,.5*f));ln(c,[(1365,740),(1365,800)],1,IVORY,7,t);ln(c,[(1260,802),(1470,802)],1,IVORY,7,t)
    b=path([(560,850),(540,730),(575,640),(650,610),(715,650),(730,740),(840,790),(850,850)],True);c.drawPath(b,P(0xFF0C0D14));ln(c,b,1,IVORY,8,t);h=ell(655,535,74,80);c.drawPath(h,P(0xFF0C0D14));ln(c,h,1,IVORY,8,t);ln(c,[(590,500),(620,445),(680,440),(725,480)],1,IVORY,8,t)
@shot("And Oda was worried that someone young")
def _(c,t,d):c.save();z=1+.05*io(t/d);c.translate(960,560);c.scale(z,z);c.translate(-960,-560);kid(c,t,False,False);c.restore();txt(c,"TODAY",250,230,110,"big",IVORY,seg(t,1,1.4),"l")
@shot("might never feel what kids felt")
def _(c,t,d):c.save();z=1.05+.05*io(t/d);c.translate(960,560);c.scale(z,z);c.translate(-960,-560);kid(c,t,True,True);c.restore();parts(c,"dust",t,60,0xFFFFD9A0);txt(c,"1999",250,230,140,"big",0xFFFFC37A,seg(t,.3,.8),"l")
@shot("I kind of love that")
def _(c,t,d):
    bg(c,0xFF16202F);q=out(seg(t,.2,2.4));R_=random.Random(3)
    for i in range(int(1500*q)):
        x,y=R_.random()*W,R_.random()*H;c.drawCircle(x,y,3.2,P(0xFFFFD75E,.55+.3*math.sin(t*2+i)))
    c.drawRoundRect(skia.Rect(400,360,1520,720),20,20,P(0xFF16202F,.9*q));txt(c,"600,000,000+",960,600,230,"big",IVORY,seg(t,1.1,1.7),kind="slam");txt(c,"copies in circulation",960,690,48,"ui",0xFFFFD75E,seg(t,1.7,2.2),kind="fade")
@shot("and he's thinking about the one person")
def _(c,t,d):bg(c,0xFF16202F);q=io(seg(t,0,1));dot(c,960,540,lerp(4,34,q),t);txt(c,"one person who hasn't started",960,720,62,"serif",IVORY,seg(t,.9,2),kind="fade")
@shot("So this version is made for that person")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.3,1.02),(.55,.42),(.5,.5));glow(c,200,100,900,0xFFFFFFFF,.3);tag(c,"THE ONE PIECE, 2027",t)
@shot("It's called THE ONE PIECE")
def _(c,t,d):
    bg(c,0xFF1C5E9A);grad(c,0xFF2F8BD0,0xFF134B80);parts(c,"dust",t,40);txt(c,"ONE PIECE",960,760,330,"big",IVORY,seg(t,.1,.6),sh=14);q=seg(t,1.0,1.25);y=lerp(-300,400,q*q)+(-60*abs(math.sin((t-1.25)*9))*math.exp(-(t-1.25)*5) if t>1.25 else 0)
    c.save();c.translate(960,y);c.rotate(-4*(1-seg(t,1.25,1.7)));txt(c,"THE",0,0,250,"big",RED,1,sh=14);c.restore();ln(c,[(790,440),(960,455),(1130,436)],seg(t,1.8,2.2),0xFFFFD75E,14,t)
@shot("Seven episodes")
def _(c,t,d):
    bg(c,PAPER);grad(c,0xFFF6E8C6,0xFFE2C48E);sea(c,t,800);ln(c,[(200,770),(300,880),(960,910),(1620,880),(1740,760)],1,NAVY,9,t)
    for i in range(7):
        q=back(seg(t,.12+i*.13,.45+i*.13));x=320+i*213;ln(c,[(x,800),(x,260)],1,NAVY,6,t);b=path([(x+6,300),(x+6+150*q,400+8*math.sin(t*3+i)),(x+6+165*q,600),(x+6,680)],True)
        if q>0:c.drawPath(b,P(0xFFFBF4E2));ln(c,b,1,NAVY,6,t);txt(c,str(i+1),x+80,560,100,"big",RED,q)
    txt(c,"ABOUT 300 MINUTES",960,190,110,"big",NAVY,seg(t,1.7,2.2),kind="pop")
@shot("It stops around the time Luffy meets")
def _(c,t,d):
    grad(c,0xFFF9D9A2,0xFFF0A66A);c.drawCircle(1450,430,150,P(0xFFFFEFC8,.8));c.save();c.translate(960,600+10*math.sin(t*1.5));c.rotate(1.2*math.sin(t*1.1));c.scale(1.15,1.15);q=io(seg(t,0,1.4))
    hull=path([(-430,60),(-380,190),(-200,240),(200,240),(380,190),(430,60)],True);c.drawPath(hull,P(0xFFA5512F,q));ln(c,hull,q,NAVY,8,t);h1=box(-300,-120,600,180);c.drawPath(h1,P(0xFFF7EBD0,q));ln(c,h1,q,NAVY,7,t);h2=box(-190,-270,380,150);c.drawPath(h2,P(0xFFF7EBD0,q));ln(c,h2,q,NAVY,7,t)
    rf=path([(-230,-270),(0,-390),(230,-270)],True,False);c.drawPath(rf,P(0xFF3E7D6B,q));ln(c,rf,q,NAVY,7,t)
    for x in range(-240,241,120):c.drawPath(box(x-32,-80,64,80,30),P(0xFFFFC65A,q*(.8+.2*math.sin(t*4+x))));ln(c,box(x-32,-80,64,80,30),q,NAVY,5,t)
    ln(c,[(0,-390),(0,-500)],q,NAVY,6,t);ln(c,[(0,-500),(90,-475),(0,-450)],q,RED,8,t);c.restore();sea(c,t,860,NAVY,18);c.drawPath(path([(x,880+18*math.sin(x/170+t*1.6)) for x in range(-60,2000,60)]+[(2000,1200),(-60,1200)],True,False),P(0xFF2F7FB8,.9))
@shot("And his Japanese voice")
def _(c,t,d):
    bg(c,0xFF16202F);q=io(seg(t,.2,d*.75));n=170
    for i in range(n):
        x=140+i*1640/n
        if i/n>q:break
        a=abs(math.sin(i*.35)*math.sin(i*.081+1))*190*(.55+.45*math.sin(t*7+i*.6))+6;c.drawLine(x,540-a,x,540+a,P(lerp and (0xFFFFD75E if i<n*.93 else RED),.95,stroke=6))
    txt(c,"1999",180,860,80,"big",IVORY,seg(t,.2,.6));txt(c,"2027",1740,860,80,"big",RED,seg(q,.93,1));txt(c,"MAYUMI TANAKA",960,240,130,"big",IVORY,seg(t,1.1,1.7));txt(c,"the voice of Luffy",960,310,46,"ui",0xFFFFD75E,seg(t,1.6,2.1),kind="fade")
@shot("Now she gets to play his first day")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.5,1.35),(.52,.5),(.52,.46));tint(c,0xFFFFB45A,.12);parts(c,"dust",t,50)
@shot("Netflix February fourth")
def _(c,t,d):back_(c,"onepiece/media0.jpg",.25,t);card(c,"onepiece/media0.jpg",t,560,540,880,ry=lerp(28,6,out(t/.8)),b=12);txt(c,"NETFLIX",1370,250,80,"wide",IVORY,seg(t,.1,.5),track=10);txt(c,"FEB",1190,600,280,"big",IVORY,seg(t,.5,.9),kind="slam",sh=12);txt(c,"4",1590,600,330,"big",RED,seg(t,.95,1.25),kind="slam",sh=12);txt(c,"ALL 7 AT ONCE",1370,790,100,"big",0xFFFFD75E,seg(t,1.7,2.1),kind="pop",sh=8)
@shot("If you've ever said")
def _(c,t,d):bg(c,PAPER);month(c,"FEBRUARY 2027",610,300,700,NAVY,seg(t,0,.7),28,0,4,seg(t,.8,1.6),t=t);txt(c,"someday",960,1010,110,"hand",RED,seg(t,1.4,2.2),kind="type")
@shot("that's someday")
def _(c,t,d):cover(c,"onepiece/tudum0.jpg",t/d,(1.25,1.0),(.52,.45),(.5,.5));tint(c,0xFFFFB45A,.1);parts(c,"dust",t,60);txt(c,"FEB 4",120,960,170,"big",IVORY,seg(t,.1,.5),"l",sh=14)
