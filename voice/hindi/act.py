"""act.py : builds joke files from picks.json. Per beat: file, up (semitones), wide (pitch swing x), speed, gap after (s), end (semitone jump at end), db
picks = {"A": {"joke3":[{...},...],...}}"""
import json,os,sys,numpy as np,soundfile as sf,librosa,parselmouth
from parselmouth.praat import call
SR=48000
def beat(b):
    y,_=librosa.load(b["file"],sr=SR);y=librosa.effects.trim(y,top_db=38)[0];y=np.pad(y,int(.03*SR))
    if "cut" in b: y=y[:int(b["cut"]*SR)]
    s=parselmouth.Sound(y.astype("float64"),SR);m=call(s,"To Manipulation",.01,75,600);p=call(m,"Extract pitch tier");n=int(call(p,"Get number of points"))
    if n:
        P=[(call(p,"Get time from index",i),call(p,"Get value at index",i)) for i in range(1,n+1)];md=np.median([f for _,f in P]);D=s.duration
        call(p,"Remove points between",0,D)
        for t,f in P:
            st=12*np.log2(f/md);st=np.clip(st,-10,10)*b.get("wide",1)+b.get("up",0)+b.get("end",0)*np.clip((t/D-.55)/.45,0,1)
            call(p,"Add point",t,float(np.clip(md*2**(st/12),70,620)))
        call([m,p],"Replace pitch tier")
    d=call(m,"Extract duration tier");call(d,"Add point",0,1/b.get("speed",1));call([m,d],"Replace duration tier")
    o=call(m,"Get resynthesis (overlap-add)").values[0]
    o=o/(np.sqrt(np.mean(o[np.abs(o)>.01]**2))+1e-9)*10**((-20+b.get("db",0))/20);k=int(.012*SR);o[:k]*=np.linspace(0,1,k);o[-k:]*=np.linspace(1,0,k)
    return np.concatenate([o,np.zeros(int(b.get("gap",0)*SR))])
if __name__=="__main__":
    os.makedirs("final",exist_ok=True)
    for v,J in json.load(open("picks.json",encoding="utf8")).items():
        for n,B in J.items():
            y=np.concatenate([beat(b) for b in B]);y=np.tanh(y*1.1)/1.1;y*=.89/np.abs(y).max();sf.write(f"final/{n}-voice{v}.wav",y,SR);print(n,v,round(len(y)/SR,1),"s")
