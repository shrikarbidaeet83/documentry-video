import json,glob,os,numpy as np,soundfile as sf,parselmouth
from parselmouth.praat import call
R=json.load(open("round3/report.json",encoding="utf8"))
for f in sorted(glob.glob("round3/*.wav"))+["final/joke5-voiceA.wav"]:
    s=parselmouth.Sound(f).convert_to_mono();p=s.to_pitch_ac(pitch_floor=70,pitch_ceiling=500);t=p.xs();v=p.selected_array["frequency"];k=v>0;t,v=t[k],v[k];m=np.median(v)
    st=12*np.log2(v/m);e=t[-1];last=st[t>e-.25].mean();pre=st[(t>e-.9)&(t<=e-.25)].mean()
    h=s.to_harmonicity_cc().values;h=h[h>-100]
    r=R.get(os.path.basename(f),{}).get("heard","");print(os.path.basename(f)[2:-4],round(s.duration,1),"med",int(m),"p10-90",*np.percentile(v,[10,90]).astype(int),"END",round(last-pre,1),"clear",round(np.median(h),1),r,flush=True)
