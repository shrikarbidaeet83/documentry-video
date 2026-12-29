"""Join directed lines: trim, small pitch/tempo change, exact pause per line. assemble.py lines.json linesdir out.wav"""
import sys,json,subprocess,tempfile,os
import numpy as np,soundfile as sf
L=json.load(open(sys.argv[1],encoding="utf8"));d,out=sys.argv[2:4];parts=[];sr=None
for i,l in enumerate(L):
    t=tempfile.mktemp(suffix=".wav");p=2**(l.get("pitch",0)/12)
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{d}/{i:03}.wav","-af",f"rubberband=pitch={p:.4f}:tempo={l.get('tempo',1)}:formant=preserved","-ar","48000","-ac","1",t],check=True)
    x,sr=sf.read(t);os.remove(t);w=480;e=np.array([np.sqrt(np.mean(x[a:a+w]**2)) for a in range(0,len(x)-w,w)])
    k=np.where(e>e.max()*.02)[0];x=x[max(0,k[0]*w-1000):min(len(x),(k[-1]+2)*w+1000)]
    n=240;x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n)
    r=np.sqrt(np.mean(x[np.abs(x)>.02]**2)) if (np.abs(x)>.02).any() else .1
    x=x*(.1/r)*10**(l.get("db",0)/20);print(i,round(len(x)/sr,2),"s, gap",l["gap"])
    parts+=[x,np.zeros(int(l["gap"]*sr))]
y=np.concatenate(parts);y*=min(1,.89/np.abs(y).max());sf.write(out,y,sr);print(out,round(len(y)/sr,1),"s")
