import re
p=open("build/shots3.py",encoding="utf8").read()
def r(a,b):
    global p
    assert p.count(a)==1,(p.count(a),a);p=p.replace(a,b)
r("[(1180,300),(1420,270),(1640,330),(1650,440),(1400,490),(1180,450),(1165,330),(1260,280)]","[(320,530),(540,480),(760,520),(770,660),(540,715),(330,690),(305,560),(420,490)]")
r('(1.6,1.9),(.32,.25),(.36,.3)','(1.3,1.5),(.45,.3),(.42,.33)')
a=p.index("    for ax in range(6):");b=p.index('    txt(c,"SEALED"')
p=p[:a]+'''    R1,R2=math.radians(a+30),math.radians(24+6*math.sin(t));h=200*s
    def pj(x,y,z):
        x,z=x*math.cos(R1)+z*math.sin(R1),-x*math.sin(R1)+z*math.cos(R1);y,z=y*math.cos(R2)-z*math.sin(R2),y*math.sin(R2)+z*math.cos(R2);k=1500/(1500-z);return 960+x*k,480+y*k,z
    FC=[]
    for ax in range(3):
        for sg in(-1,1):
            def pt(u,v,ax=ax,sg=sg):o=[0,0,0];o[ax]=sg*h;o[(ax+1)%3]=u*h;o[(ax+2)%3]=v*h;return pj(*o)
            FC.append((pt(0,0)[2],pt))
    for z,pt in sorted(FC,key=lambda f:f[0]):
        b=path([pt(u,v)[:2] for u,v in((-1,-1),(1,-1),(1,1),(-1,1))],True,False);c.drawPath(b,P(0xFF1B1D24,.25+.7*q));ln(c,b,1,IVORY,6,t)
        for u,v in((-.5,-.5),(.5,-.5),(0,0),(-.5,.5),(.5,.5)):
            o=.12*(1-.85*(math.sin(t*2+u*7+v*3+z*.01)>.93));e=path([pt(u-.22,v)[:2],pt(u,v-o)[:2],pt(u+.22,v)[:2],pt(u,v+o)[:2]],True);c.drawPath(e,P(BR,.95));X,Y_,_z=pt(u,v);c.drawCircle(X,Y_,10,P(INK))
'''+p[b:]
r("fig(c,820,850,3.0,0,0xFF26334F,False)","fig(c,820,850,3.0,0,0xFF3C5080,False)")
open("build/shots3.py","w",encoding="utf8").write(p)
