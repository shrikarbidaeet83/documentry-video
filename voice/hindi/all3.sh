export PYTHONUTF8=1
colab new -s hindi --gpu T4 </dev/null || exit 1
colab exec -s hindi --timeout 600 < setup.py
colab upload -s hindi round1/refA_s1.wav content/refA.wav </dev/null
rm -rf out; bash run.sh r3.json; mkdir -p round3; cp out/* round3/; colab stop -s hindi </dev/null
