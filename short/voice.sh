export PYTHONUTF8=1
for f in script.py ven.py vhi.py vck.py job.sh; do colab upload -s short $f content/$f </dev/null; done
colab upload -s short ../voice/hindi/round1/refA_s1.wav content/refA.wav </dev/null
echo "import subprocess;print(subprocess.run('bash /content/job.sh 2>&1 | tail -c 3000',shell=True,capture_output=True,text=True).stdout)" | colab exec -s short --timeout 1700
colab download -s short content/o.tar v/o.tar </dev/null && tar xf v/o.tar -C v && rm v/o.tar && colab stop -s short </dev/null
