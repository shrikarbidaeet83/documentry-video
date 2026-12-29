"""build.py LANG [plan|audio|video|all] : voice + scenes + score -> short-LANG.mp4"""
import sys,json,os,subprocess;L=sys.argv[1];STEP=sys.argv[2] if len(sys.argv)>2 else "all"
os.chdir(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,"../build")
import numpy as np,soundfile as sf,librosa
import script;from picks import TAKE,CUE,TEMPO
S=script.EN if L=="en" else script.HI;SR=48000;ID=[e[0] for e in S]
W=json.load(open("v/words.json",encoding="utf8"))
def voice():
    y=np.zeros(int(.35*SR));st={};off={}
    for k,gap,_,_ in S:
        g_=f"v/t_{L}_{k}.wav";subprocess.run(["ffmpeg","-v","error","-y","-i",f"v/{L}_{k}_{TAKE[L][k]}.wav","-af",f"atempo={TEMPO[L]}","-ar","48000",g_],check=True);x,_=librosa.load(g_,sr=SR);_,(a,b)=librosa.effects.trim(x,top_db=42);a=max(0,a-int(.03*SR));b=min(len(x),b+int(.10*SR));x=x[a:b].copy();x*=.085/np.sqrt(np.mean(x[np.abs(x)>.01]**2));n=int(.01*SR);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
        st[k]=len(y)/SR;off[k]=a/SR;y=np.concatenate([y,x,np.zeros(int(gap*.8*SR))])
    return y,st,off
Y,ST,OFF=voice();END=len(Y)/SR+.5
def word(k,i):return ST[k]+W[f"{L}_{k}_{TAKE[L][k]}"][i][1]/TEMPO[L]-OFF[k]
TR=dict(op=("zoom",.5),op2=("pull",.5),op3=("up",.42),kb=("iris",.6),kb2=("up",.45),cm=("spin",.55),cm2=("left",.45),dd=("zoom",.45),oct=("down",.5),oct2=("left",.5),end=("pull",.6))
def plan():
    b={};q={}
    for k in ID:
        c=CUE[L][k];b[k]=0. if k=="hook" else (word(k,c["_start"])-.12 if "_start" in c else ST[k]-.18)
    for k in ID:q[k]={n:(word(k,v)-b[k] if isinstance(v,int) else word(k,v[0])-b[k]+v[1]) for n,v in CUE[L][k].items() if n!="_start"}
    e={k:(b[ID[i+1]] if i+1<len(ID) else END) for i,k in enumerate(ID)};return b,e,q
B_,E_,Q=plan()
def audio():
    from synth import phonk,wide,drums,sparse,whoosh,hit,tick,stamp,pop,paper,pen,add,steel,heart,lp
    N=int(END*SR);m=np.zeros((N+4*SR,2));f=np.zeros((N+4*SR,2))
    def cue(a,b,g,x,fi=.15,fo=.5):
        n=int((b-a+fo)*SR);x=x[:n];n=len(x);e=np.minimum(1,np.arange(n)/SR/fi)*np.minimum(1,(n-np.arange(n))/SR/fo);x=x/np.sqrt((x**2).mean())*.07*g;i=int(a*SR);n=min(n,len(m)-i);m[i:i+n]+=(x*e[:,None])[:n]
    # beat stops dead on each punch line, then drops back in: the silence helps the joke
    P=[B_["op3"],Q["kb2"]["punch"]+B_["kb2"]-.05,B_["cm2"],B_["oct2"]];R=[B_["kb"],B_["cm"],B_["dd"],B_["end"]]
    cue(0,P[0],1.,drums(P[0]+1,132),.02,.12);cue(R[0],P[1],.95,phonk(P[1]-R[0]+1,72,"dark",-2,True,0),.2,.12);cue(R[1],P[2],1.05,phonk(P[2]-R[1]+1,68,"dark",1,True,0),.05,.12);cue(R[2],P[3],1.05,drums(P[3]-R[2]+1,150),.02,.12);cue(R[3],END,.95,wide(END-R[3]+2,92,"warm",0,1.),.1,1.2)
    F=lambda t,x,g=1.,pan=0:add(f,x,max(0,t),g,pan);A=lambda k,n:B_[k]+Q[k][n]
    for k in ID[1:]:F(B_[k]-.3,whoosh(.6,250,5200),.55,-.2)
    F(A("hook","year"),hit(1.),.8);F(A("hook","line"),stamp(),.6);F(A("hook","huge"),hit(.8),.8)
    for k in("op","kb","cm","dd"):F(A(k,"name"),stamp(),.75);F(A(k,"name")+.2,pop(500),.5)
    for i in range(22):F(A("op","over")+.1+1.2*(i/22)**1.7,tick(1800+i*60),.5)
    F(A("op","over")+1.4,pop(900),.8)
    for i in range(16):F(A("op2","num")+i*.04,tick(2200+i*70),.4)
    F(A("op2","num")+.65,hit(1.1),.6);F(B_["op3"]+.05,paper(.4),.9);F(B_["op3"]+.5,stamp(),1.5);F(B_["op3"]+.5,hit(1.2,1.),.6)
    g=max(.6,Q["kb"]["joke"]-Q["kb"]["net"])/6.3
    for i in range(6):F(A("kb","net")+i*g,pop(560+i*70),.7,(-.5,.5)[i%2])
    F(A("kb","joke"),stamp(),.9)
    for i in range(20):F(A("kb2","num")-.1+i*.05,tick(1500+i*60),.4)
    F(A("kb2","punch"),pop(700),1.);F(A("kb2","punch")+.12,pop(1050),1.)
    for i in range(3):F(A("cm","kill")+.2+i*.75,heart(),1.0)
    F(A("cm","kill"),steel(),.6);F(A("cm","heart")-.4,hit(.9),.7)
    for i in range(3):F(A("cm2","punch")+i*.28,pop(800),.9);F(A("cm2","punch")+i*.28+.07,pop(1200),.7)
    for n in("g","a","c"):F(A("dd",n),whoosh(.3,600,7000),.7);F(A("dd",n)+.12,stamp(),.7)
    m0=A("oct","mind");[F(max(B_["oct"]+.1,m0-x),paper(.32),1.) for x in(1.35,1.,.65)];F(m0,hit(.8),1.);F(m0,whoosh(.7,200,7000),.8)
    for n in "dsjf":F(A("oct",n)-.05,stamp(),.8)
    F(A("oct","same"),hit(1.),.9);F(A("oct2","mail"),paper(.35) if L=="hi" else pop(500),.9)
    for i in range(14):F(A("oct2","mail")+.4+i*.09,tick(2600+(i*7)%5*120),.28) if L=="en" else (i%3==0 and F(A("oct2","mail")+.4+i*.09,pen(.3),1.))
    F(A("oct2","reply"),pop(650),1.);F(A("oct2","reply")+.1,pop(980),1.);F(A("end","say"),pop(700),.8)
    v=np.zeros(N);v[:len(Y)]=Y[:N];m=m[:N];f=f[:N];w=int(.12*SR);env=np.convolve(np.abs(v),np.ones(w)/w,"same");d=np.clip(env/.03,0,1);d=np.convolve(d,np.ones(w)/w,"same")[:,None]
    x=v[:,None]*1.0+m*(1-.62*d)*.8+f*(1-.45*d)*.38;sf.write(f"mix_{L}.wav",np.tanh(x*1.05)*.9,SR)
    r=lambda z:20*np.log10(np.sqrt((z**2).mean())+1e-9);k=d[:,0]>.9;print("voice over music+effects while speaking:",round(r(v[k])-r((m*(1-.62*d)*.8+f*(1-.45*d)*.38)[k].mean(1)),1),"dB")
def video():
    from scenes import SC,gpu,skia,bg,finish,W as WW,H as HH,INK
    from fx import transition
    w,x,s=gpu();mk=lambda:skia.Surface.MakeRenderTarget(x,skia.Budgeted.kNo,skia.ImageInfo.MakeN32Premul(WW,HH),4);sa,sb=mk(),mk();n=int(END*30)
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1920x1080","-r","30","-i","-","-i",f"mix_{L}.wav","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","48000","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p","-c:a","aac","-b:a","256k","-shortest","-movflags","+faststart",f"short-{L}.mp4"],stdin=subprocess.PIPE)
    def one(S_,k,t):c=S_.getCanvas();c.restoreToCount(1);c.save();bg(c,INK);SC[k](c,t-B_[k],E_[k]-B_[k],Q[k],L);c.restoreToCount(1)
    for i in range(n):
        t=i/30;c=s.getCanvas();c.restoreToCount(1);j=None
        for k in ID[1:]:
            if B_[k]-TR[k][1]*.5<=t<B_[k]+TR[k][1]*.5:j=k
        if j:
            o=ID[ID.index(j)-1];one(sa,o,t);one(sb,j,max(t,B_[j]+.0));c.save();transition(c,sa.makeImageSnapshot(),sb.makeImageSnapshot(),(t-B_[j])/TR[j][1]+.5,TR[j][0]);c.restoreToCount(1)
        else:one(s,[k for k in ID if B_[k]<=t][-1],t)
        c=s.getCanvas();finish(c,t,.05,.28);p.stdin.write(s.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
        if i%300==0:print(i,"/",n,flush=True)
    p.stdin.close();p.wait();print("video done")
if STEP in("plan","all"):
    print("length",round(END,1));[print(k,round(B_[k],2),round(E_[k]-B_[k],2),{a:round(b,2) for a,b in Q[k].items()}) for k in ID]
if STEP in("audio","all"):audio()
if STEP in("video","all"):video()
