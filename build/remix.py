"""remix.py : colab/out stems -> effects kept under the voice, tear sound tamed -> deliver/2027-anime.mp4 (picture copied, not re-encoded). colab/out is not changed."""
import json,os,re,shutil,subprocess as sp,numpy as np,soundfile as sf
from scipy.ndimage import uniform_filter1d,minimum_filter1d
from scipy.signal import butter,sosfiltfilt
o="colab/out/";SR=48000;T=json.load(open(o+"timeline.json"));os.makedirs("deliver",exist_ok=True)
V,M,E=(sf.read(o+k+".flac",dtype="float32")[0] for k in("voice","music","effects"));n=min(map(len,(V,M,E)));V,M,E=V[:n],M[:n],E[:n].copy()
# the paper tear at the start of DAN DA DAN: softer and less sharp
a=next(s for s in T["start"] if abs(s-283.4)<.6);i,j=int((a-.02)*SR),int((a+.75)*SR);e=np.ones(j-i);f=int(.02*SR);e[:f]=np.linspace(0,1,f);e[-f:]=np.linspace(1,0,f)
soft=sosfiltfilt(butter(2,7000,"low",fs=SR,output="sos"),E[i:j],axis=0)*.4;E[i:j]=E[i:j]*(1-e[:,None])+soft*e[:,None]
B=1200;m=n//B;r=lambda x:np.sqrt((x[:m*B].reshape(m,-1)**2).mean(1)+1e-10);act=np.zeros(m,bool)
for w,u,v,_ in T["words"]:act[max(0,int(u*SR/B)-1):int(v*SR/B)+2]=1
rv=uniform_filter1d(r(V),24);re_=r(E);g=np.ones(m);g[act]=np.clip(rv[act]*10**(-7/20)/re_[act],10**(-10/20),1)
g=uniform_filter1d(minimum_filter1d(g,3),5);E*=np.interp(np.arange(n)/B,np.arange(m)+.5,g)[:,None].astype("float32")
X=np.tanh((V+M+E)*.98);sf.write("deliver/effects.flac",E,SR);sf.write("deliver/mix.wav",X,SR,subtype="PCM_24")
db=lambda x:20*np.log10(x);bad=0
for w,u,v,_ in T["words"]:
    p,q=int(u*SR),int(v*SR);bad+=db(np.sqrt((V[p:q]**2).mean()+1e-10)/np.sqrt((M[p:q]**2).mean()+(E[p:q]**2).mean()+1e-10))<4
print("words under 4 dB clear:",bad,"| tear peak",round(float(np.abs(E[i:j]).max()),2),"| mix peak",round(float(np.abs(X).max()),2))
L="loudnorm=I=-14:TP=-1.5:LRA=11";z=sp.run(["ffmpeg","-hide_banner","-i","deliver/mix.wav","-af",L+":print_format=json","-f","null","-"],capture_output=True,text=True).stderr;k=json.loads(z[z.rindex("{"):z.rindex("}")+1])
af=L+f":measured_I={k['input_i']}:measured_TP={k['input_tp']}:measured_LRA={k['input_lra']}:measured_thresh={k['input_thresh']}:offset={k['target_offset']}:linear=true,aresample=48000"
sp.run(["ffmpeg","-v","error","-y","-i",o+"2027-anime.mp4","-i","deliver/mix.wav","-map","0:v","-map","1:a","-c:v","copy","-af",af,"-c:a","aac","-b:a","320k","-movflags","+faststart","deliver/2027-anime.mp4"],check=True)
for q in("voice","music"):shutil.copy(o+q+".flac","deliver/")
shutil.copy(o+"2027-anime.srt","deliver/");os.remove("deliver/mix.wav")
z=sp.run(["ffmpeg","-hide_banner","-i","deliver/2027-anime.mp4","-vn","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"(?:I|LRA|Peak):\s+[-\d.]+ \w+",z)[-3:]);print(sp.run(["ffprobe","-v","error","-show_entries","stream=codec_type,duration,nb_frames","-of","compact","deliver/2027-anime.mp4"],capture_output=True,text=True).stdout)
