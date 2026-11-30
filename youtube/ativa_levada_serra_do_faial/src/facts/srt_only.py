import json, math, textwrap, os
H=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(H)
plan=[w for w in json.load(open(f"{L}/slow_plan.json")) if not (w["src"]=="09_IMG_3596.MOV" and w["t0"]<20)]
durs=[w["dur"]/0.6 for w in plan]; offs=[0.0]
for d in durs[:-1]: offs.append(offs[-1]+d-1.2)
C0=offs[next(i for i,w in enumerate(plan) if w["src"]=="10_IMG_3597.MOV")]
CARDS=json.load(open(f"{H}/cards.json"))
def ts(x): h,r=divmod(x,3600); m,s=divmod(r,60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}"
def parts(t):
    n=math.ceil(len(textwrap.wrap(t,42))/2)
    if n==1: return [t]
    w=t.split(); out=[]; cur=[]; target=len(t)/n
    for x in w:
        cur.append(x)
        if len(" ".join(cur))>=target and len(out)<n-1: out.append(" ".join(cur)); cur=[]
    if cur: out.append(" ".join(cur))
    return out
for lg in ["en","pt","de","ru"]:
    k=0
    with open(f"{H}/out/ativa_levada_serra_slow_walk_facts_1920x1080.{lg}.srt","w") as f:
        for c in CARDS:
            if not c.get("srt"): continue
            a=C0+c["rel"] if "rel" in c else c["t"]; b=a+c["d"]; ps=parts(c["srt"][lg]); tot=sum(map(len,ps)); t0=a
            for p in ps:
                assert len(textwrap.wrap(p,42))<=3,(lg,p)
                k+=1; t1=t0+(b-a)*len(p)/tot; f.write(f"{k}\n{ts(t0)} --> {ts(t1-0.05)}\n"+"\n".join(textwrap.wrap(p,42))+"\n\n"); t0=t1
print("ok")
