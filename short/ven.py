import torch,soundfile as sf,os,sys
from qwen_tts import Qwen3TTSModel
sys.path.insert(0,"/content");from script import EN
os.makedirs("/content/o",exist_ok=True)
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",device_map="cuda:0",dtype=torch.float16)
for s in(1,2,3):
    torch.manual_seed(s);w,sr=m.generate_custom_voice(text=[e[3] for e in EN],language=["English"]*len(EN),speaker=["Aiden"]*len(EN),instruct=[e[2]+". Natural, talking to one friend." for e in EN])
    for e,x in zip(EN,w):sf.write(f"/content/o/en_{e[0]}_{s}.wav",x,sr)
    print("en take",s,flush=True)
