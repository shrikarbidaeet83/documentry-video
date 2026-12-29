import json,numpy as np,parselmouth
from act import beat,SR
for v,J in json.load(open("picks.json")).items():
    for n,B in J.items():
        for b in B:
            f=parselmouth.Sound(beat({**b,"gap":0}),SR).to_pitch_ac(pitch_floor=70,pitch_ceiling=650,octave_jump_cost=.6).selected_array["frequency"];f=f[f>0];print(v,n,b["file"][-11:-4],np.percentile(f,[10,50,90]).astype(int),flush=True)
