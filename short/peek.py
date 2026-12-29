"""peek.py LANG : test stills with rough cue times"""
import sys;from scenes import *;from PIL import Image
L=sys.argv[1];only=sys.argv[2:] 
Q=dict(hook=dict(year=.4,line=1.3,huge=3.5),op=dict(name=.4,over=4.5),op2=dict(num=1.6),op3={},kb=dict(name=.4,net=3,joke=6.6),kb2=dict(num=.8,punch=2.6),cm=dict(name=.4,kill=2.6,heart=4.8),cm2=dict(punch=.8),dd=dict(name=.2,g=2.2,a=2.8,c=3.4),oct=dict(mind=1.8,d=2.4,s=3.6,j=4.4,f=5.4,same=6.4),oct2=dict(mail=.8,reply=3.1),end=dict(say=.6))
T=dict(hook=[.3,1.1,3.0],op=[1.4,5.0,6.2],op2=[.7,2.4],op3=[.4,1.3],kb=[1.5,4.6,7.2],kb2=[1.7,3.4],cm=[1.5,3.4,5.4],cm2=[.7,2.2],dd=[1.2,3.0,4.0],oct=[.5,1.0,2.0,2.9,5.9,7.2],oct2=[2.0,3.8],end=[.5,2.6])
w,x,s=gpu();c=s.getCanvas();ims=[]
for k in T:
    if only and k not in only:continue
    for t in T[k]:
        c.restoreToCount(1);c.save();bg(c,INK);SC[k](c,t,max(T[k])+.6,Q[k],L);c.restoreToCount(1);finish(c,t);a=s.toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3];ims.append(Image.fromarray(a).resize((640,360)))
n=len(ims);S=Image.new("RGB",(1920,360*((n+2)//3)))
for i,m in enumerate(ims):S.paste(m,(i%3*640,i//3*360))
S.save(f"peek_{L}.jpg",quality=86);print(n)
