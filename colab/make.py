"""make.py : writes 2027-anime-colab.ipynb, and (when all 26 voice parts exist) 2027-anime-colab.zip"""
import json,os,glob,zipfile,ast,wave
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C=[]
md=lambda s:C.append(dict(cell_type="markdown",metadata={},source=s))
def code(s):ast.parse(s);C.append(dict(cell_type="code",metadata={},execution_count=None,outputs=[],source=s))
md("# 2027 anime video: Colab render\n1. Upload `2027-anime-colab.zip` to the top level of **My Drive**.\n2. **Runtime > Change runtime type > T4 GPU > Save**.\n3. **Runtime > Run all**, then allow access to Google Drive.\n\nThe result is saved in **My Drive / 2027-anime-output**. If Colab disconnects, choose Run all again: finished shots are kept.")
code('''# 1. Drive, GPU check, project files
import os,subprocess,sys,time,shutil,hashlib,glob,zipfile
from google.colab import drive
drive.mount('/content/drive')
D='/content/drive/MyDrive';Z=D+'/2027-anime-colab.zip';O=D+'/2027-anime-output'
assert os.path.exists(Z),'2027-anime-colab.zip is not in the top level of My Drive'
assert subprocess.run(['nvidia-smi']).returncode==0,'No GPU: Runtime > Change runtime type > T4 GPU, then Run all'
os.makedirs(O,exist_ok=True);P='/content/project';os.makedirs(P,exist_ok=True)
zipfile.ZipFile(Z).extractall(P);os.chdir(P);PY='/content/venv/bin/python'
def sh(c,**k):
    p=subprocess.Popen(c,shell=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,executable='/bin/bash',**k)
    o=[]
    for l in p.stdout:print(l,end='');o.append(l)
    assert p.wait()==0,'This step failed; copy the lines above into the chat'
    return ''.join(o)
print('Project ready')''')
code('''# 2. Install the same library versions as the PC
sh('apt-get -qq update && apt-get -qq install -y xvfb ffmpeg libegl1 libgl1 libgles2 libopengl0 libfontconfig1 libxcursor1 libxi6 libxinerama1 libxrandr2 > /dev/null')
sh('pip -q install uv openai-whisper')
sh('uv venv -q --clear --python 3.11 /content/venv && uv pip install -q --python /content/venv/bin/python numpy==1.26.4 scipy==1.17.1 pillow==12.3.0 skia-python==144.1 soundfile==0.14.0 librosa glfw PyOpenGL')
v='/usr/share/glvnd/egl_vendor.d/10_nvidia.json'
if not os.path.exists(v):
    os.makedirs(os.path.dirname(v),exist_ok=True);open(v,'w').write('{"file_format_version":"1.0.0","ICD":{"library_path":"libEGL_nvidia.so.0"}}')
print('Installed')''')
code('''# 3. Make sure the GPU really draws the pictures (without it, the render would take many hours)
CMD=None
def probe(name,prefix,mode):
    r=subprocess.run(f'{prefix} {PY} colab/run.py probe {mode}',shell=True,capture_output=True,text=True);print(name,'->',(r.stdout+r.stderr)[-700:]);return 'PROBE OK' in r.stdout
if probe('Direct GPU','','egl'):CMD=('','egl')
else:
    sh('wget -q -O /tmp/vgl.deb https://github.com/VirtualGL/virtualgl/releases/download/3.1.3/virtualgl_3.1.3_amd64.deb && apt-get -qq install -y /tmp/vgl.deb > /dev/null')
    x='xvfb-run -a -s "-screen 0 1280x720x24" vglrun -d egl'
    if probe('VirtualGL',x,'glfw'):CMD=(x,'glfw')
assert CMD,'Colab GPU drawing does not work here. Stop, and copy the lines above into the chat.'
e=subprocess.run('ffmpeg -v error -f lavfi -i testsrc2=s=1920x1080:d=1 -pix_fmt yuv420p -c:v h264_nvenc -preset p5 -rc vbr -cq 17 -b:v 0 -f null -',shell=True,capture_output=True,text=True)
ENC='nvenc' if e.returncode==0 else 'x264';print('Using',CMD[1],'and',ENC)''')
code('''# 4. Match words to the voice, then build the timeline
sh(sys.executable+' colab/words.py')
sh(PY+' colab/run.py align')
sh(PY+' build/timeline.py')
H=hashlib.sha1(b''.join(open(f,'rb').read() for f in ['build/timeline.json',*sorted(glob.glob('build/*.py'))])).hexdigest()[:10]
K=f'{O}/shots-{H}';os.makedirs(K,exist_ok=True);os.makedirs('build/shots',exist_ok=True)
for f in glob.glob(K+'/*.mp4'):shutil.copy(f,'build/shots/')
print(len(glob.glob('build/shots/*.mp4')),'shots already finished')''')
code('''# 5. Render all shots and mix the sound together. Each finished shot is copied to Drive.
import json
n=len(json.load(open('build/timeline.json'))['start']);h=n//2;E=dict(os.environ,ENC=ENC);J=[]
for a,b in((0,h),(h,n)):J.append((f'render {a}-{b}',subprocess.Popen(f'{CMD[0]} {PY} colab/run.py render {CMD[1]} {a} {b} > /content/r{a}.log 2>&1',shell=True,env=E),f'/content/r{a}.log'))
J.append(('sound mix',subprocess.Popen(f'{PY} -u build/mix.py > /content/mix.log 2>&1',shell=True),'/content/mix.log'))
def keep():
    for f in glob.glob('build/shots/???.mp4'):
        g=K+'/'+os.path.basename(f)
        if not os.path.exists(g):shutil.copy(f,g+'.part');os.replace(g+'.part',g)
T=time.time();c0=len(glob.glob('build/shots/???.mp4'))
while any(p.poll() is None for _,p,_ in J):
    time.sleep(20);keep();c=len(glob.glob('build/shots/???.mp4'));m=(time.time()-T)/60
    print(f'{m:.0f} min: {c}/{n} shots'+(f', about {m/(c-c0)*(n-c):.0f} min left' if c>c0 else ''),'| mix','running' if J[2][1].poll() is None else 'finished',flush=True)
keep();bad=[(a,open(f).read()[-1500:]) for a,p,f in J if p.returncode]
for a,t in bad:print('FAILED:',a,t)
assert not bad,'Copy the lines above into the chat'
print(open('/content/mix.log').read())''')
code('''# 6. Join, check and save to Drive
sh(PY+' build/join.py')
for f in glob.glob('deliver/*'):shutil.copy(f,O)
for f in('timeline.json','voice.wav','music.wav','effects.wav','mix.wav'):shutil.copy('build/'+f,O)
shutil.copytree('build/al',O+'/al',dirs_exist_ok=True)
sh('ffmpeg -v error -y -i deliver/2027-anime.mp4 -vf "fps=1/25,scale=384:-1,tile=5x6" -frames:v 1 /content/sheet.jpg')
from IPython.display import Image,display
display(Image('/content/sheet.jpg'));drive.flush_and_unmount()
print('DONE. The video is in My Drive / 2027-anime-output / 2027-anime.mp4')''')
json.dump(dict(nbformat=4,nbformat_minor=0,metadata=dict(accelerator="GPU",colab=dict(gpuType="T4",provenance=[]),kernelspec=dict(name="python3",display_name="Python 3")),cells=C),open("colab/2027-anime-colab.ipynb","w",encoding="utf8"),indent=1)
n=sum(1 for _ in open("voice/qwen/chunks.txt",encoding="utf8"));V=[f"voice/qwen/full/{i:02}_aiden_s5.wav" for i in range(n)];miss=[v for v in V if not os.path.exists(v)]
print("notebook written;",n-len(miss),"of",n,"voice parts")
if not miss:
    for v in V:assert wave.open(v).getnframes()>0
    F=V+["voice/qwen/chunks.txt","colab/run.py","colab/words.py"]+glob.glob("build/*.py")+glob.glob("build/fonts/*.ttf")+[f for f in glob.glob("assets/**/*",recursive=True) if os.path.isfile(f)]
    z="colab/2027-anime-colab.zip"
    with zipfile.ZipFile(z+".tmp","w",zipfile.ZIP_DEFLATED) as q:
        for f in F:q.write(f,f.replace("\\","/"))
    os.replace(z+".tmp",z);print("zip written",len(F),"files",round(os.path.getsize(z)/1e6),"MB")
