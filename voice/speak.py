"""Directed narration, line by line. Usage: speak.py original|turbo lines.json outdir"""
import sys,json,os,time,warnings;warnings.filterwarnings("ignore")
import torch,soundfile as sf
torch.set_num_threads(4)
kind,lines,out=sys.argv[1:4];os.makedirs(out,exist_ok=True);L=json.load(open(lines,encoding="utf8"))
t=time.time()
if kind=="turbo":
    from chatterbox.tts_turbo import ChatterboxTurboTTS as M
else:
    from chatterbox.tts import ChatterboxTTS as M
m=M.from_pretrained(device="cpu");print("loaded",round(time.time()-t),flush=True)
for i,l in enumerate(L):
    p=f"{out}/{i:03}.wav"
    if os.path.exists(p): continue
    torch.manual_seed(l.get("seed",7));t=time.time()
    k={} if kind=="turbo" else dict(exaggeration=l["ex"],cfg_weight=l["cfg"])
    w=m.generate(l.get(kind,l["text"]),temperature=l.get("temp",.8),**k)
    sf.write(p,w.squeeze().numpy(),m.sr);print(i,round(w.shape[-1]/m.sr,1),"s audio in",round(time.time()-t),"s",flush=True)
print("done")
