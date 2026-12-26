"""Exact checks behind the episode's pictures: right triangles with fraction sides, the two-egg test, the grid that loses rows. Standard library only."""
import json, random
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, log, sqrt

def need(ok, why):                                  # not an assert: python -O leaves those out
    if not ok: raise ValueError(why)
out = {}
# 1. right triangles with fraction sides: area n
tri = {5: (F(3, 2), F(20, 3), F(41, 6)), 6: (F(3), F(4), F(5)), 7: (F(24, 5), F(35, 12), F(337, 60))}
z157 = (F(6803298487826435051217540, 411340519227716149383203), F(411340519227716149383203, 21666555693714761309610),
        F(224403517704336969924557513090674863160948472041, 8912332268928859588025535178967163570016480830))
for n, (a, b, c) in {**tri, 157: z157}.items():
    need(a * a + b * b == c * c and a * b / 2 == n, f"the sides do not make a right triangle of area {n}")
    out[f"triangle_{n}"] = [str(x) for x in (a, b, c)]
    # the trade in the episode: a point on y^2 = x^3 - n^2 x, and the same triangle back from it
    x = n * (a + c) / b; y = 2 * n * x / b
    need(y * y == x ** 3 - n * n * x and ((x * x - n * n) / y, 2 * n * x / y, (x * x + n * n) / y) == (a, b, c), f"the trade fails for area {n}")
    out[f"point_{n}"] = [str(x), str(y)]
need(out["point_5"] == ["25/4", "75/8"], "not the point in the episode")
# 2. Tunnell's counts for odd squarefree n: congruent => A = 2B; under BSD the converse holds
def squarefree(n): return n > 0 and all(n % (p * p) for p in range(2, isqrt(n) + 1))
def tunnell(n):
    need(n % 2 and squarefree(n), f"{n}: these two eggs are for odd areas with no square factor")
    m = isqrt(n) + 1; A = B = 0
    for x, y, z in product(range(-m, m + 1), repeat=3):
        q = 2 * x * x + y * y
        A += q + 8 * z * z == n; B += q + 32 * z * z == n
    return A, B
def tunnell_even(n):
    need(n % 2 == 0 and squarefree(n), f"{n}: these two eggs are for even areas with no square factor")
    m = isqrt(n) + 1; h = n // 2; A = B = 0
    for x, y, z in product(range(-m, m + 1), repeat=3):
        q = 4 * x * x + y * y
        A += q + 8 * z * z == h; B += q + 32 * z * z == h
    return A, B
out["tunnell"] = {n: (tunnell(n) if n % 2 else tunnell_even(n)) for n in (1, 2, 3, 5, 6, 7, 10, 11, 13, 14, 15, 17, 19, 21, 23, 29, 31, 34, 41, 157)}
need([out["tunnell"][n] for n in (1, 41, 157)] == [(2, 2), (32, 16), (0, 0)], "not the counts in the episode")
out["passes"] = [n for n, (a, b) in out["tunnell"].items() if a == 2 * b]
# 3. an integer table loses rank at some primes, and the total loss is capped by the size of its entries
def det(M):
    M = [[F(v) for v in r] for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i]), None)
        if p is None: return 0
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            k = M[r][i] / M[i][i]
            for c in range(i, n): M[r][c] -= k * M[i][c]
    return int(d)
def rank_mod(M, p):
    M = [[v % p for v in r] for r in M]; n = len(M); r = 0
    for c in range(n):
        q = next((i for i in range(r, n) if M[i][c]), None)
        if q is None: continue
        M[r], M[q] = M[q], M[r]; inv = pow(M[r][c], -1, p); M[r] = [v * inv % p for v in M[r]]
        for i in range(n):
            if i != r and M[i][c]: k = M[i][c]; M[i] = [(a - k * b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def factor(n):
    n, f, p = abs(n), {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
rng = random.Random(18); best = None
for _ in range(60000):
    M = [[rng.randint(0, 9) for _ in range(5)] for _ in range(5)]; d = det(M)
    if not d: continue
    f = factor(d); lost = {p: 5 - rank_mod(M, p) for p in f}
    if max(f) <= 13 and lost.get(2, 0) >= 2 and lost.get(3, 0) >= 1 and lost.get(5, 0) >= 1 and len(f) >= 4 and sum(lost.values()) >= 5:
        best = (M, d, f, lost); break
M, d, f, lost = best; had = 1.0
for r in M: had *= sqrt(sum(v * v for v in r))
spent = sum(k * log(p) for p, k in lost.items())
out["table"] = {"rows": M, "det": d, "factors": f, "rows_lost": lost, "budget_log_hadamard": log(had), "log_det": log(abs(d)), "spent_log": spent, "hadamard": had}
need(spent <= log(abs(d)) + 1e-9 <= log(had) + 1e-9, "the grid lost more rows than its numbers can pay for")
need(lost == {2: 2, 3: 1, 5: 1, 13: 1} and int(had) == 326995, "not the grid in the episode")
print(json.dumps(out, indent=1)); open("exact.json", "w").write(json.dumps(out, indent=1) + "\n")
