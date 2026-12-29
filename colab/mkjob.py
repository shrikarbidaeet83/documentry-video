"""mkjob.py : turns the notebook's code into job.py (no Google Drive), run on the Colab machine by go.sh"""
import json,ast,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S="\n\n".join(c["source"] for c in json.load(open("2027-anime-colab.ipynb",encoding="utf8"))["cells"] if c["cell_type"]=="code")
def r(a,b):
    global S
    assert S.count(a)==1,(S.count(a),a);S=S.replace(a,b)
r("from google.colab import drive\ndrive.mount('/content/drive')\n","")
r("D='/content/drive/MyDrive';Z=D+'/2027-anime-colab.zip';O=D+'/2027-anime-output'","Z='/content/2027-anime-colab.zip';O='/content/out'")
r("assert os.path.exists(Z),'2027-anime-colab.zip is not in the top level of My Drive'","assert os.path.exists(Z),'zip missing'")
r("from IPython.display import Image,display\ndisplay(Image('/content/sheet.jpg'));drive.flush_and_unmount()\n","shutil.copy('/content/sheet.jpg',O)\nfor w in('voice','music','effects','mix'):sh(f'ffmpeg -v error -y -i {O}/{w}.wav {O}/{w}.flac && rm {O}/{w}.wav')\n")
r("print('DONE. The video is in My Drive / 2027-anime-output / 2027-anime.mp4')","""sh(f"cd {O} && rm -rf /content/dl && mkdir /content/dl && tar cf - --exclude='shots-*' . | split -b 20M -d -a 3 - /content/dl/p. && cd /content/dl && sha256sum p.* > SUMS && ls -la")\nprint('JOB DONE')""")
S="import builtins,functools\nprint=functools.partial(builtins.print,flush=True)\n"+S
import re
ast.parse(S);assert not re.search('MyDrive|drive\\.mount|google.colab',S),'drive left over'
open("job.py","w",encoding="utf8",newline="\n").write(S);print("job.py",len(S))
