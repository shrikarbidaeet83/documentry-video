"""script.md -> paste-ready ElevenLabs v4 text (one .txt per recording)."""
import re, pathlib
here = pathlib.Path(__file__).parent
src = (here.parent.parent / "script.md").read_text(encoding="utf8")
TAG = {  # directions that could be mistaken for a sound effect or read oddly
 "falling":"curious, slowing down","gentle, falling":"gentle, slowing down","slow, falling":"slow, sad",
 "clean, sharp":"crisp, confident voice","clipped":"brisk voice","punchy":"punchy, confident voice",
 "rough, low":"low, rough voice","rough, warm":"rough, warm voice","gravelly, building":"gravelly voice, building",
 "cold, precise":"cold, precise voice","sudden stop, normal voice":"calm, normal voice",
 "barely above a whisper":"whispers","warm, a small laugh":"laughs softly] [warm",
 "drop, dark":"low, dark voice","hard, rhythmic":"hard, intense voice","almost breaking":"voice almost breaking",
 "lower, a shadow in it":"lower, ominous voice","very fast, high":"excited, very fast, high voice",
 "laughing, then sincere":"laughs] [sincere","clear, lifting":"clear, bright voice",
 "steady":"steady voice","dry":"dry, deadpan","quick":"quick, light"}
NAMES = {"Frieren","Macht"}
def conv(t):
    t = "\n".join(l for l in t.splitlines() if not l.startswith("#") and l.strip() != "---")
    t = re.sub(r"\[([^\]]+)\]", lambda m: f"[{TAG.get(m[1], m[1])}]", t)
    def push(m):
        w = m[1]
        return w if w in NAMES or " " in w.strip() else w.upper()
    t = re.sub(r"\*\*(.+?)\*\*", push, t)
    t = re.sub(r"[ ]*///[ ]*", " ...\n\n", t)
    t = re.sub(r"[ ]*//[ ]*", "\n\n", t)
    t = re.sub(r"[ ]+/(?=\s)[ ]*", "\n", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
parts = re.split(r"(?m)^## \d+\. .*$", src)[1:]
assert len(parts) == 8
cut = parts[1].index("[slower, thoughtful] The head of WIT")
octs = re.split(r"(?m)^### .*$", parts[6]); assert len(octs) == 5
out = {"01-first-minute":parts[0]+parts[1][:cut],"02-one-piece":parts[1][cut:],"03-kagurabachi":parts[2],
 "04-chainsaw-man":parts[3],"05-dan-da-dan":parts[4],"06-no-date-yet":parts[5],
 "07-october-dungeon-spy":octs[0]+octs[1]+octs[2],"08-october-jjk":octs[3],"09-frieren":octs[4],"10-ending":parts[7]}
words = lambda s: re.findall(r"[\w'’-]+", re.sub(r"\[[^\]]*\]","",s).lower())
plain = lambda s: words("\n".join(l for l in s.splitlines() if not l.startswith("#")).replace("**",""))
tot = 0
for k,v in out.items():
    c = conv(v); assert plain(v) == words(c), k
    assert not re.search(r"\*|(?<!\w)/", c), k
    (here/"text"/f"{k}.txt").write_text(c, encoding="utf8"); tot += len(c)
    print(k, len(words(c)), "words", len(c), "chars")
assert sum((plain(p) for p in parts), []) == sum((words(conv(v)) for v in out.values()), [])
print("total chars", tot)
