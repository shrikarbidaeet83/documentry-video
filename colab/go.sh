#!/bin/bash
# go.sh start | watch | fetch : run the render on Colab from this PC (sign in once first with: colab sessions)
cd "$(dirname "$0")" || exit 1; export PYTHONUTF8=1; N=anime; T="$2"
send(){
  rm -rf up; mkdir up; split -b 10M -d -a 2 2027-anime-colab.zip up/z.; cp job.py up/
  for f in up/*; do colab upload -s $N "$f" "content/$(basename $f)" </dev/null || exit 1; done
  H=$(sha256sum 2027-anime-colab.zip | cut -c1-64)
  printf '%s\n' "import subprocess,hashlib" "subprocess.run('cat /content/z.* > /content/2027-anime-colab.zip',shell=True,check=True)" "assert hashlib.sha256(open('/content/2027-anime-colab.zip','rb').read()).hexdigest()=='$H','upload damaged'" "subprocess.Popen('nohup python3 /content/job.py > /content/job.log 2>&1',shell=True,start_new_session=True)" "print('JOB STARTED')" | colab exec -s $N
}
case "$1" in
start)
  colab new -s $N --gpu T4 </dev/null || exit 1
  send ;;
redo) # same machine, new package: stop the running job, upload again, start again
  colab restart-kernel -s $N </dev/null || exit 1
  printf '%s\n' "import subprocess" "for k in('/content/job.py','colab/run.py','build/mix.py','colab/words.py'):subprocess.run(['pkill','-f',k])" "subprocess.run('rm -rf /content/project /content/out /content/dl /content/z.* /content/job.log',shell=True)" "print('STOPPED')" | colab exec -s $N || exit 1
  send ;;
watch) # follows the log, which also keeps the Colab machine awake; ends when the job ends
  printf '%s\n' "import time,subprocess,os" "p=0" "while True:" "    s=open('/content/job.log',errors='replace').read();print(s[p:],end='',flush=True);p=len(s)" "    if subprocess.run(['pgrep','-f','/content/job.py'],capture_output=True).returncode:break" "    time.sleep(15)" "print('JOB ENDED')" "" | colab exec -s $N --timeout 1800 ;;
fetch)
  rm -rf down; mkdir down; colab download -s $N content/dl/SUMS down/SUMS </dev/null || exit 1; sed -i 's/\r//' down/SUMS
  for f in $(awk '{print $2}' down/SUMS); do colab download -s $N content/dl/$f down/$f </dev/null || exit 1; done
  (cd down && sha256sum -c --quiet SUMS && mkdir -p ../out && cat p.* | tar xf - -C ../out && ls -la ../out) ;;
esac
