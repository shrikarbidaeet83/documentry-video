import sys,time;sys.path.insert(0,"build")
import importlib;from eng import *
S=importlib.import_module(sys.argv[1]).S;w,x,s=gpu();c=s.getCanvas();R=[]
for i in map(int,sys.argv[2].split(",")):
    t0=0
    for k in range(14):
        if k==4:t0=time.time()
        c.save();S[i][1](c,1+k/30,4);finish(c,k/30);c.restoreToCount(1);a=s.toarray(colorType=skia.kRGBA_8888_ColorType)
    R.append((i,round((time.time()-t0)*100)))
print("ms/frame incl readback",R)
