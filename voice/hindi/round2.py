import json
L=[("3b","लेकिन फिर भी, पता है क्या?","quiet, low, slow, suspenseful, secretive",[1,2,3]),
("3c","रेंट नहीं माँग रहा था कोई! सेट था लौंडा!","very high pitch, excited, laughing, goofy, clear words",[3,4,5,6]),
("4b","पूरी क्लास ज़ोर ज़ोर से हँस रही थी।","laughing while talking, cheerful, high pitch",[3,4,5]),
("4c","लेकिन मैं? मैं बिल्कुल नहीं हँसा।","dead serious, very low pitch, slow, ashamed",[1,2,3,4]),
("5a","सासुके ने गाँव छोड़ा। दोस्त छोड़े। सब छोड़ दिया।","very deep bass male voice, slow, cool, movie trailer",[3,4,5]),
("5b","और नारुतो? सालों तक उसके पीछे भागा!","rising pitch, faster and faster, disbelief",[3,4,5]),
("5c","अरे, इतना तो रिकवरी एजेंट भी नहीं भागता!","shouting, very high pitch, outraged, comic",[3,4,5,6])]
json.dump([dict(out=v+"L"+a,text=t,style=s,ref=f"/content/ref{v}.wav",seeds=S,steps=12) for v in "AB" for a,t,s,S in L],open("r2.json","w",encoding="utf8"),ensure_ascii=False)
