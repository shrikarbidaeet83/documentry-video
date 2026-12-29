import numpy as np,soundfile as sf,librosa,parselmouth
def L(f):
    y,sr=librosa.load(f"round3/R3{f}.wav",sr=48000);y=librosa.effects.trim(y,top_db=40)[0];k=480;y=y.copy();y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k);return y/np.sqrt(np.mean(y**2))*.09
g=lambda s:np.zeros(int(s*48000))
for n,P in dict(sober=[L("5a_s14"),g(.45),L("5b_s12"),g(.7),L("5c_sober_s13")*.95],funny=[L("full_funny_s2")]).items():
    y=np.concatenate([g(.1),*P,g(.3)]);y*=.89/np.abs(y).max();f=f"final/joke5-v2-{n}.wav";sf.write(f,y,48000)
    s=parselmouth.Sound(f);p=s.to_pitch_ac(pitch_floor=75,pitch_ceiling=450,octave_jump_cost=.9);v=p.selected_array["frequency"];t=p.xs()
    print(n,round(s.duration,1),"s, peak",round(np.abs(y).max(),2),"last 1.6s pitch:",[int(np.median(v[(t>=a)&(t<a+.1)&(v>0)])) if ((t>=a)&(t<a+.1)&(v>0)).any() else 0 for a in np.arange(s.duration-1.9,s.duration-.3,.1)])
