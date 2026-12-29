"""join.py OUT.wav take1.wav take2.wav ... : natural join. No pitch or speed edits; pause per beat from the emotion map; keeps most of each take's own loudness."""
import sys,os,subprocess,numpy as np,soundfile as sf
B=[l.rstrip("\n").split("|") for l in open("beats.txt",encoding="utf8") if l.strip() and l[0]!="#"];out=sys.argv[1];P=[];sr=24000;t=0
for f in sys.argv[2:]:
    i=int(os.path.basename(f)[:2]);x,s=sf.read(f);assert s==sr;w=240
    e=np.array([np.sqrt(np.mean(x[a:a+w]**2)) for a in range(0,len(x)-w,w)]);k=np.where(e>max(e.max()*.015,1e-3))[0]
    x=x[max(0,k[0]*w-900):min(len(x),(k[-1]+1)*w+2400)].copy();x[:240]*=np.linspace(0,1,240);x[-1200:]*=np.linspace(1,0,1200)
    r=20*np.log10(np.sqrt(np.mean(x[np.abs(x)>.015]**2)));target=-20+(int(B[i][2])-3)*1.2
    x*=10**((target-r)*.7/20);g=float(B[i][3]);print(f"{t:6.2f}",os.path.basename(f),B[i][1],round(len(x)/sr,1),"pause",g);P+=[x,np.zeros(int(g*sr))];t+=len(x)/sr+g
y=np.concatenate(P);n=np.convolve(np.random.default_rng(1).normal(0,1,len(y)),np.ones(12)/12,"same");y+=n/n.std()*10**(-68/20)
sf.write(out+".t.wav",y/max(1,np.abs(y).max()),sr)
subprocess.run(["ffmpeg","-v","error","-y","-i",out+".t.wav","-af","highpass=f=65,acompressor=threshold=-16dB:ratio=1.6:attack=20:release=200,volume=4dB,alimiter=limit=0.84:level=false","-ar","48000",out],check=True);os.remove(out+".t.wav");print(out,round(t,1),"s")
