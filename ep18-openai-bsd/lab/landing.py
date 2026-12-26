"""L(E, s) for real s from 0.2 to 1.8 and the leading coefficient at s = 1, from PARI, for the pictures "landing" and "strong".
  uv run --with cypari python landing.py"""
import json
from cypari import pari
pari.allocatemem(1024 * 1024 * 1024); pari("default(realprecision, 38)")
C = {"32.a3": "[0,0,0,-1,0]", "37.a1": "[0,0,1,-1,0]", "389.a1": "[0,1,1,-2,0]", "5077.a1": "[0,0,1,-7,6]"}
def need(ok, why):                                  # not an assert: python -O leaves those out
    if not ok: raise ValueError(why)
out = {}
for k, a in C.items():
    pari(f"E=ellinit({a}); AR=ellanalyticrank(E); r=AR[1]; lead=AR[2]/r!; L=lfuninit(lfuncreate(E),[1,1,0]);")
    v = [float(pari(f"real(lfun(L,{20 + i}/100))")) for i in range(161)]
    r, lead = int(pari("r")), float(pari("lead"))
    # near s = 1 the function has to look like lead * (s-1)^r, and at 1 it is lead itself at rank zero and nothing at all above that
    for i in (79, 81):
        x = (20 + i) / 100 - 1
        need(abs(v[i] / (lead * x ** r) - 1) < 0.05, f"{k}: {v[i]} beside s = 1, not {lead * x ** r}")
    need(abs(v[80] - (0 if r else lead)) < 1e-12, f"{k}: {v[80]} at s = 1")
    out[k] = {"rank": r, "leading": str(pari("lead"))[:22], "from": 0.2, "step": 0.01, "L": [round(x, 9) for x in v]}
print({k: (o["rank"], o["leading"], o["L"][0], o["L"][80], o["L"][160]) for k, o in out.items()}); open("landing.json", "w").write(json.dumps(out) + "\n")
