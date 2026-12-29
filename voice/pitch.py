import sys,numpy as np,librosa,soundfile as sf
x,sr=sf.read(sys.argv[1]);f,v,_=librosa.pyin(x,fmin=60,fmax=400,sr=sr,frame_length=4096,hop_length=1024);f=f[~np.isnan(f)]
print("pitch median",round(np.median(f)),"Hz, 5-95% range",np.percentile(f,[5,95]).round(),"spread",round(12*np.log2(np.percentile(f,95)/np.percentile(f,5)),1),"semitones")
