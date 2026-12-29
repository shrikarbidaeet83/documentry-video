"""check every shot cue exists, in order, in the narration"""
import sys,re;sys.path.insert(0,"build")
from shots1 import S as A;from shots2 import S as B;from shots3 import S as C
nz=lambda s:[w.replace("-","").replace("'","") for w in re.findall(r"[a-z0-9'-]+",s.lower().replace("’","'"))]
SH=A+B+C
def locate(words):
    W=[("".join(nz(w))) for w in words];p=0;out=[]
    for cue,f,look in SH:
        c=nz(cue);k=next((i for i in range(p,len(W)-len(c)+1) if W[i:i+len(c)]==c),None)
        if k is None:print("CUE NOT FOUND:",cue);out.append(None);continue
        out.append(k);p=k+1
    return out
if __name__=="__main__":
    w=[x for l in open("voice/qwen/chunks.txt",encoding="utf8") for x in l.rstrip("\n").split("|")[5].split() if nz(x)]
    r=locate(w);print(len(SH),"shots",len(w),"words; missing",r.count(None));g=[(b-a,SH[i][0]) for i,(a,b) in enumerate(zip(r,r[1:])) if a is not None and b is not None];print("longest",sorted(g)[-8:]);print("shortest",sorted(g)[:5])
