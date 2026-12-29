"""mklines.py REMOTE_REF : jobs for jokes 3,4,5, each beat acted separately"""
import json,sys
R=sys.argv[1];S=[1,2,3,4]
L=[("3a","नारुतो के माँ-बाप नहीं थे। दोस्त नहीं थे। पूरा गाँव उससे नफ़रत करता था।","very sad, slow, low pitch, emotional, almost crying"),
("3b","और फिर भी...","low quiet suspenseful whisper, slow"),
("3c","रेंट नहीं माँग रहा था कोई! सेट था लौंडा!","suddenly very high pitch, squeaky, excited, fast, laughing, goofy"),
("4a","एग्ज़ाम में तीन बार फ़ेल हुआ!","shocked, mocking, high pitch, exaggerated"),
("4b","पूरी क्लास हँस रही थी।","laughing while talking, cheerful, high pitch"),
("4c","मैं नहीं हँसा।","suddenly dead serious, very low pitch, slow, quiet, ashamed"),
("5a","सासुके ने गाँव छोड़ा। दोस्त छोड़े। सब छोड़ दिया।","very deep low pitch, slow, cool, dramatic movie trailer voice"),
("5b","और नारुतो? सालों तक उसके पीछे भागा!","rising pitch, faster and faster, disbelief, out of breath"),
("5c","अरे इतना तो रिकवरी एजेंट भी नहीं भागता!","shouting in very high pitch, weird cracking voice, outraged, comic")]
json.dump([dict(out="L"+a,text=t,style=s,ref=R,seeds=S) for a,t,s in L],open("lines.json","w",encoding="utf8"),ensure_ascii=False)
