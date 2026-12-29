"""Scenes: f(c,t,d,q,L)  t=seconds in scene, d=length, q=cue times (seconds in scene), L='en'|'hi'"""
from fx import *
O="onepiece/";POST=["kagurabachi/kv_tall.webp","chainsaw/assassins_teaser.jpg","dandadan/s3_kv.webp","dungeon/s2_vis1.webp","jjk/al172463_cover.jpg","spy/al177937_cover.jpg","frieren/al154587_cover.jpg","onepiece/media0.jpg","bluelock/nel_visual.png","gachiakuta/kv.jpg","bluebox/1st_2.jpg","chainsaw/portal2.jpg"]
def hook(c,t,d,q,L):
    grad(c,0xFF3A1036,0xFF07060E,0,True,.5,.5,1200);rays(c,W/2,H/2,0xFFFF5A3C,t,18,.30,.10)
    sp=out(seg(t,0,1.0))*1.5+t*.55;C=[]
    for i in range(26):
        u,v,s,r=PT[i+30];z=((i/26*6-sp*1.15)%6)+.12;C.append((z,i,r,s))
    for z,i,r,s in sorted(C,reverse=True): # tunnel of posters flying past the camera
        g=i*2.399;k=1/z;R=560+90*s;x=W/2+math.cos(g+t*.05)*R*k*1.25;y=H/2+math.sin(g+t*.05)*R*k*.8;h=430*k
        if h>1500 or not(-900<x<W+900):continue
        a=seg(z,.12,.4)*(1-seg(z,4.8,6));I=img(POST[i%12]);w=h*I.width()/I.height();c.save();persp(c,x,y,-34*math.cos(g),20*math.sin(g),8*(r-.5));rc=skia.Rect(-w/2,-h/2,w/2,h/2);c.drawRect(rc.makeOutset(5*k,5*k),P(IVORY,a));c.drawImageRect(I,rc,LIN,skia.Paint(Alphaf=a,AntiAlias=True));c.drawRect(rc,P(INK,.75*seg(z,1.2,5)*a));c.restore()
    glow(c,W/2,H/2,700,0xFFFF7A3C,.28);k=t-q["year"]
    if k>0:
        s=lerp(3.2,1,out(seg(k,0,.32)))*(1+.025*t);c.save();c.translate(W/2,H/2+noise(t*30)*10*(1-seg(k,.2,.6)));c.scale(s,s);c.saveLayerAlpha(None,int(255*seg(k,0,.12)));arttext(c,"2027",0,150,430,[("onepiece/tudum0.jpg",.62,.4),("chainsaw/portal2.jpg",.5,.35),("dandadan/s3_kv.webp",.5,.6),("frieren/al182255_cover.jpg",.45,.3)],t,glowc=0xFFFF5A2C,ew=9,track=14);c.restore();c.restore()
        a=q["line"]-0
        if t>a:
            z=out(seg(t,a,a+.35));c.save();c.translate(W/2,H/2+275);w=760;c.scale(max(.01,z),1);slab(c,-w/2,-62,w,104,RED);c.restore();s_(c,"THE ANIME LINEUP",W/2+12,H/2+240+14,74,WHITE,"big",seg(t,a+.15,a+.35),"c")
    if t>q["huge"]:c.drawPaint(P(WHITE,.55*(1-seg(t,q["huge"],q["huge"]+.35))))
def op(c,t,d,q,L):
    cover(c,O+"tudum0.jpg",t/d,(1.06,1.22),(.6,.45),(.66,.42),shake=2,t=t);rays(c,W*.68,H*.3,0xFFFFF3B0,t,20,.20,.10);parts(c,"petal",t,18,WHITE,.7)
    p=skia.GradientShader.MakeLinear([(0,H*.45),(0,H)],[alpha(0xFF06131F,0),alpha(0xFF06131F,.82)]);c.drawPaint(skia.Paint(Shader=p))
    namecard(c,t-q["name"],"THE ONE PIECE","FEB 4","NETFLIX  /  WIT STUDIO",0xFFE0322B,out_=q["over"]-q["name"]-.1)
    k=t-q["over"]
    if k>0: # rewind: episode counter spins from 1,180 back to 1
        e=out(seg(k,.1,1.35));n=int(round(lerp(1180,1,e)));v=1-seg(k,.9,1.35)
        for i in range(16):
            y=(i*83+t*900)%H;c.drawRect(skia.Rect(0,y,W,y+5+12*PT[i][2]),P(WHITE,.16*v))
        rr(c,W/2-430,650,860,300,34,INK,.9*seg(k,0,.15),20);s_(c,"EPISODE",W/2-370,735,50,IVORY,"wide");s_(c,f"{n:,}",W/2+370,905,240,YEL if n==1 else WHITE,"big",1,"r")
        for j in(0,1):
            x=W/2-350+j*78-12*math.sin(t*14)*v;c.drawPath(path([(x+70,790),(x,845),(x+70,900)],True,False),P(RED))
@functools.lru_cache(1)
def tiles():
    R=random.Random(3);return [((O+"al21_banner.jpg",O+"al21_cover.jpg")[R.random()<.3],R.uniform(.08,.92),R.uniform(.25,.75),R.random()) for _ in range(1200)]
_mos=None
def mosaic():
    global _mos
    if _mos is None: # 40 x 30 episode tiles, drawn once
        s=skia.Surface(3840,2160);k=s.getCanvas();k.clear(INK);w,h=96,72
        for i,(n,u,v,r) in enumerate(tiles()):
            x,y=i%40*w,i//40*h;pic(k,n,x+3,y+3,w-6,h-6,5,(u,v),1.5 if "banner" in n else 1.8);k.drawString(str(i+1),x+9,y+h-10,font("ui",15),P(WHITE,.9))
        _mos=s.makeImageSnapshot()
    return _mos
def op2(c,t,d,q,L):
    m=mosaic();e=io(seg(t,0,max(1.6,q["num"]+.5)));k=math.exp(lerp(math.log(9),math.log(.52),e));bg(c,INK);c.save();c.translate(W/2,H/2);c.rotate(lerp(-5,0,e));c.scale(k*(1+.02*t),k*(1+.02*t));c.translate(-lerp(1010,1920,e),-lerp(760,1080,e));c.drawImage(m,0,0,LIN);c.restore();tint(c,INK,.42*seg(t,q["num"]-.2,q["num"]+.2))
    k=t-q["num"]
    if k>0:
        n=int(lerp(1,1180,out(seg(k,0,.7))));c.save();s=1+.03*k;c.translate(W/2,H/2);c.scale(s,s);p,w=tpath(f"{n:,}","big",420,4);c.translate(-w/2,120);c.drawPath(p,P(BLK,.7,blur=30));c.drawPath(p,P(YEL));c.restore();s_(c,"EPISODES. AND STILL GOING.",W/2,H/2+245,72,WHITE,"big",seg(k,.35,.6),"c")
def doc(c,t,L):
    """the joke document"""
    w,h=900,1010;rr(c,-w/2,-h/2,w,h,10,0xFFFBF6E9,1,40);x=-w/2+70
    if L=="en":
        s_(c,"FIRST BANK OF ANIME",0,-h/2+92,42,0xFF35507A,"wide",1,"c");s_(c,"MORTGAGE AGREEMENT",0,-h/2+180,82,INK,"big",1,"c");R=[("Borrower","You, since 1999"),("Amount","1,180 episodes"),("Term","30 years, probably more"),("Monthly payment","Your sleep"),("Down payment","\"Just try the first 100\"")]
    else:
        s_(c,"JEEVAN ANIME BIMA",0,-h/2+92,42,0xFF35507A,"wide",1,"c");s_(c,"POLICY BOND",0,-h/2+180,92,INK,"big",1,"c");R=[("Shuru kiya","Papa ne, 1999"),("Poora karega","Beta"),("Total kisht","1,180 episodes"),("Maturity date","Pata nahi"),("Nominee","Pota")]
    c.drawRect(skia.Rect(x,-h/2+215,w/2-70,-h/2+220),P(INK))
    for i,(a,b) in enumerate(R):
        y=-h/2+305+i*88;s_(c,a,x,y,34,0xFF7B7466);s_(c,b,w/2-70,y,37,INK,"ui",1,"r");c.drawRect(skia.Rect(x,y+24,w/2-70,y+26),P(INK,.2))
    pic(c,O+"al21_cover.jpg",x,h/2-262,170,200,6,(.45,.55),1.7);s_(c,"Signature",w/2-70,h/2-70,28,0xFF7B7466,"ui",1,"r");ln(c,[(w/2-350,h/2-130),(w/2-300,h/2-190),(w/2-270,h/2-110),(w/2-225,h/2-180),(w/2-180,h/2-120),(w/2-80,h/2-165)],seg(t,.1,.6),0xFF1E3FA8,7,0,rough=0)
def op3(c,t,d,q,L):
    c.save();c.translate(W/2,H/2);k=.52+.01*t;c.scale(k,k);c.translate(-1920,-1080);c.drawImage(mosaic(),0,0,LIN);c.restore();tint(c,0xFF0A1E33,.78);rays(c,W/2,H/2,YEL,t,16,.16)
    e=spring(t+.02,1.5,7);c.save();persp(c,W/2-330,H/2+30+(1-e)*700,lerp(-40,-9,e)+2*math.sin(t),6,lerp(14,-3,e),.98);doc(c,t,L);k=t-.5
    if k>0:
        z=lerp(3,1,out(seg(k,0,.16)));c.translate(150,215);c.rotate(-14);c.scale(z,z);p=P(RED,seg(k,0,.08)*.93,stroke=12);c.drawRoundRect(skia.Rect(-255,-78,255,78),14,14,p);s_(c,"APPROVED",0,40,112,RED,"big",.95,"c")
    c.restore();punch(c,"IT'S A MORTGAGE" if L=="en" else "LIC POLICY",t-.08,560,(118 if L=="en" else 150),YEL,W-470)
def kb(c,t,d,q,L):
    cover(c,"kagurabachi/kv.webp",t/d,(1.05,1.3),(.5,.45),(.5,.55),t=t);glow(c,W/2,H*.62,600,RED,.30+.1*math.sin(t*3));parts(c,"ember",t,70,0xFFFF4A3A);tint(c,INK,.35*seg(t,q["net"]-.1,q["net"]+.3))
    namecard(c,t-q["name"],"KAGURABACHI","APRIL 3","CYPIC",RED,out_=q["net"]-q["name"]-.15)
    C=[("mangafan_01","greatest manga ever written"),("trust_me_bro","better than Shakespeare"),("chapter_1_andy","I have read 1 chapter. It's peak."),("definitely_real","my doctor recommended this"),("goat_detector","10/10. haven't opened it yet"),("honest_reviewer","cried 14 times (it's 1 chapter)")] if L=="en" else [("manga_premi","duniya ki sabse mahaan manga"),("bharosa_rakho","Sholay ke baad yahi hai"),("chapter_1_wala","ek chapter padha. zindagi badal gayi"),("sharma_ji_ka_beta","doctor ne likh ke di hai"),("sachcha_reviewer","10/10. abhi kholi nahi hai"),("papa_ki_pari","14 baar roya (1 chapter hai)")]
    for i,(u,m) in enumerate(C):
        k=t-q["net"]-i*(max(.6,q["joke"]-q["net"])/6.3)
        if k<=0:continue
        e=spring(k,1.7,8);w=max(tw(m,"ui",44),420)+170;x=(130 if i%2==0 else W-130-w)+(1-e)*(-900 if i%2==0 else 900);y=70+i*158-24*seg(t,q["net"],d);fr=seg(t,q["joke"],q["joke"]+.15);c.save();c.translate(x+w/2,y+62);c.rotate((3 if i%2 else -3)*(1+1.6*fr));c.translate(-w/2,-62)
        rr(c,0,0,w,130,26,WHITE,.97,18);c.drawCircle(66,65,40,P((RED,0xFF3B6FE0,0xFF2FA36B,0xFFE8912D,0xFF8A4FD0,0xFF1F9EA8)[i]));s_(c,u[0].upper(),66,82,48,WHITE,"big",1,"c");s_(c,u,126,50,28,0xFF6D7280);s_(c,m,126,102,44,INK);c.restore()
    k=t-q["joke"]
    if k>0:punch(c,"(AS A JOKE)" if L=="en" else "(MAZAAK MEIN)",k,600,150)
def kb2(c,t,d,q,L):
    back_(c,"kagurabachi/kv_tall.webp",.35,t);rays(c,W/2,H*.9,RED,t,18,.35);k=t-q["num"];e=out(seg(k,-.1,1.0))
    for j in range(7): # towers of volumes grow
        n=int(e*(3+[2,4,6,0,6,4,2][j]))
        if j==3:continue
        for i in range(n):
            x=W/2+(j-3)*265+6*math.sin(i*2.1+j);y=H-34-i*50;rr(c,x-112,y-44,224,44,5,(0xFF17171C,RED,0xFFEDE4D0)[(i+j)%3],1,5);s_(c,"KAGURABACHI",x-96,y-13,25,(IVORY,WHITE,INK)[(i+j)%3],"big")
    n=int(5_000_000*e)
    if k>-.1:p,w=tpath(f"{n:,}","big",230,4);c.save();c.translate(W/2-w/2,330);c.drawPath(p,P(BLK,.7,blur=26));c.drawPath(p,P(YEL));c.restore();s_(c,"COPIES SOLD",W/2,420,70,WHITE,"big",seg(k,.2,.5),"c")
    k=t-q["punch"]
    if k<=0:return
    e=spring(k,1.5,7);c.save();c.translate(W/2,540+(1-e)*760);c.rotate(-1.5+math.sin(t*1.2));tint(c,INK,0)
    if L=="en":
        rr(c,-560,-190,1120,420,30,WHITE,1,46);c.drawCircle(-435,-60,82,P(0xFF1D5FBF));s_(c,"LOL",-435,-34,74,WHITE,"big",1,"c");s_(c,"The Joke",-320,-85,62,INK,"wide");s_(c,"started a new position",-320,-28,40,0xFF5A606B);s_(c,"Actual Anime, full time",-320,38,54,INK);s_(c,"April 2027 to present",-320,88,34,0xFF7B828E);rr(c,-320,122,350,74,37,0xFF1D5FBF);s_(c,"Congratulate",-145,172,36,WHITE,"ui",1,"c");s_(c,"5,000,000 reactions",510,172,32,0xFF7B828E,"ui",1,"r")
    else:
        rr(c,-600,-250,1200,560,8,0xFFF4EBCF,1,46);rr(c,-600,-250,1200,110,8,0xFFC9201C);s_(c,"HARDCORE CLASSES KA EK AUR SELECTION",0,-172,62,WHITE,"big",1,"c");pic(c,"kagurabachi/al211496_cover.png",-540,-105,260,370,6,(.55,.3),1.35);s_(c,"AIR 1",-230,60,190,0xFFC9201C,"big");s_(c,"KAGURABACHI",-225,150,92,INK,"big");s_(c,"\"Maine toh bas mazaak mein",-225,215,42,INK);s_(c,"form bhara tha.\"",-225,264,42,INK)
    c.restore()
def cm(c,t,d,q,L):
    cover(c,"chainsaw/portal3.jpg",t/d,(1.0,1.18),(.5,.72),(.5,.80),shake=3,t=t);tint(c,0xFF2A0014,.12);p=skia.GradientShader.MakeLinear([(0,H*.4),(0,H)],[alpha(INK,0),alpha(INK,.7)]);c.drawPaint(skia.Paint(Shader=p))
    namecard(c,t-q["name"],"CHAINSAW MAN","SUMMER 2027","ASSASSINS ARC  /  MAPPA",0xFFE2187D,out_=q["kill"]-q["name"]-.1)
    k=t-q["kill"]
    if k>0: # red strings from every side tighten around a beating heart
        tint(c,INK,.55*seg(k,0,.3));b=1+.10*max(0,math.sin(t*7.5))**3;hx,hy=W/2,H/2-10
        for i in range(18):
            g=i/18*math.tau+.2;e=out(seg(k,i*.045,i*.045+.4));x0,y0=hx+1300*math.cos(g),hy+1300*math.sin(g);x1,y1=lerp(x0,hx,e),lerp(y0,hy,e);w=26*(1-e)*math.sin(t*22+i);ln(c,[(x0,y0),((x0+x1)/2+w,(y0+y1)/2-w),(x1,y1)],1,0xFFFF1F4B,7,t,rough=0)
        z=230*b*back(seg(t,q["heart"]-.55,q["heart"]-.1))
        if z>2:
            c.drawPath(heart(hx,hy,z),P(0xFFFF1F4B,.8,blur=60,mode=skia.BlendMode.kScreen));c.drawPath(heart(hx,hy,z),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((hx-60,hy-90),z*1.9,[0xFFFF6B86,0xFFE0123F,0xFF6B0420])));c.drawPath(heart(hx,hy,z),P(IVORY,1,stroke=9))
            c.save();c.clipPath(heart(hx,hy,z),True);c.drawOval(skia.Rect(hx-z*.85,hy-z*.85,hx-z*.3,hy-z*.45),P(WHITE,.5,blur=10));c.restore()
        for i in range(6):
            g=i/6*math.tau+t*.25;s=1-out(seg(k,.2+i*.1,.8+i*.1));R=390+700*s;x,y=hx+R*math.cos(g),hy+R*.8*math.sin(g);pt=P(WHITE,seg(k,.2+i*.1,.5+i*.1),stroke=5);c.drawCircle(x,y,46,pt);[c.drawLine(x+a*30,y+b_*30,x+a*66,y+b_*66,pt) for a,b_ in((1,0),(-1,0),(0,1),(0,-1))]
def cm2(c,t,d,q,L):
    grad(c,0xFFFF5C8A,0xFF7A1D6B,60);dots(c,0xFFFFC2D6,t,.35);
    for i in range(14):
        u,v,s,r=PT[i+60];c.drawPath(heart(((u+.02*math.sin(t+r*9))%1)*W,((v-t*(.08+.1*s))%1.2-.1)*H,18+34*s),P(WHITE,.25))
    e=spring(t+.05,1.3,6);c.save();persp(c,W*.36,H/2+(1-e)*900,16+3*math.sin(t*.9),0,-5,1.);w,h=520,980;rr(c,-w/2-16,-h/2-16,w+32,h+32,72,0xFF15151B,1,44);rr(c,-w/2,-h/2,w,h,58,WHITE);pic(c,"chainsaw/portal1.jpg",-w/2,-h/2,w,650,56,(.52,.36),1.9);c.drawRect(skia.Rect(-w/2,60,w/2,170),skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,60),(0,170)],[alpha(BLK,0),alpha(BLK,.8)])));s_(c,"Denji, 17" if 0 else "Denji",-w/2+34,140,64,WHITE,"wide")
    if L=="en":s_(c,"Likes: jam on bread",-w/2+34,226,34,INK);s_(c,"Job: chainsaw",-w/2+34,274,34,INK);s_(c,"Has a dog (it's complicated)",-w/2+34,322,34,INK)
    else:s_(c,"Kaam: chainsaw (permanent)",-w/2+34,226,32,INK);s_(c,"Ghar: nahi hai",-w/2+34,274,32,INK);s_(c,"Family: ek kutta tha",-w/2+34,322,32,INK)
    c.drawCircle(-95,410,52,P(0xFFEDEFF3));s_(c,"X",-95,432,60,0xFF8A8F9C,"big",1,"c");c.drawCircle(95,410,52,P(RED));c.drawPath(heart(95,412,25),P(WHITE));c.restore()
    k=t-q["punch"]
    N=[("Assassin, 2 miles away","wants your heart"),("Assassin, 1 mile away","wants your heart"),("Assassin, behind you","wants your heart")] if L=="en" else [("Naye rishte","0"),("Profile dekha","3 killers ne"),("Request aayi","\"Dil chahiye. Literally.\"")]
    for i,(a,b) in enumerate(N):
        z=k-i*.28
        if z>0:e=spring(z,1.7,8);x,y=W*.56+(1-e)*1000,190+i*215;rr(c,x,y,740,178,34,WHITE,.97,26);c.drawCircle(x+92,y+89,54,P((0xFFE2187D,0xFF7A1D6B,INK)[i]));c.drawPath(heart(x+92,y+92,25),P(WHITE));s_(c,a,x+170,y+76,44,INK,"wide");s_(c,b,x+170,y+132,42,0xFFE2187D)
    punch(c,"SO POPULAR" if L=="en" else "0 RISHTE",k-.95 if L=="en" else k-.1,985,116,YEL,W*.755)
def dd(c,t,d,q,L):
    n="dandadan/s3_kv.webp";cover(c,n,t/d,(1.05,1.25),(.5,.45),(.5,.62),shake=5,t=t);parts(c,"speed",t,50,0xFFFFF0A0,.8);K=[q["g"],q["a"],q["c"]];F_=[(.5,.13),(.46,.55),(.62,.72)];S=["GHOSTS","ALIENS","CHAOS"] if L=="en" else ["BHOOT","ALIEN","BAWAAL"];C=[0xFF7B2FF7,0xFF17B890,RED]
    for i in range(3):
        k=t-K[i]
        if k<=0:continue
        e=out(seg(k,0,.3));x=i*W/3;o=(1-e)*H*(1 if i%2 else -1);p=skia.Path();p.moveTo(x-(0 if i==0 else -60),0+o);p.lineTo(x+W/3+(60 if i<2 else 0),0+o);p.lineTo(x+W/3-(60 if i<2 else 0),H+o);p.lineTo(x-(0 if i==0 else 60),H+o);p.close();c.save();c.clipPath(p,True);pic(c,n,x-70,o,W/3+140,H,0,F_[i],2.1+.12*k);tint(c,C[i],.25);c.restore();c.drawPath(p,P(IVORY,1,stroke=10));punch(c,S[i],k-.08,930+o,130,WHITE,x+W/6)
    namecard(c,t-q["name"],"DAN DA DAN S3","JULY","SCIENCE SARU",0xFFE0322B,x=90,y=780,out_=q["g"]-q["name"]-.15)
MN=["JULY","AUGUST","SEPTEMBER","OCTOBER"]
def page(c,w,h,name,col,a=1.,first=4,days=31):
    c.drawRect(skia.Rect(-w/2,0,w/2,h),skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeLinear([(0,0),(0,h)],[0xFFFFFBF1,0xFFE9DDC4])));c.drawRect(skia.Rect(-w/2,0,w/2,h*.36),P(col));s_(c,name,0,h*.27,h*.24,WHITE,"big",1,"c");s_(c,"2027",w/2-26,h*.07,h*.05,WHITE,"wide",.85,"r");cw=w*.9/7
    for i in range(days):
        k=i+first;x=-w*.45+(k%7)*cw;y=h*.405+(k//7)*h*.112;rr(c,x+3,y+3,cw-6,h*.112-6,6,0xFFFFFFFF,.75);s_(c,str(i+1),x+cw/2,y+h*.077,h*.055,INK if k%7 else RED,"wide",.85,"c")
def calendar(c,t,flips,burst):
    """solid desk calendar: stand, stack of pages, rings, pages that really turn over"""
    w,h=900,720;c.save();persp(c,W/2,H/2-h/2+20,-22+16*io(seg(t,0,2.2))+2*math.sin(t),12,0,.86+.05*t);
    c.drawOval(skia.Rect(-w*.62,h-6,w*.62,h+80),P(BLK,.55,blur=34))
    for i in range(12,0,-1):c.drawRoundRect(skia.Rect(-w/2+i*2.0,i*2.4,w/2+i*2.0,h+i*2.4),8,8,P((0xFFCBBE9F,0xFFF3E9D2)[i%2]))
    cur=sum(t>f+.3 for f in flips);co=[0xFF1F8A8C,0xFFE8912D,0xFF9C5A2E,0xFFD9361E];fr=[4,0,3,5];nd=[31,31,30,31];page(c,w,h,MN[min(3,sum(t>f for f in flips))],co[min(3,sum(t>f for f in flips))],1,fr[min(3,sum(t>f for f in flips))],nd[min(3,sum(t>f for f in flips))])
    for i,f in enumerate(flips):
        p=seg(t,f,f+.3)
        if 0<p<1: # this page swings up and over the rings
            c.save();m=skia.M44();e=skia.M44();e.setRC(3,2,-1/1800.);m=skia.M44(e,skia.M44.Rotate(skia.V3(1,0,0),math.radians(172*io(p))));c.concat(m)
            if p<.5:page(c,w,h,MN[i],co[i],1,fr[i],nd[i])
            else:c.drawRect(skia.Rect(-w/2,0,w/2,h),P(0xFFE4D8BE))
            c.drawRect(skia.Rect(-w/2,0,w/2,h),P(BLK,.35*math.sin(p*math.pi)));c.restore()
    for i in range(13):x=-w/2+50+i*(w-100)/12;c.drawRoundRect(skia.Rect(x-7,-34,x+7,26),7,7,P(0xFF2B2B31));c.drawRoundRect(skia.Rect(x-4,-32,x-1,20),2,2,P(WHITE,.6))
    c.restore()
N4=[("dungeon/s2_vis1.webp","DELICIOUS IN DUNGEON","TRIGGER / NETFLIX",0xFF5A4FD0),("spy/al219714_cover.jpg","SPY x FAMILY","SEASON 4",0xFFE8793A),("jjk/al209895_cover.jpg","JUJUTSU KAISEN","SEASON 4 / MAPPA",0xFFC9201C),("frieren/al182255_cover.jpg","FRIEREN","SEASON 3",0xFF2FA0D8)]
def oct_(c,t,d,q,L):
    K=[q["d"],q["s"],q["j"],q["f"]];b=q["mind"];grad(c,0xFF7A2A12,0xFF160A10,0,True,.5,.45,1150);rays(c,W/2,H*.45,0xFFFFA23C,t,20,.28,.14);leaves(c,t,22,.9)
    f0=[max(.15,b-1.35),max(.45,b-1.0),max(.75,b-.65)];z=seg(t,b+.1,b+.55)
    if z<1:
        c.save();s=1+1.6*z**2;c.translate(W/2+noise(t*40)*16*seg(t,b-.3,b+.1),H/2);c.scale(s,s);c.translate(-W/2,-H/2);c.saveLayerAlpha(None,int(255*(1-z)));calendar(c,t,f0,b);c.restore();c.restore()
    if t>b:c.drawPaint(P(0xFFFFE2A8,.75*(1-seg(t,b+.1,b+.5))*seg(t,b,b+.1)))
    for i in range(30): # paper scraps thrown out of the calendar
        k=t-b
        if 0<k<1.6:u,v,s,r=PT[i+90];g=u*math.tau;R=(300+1500*s)*out(k/1.3);c.save();c.translate(W/2+R*math.cos(g),H/2+R*.7*math.sin(g)+300*k*k);c.rotate(k*500*(r-.5));c.drawRect(skia.Rect(-26,-18,26,18),P((IVORY,RED,YEL)[i%3],1-seg(k,1.1,1.6)));c.restore()
    g=io(seg(t,q["same"]-.15,q["same"]+.35))
    if g<1:
        for i in range(4):
            k=t-K[i]+.12
            if k<=0:continue
            e=spring(k,1.35,6.5);x=W/2+(i-1.5)*445;c.save();c.translate((W/2-x)*g*.9,0)
            hi=1-seg(t,K[i+1]-.12,K[i+1]+.2) if i<3 else 1;card(c,N4[i][0],t+i,lerp(W/2,x,out(seg(k,0,.45))),lerp(H/2+80,H/2-30,e),560,(i-1.5)*-9+(1-e)*70,0,(i-1.5)*2.5,s=max(.02,e)*(1+.10*hi)*(1-.6*g),b=10);c.restore()
            if g<.3:
                w=max(tw(N4[i][1],"big",50),200)+44;a=seg(k,.15,.4)*(1-g*3);c.save();c.translate(x,H/2+365+20*hi);rr(c,-w/2,-52,w,74,8,N4[i][3],a);s_(c,N4[i][1],0,4,50,WHITE,"big",a,"c");s_(c,N4[i][2],0,64,30,IVORY,"wide",a,"c");c.restore()
    if g>0:
        s=lerp(.3,1,back(g))*(1+.02*(t-q["same"]));c.save();c.translate(W/2,H/2);c.scale(s,s);c.saveLayerAlpha(None,int(255*seg(g,.1,.5)));arttext(c,"OCTOBER",0,130,400,[("dungeon/s2_vis1.webp",.6,.35),("dungeon/s1_vis3.webp",.5,.5),("spy/al177937_cover.jpg",.45,.35),("spy/al158927_banner.jpg",.5,.5),("jjk/al172463_cover.jpg",.55,.62),("jjk/al209895_cover.jpg",.5,.45),("frieren/al154587_cover.jpg",.4,.4)],t,glowc=0xFFFF8A2C,ew=8,track=8);c.restore();c.restore();s_(c,"4 SHOWS. 1 MONTH.",W/2,H/2+260,84,YEL,"big",seg(t,q["same"]+.3,q["same"]+.5),"c")
def oct2(c,t,d,q,L):
    cover(c,"frieren/al154587_cover.jpg",t/d,(1.0,1.1),(.5,.42),(.5,.5),t=t);soft_=.45;tint(c,0xFF0F2A1C,soft_);parts(c,"petal",t,26,WHITE,.8);e=spring(t-q["mail"]+.05,1.35,7);k=t-q["mail"]
    if k>0:
        c.save();persp(c,W/2-150,H/2-20+(1-e)*900,-5+2*math.sin(t*.8),3,-1.5)
        if L=="en":
            w,h=1240,640;rr(c,-w/2,-h/2,w,h,22,WHITE,1,46);rr(c,-w/2,-h/2,w,84,22,0xFF2A2F3A);[c.drawCircle(-w/2+46+i*42,-h/2+42,13,P(x)) for i,x in enumerate((0xFFFF5F57,0xFFFFBD2E,0xFF28C840))];s_(c,"New message",0,-h/2+54,34,WHITE,"ui",1,"c");s_(c,"To:  my boss",-w/2+50,-h/2+150,38,0xFF6D7280);s_(c,"Subject:  Out sick, Oct 1 to Oct 31",-w/2+50,-h/2+214,42,INK,"wide");c.drawRect(skia.Rect(-w/2+50,-h/2+242,w/2-50,-h/2+244),P(INK,.2))
            T="Hi. I can feel it coming.|It's very serious. It has 4 parts.|Please don't call between episodes."
        else:
            w,h=1240,640;rr(c,-w/2,-h/2,w,h,6,0xFFFDFBF2,1,46);[c.drawRect(skia.Rect(-w/2,-h/2+96+i*68,w/2,-h/2+98+i*68),P(0xFF6FA8DC,.55)) for i in range(8)];c.drawRect(skia.Rect(-w/2+110,-h/2,-w/2+113,h/2),P(RED,.6));s_(c,"Respected Sir,",-w/2+150,-h/2+84,58,0xFF1E3FA8,"hand");s_(c,"Subject: Dadi ki tabiyat (is saal 4th baar)",-w/2+150,-h/2+152,54,0xFF1E3FA8,"hand");T="1 se 31 October tak chutti chahiye.|Dadi ne kaha hai TV on rakhna.|Aapka aagyakaari, October tak bimaar"
        n=int(len(T)*seg(k,.35,1.7))
        for i,x in enumerate(T[:n].split("|")):s_(c,x,-w/2+(50 if L=="en" else 150),(-h/2+320+i*66) if L=="en" else (-h/2+288+i*68),44 if L=="en" else 54,INK if L=="en" else 0xFF1E3FA8,"ui" if L=="en" else "hand")
        if L=="en":rr(c,-w/2+50,h/2-112,470,76,14,0xFFEDEFF3);pic(c,"frieren/al154587_cover.jpg",-w/2+60,h/2-104,60,60,8,(.35,.45),1.6);s_(c,"doctors_note.png",-w/2+138,h/2-62,34,INK);rr(c,w/2-230,h/2-112,180,76,38,0xFF2F6FED);s_(c,"Send",w/2-140,h/2-61,38,WHITE,"ui",1,"c")
        c.restore()
    k=t-q["reply"]
    if k>0:e=spring(k,1.8,8);s="Your doctor is an elf?" if L=="en" else "Dadi ko bhi Frieren pasand hai?";w=tw(s,"wide",52)+100;c.save();c.translate(W-90-w/2,H-150);c.scale(max(.01,e),max(.01,e));rr(c,-w/2,-92,w,164,40,0xFF25D366 if L=="hi" else 0xFF2F6FED,1,28);s_(c,"BOSS",-w/2+50,-42,28,WHITE,"wide",.85);s_(c,s,-w/2+50,32,52,WHITE,"wide");c.restore()
def end(c,t,d,q,L):
    """coloured living room at night; the TV flips through the shows and lights the room"""
    X=["onepiece/tudum0.jpg","kagurabachi/kv.webp","chainsaw/portal2.jpg","dandadan/s3_kv.webp","dungeon/s1_vis3.webp","spy/al177937_cover.jpg","jjk/al172463_cover.jpg","frieren/al182255_cover.jpg"];LC=[0xFF4FB4FF,0xFFFF4444,0xFFFF2A3A,0xFFFFD23C,0xFF7F7BFF,0xFFFFA07A,0xFF4C7BFF,0xFF46D6FF]
    u=t/.42;i=int(u)%8;f=seg(u%1,0,.3);z=lerp(1.35,1.0,out(seg(t,0,1.6)))+.0*t;c.save();c.translate(W/2,H*.40);c.scale(z*(1+.012*t),z*(1+.012*t));c.translate(-W/2,-H*.40)
    grad(c,0xFF2B2350,0xFF15112B,90);c.drawRect(skia.Rect(-300,820,W+300,H+300),P(0xFF3A2536))
    for k in range(9):c.drawLine(-300+k*300,820,-700+k*400,H+200,P(0xFF241626,1,stroke=5))
    rr(c,120,130,330,430,14,0xFF0D1838);rr(c,120,130,330,430,14,0xFF6B4A55,0);c.save();c.clipRect(skia.Rect(132,142,438,548));c.drawCircle(350,240,52,P(0xFFFFF2C8));glow(c,350,240,190,0xFFFFE9A8,.5)
    for a,b,s,r in PT[:26]:c.drawCircle(132+a*306,142+b*406,1+2*s,P(WHITE,.4+.6*abs(math.sin(t*2+r*9))))
    for k in range(6):c.drawRect(skia.Rect(132+k*52,430-46*((k*7)%3),180+k*52,550),P(0xFF1C274F));[c.drawRect(skia.Rect(142+k*52+j*16,456+m*26,150+k*52+j*16,466+m*26),P(YEL,.75)) for j in(0,1) for m in range(3) if (k+j+m)%2]
    c.restore();c.drawRoundRect(skia.Rect(126,136,444,554),12,12,P(0xFF7A5560,1,stroke=18));c.drawLine(285,136,285,554,P(0xFF7A5560,1,stroke=9));c.drawLine(126,345,444,345,P(0xFF7A5560,1,stroke=9))
    for k in range(2):c.drawRect(skia.Rect(1500,250+k*170,1850,264+k*170),P(0xFF7A5560));[rr(c,1515+j*34,250+k*170-(92+((j*5+k)%4)*12),28,92+((j*5+k)%4)*12,3,(RED,0xFF2FA36B,YEL,0xFF3B6FE0,IVORY,0xFFE2187D)[(j+k*2)%6]) for j in range(9)]
    c.drawRect(skia.Rect(1610,540,1622,830),P(0xFF52384A));p=skia.Path();p.moveTo(1560,560);p.lineTo(1672,560);p.lineTo(1702,650);p.lineTo(1530,650);p.close();c.drawPath(p,P(0xFFFFC46B));glow(c,1616,640,420,0xFFFFA646,.42+.02*math.sin(t*7))
    rr(c,470,160,980,570,20,0xFF0A0A10,1,30);rr(c,560,745,800,85,8,0xFF5B3B45);pic(c,X[i-1],486,176,948,538,8,(.5,.4),1.05);pic(c,X[i],486,176,948,538,8,(.5,.4),1.18-.13*out(f),f);col=LC[i]
    glow(c,W/2,820,1050,col,.24+.03*math.sin(t*13));glow(c,W/2,900,900,col,.20)
    # sofa, two friends and a cat seen from behind, rim-lit by the TV
    for x,hc,sw in((820,0xFF2A1B22,0xFF3D6FB8),(1110,0xFF7A3E1D,0xFFD9503A)):
        b=5*math.sin(t*2.2+x);c.drawPath(path([(x-125,1000),(x-112,850+b),(x-50,800+b),(x+50,800+b),(x+112,850+b),(x+125,1000)]),P(sw));c.drawCircle(x,742+b,66,P(hc));c.drawPath(path([(x-64,730+b),(x-40,676+b),(x+8,662+b),(x+52,690+b),(x+66,740+b)]),P(col,.9,stroke=5))
        for k in range(5):g=-2.6+k*.55;c.drawPath(path([(x+50*math.cos(g),742+b+50*math.sin(g)),(x+86*math.cos(g+.1),742+b+86*math.sin(g+.1)),(x+52*math.cos(g+.45),742+b+52*math.sin(g+.45))],True,False),P(hc))
    rr(c,520,868,880,330,60,0xFF8E2F45);rr(c,440,905,170,300,60,0xFFA33A52);rr(c,1310,905,170,300,60,0xFFA33A52);c.drawRoundRect(skia.Rect(520,868,1400,1198),60,60,P(col,.35,stroke=5));c.drawLine(960,900,960,1190,P(0xFF6B2034,1,stroke=6))
    x,y=1385,905;c.drawOval(skia.Rect(x-62,y-92,x+62,y+8),P(0xFF18141C));c.drawCircle(x,y-112,40,P(0xFF18141C));[c.drawPath(path([(x+s*36,y-128),(x+s*32,y-176),(x+s*4,y-146)],True,False),P(0xFF18141C)) for s in(-1,1)];w=26*math.sin(t*3);ln(c,[(x+50,y-10),(x+105,y-20),(x+118+w*.4,y-80),(x+100+w,y-122)],1,0xFF18141C,17,0,rough=0)
    rr(c,925,905,80,78,8,WHITE);[c.drawRect(skia.Rect(933+k*20,905,943+k*20,983),P(RED)) for k in range(4)];[c.drawCircle(931+k*17,900-7*(k%2),14,P(0xFFFFF0C0)) for k in range(5)]
    c.restore()
    k=t-q["say"]
    if k>0:
        T="Which one first?" if L=="en" else "Pehle kaunsa?";e=spring(k,1.6,8);w=940;c.save();c.translate(W/2,140);c.scale(max(.01,e),max(.01,e));rr(c,-w/2,-70,w,140,70,WHITE,1,34);c.drawCircle(-w/2+74,0,46,P(RED));c.drawPath(path([(-w/2+60,-22),(-w/2+96,0),(-w/2+60,22)],True,False),P(WHITE));s_(c,T[:int(len(T)*seg(k,.2,1.))]+("|" if int(t*3)%2 else ""),-w/2+146,20,58,INK,"wide");c.restore()
SC=dict(hook=hook,op=op,op2=op2,op3=op3,kb=kb,kb2=kb2,cm=cm,cm2=cm2,dd=dd,oct=oct_,oct2=oct2,end=end)
