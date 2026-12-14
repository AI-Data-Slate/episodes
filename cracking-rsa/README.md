# Cracking RSA: small keys on Colab GPU vs. real-world encryption

Reproducible examples for the AI Data Slate RSA cracking Shorts.

Published: 2026-12-07

- **Field Slate 07 (Home CPU scaling):** https://youtube.com/shorts/3n5n9FEydio
- **COOKED 101 #04 (Colab GPU credits vs CPU GNFS):** https://youtube.com/shorts/f_2OajrK-w4

Every key generated here is synthetic and created locally during the run (or is a published RSA Challenge record whose factors are public). Never run factoring tools against keys you do not own.

## Files

- `colab_crack_rsa.ipynb` — Ready-to-run Google Colab notebook (`T4` / `L4` / `A100` / `H100`). Generates a synthetic 264-bit (~80-digit) RSA key, encrypts a short message, throws away `p` and `q`, builds [`drjanosch42/cuda-mpqs`](https://github.com/drjanosch42/cuda-mpqs) on the GPU, factors `N`, reconstructs `d`, and decrypts the message.
- `colab_crack_rsa.py` — Standalone Python script (standard library only) with the exact same end-to-end flow for Colab CLI (`colab run --gpu T4 colab_crack_rsa.py`) or local CPU testing (`--local-toy`).
- `weak_keys.py` — Three ~2048-bit keys with classic key-generation mistakes (close primes, shared prime, smooth `p - 1`) broken in under a second on a laptop CPU.
- `verify_records.py` — Verifies the 2026 RSA-260 and RSA-896 factoring records (`p * q == N`, primality, and the RSA-896 GNFS polynomial resultant) in microseconds.

## Run on Google Colab (GPU credits or free T4)

Open `colab_crack_rsa.ipynb` in Google Colab with a GPU runtime (`Runtime -> Change runtime type -> T4 GPU`), or run the script directly on a Colab GPU VM:

```bash
python3 colab_crack_rsa.py --bits 264
python3 colab_crack_rsa.py --bits 300
```

Measured on a Colab Tesla T4 (compute capability 7.5, 2 vCPUs, CUDA 13.0; `1.44` Colab compute units for a 69-minute session) and an off-hours NVIDIA L4 (`1.48` CCU total including CPU-side pre-build, `0 s` GPU compile burn) with `drjanosch42/cuda-mpqs`:

- Build time: `580.7 s` (~9.7 min on 2 vCPUs when compiled on T4) — avoided on GPU by pre-building on a Colab CPU runtime (`0.08 CCU/hr`)
- 79-digit (~265-bit) semiprime (`--lp1_bound 0`): `15.65 s` (T4) | `10.16 s` (L4)
- 91-digit (300-bit) semiprime: `681.8 s` (~11.4 min, T4) | `325.25 s` (~5.4 min, L4)
- 100-digit (330-bit) semiprime: timed out at `2,400 s` (40 min, T4) and `1,800 s` (30 min, L4)

Note: `cuda-mpqs` requires `--lp1_bound 0` below ~85 digits (handled automatically by the script and notebook). Algorithm beats raw GPU hardware here: a single 12-thread consumer CPU (AMD Ryzen 7 255, 8 cores / 16 threads, `cado-nfs.py -t 12` — **not** single-core) running GNFS (CADO-NFS) factored the exact same 300-bit key in `136.3 s` (vs. `681.8 s` on the T4), factored the 330-bit key in `390.4 s` (where the T4 timed out at 40 min), and factored 384-bit (`116` digits) in `2,732.6 s` (`45.5 min` wall time; `23,154.3` CPU-s across 12 threads) for `$0`. By GNFS `L[1/3]` scaling (`~217x` the 384-bit work), 512-bit takes `~5–7 days` on that same 12-thread CPU (`~58 days` if restricted to a single core). Reaching 800+ bits requires GNFS on Hopper-class GPUs (`sm_90+`, e.g. H100) and GPU-years of compute; RSA-2048 is roughly `3.5e10` times harder than RSA-896.

## Run locally with zero dependencies

Try the exact same encrypt -> crack -> derive `d` -> decrypt flow on a laptop CPU with an 80-bit toy key:

```bash
python3 colab_crack_rsa.py --local-toy --bits 80
```

Real output:

```text
=== Synthetic 80-bit (24-digit) RSA Challenge ===
Public N   : 959902557375938367663643
Public e   : 65537
Ciphertext : 517023132251043781580225
[crack] Mode: local CPU (pure-Python Pollard's rho)
[crack] Factored 80-bit N in 0.33 s
Recovered p: 943709457913
Recovered q: 1017158988211
p * q == N : True
Decrypted  : 'Cracked!'
```

Verify the 2026 records and the three broken ~2048-bit weak keys:

```bash
python3 verify_records.py
python3 weak_keys.py
```

Real output:

```text
RSA-260: 862 bits, 260 digits | p*q == N: True (3.6 us) | p, q prime: True
RSA-896: 896 bits, 270 digits | p*q == N: True (4.3 us) | p, q prime: True
RSA-896 polynomial pair: Res(f, g) = -8 * N (exact: True)

close primes, 2048-bit key: factored by Fermat in 0.0000 s -> True
shared prime, two 2048-bit keys: gcd in 0.032 ms -> True
smooth p-1, 2047-bit key: factored by Pollard p-1 in 0.674 s -> True
```
