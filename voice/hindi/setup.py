import subprocess,sys
r=subprocess.run("pip install -q uv && uv venv -q --clear --python 3.11 /content/v && uv pip install -q --python /content/v/bin/python torch==2.8.0 torchaudio==2.8.0 torchcodec==0.7 voxcpm soundfile librosa openai-whisper setuptools 2>&1 | tail -5",shell=True,capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-1500:])
print(subprocess.run("nvidia-smi -L; /content/v/bin/python -c 'import torch,voxcpm;print(torch.__version__,torch.cuda.is_available())' 2>&1|tail -3",shell=True,capture_output=True,text=True).stdout)
