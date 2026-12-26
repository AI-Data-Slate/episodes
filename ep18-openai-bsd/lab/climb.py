"""What the computer saw: the points on a curve at each prime, divided by the prime, all multiplied together. For the picture "the slope is roughly the rank".
  uv run --with cypari==2.5.7 python climb.py

Up is log(product), across is log(log(prime)), so a product that grows like log(prime)^r becomes a straight line of slope r. The slope is the least-squares
line through the saved points from prime 11 on. A second one starts at prime 1,000, to show how much the start matters. Both are measurements on four curves.
They prove nothing about other curves or larger primes."""
from math import log
from cypari import pari
from check import need, settle
pari.allocatemem(512 * 1024 * 1024)
C = {"32.a3": [0, 0, 0, -1, 0], "37.a1": [0, 0, 1, -1, 0], "389.a1": [0, 1, 1, -2, 0], "5077.a1": [0, 0, 1, -7, 6]}
BELOW, STEPS = 200_000, 700


def count(a, p):
    """The points at prime p, by trying every pair of remainders, and the one at infinity."""
    a1, a2, a3, a4, a6 = a
    return 1 + sum((y * y + a1 * x * y + a3 * y - x ** 3 - a2 * x * x - a4 * x - a6) % p == 0 for x in range(p) for y in range(p))


def slope(points, start):
    at = [(log(log(p)), log(v)) for p, v in points if p >= start]
    mx, my = (sum(c) / len(at) for c in zip(*at))
    return sum((x - mx) * (y - my) for x, y in at) / sum((x - mx) ** 2 for x, _ in at)


out = {}
for k, a in C.items():
    pari(f"E=ellinit({a}); P=primes([2,{BELOW}]);")
    rank, conductor = int(pari("ellanalyticrank(E)[1]")), int(pari("ellglobalred(E)[1]"))
    need(k.startswith(f"{conductor}."), f"{k}: this curve has conductor {conductor}")
    points, total = [], 1.0
    for p, ap in zip(map(int, pari("P")), map(int, pari("[ellap(E,p)|p<-P]"))):
        if conductor % p == 0:                                                       # the curve breaks down here, so this prime is left out
            continue
        n = p + 1 - ap
        if p < 60:                                                                   # small enough to count again without PARI
            need(n == (tried := count(a, p)), f"{k}: PARI counts {n} points at {p}, trying every pair gives {tried}")
        total *= n / p
        points.append((p, total))
    keep = sorted({round(len(points) ** (i / (STEPS - 1))) for i in range(STEPS)})      # evenly spread on a log scale: 466 of about 18,000 primes
    seen = [points[i - 1] for i in keep]
    out[k] = {"rank": rank, "slope": round(slope(seen, 11), 9), "slope_from_1000": round(slope(seen, 1000), 9), "points": [[p, round(v, 5)] for p, v in seen]}
    print(f"{k}: rank {rank}, slope {out[k]['slope']:.2f}, from prime 1,000 on {out[k]['slope_from_1000']:.2f}")
settle("climb.json", out)
