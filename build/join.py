"""join.py : all shots + mix.wav -> deliver/2027-anime.mp4 at -14 LUFS, then checks length, frame count and loudness"""
import json,os,re,subprocess as sp
TL=json.load(open("build/timeline.json"));st=TL["start"]+[TL["end"]];n=len(st)-1;os.makedirs("deliver",exist_ok=True)
F=[f"build/shots/{i:03}.mp4" for i in range(n)];miss=[f for f in F if not os.path.exists(f)];assert not miss,miss
open("build/list.txt","w").write("".join(f"file 'shots/{i:03}.mp4'\n" for i in range(n)))
LN="loudnorm=I=-14:TP=-1.5:LRA=11"
e=sp.run(["ffmpeg","-hide_banner","-i","build/mix.wav","-af",LN+":print_format=json","-f","null","-"],capture_output=True,text=True).stderr
m=json.loads(e[e.rindex("{"):e.rindex("}")+1])
af=LN+f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000"
o="deliver/2027-anime.mp4"
sp.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","build/list.txt","-i","build/mix.wav","-c:v","copy","-af",af,"-c:a","aac","-b:a","320k","-movflags","+faststart",o],check=True)
r=sp.run(["ffprobe","-v","error","-show_entries","stream=codec_type,duration,nb_frames","-of","json",o],capture_output=True,text=True).stdout
want=sum(round((b-a)*30) for a,b in zip(st,st[1:]));print("frames wanted",want,"timeline",TL["end"],r)
e=sp.run(["ffmpeg","-hide_banner","-i",o,"-vn","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"(?:I|LRA|Peak):\s+[-\d.]+ \w+",e)[-3:],round(os.path.getsize(o)/1e6),"MB")
