"""F0 and pause stats; phrase = speech between gaps >=0.12 s. Music under speech makes reference numbers rough."""
import sys,numpy as np,librosa,warnings;warnings.filterwarnings("ignore")
for p in sys.argv[1:]:
    x,_=librosa.load(p,sr=16000);f,v,_=librosa.pyin(x,fmin=65,fmax=400,sr=16000,frame_length=1024,hop_length=256);g=f[~np.isnan(f)];st=12*np.log2(f/np.median(g))
    r=librosa.feature.rms(y=x,frame_length=512,hop_length=160)[0];db=20*np.log10(r+1e-6);th=np.percentile(db,95)-28;s=db>th
    gaps=[];ph=[];a=0
    for i in range(1,len(s)+1):
        if i==len(s) or s[i]!=s[a]:
            d=(i-a)/100
            if not s[a] and d>=.12 and a>0 and i<len(s): gaps.append(d)
            a=i
    s2=np.split(st,np.where(np.diff(np.isnan(st).astype(int)))[0]+1)
    gaps=np.array(gaps) if gaps else np.zeros(1)
    print(p[-14:],f"med {np.median(g):.0f}Hz mean {g.mean():.0f} std {g.std():.0f}Hz/{np.nanstd(st):.1f}st 5-95% {np.nanpercentile(st,95)-np.nanpercentile(st,5):.1f}st | gaps n={len(gaps)} med {np.median(gaps):.2f} p90 {np.percentile(gaps,90):.2f} max {gaps.max():.2f} | {len(x)/16000:.0f}s")
