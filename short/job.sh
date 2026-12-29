cd /content; mkdir -p o; pip install -q uv 2>&1|tail -1
(uv venv -q --clear --python 3.11 q && uv pip install -q --python q/bin/python qwen-tts openai-whisper setuptools 2>&1|tail -3) &
(uv venv -q --clear --python 3.11 v && uv pip install -q --python v/bin/python torch==2.8.0 torchaudio==2.8.0 torchcodec==0.7 voxcpm soundfile 2>&1|tail -3) &
wait; export HF_HUB_DISABLE_PROGRESS_BARS=1
q/bin/python ven.py 2>&1 | tail -6; v/bin/python vhi.py 2>&1 | grep -v it/s | tail -5; q/bin/python vck.py 2>&1 | tail -3
tar cf o.tar -C o .; ls o | wc -l
