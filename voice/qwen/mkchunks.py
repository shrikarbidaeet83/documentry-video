B=[l.rstrip("\n").split("|") for l in open("beats.txt",encoding="utf8") if l.strip() and l[0]!="#"]
base="Natural, relaxed storyteller talking to one friend. Conversational, steady tone, sentences flowing together at an easy, fairly quick pace, short pauses, never theatrical."
T={"cold":"Quietly intriguing.","onepiece":"Warm and lightly amused throughout.","kagura":"Calm, a little serious, with dry humour.","chainsaw":"Grounded and a little gritty, with affection.","dandadan":"Upbeat, fast and playful throughout.","nodate":"Reflective, a little wistful.","october":"Calm and confident.","dungeon":"Dry, amused and affectionate.","spy":"Light and fond.","jjk":"Low, serious and tense throughout.","frieren":"Soft, gentle and unhurried.","ending":"Warm, close and sincere."}
hot={(25,27):"Real sadness here: soft, slower and heartfelt, restrained, never acted.",(57,58):"Real grief here: quiet, slow and restrained, close to tears, never acted."}
R=[(0,3),(4,8),(9,10),(11,13),(14,16),(17,19),(20,22),(23,24),(25,27),(28,30),(31,32),(33,34),(35,36),(37,38),(39,40),(41,41),(42,43),(44,47),(48,49),(50,51),(52,54),(55,56),(57,58),(59,61),(62,65),(66,67)]
assert [i for a,b in R for i in range(a,b+1)]==list(range(68))
o=open("chunks.txt","w",encoding="utf8")
for a,b in R:
    c=B[a][0];g={(42,43):1.0,(25,27):.9,(57,58):1.2}.get((a,b), .9 if b+1<68 and B[b+1][0]!=c else .4)
    o.write("|".join([c,"intense" if (a,b) in hot else "steady","3",str(g),base+" "+(hot.get((a,b)) or T[c])," ".join(B[i][5] for i in range(a,b+1))])+"\n")
o.close();print(len(R))
