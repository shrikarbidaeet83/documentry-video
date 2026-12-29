import whisper,glob,librosa,numpy as np
a=whisper.load_model("large-v3-turbo")
for f in sorted(glob.glob("/content/joke*.wav")):
    r=a.transcribe(f,language="hi");y,_=librosa.load(f,sr=16000);print(f[9:],round(len(y)/16000,1))
    for s in r["segments"]:
        z=y[int(s["start"]*16000):int(s["end"]*16000)];p=librosa.pyin(z,fmin=60,fmax=700,sr=16000)[0];p=p[~np.isnan(p)];print("  ",round(s["start"],1),round(s["end"],1),np.percentile(p,[10,50,90]).astype(int) if len(p) else "",s["text"])
