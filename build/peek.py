"""peek.py module out.jpg first last [frac] : contact sheet of shots at two moments"""
import sys,os,time;sys.path.insert(0,os.path.dirname(__file__))
import importlib
from eng import *
from PIL import Image
m=importlib.import_module(sys.argv[1]);S=m.S;a,b=int(sys.argv[3]),int(sys.argv[4]);D=4.0;I=[];w_,x_,s=gpu();T=[]
for i in range(a,min(b,len(S))):
    for fr in ((.3,.85) if len(sys.argv)<6 else (float(sys.argv[5]),)):
        c=s.getCanvas();c.save();t0=time.time()
        try:S[i][1](c,D*fr,D);finish(c,D*fr)
        except Exception as e:print(i,S[i][0],repr(e))
        c.restoreToCount(1);A=s.toarray(colorType=skia.kRGBA_8888_ColorType);T.append((time.time()-t0,i));I.append(Image.fromarray(A).convert("RGB").resize((480,270)))
n=4;S_=Image.new("RGB",(480*n,270*((len(I)+n-1)//n)))
for k,i in enumerate(I):S_.paste(i,(480*(k%n),270*(k//n)))
S_.save(sys.argv[2],quality=85);print("avg ms",round(1000*sum(x[0] for x in T)/len(T)),"slowest",[(round(x*1000),i) for x,i in sorted(T)[-4:]],len(S))
