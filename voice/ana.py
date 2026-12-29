import sys,numpy as np,librosa,soundfile as sf
for p in sys.argv[1:]:
    x,sr=sf.read(p);x=x if x.ndim==1 else x.mean(1);x=librosa.resample(x,orig_sr=sr,target_sr=16000);f,v,_=librosa.pyin(x,fmin=60,fmax=400,sr=16000,frame_length=1024,hop_length=256)
    g=f[~np.isnan(f)];s=12*np.log2(g/np.median(g));r=librosa.feature.rms(y=x,frame_length=1024,hop_length=256)[0];r=20*np.log10(r[r>r.max()*.05])
    print(p[-26:],f"{len(x)/16000:.1f}s med {np.median(g):.0f}Hz sd {s.std():.1f}st range {np.percentile(s,95)-np.percentile(s,5):.1f}st loud-sd {r.std():.1f}dB")
