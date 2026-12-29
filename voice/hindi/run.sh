#!/bin/bash
# run.sh JOBS.json : send jobs to Colab session "hindi", generate, download new wavs to ./out
cd "$(dirname "$0")"; export PYTHONUTF8=1
colab upload -s hindi gen.py content/gen.py </dev/null; colab upload -s hindi "$1" content/jobs.json </dev/null
printf '%s\n' "import subprocess" "p=subprocess.Popen('rm -rf /content/o; cd /content; HF_HUB_DISABLE_PROGRESS_BARS=1 /content/v/bin/python gen.py jobs.json 2>&1 | grep -v -i -E \"warn|it/s\" | tail -c 9000; cd /content/o && tar cf /content/o.tar .',shell=True,stdout=subprocess.PIPE,text=True)" "print(p.communicate()[0])" | colab exec -s hindi --timeout 1500
mkdir -p out; colab download -s hindi content/o.tar o.tar </dev/null && tar xf o.tar -C out
