"""run.py align | probe MODE | render MODE A B : runs the project's own scripts with only the Colab changes swapped in"""
import sys,os
sys.path.insert(0,"build")
def swap(s,a,b):
    assert s.count(a)==1,("script changed, cannot adapt",a[:60],s.count(a));return s.replace(a,b)
def egl():
    os.environ["PYOPENGL_PLATFORM"]="egl"
    from OpenGL import EGL as E
    import ctypes
    d=E.eglGetDisplay(E.EGL_DEFAULT_DISPLAY);a,b=ctypes.c_long(),ctypes.c_long();assert E.eglInitialize(d,a,b)
    cfg=(E.EGLConfig*1)();n=ctypes.c_long();at=lambda *v:(ctypes.c_int*len(v))(*v)
    E.eglChooseConfig(d,at(E.EGL_SURFACE_TYPE,E.EGL_PBUFFER_BIT,E.EGL_RENDERABLE_TYPE,E.EGL_OPENGL_BIT,E.EGL_RED_SIZE,8,E.EGL_GREEN_SIZE,8,E.EGL_BLUE_SIZE,8,E.EGL_ALPHA_SIZE,8,E.EGL_NONE),cfg,1,n);assert n.value
    E.eglBindAPI(E.EGL_OPENGL_API);k=E.eglCreateContext(d,cfg[0],E.EGL_NO_CONTEXT,None);p=E.eglCreatePbufferSurface(d,cfg[0],at(E.EGL_WIDTH,64,E.EGL_HEIGHT,64,E.EGL_NONE));assert E.eglMakeCurrent(d,p,p,k)
    return d,k,p
def setup(mode):
    import eng,skia
    if mode=="egl":
        def gpu():
            w=egl();x=skia.GrDirectContext.MakeGL();assert x,"Skia refused the EGL context"
            return w,x,skia.Surface.MakeRenderTarget(x,skia.Budgeted.kNo,skia.ImageInfo.MakeN32Premul(eng.W,eng.H),4)
        eng.gpu=gpu
    return eng
job=sys.argv[1]
if job=="align":
    s=open("build/align.py",encoding="utf8").read().split("\n");k=[i for i,l in enumerate(s) if l.strip().startswith("subprocess.run([W+")];assert len(k)==1,"align.py changed"
    s[k[0]]="    pass";sys.argv=["align.py"];exec(compile("\n".join(s),"align.py","exec"),{"__name__":"__main__"})
elif job=="probe":
    import time;eng=setup(sys.argv[2]);w,x,s=eng.gpu()
    if sys.argv[2]!="egl":os.environ["PYOPENGL_PLATFORM"]="glx"
    from OpenGL.GL import glGetString,GL_RENDERER
    r=glGetString(GL_RENDERER).decode();print("drawing on:",r);assert any(k in r for k in("NVIDIA","Tesla","L4","A100")),"software drawing only"
    from cues import SH
    import skia;c=s.getCanvas()
    def fr(i,t):
        c.save();c.save();SH[i][1](c,t,3.);c.restoreToCount(1);eng.finish(c,t);return s.toarray(colorType=skia.kRGBA_8888_ColorType)
    ms=[]
    for i in(3,30,70,110,150):
        fr(i,1.);a=time.time();z=[fr(i,1.2+k*.1) for k in range(5)][-1];ms.append((time.time()-a)/5*1000);assert z[...,:3].std()>2,"blank picture"
    print("PROBE OK",round(sum(ms)/5),"ms/frame")
elif job=="render":
    setup(sys.argv[2]);s=open("build/render.py",encoding="utf8").read()
    if os.environ.get("ENC")=="nvenc":s=swap(s,'"-c:v","libx264","-preset","veryfast","-crf","15"','"-c:v","h264_nvenc","-preset","p5","-rc","vbr","-cq","17","-b:v","0"')
    sys.argv=["render.py",*sys.argv[3:5]];exec(compile(s,"render.py","exec"),{"__name__":"__main__"})
