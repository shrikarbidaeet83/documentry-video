import whisper,glob,json,os
a=whisper.load_model("large-v3-turbo");R={}
for f in sorted(glob.glob("/content/o/*.wav")):
    n=os.path.basename(f)[:-4];r=a.transcribe(f,language=n[:2],word_timestamps=True);R[n]=[(w["word"].strip(),round(w["start"],2),round(w["end"],2)) for s in r["segments"] for w in s["words"]]
json.dump(R,open("/content/o/words.json","w"),ensure_ascii=False);print("CHECKED",len(R))
