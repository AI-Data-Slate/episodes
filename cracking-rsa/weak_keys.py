"""Big keys that break instantly: RSA's real-world failures are about structure, not size.

    python3 weak_keys.py

Three 2048-bit keys, each with one generation mistake, each broken in well under a second on a
laptop. A correctly generated 2048-bit key is ~35 billion times harder than the 896-bit record.
Standard library only.
"""
import math
import random
import time


def is_probable_prime(n, rounds=30):
    if n < 4:
        return n in (2, 3)
    for sp in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % sp == 0:
            return n == sp
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for _ in range(rounds):
        x = pow(random.randrange(2, n - 1), d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_prime(n):
    n |= 1
    while not is_probable_prime(n):
        n += 2
    return n


def random_prime(bits, rng):
    return next_prime(rng.getrandbits(bits) | (3 << (bits - 2)) | 1)


rng = random.Random(2026)

# 1. Primes too close together -> Fermat's method (1643) finds them in a few steps.
p = random_prime(1024, rng)
q = next_prime(p + rng.getrandbits(400))
n = p * q
t = time.perf_counter()
a = math.isqrt(n) + 1
while math.isqrt(a * a - n) ** 2 != a * a - n:
    a += 1
f = a - math.isqrt(a * a - n)
print(f"close primes, {n.bit_length()}-bit key: factored by Fermat in {time.perf_counter() - t:.4f} s -> {f in (p, q)}")

# 2. Two keys share a prime (weak RNG at first boot) -> one gcd.
shared = random_prime(1024, rng)
n1, n2 = shared * random_prime(1024, rng), shared * random_prime(1024, rng)
t = time.perf_counter()
g = math.gcd(n1, n2)
print(f"shared prime, two {n1.bit_length()}-bit keys: gcd in {(time.perf_counter() - t) * 1e3:.3f} ms -> {g == shared}")

# 3. p-1 has only small factors -> Pollard p-1 (1974).
small = [x for x in range(3, 5000, 2) if is_probable_prime(x)]
while True:
    m = 2
    for r in rng.sample(small, len(small)):
        if m.bit_length() >= 1023:
            break
        m *= r
    if m.bit_length() == 1023 and is_probable_prime(m + 1):
        p = m + 1
        break
q = random_prime(1024, rng)
n = p * q
t = time.perf_counter()
x = 2
for r in range(2, 5000):
    x = pow(x, r, n)
f = math.gcd(x - 1, n)
print(f"smooth p-1, {n.bit_length()}-bit key: factored by Pollard p-1 in {time.perf_counter() - t:.3f} s -> {f in (p, q)}")
