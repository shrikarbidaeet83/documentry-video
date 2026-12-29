import json
C="close microphone, dry clean studio recording"
a="सासुके ने गाँव छोड़ा। दोस्त छोड़े। सब छोड़ दिया।";b="और नारुतो, सालों तक उसके पीछे भागा।";c="इतना तो रिकवरी एजेंट भी नहीं भागता।"
L=[("full_sober",f"{a} {b} {c}",f"deadpan stand-up comedian, calm serious straight face, matter of fact statement, {C}",range(1,7)),
("full_funny",f"{a} {b} अरे भाई, {c}",f"funny roast comedian telling a story to friends, playful, amused, confident statement, {C}",range(1,7)),
("5a",a,f"deep low voice, slow, serious, cool, {C}",range(11,15)),
("5b",b,f"amused, energetic storytelling, statement, {C}",range(11,15)),
("5c_sober",c,f"deadpan, calm, serious straight face, flat falling ending, matter of fact, {C}",range(11,18)),
("5c_funny","अरे भाई, "+c,f"amused, holding back laughter, teasing roast, confident statement with falling ending, {C}",range(11,18))]
json.dump([dict(out="R3"+n,text=t,style=s,ref="/content/refA.wav",seeds=list(S),steps=20) for n,t,s,S in L],open("r3.json","w",encoding="utf8"),ensure_ascii=False)
