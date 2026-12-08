"""End-to-end RSA cracking demo for small keys on a Google Colab GPU (or locally on CPU).

What this script does:
  1. Generates a synthetic small RSA keypair (default: 264-bit / ~80 digits, seedable).
  2. Encrypts a short message with the public key (N, e) and discards the private key.
  3. Factors N using cuda-mpqs on a Colab GPU (T4 / L4 / A100 / H100) — or using
     pure-Python Pollard's rho in --local-toy mode (<= 96 bits, no GPU needed).
  4. Reconstructs the private exponent d from the recovered primes (p, q) and decrypts
     the ciphertext back to the original message.

Usage:
  # On a Google Colab GPU VM (CLI or notebook !python3):
  python3 colab_crack_rsa.py --bits 264
  python3 colab_crack_rsa.py --bits 300

  # On any laptop CPU (no GPU, stdlib only, fast toy key):
  python3 colab_crack_rsa.py --local-toy --bits 80

Every key generated here is synthetic and owned by this run. Never point factoring
tools at keys you do not own.
"""
from __future__ import annotations

import argparse
import math
import os
import random
import re
import shutil
import subprocess
import sys
import time

CUDA_MPQS_REPO = "https://github.com/drjanosch42/cuda-mpqs"
DEFAULT_WORK_DIR = "/content/cuda-mpqs"
E = 65537


def is_probable_prime(n: int, rounds: int = 40) -> bool:
    """Miller-Rabin primality test (stdlib only)."""
    if n < 4:
        return n in (2, 3)
    for sp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        if n % sp == 0:
            return n == sp
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    rng = random.Random(n ^ 0x5EED2026)
    for _ in range(rounds):
        x = pow(rng.randrange(2, n - 1), d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits: int, rng: random.Random) -> int:
    """Generate a probable prime with exactly `bits` bits (top two bits set)."""
    while True:
        cand = rng.getrandbits(bits) | (3 << (bits - 2)) | 1
        while cand.bit_length() == bits:
            if is_probable_prime(cand):
                return cand
            cand += 2


def generate_rsa_key(bits: int, seed: int) -> tuple[int, int, int, int]:
    """Return (N, e, p, q) with N exactly `bits` bits and gcd(e, phi(N)) == 1."""
    rng = random.Random(f"ai-data-slate-colab-rsa:{bits}:{seed}")
    half = bits // 2
    while True:
        p = random_prime(half, rng)
        q = random_prime(bits - half, rng)
        if p == q:
            continue
        n = p * q
        if n.bit_length() != bits:
            continue
        phi = (p - 1) * (q - 1)
        if math.gcd(E, phi) == 1:
            return n, E, min(p, q), max(p, q)


def encrypt_text(message: str, n: int, e: int) -> int:
    """Raw textbook RSA encryption of a short UTF-8 message (for demonstration only)."""
    raw = message.encode("utf-8")
    m = int.from_bytes(raw, "big")
    if m >= n:
        max_bytes = (n.bit_length() - 1) // 8
        raise ValueError(
            f"Message is {len(raw)} bytes, but a {n.bit_length()}-bit modulus holds at most {max_bytes} bytes."
        )
    return pow(m, e, n)


def decrypt_text(ciphertext: int, d: int, n: int) -> str:
    m = pow(ciphertext, d, n)
    length = max(1, (m.bit_length() + 7) // 8)
    return m.to_bytes(length, "big").decode("utf-8")


def pollard_rho(n: int) -> int:
    """Brent's cycle-finding variant of Pollard's rho (stdlib only, for small toy keys)."""
    if n % 2 == 0:
        return 2
    rng = random.Random(2026)
    while True:
        c = rng.randrange(1, n)
        y = rng.randrange(1, n)
        m, g, r, q_acc = 128, 1, 1, 1
        x = y
        ys = y
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(m, r - k)):
                    y = (y * y + c) % n
                    q_acc = (q_acc * abs(x - y)) % n
                g = math.gcd(q_acc, n)
                k += m
            r *= 2
        if g == n:
            while True:
                ys = (ys * ys + c) % n
                g = math.gcd(abs(x - ys), n)
                if g > 1:
                    break
        if 1 < g < n:
            return g


def run_cmd(cmd: str, cwd: str | None = None, timeout: int | None = None) -> tuple[int, str, float]:
    t0 = time.perf_counter()
    proc = subprocess.run(
        cmd, shell=True, cwd=cwd, capture_output=True, text=True, timeout=timeout
    )
    return proc.returncode, proc.stdout + proc.stderr, time.perf_counter() - t0


def ensure_cuda_mpqs(work_dir: str) -> str:
    """Clone and compile drjanosch42/cuda-mpqs if not already built."""
    binary = os.path.join(work_dir, "build", "tests", "cuda-mpqs")
    if os.path.isfile(binary):
        print(f"[build] Reusing existing binary: {binary}", flush=True)
        return binary

    if not shutil.which("nvcc") or not shutil.which("cmake"):
        raise RuntimeError(
            "nvcc and cmake are required for GPU mode. Run this on a Google Colab GPU runtime "
            "(or pass --local-toy for a quick CPU demo)."
        )

    if not os.path.isdir(work_dir):
        print(f"[build] Cloning {CUDA_MPQS_REPO} -> {work_dir} ...", flush=True)
        rc, out, secs = run_cmd(
            f"git clone -q --recurse-submodules {CUDA_MPQS_REPO} {work_dir}", timeout=600
        )
        if rc != 0:
            raise RuntimeError(f"git clone failed (rc={rc}):\n{out[-800:]}")
        print(f"[build] Cloned in {secs:.1f} s", flush=True)

    print("[build] Compiling cuda-mpqs (takes ~8-10 min on a 2-vCPU Colab T4)...", flush=True)
    rc, out, secs = run_cmd(
        "cmake -B build -DGPU_TARGET=native -DCMAKE_BUILD_TYPE=Release "
        "&& cmake --build build -j$(nproc)",
        cwd=work_dir,
        timeout=1800,
    )
    if rc != 0 or not os.path.isfile(binary):
        raise RuntimeError(f"cuda-mpqs build failed (rc={rc}):\n{out[-1200:]}")
    print(f"[build] Built {binary} in {secs:.1f} s", flush=True)
    return binary


def factor_with_cuda_mpqs(n: int, binary: str, timeout: int) -> tuple[int, int, float]:
    digits = len(str(n))
    # Upstream README notes single-large-prime mode is unstable below ~85 digits.
    extra = "--lp1_bound 0" if digits < 85 else ""
    cmd = f"{binary} --N {n} {extra} --verbose"
    print(f"[crack] Running: {cmd}", flush=True)
    rc, out, secs = run_cmd(cmd, timeout=timeout)
    if rc != 0:
        raise RuntimeError(f"cuda-mpqs exited with rc={rc} after {secs:.1f} s:\n{out[-1200:]}")

    for tok in re.findall(r"\d{15,}", out):
        cand = int(tok)
        if 1 < cand < n and n % cand == 0:
            p = min(cand, n // cand)
            return p, n // p, secs
    raise RuntimeError(f"cuda-mpqs exited 0 but no valid factor was parsed:\n{out[-1200:]}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Encrypt, crack on GPU (or toy CPU), and decrypt a small RSA key.")
    ap.add_argument("--bits", type=int, default=264, help="RSA modulus size in bits (default: 264 for GPU, use 64-96 for --local-toy).")
    ap.add_argument("--seed", type=int, default=1, help="Deterministic seed for synthetic key generation.")
    ap.add_argument("--message", type=str, default=None, help="Short plaintext message to encrypt and recover.")
    ap.add_argument("--local-toy", action="store_true", help="Use pure-Python Pollard's rho on CPU (no GPU needed; keep --bits <= 96).")
    ap.add_argument("--work-dir", type=str, default=DEFAULT_WORK_DIR, help="Build directory for cuda-mpqs.")
    ap.add_argument("--timeout", type=int, default=2400, help="Factoring timeout in seconds (default: 2400).")
    args = ap.parse_args()

    if args.local_toy and args.bits > 112:
        print("Warning: --local-toy uses pure-Python Pollard's rho; >112 bits will be slow.", file=sys.stderr)
    if not args.local_toy and args.bits < 200:
        print("Warning: cuda-mpqs is tuned for ~75-100 digit (~250-330 bit) moduli; use --local-toy for smaller keys.", file=sys.stderr)

    default_msg = "Cracked!" if args.bits < 128 else "AI Data Slate: small RSA cracked"
    message = args.message or default_msg

    # Step 1: Generate synthetic RSA keypair and encrypt a message.
    n, e, _secret_p, _secret_q = generate_rsa_key(args.bits, args.seed)
    ciphertext = encrypt_text(message, n, e)
    # Discard the secret primes so the attack only sees the public key (N, e) and ciphertext.
    del _secret_p, _secret_q

    print(f"=== Synthetic {n.bit_length()}-bit ({len(str(n))}-digit) RSA Challenge ===")
    print(f"Public N   : {n}")
    print(f"Public e   : {e}")
    print(f"Ciphertext : {ciphertext}")

    # Step 2: Factor N from the public key alone.
    if args.local_toy:
        print("[crack] Mode: local CPU (pure-Python Pollard's rho)", flush=True)
        t0 = time.perf_counter()
        f = pollard_rho(n)
        secs = time.perf_counter() - t0
        p, q = min(f, n // f), max(f, n // f)
    else:
        rc, gpu_info, _ = run_cmd(
            "nvidia-smi --query-gpu=name,compute_cap,memory.total --format=csv,noheader"
        )
        if rc == 0:
            print(f"[env] GPU: {gpu_info.strip()}", flush=True)
        binary = ensure_cuda_mpqs(args.work_dir)
        p, q, secs = factor_with_cuda_mpqs(n, binary, timeout=args.timeout)

    assert p * q == n and 1 < p < n, "Recovered factors failed verification!"
    print(f"[crack] Factored {n.bit_length()}-bit N in {secs:.2f} s")
    print(f"Recovered p: {p}")
    print(f"Recovered q: {q}")
    print(f"p * q == N : {p * q == n}")

    # Step 3: Reconstruct private key d and decrypt the ciphertext.
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    recovered = decrypt_text(ciphertext, d, n)
    print(f"Decrypted  : {recovered!r}")
    assert recovered == message, "Decrypted plaintext mismatch!"
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
