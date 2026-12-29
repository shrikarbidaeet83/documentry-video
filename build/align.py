"""align.py : for every finished narration part, find when each word is spoken (whisper), cache in build/al/NN.json"""
import json,os,re,subprocess,difflib,sys,numpy as np,soundfile as sf,librosa
W="C:/Users/Netizens/Desktop/video-editorr/apps/desktop/resources/";os.makedirs("build/al",exist_ok=True)
L=[l.rstrip("\n").split("|") for l in open("voice/qwen/chunks.txt",encoding="utf8")]
nz=lambda s:re.findall(r"[a-z0-9'-]+",s.lower().replace("’","'"))
for i,l in enumerate(L):
    f=f"voice/qwen/full/{i:02}_aiden_s5.wav";o=f"build/al/{i:02}.json"
    if not os.path.exists(f) or os.path.exists(o):continue
    x,sr=sf.read(f);y=librosa.resample(x,orig_sr=sr,target_sr=16000);sf.write(f"build/al/{i:02}.wav",y,16000)
    subprocess.run([W+"whisper/win32-x64/whisper-cli.exe","-m",W+"models/whisper/ggml-large-v3-turbo-q5_0.bin","-t","4","-l","en","-np","-ml","1","-sow","-oj","-of",f"build/al/{i:02}w","--prompt",l[5][:200],f"build/al/{i:02}.wav"],capture_output=True)
    R=json.load(open(f"build/al/{i:02}w.json",encoding="utf8"))["transcription"];H=[]
    for r in R:
        ws=nz(r["text"]);a,b=r["offsets"]["from"]/1000,r["offsets"]["to"]/1000
        for k,w in enumerate(ws):H.append((w,a+(b-a)*k/len(ws),a+(b-a)*(k+1)/len(ws)))
    raw=l[5].split();S=[(w,"".join(nz(w)) or "") for w in raw];S=[s for s in S if s[1]]
    key=lambda w:w.replace("-","").replace("'","")
    m=difflib.SequenceMatcher(None,[key(s[1]) for s in S],[key(h[0]) for h in H],autojunk=False);T=[None]*len(S)
    for a,b,n in m.get_matching_blocks():
        for k in range(n):T[a+k]=H[b+k][1:]
    miss=[k for k,t in enumerate(T) if t is None];dur=len(x)/sr;k=0
    while k<len(T):
        if T[k] is None:
            j=k
            while j<len(T) and T[j] is None:j+=1
            a=T[k-1][1] if k else 0.;b=T[j][0] if j<len(T) else dur
            c=[len(S[q][1])+1 for q in range(k,j)];s=sum(c);u=a
            for q in range(k,j):v=u+(b-a)*c[q-k]/s;T[q]=(u,v);u=v
            k=j
        else:k+=1
    json.dump(dict(words=[[s[0],round(t[0],3),round(t[1],3)] for s,t in zip(S,T)],dur=dur,heard=" ".join(h[0] for h in H)),open(o,"w"))
    print(i,len(S),"words,",len(miss),"not matched:",[S[q][0] for q in miss][:14],flush=True)
