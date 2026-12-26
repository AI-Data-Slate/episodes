"""Both sides of the strong BSD formula for four curves, and the congruent number curves used in the episode. All from PARI.
  uv run --with cypari python formula.py"""
import json
from cypari import pari
pari.allocatemem(1024 * 1024 * 1024); pari("default(realprecision, 38)")
C = {"32.a3": "[0,0,0,-1,0]", "37.a1": "[0,0,1,-1,0]", "389.a1": "[0,1,1,-2,0]", "5077.a1": "[0,0,1,-7,6]"}
s = lambda x, n=22: str(pari(x))[:n]
out = {}
for k, a in C.items():
    pari(f"E=ellinit({a}); AR=ellanalyticrank(E); r=AR[1]; lead=AR[2]/r!; T=elltors(E)[1]; G=ellglobalred(E); tam=G[3];")
    pari("om=if(E.disc>0,2,1)*real(E.omega[1]); if(om<0,om=-om);")
    pari("P=ellsaturation(E,ellrank(E)[4],200); R=if(#P==0,1,matdet(ellheightmatrix(E,P)));")
    pari("rhs=om*R*tam/T^2; sha=lead/rhs;")
    out[k] = {"rank": int(pari("r")), "leading": s("lead"), "period": s("om"), "regulator": s("R"), "local": int(pari("tam")), "torsion": int(pari("T")),
              "right_side_without_sha": s("rhs"), "sha_from_the_formula": s("sha"), "generators": str(pari("P")), "conductor": int(pari("G[1]"))}
for n in (1, 5, 6, 7, 41, 157):
    pari(f"E=ellinit([0,0,0,-{n*n},0]); AR=ellanalyticrank(E);")
    out[f"congruent_{n}"] = {"analytic_rank": int(pari("AR[1]")), "leading": s("AR[2]")}
print(json.dumps(out, indent=1)); open("formula.json", "w").write(json.dumps(out, indent=1) + "\n")
