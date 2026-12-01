#!/usr/bin/env python3
"""Hash the leaked paper title and compare it with the two publicly posted commitments."""
import hashlib

TITLE = (b"Quasi-polynomial quantum algorithms for integral lattices and "
         b"module lattices of small rank over power-of-two cyclotomic rings")

# Hashes as posted publicly, unsalted: H(title).
POSTED = {
    "sha256": "cfbaf75b3a174da179befb0af94421f60a2cdfcf94b24ab1aa565978d6f335a4",
    "sha3-256": "560296b35da4dc4add8104d573b5c479eb3c97c66b677a3513b5aaa6432aa387",
}
COMPUTED = {
    "sha256": hashlib.sha256(TITLE).hexdigest(),
    "sha3-256": hashlib.sha3_256(TITLE).hexdigest(),
}

ok = True
for name, digest in COMPUTED.items():
    match = digest == POSTED[name]
    ok = ok and match
    print(f"{name:<8} {digest}  {'MATCH' if match else 'NO MATCH'}")
raise SystemExit(0 if ok else 1)
