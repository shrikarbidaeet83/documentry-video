"""say.py OUTDIR VOICE SEEDS IDS [device] : speak beats (0-based ids, e.g. 0-7,28) with Qwen3-TTS, one load"""
import sys,json,subprocess,base64,os,time,wave
out,voice,seeds,ids=sys.argv[1:5];dev=sys.argv[5] if len(sys.argv)>5 else "cpu";os.makedirs(out,exist_ok=True)
B=[l.rstrip("\n").split("|") for l in open(os.environ.get("BEATS","beats.txt"),encoding="utf8") if l.strip() and l[0]!="#"];assert all(len(b)==6 for b in B)
I=[]
for p in ids.split(","): a,_,b=p.partition("-");I+=range(int(a),int(b or a)+1)
p=subprocess.Popen([os.path.abspath("bin/speech.exe"),"worker","models/cv-Q6.gguf","--device",dev,"--threads","4","--no-warmup"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=open("worker.log","w"),text=True,encoding="utf8")
r=json.loads(p.stdout.readline());print(r["type"],r.get("error"),flush=True);T=time.time()
if r["type"]!="ready": sys.exit(1)
for s in map(int,seeds.split(",")):
    for i in I:
        f=f"{out}/{i:02}_{voice}_s{s}.wav"
        if os.path.exists(f): continue
        p.stdin.write(json.dumps(dict(type="synthesize",id=f,text=B[i][5],voice=voice,language="en",seed=s*1000+i,instructions=B[i][4],max_seconds=100))+"\n");p.stdin.flush();d=b""
        while True:
            m=json.loads(p.stdout.readline())
            if m["type"]=="chunk": d+=base64.b64decode(m["pcm"])
            elif m["type"]!="progress": break
        if m["type"]!="end": print(f,m,flush=True);continue
        w=wave.open(f,"wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(d);w.close()
        print(os.path.basename(f),B[i][1],round(len(d)/48000,1),"s",m["stop"],"clock",round(time.time()-T),flush=True)
p.stdin.close();p.wait()
