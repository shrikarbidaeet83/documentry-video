import os;os.environ["TORCHDYNAMO_DISABLE"]="1"
import torch,soundfile as sf,sys
from voxcpm import VoxCPM
sys.path.insert(0,"/content");from script import HI
m=VoxCPM.from_pretrained("openbmb/VoxCPM2",load_denoiser=False)
for e in HI:
    for s in(1,2,3):
        torch.manual_seed(s);w=m.generate(text=f"({e[2]}, close microphone, dry clean studio recording){e[3]}",cfg_value=2.0,inference_timesteps=16,reference_wav_path="/content/refA.wav");sf.write(f"/content/o/hi_{e[0]}_{s}.wav",w,m.tts_model.sample_rate)
    print("hi",e[0],flush=True)
