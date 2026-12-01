#!/usr/bin/env python3
"""Salted hash commitment: commit now, reveal later, and nobody can confirm a guess in between.

    python3 salted_commitment.py "message"                 # commit: prints digest (publish) and salt (keep secret)
    python3 salted_commitment.py "message" SALT_HEX DIGEST # verify a reveal
"""
import hashlib
import hmac
import secrets
import sys


def commit(message: bytes, salt: bytes) -> str:
    # Length-prefix the salt so (salt, message) pairs cannot collide by shifting bytes between them.
    return hashlib.sha256(len(salt).to_bytes(2, "big") + salt + message).hexdigest()


def main() -> int:
    if len(sys.argv) == 2:
        salt = secrets.token_bytes(32)
        print("publish now  digest:", commit(sys.argv[1].encode(), salt))
        print("keep secret  salt:  ", salt.hex())
        return 0
    if len(sys.argv) == 4:
        digest = commit(sys.argv[1].encode(), bytes.fromhex(sys.argv[2]))
        ok = hmac.compare_digest(digest, sys.argv[3].lower())
        print("VALID reveal" if ok else "INVALID reveal")
        return 0 if ok else 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
