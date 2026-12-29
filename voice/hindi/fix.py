import subprocess
r=subprocess.run("uv pip install -q --python /content/v/bin/python torch==2.8.0 torchaudio==2.8.0 torchcodec==0.7 2>&1|tail -5; /content/v/bin/python -c 'import torch,voxcpm,whisper;print(torch.__version__,torch.cuda.is_available())' 2>&1|tail -4",shell=True,capture_output=True,text=True);print(r.stdout)
