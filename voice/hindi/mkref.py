import json
t="अरे भाई, सुनो ना! आज मैं तुम्हें एक ऐसी कहानी सुनाने वाला हूँ, जो सुनकर तुम्हारा दिमाग हिल जाएगा। मतलब, सच में, मैं मज़ाक नहीं कर रहा!"
D={"A":"A 24 year old Indian man from Mumbai, funny Hindi YouTuber, bright expressive voice, very animated, pitch jumping high and low",
"B":"A young Indian male stand-up comedian, slightly nasal mischievous voice, playful, big pitch swings, casual Hindi like talking to friends",
"C":"A young Indian man, warm mid-low voice, cheeky and sarcastic, energetic Hindi roast YouTuber, natural and conversational"}
json.dump([dict(out="ref"+k,text=t,style=s,seeds=[1,2,3]) for k,s in D.items()],open("jobs.json","w",encoding="utf8"),ensure_ascii=False)
