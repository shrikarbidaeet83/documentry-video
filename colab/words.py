"""words.py : word times for each narration part, on Colab's GPU (Colab's own Python + openai-whisper).
A long prompt makes whisper skip sentences, so listen without one first and keep the attempt that matches the script best."""
import json,os,re,difflib,whisper
L=[l.rstrip("\n").split("|") for l in open("voice/qwen/chunks.txt",encoding="utf8")]
nz=lambda s:[w.replace("-","").replace("'","") for w in re.findall(r"[a-z0-9'-]+",s.lower().replace("\u2019","'"))]
os.makedirs("build/al",exist_ok=True);m=whisper.load_model("turbo",device="cuda");low=[]
for i,l in enumerate(L):
    want=nz(l[5]);best=(-1,[])
    for kw in(dict(),dict(initial_prompt="Anime names: One Piece, Luffy, Kagurabachi, Chihiro, Denji, Pochita, Laios, Loid, MAPPA, Frieren, Himmel, Macht, Denken."),dict(temperature=.2),dict(temperature=.4),dict(initial_prompt=l[5][:200])):
        r=m.transcribe(f"voice/qwen/full/{i:02}_aiden_s5.wav",language="en",word_timestamps=True,condition_on_previous_text=False,**kw)
        T=[dict(text=w["word"],offsets={"from":int(w["start"]*1000),"to":int(w["end"]*1000)}) for s in r["segments"] for w in s.get("words",[])]
        got=[x for w in T for x in nz(w["text"])];ok=sum(b.size for b in difflib.SequenceMatcher(None,want,got,autojunk=False).get_matching_blocks())/len(want)
        if ok>best[0]:best=(ok,T)
        if ok>=.93:break
    json.dump(dict(transcription=best[1]),open(f"build/al/{i:02}w.json","w",encoding="utf8"));print(i,f"{best[0]:.0%} of the script matched",flush=True)
    if best[0]<.75:low.append(i)
assert not low,f"too few words heard in parts {low}: pictures would drift, so stopping before the render"
