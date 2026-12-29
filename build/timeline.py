"""timeline.py : narration parts -> one voice track with natural, uneven pauses + exact start of every shot + captions"""
import sys,os,json,re;sys.path.insert(0,"build")
import numpy as np,soundfile as sf
from cues import SH,locate,nz
L=[l.rstrip("\n").split("|") for l in open("voice/qwen/chunks.txt",encoding="utf8")];SR=48000
EXTRA={"Why would you do that":1.0,"They missed the seventh":1.05,"And Pochita gives":1.05,"And somehow it's a love":.75,"October A":0,"A hero named Himmel":1.15,"That's the first episode":.65,"So why didn't she try":.8,"The whole show comes":1.35,"Right your turn":1.2,"Hardly anyone asks":.65,"So maybe it doesn't":.7,"And then October":1.0,"The manga was actually good":.6}
rng=np.random.default_rng(11);n=min(len(L),int(sys.argv[1]) if len(sys.argv)>1 else 99)
words=[];parts=[];t=.45;import librosa
for i in range(n):
    a=json.load(open(f"build/al/{i:02}.json",encoding="utf8"));x,s=sf.read(f"voice/qwen/full/{i:02}_aiden_s5.wav");x=librosa.resample(x,orig_sr=s,target_sr=SR,res_type="soxr_hq") if False else np.interp(np.arange(int(len(x)*SR/s))*s/SR,np.arange(len(x)),x)
    h=480;e=np.sqrt(np.convolve(x**2,np.ones(h)/h,"same")[::h]+1e-12);lv=np.percentile(e,92);q=e<lv*.045;W=a["words"]
    # silent runs
    R=[];k=0
    while k<len(q):
        if q[k]:
            j=k
            while j<len(q) and q[j]:j+=1
            R.append([k*.01,j*.01]);k=j
        else:k+=1
    head=R[0][1] if R and R[0][0]<.02 else 0;tail=R[-1][0] if R and R[-1][1]>=len(q)*.01-.03 else len(q)*.01
    ws=["".join(nz(w[0])) for w in W];ex={}
    for ph,g in EXTRA.items():
        c=nz(ph);z=next((u for u in range(len(ws)-len(c)+1) if ws[u:u+len(c)]==c),None)
        if z is not None and g:ex[z]=g
    if i==16:ex[2]=1.35   # And then ... October.
    first_extra=ex.pop(0,None)
    if first_extra and i:t+=max(0,first_extra-float(L[i-1][3]))
    cuts=[];used=set()
    for r0,r1 in R:
        g=r1-r0
        if r0<=head or r1>=tail or g<.16:continue
        mid=(r0+r1)/2;w=min(range(len(W)),key=lambda u:abs(W[u][1]-r1)+(0 if W[u][1]>r0-.25 else 9));new=g if g<.3 else .3+(g-.3)*.42
        new=min(new,.62)*rng.uniform(.88,1.12)
        if w in ex:new=ex[w];used.add(w)
        cuts.append((r0,r1,new))
    for z in set(ex)-used:cuts.append((W[z][1]-.02,W[z][1]-.01,ex[z]))
    cuts.sort();seg=[];pos=head;off=t-head;M=[(head,off)]
    for r0,r1,new in cuts:
        if r0<pos:continue
        k0=min(r0+.05,(r0+r1)/2);k1=max(r1-.05,(r0+r1)/2);seg.append(x[int(pos*SR):int(k0*SR)]);gap=max(0,new-(k0-r0)-(r1-k1));seg.append(np.zeros(int(gap*SR)));off+=gap-(k1-k0);M.append((k1,off));pos=k1
    seg.append(x[int(pos*SR):int((tail+.12)*SR)]);f=240
    for z in seg:
        if len(z)>2*f and z.any():z[:f]*=np.linspace(0,1,f);z[-f:]*=np.linspace(1,0,f)
    y=np.concatenate(seg);r=np.sqrt(np.mean(y[np.abs(y)>.02]**2));y=y*(.115/r)**.8
    mp=lambda u:u+[o for k,o in M if k<=u+1e-6 or k==M[0][0]][-1]
    for w,u,v in W:words.append([w,round(max(t,mp(max(u,head))),3),round(mp(min(max(v,head),tail)),3),i])
    parts.append((t,y));t+=len(y)/SR-.12+float(L[i][3])*rng.uniform(.9,1.1)
for k in range(1,len(words)):words[k][1]=max(words[k][1],words[k-1][1]+.02);words[k][2]=max(words[k][2],words[k][1]+.04)
TOT=t+(5.0 if n==len(L) else .5);v=np.zeros(int(TOT*SR)+SR)
for u,y in parts:v[int(u*SR):int(u*SR)+len(y)]+=y
loc=locate([w[0] for w in words]) if n==len(L) else [];st=[]
if not loc:
    ws=["".join(nz(w[0])) for w in words];p=0
    for cue,f,look in SH:
        c=nz(cue);k=next((u for u in range(p,len(ws)-len(c)+1) if ws[u:u+len(c)]==c),None)
        if k is None:break
        loc.append(k);p=k+1
for j,k in enumerate(loc):
    look=SH[j][2];look=.1 if look==.35 else look;s=0. if j==0 else max(words[k-1][2]+.03,words[k][1]-look);s=round(s*30)/30
    if st:s=max(s,st[-1]+.3)
    st.append(s)
END=round(TOT*30)/30;json.dump(dict(start=st,end=END,words=words),open("build/timeline.json","w"));sf.write("build/voice_raw.wav",v[:int(END*SR)],SR)
d=np.diff(st+[END]);print(f"{len(st)} shots, {END:.1f}s = {int(END//60)}:{END%60:04.1f}; shot length avg {d.mean():.2f} min {d.min():.2f} max {d.max():.2f}");print("long:",[(SH[i][0][:32],round(d[i],1)) for i in np.argsort(d)[-8:]]);print("short:",[(SH[i][0][:26],round(d[i],2)) for i in np.argsort(d)[:8]]);print("words/min",round(len(words)/END*60))
# captions
def ts(u):m=int(round(u*1000));return f"{m//3600000:02}:{m//60000%60:02}:{m//1000%60:02},{m%1000:03}"
out=[];cur=[]
def flush():
    if cur:out.append((cur[0][1],cur[-1][2]," ".join(w[0] for w in cur)));cur.clear()
for k,w in enumerate(words):
    if cur and (w[1]-cur[-1][2]>.45 or len(" ".join(x[0] for x in cur)+w[0])>64):flush()
    cur.append(w)
    if w[0][-1] in ".?!" and len(cur)>=3:flush()
flush();os.makedirs("deliver",exist_ok=True)
def wrap(s):
    if len(s)<=40:return s
    w=s.split();b=min(range(1,len(w)),key=lambda k:abs(len(" ".join(w[:k]))-len(" ".join(w[k:]))));return " ".join(w[:b])+"\n"+" ".join(w[b:])
open("deliver/2027-anime.srt","w",encoding="utf8").write("\n".join(f"{k+1}\n{ts(a)} --> {ts(min(max(b+.15,a+.7),out[k+1][0]-.02 if k+1<len(out) else 9e9))}\n{wrap(s)}\n" for k,(a,b,s) in enumerate(out)))
