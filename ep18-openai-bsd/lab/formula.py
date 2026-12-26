"""Both sides of the strong BSD formula for four curves, and the curves behind the two-egg test. All from PARI.
  uv run --with cypari python formula.py

"leading" is the first Taylor coefficient of L(E, s) at s = 1 that is not zero: the r-th derivative divided by r!."""
import json
from cypari import pari
pari.allocatemem(1024 * 1024 * 1024); pari("default(realprecision, 38)")
C = {"32.a3": "[0,0,0,-1,0]", "37.a1": "[0,0,1,-1,0]", "389.a1": "[0,1,1,-2,0]", "5077.a1": "[0,0,1,-7,6]"}
s = lambda x, n=22: str(pari(x))[:n]

def need(ok, why):                                  # not an assert: python -O leaves those out
    if not ok: raise ValueError(why)


def leading(a):
    """Sets E, r and lead in PARI and returns r. ellanalyticrank gives the r-th derivative, so it has to be divided by r!.
    L(1 + h) and L(1 - h) check that: their mean over h^r differs from the coefficient by about h^2."""
    pari(f"E=ellinit({a}); AR=ellanalyticrank(E); r=AR[1]; lead=AR[2]/r!; h=1/1000;")
    near, lead = float(pari("real(lfun(E,1+h)+(-1)^r*lfun(E,1-h))/2/h^r")), float(pari("lead"))
    need(abs(near / lead - 1) < 1e-3, f"{a}: {lead} is not the leading coefficient, L itself says {near}")
    return int(pari("r"))


out = {}
for rank, (k, a) in enumerate(C.items()):
    r = leading(a)
    need(r == rank, f"{k} has rank {r}, not {rank}")
    pari("T=elltors(E)[1]; G=ellglobalred(E); tam=G[3];")
    pari("om=if(E.disc>0,2,1)*real(E.omega[1]); if(om<0,om=-om);")
    pari("P=ellsaturation(E,ellrank(E)[4],200); R=if(#P==0,1,matdet(ellheightmatrix(E,P)));")
    pari("rhs=om*R*tam/T^2; sha=lead/rhs;")
    need(int(pari("abs(lead-rhs)<10^-30")), f"{k}: the two sides differ before the 30th decimal")
    out[k] = {"rank": rank, "leading": s("lead"), "period": s("om"), "regulator": s("R"), "local": int(pari("tam")), "torsion": int(pari("T")),
              "right_side_without_sha": s("rhs"), "sha_from_the_formula": s("sha"), "generators": str(pari("P")), "conductor": int(pari("G[1]"))}
yes = json.load(open("exact.json"))["passes"]                       # areas for which the eggs say that a triangle exists
for n in (1, 5, 6, 7, 41, 157):
    r = leading(f"[0,0,0,-{n * n},0]")
    need((r > 0) == (n in yes), f"area {n}: the eggs and the function disagree")
    out[f"congruent_{n}"] = {"analytic_rank": r, "leading": s("lead")}
print(json.dumps(out, indent=1)); open("formula.json", "w").write(json.dumps(out, indent=1) + "\n")
