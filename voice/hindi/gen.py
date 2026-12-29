"""gen.py JOBS.json : each job = {out,text,style,ref?,seeds}; writes /content/o/OUT_sSEED.wav + report.json (pitch, whisper text)"""
import os;os.environ["TORCHDYNAMO_DISABLE"]="1"
import json,sys,numpy as np,soundfile as sf,librosa,whisper
import torch
from voxcpm import VoxCPM
J=json.load(open(sys.argv[1],encoding="utf8"));os.makedirs("/content/o",exist_ok=True)
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False);sr=m.tts_model.sample_rate;F=[]
for j in J:
    for s in j["seeds"]:
        f=f"/content/o/{j['out']}_s{s}.wav";k=dict(reference_wav_path=j["ref"]) if j.get("ref") else {}
        torch.manual_seed(s)
        w=m.generate(text=f"({j['style']}){j['text']}",cfg_value=j.get("cfg",2.0),inference_timesteps=j.get("steps",16),**k)
        sf.write(f,w,sr);F.append((f,j["text"]));print(f,round(len(w)/sr,1),flush=True)
del m;torch.cuda.empty_cache()
a=whisper.load_model("large-v3-turbo");R={}
for f,t in F:
    y,_=librosa.load(f,sr=16000)
    q=[]
    R[os.path.basename(f)]=dict(sec=round(len(y)/16000,1),f0=q,want=t,heard=a.transcribe(f,language="hi")["text"])
    print(os.path.basename(f),R[os.path.basename(f)],flush=True)
json.dump(R,open("/content/o/report.json","w"),ensure_ascii=False,indent=1);print("GEN DONE")
