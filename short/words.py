import subprocess,json,os,numpy as np,soundfile as sf,librosa,script
from picks import TAKE
W="C:/Users/Netizens/Desktop/video-editorr/apps/desktop/resources/";y=[];pos=[]
for e in script.EN: # one file, one model load
    x,_=librosa.load(f"v/en_{e[0]}_{TAKE['en'][e[0]]}.wav",sr=16000);pos.append((sum(map(len,y))/16000,len(x)/16000));y+=[x,np.zeros(9600)]
sf.write("v/all.wav",np.concatenate(y),16000)
subprocess.run([W+"whisper/win32-x64/whisper-cli.exe","-m",W+"models/whisper/ggml-large-v3-turbo-q5_0.bin","-t","6","-l","en","-np","-ml","1","-sow","-oj","-of","v/all","v/all.wav"],capture_output=True,timeout=230)
T=[(s["text"].strip(),s["offsets"]["from"]/1000,s["offsets"]["to"]/1000) for s in json.load(open("v/all.json",encoding="utf8"))["transcription"] if s["text"].strip()]
R={}
for e,(a,d) in zip(script.EN,pos):R[f"en_{e[0]}_{TAKE['en'][e[0]]}"]=[(w,round(b-a,2),round(c-a,2)) for w,b,c in T if a-.25<=b<a+d+.3]
json.dump(R,open("v/words.json","w"))
for k,v in R.items():print(k," ".join(f"{i}:{w}@{b}" for i,(w,b,c) in enumerate(v)))
