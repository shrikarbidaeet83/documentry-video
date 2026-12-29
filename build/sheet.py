import sys,glob,os
from PIL import Image,ImageDraw
want=sys.argv[2:];W=480;fs=[]
for w in want: fs+=sorted(glob.glob(f"assets/{w}"))
ims=[]
for f in fs:
    i=Image.open(f).convert("RGB");s=i.size;i.thumbnail((W,400));c=Image.new("RGB",(W,i.size[1]+20),"white");c.paste(i,(0,20));ImageDraw.Draw(c).text((4,4),f"{f[7:]} {s[0]}x{s[1]}",fill="black");ims.append(c)
cols=4;ch=[0]*cols;P=[]
for i in ims:
    k=ch.index(min(ch));P.append((i,k*W,ch[k]));ch[k]+=i.size[1]
S=Image.new("RGB",(cols*W,max(ch)),"white")
for i,x,y in P:S.paste(i,(x,y))
S.save(sys.argv[1],quality=80);print(S.size,len(fs))
