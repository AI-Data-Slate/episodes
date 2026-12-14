# EP02: Did Anthropic Break Encryption? No. Quantum Lattices & the Unsalted Hash Leak

Video: https://youtu.be/WInfu3jWTUs

At recording, the paper was unreleased. Guessing its title from an unsalted commitment was not evidence that Claude had broken encryption. We explain the distinction and the role of structured lattices in post-quantum cryptography.

Published: 2026-11-30

Transcript: [`transcript.md`](transcript.md)

Two examples from the episode. Both are standard-library Python 3.

## `verify_title.py`: why the commitments leaked

Two people who had seen an unreleased paper posted a hash of its title as a commitment:
one SHA-256, one SHA3-256. Neither added a salt, so anyone could guess candidate titles,
hash each one and compare. This script hashes the title that was found that way and
checks it against both posted hashes.

```
$ python3 verify_title.py
sha256   cfbaf75b3a174da179befb0af94421f60a2cdfcf94b24ab1aa565978d6f335a4  MATCH
sha3-256 560296b35da4dc4add8104d573b5c479eb3c97c66b677a3513b5aaa6432aa387  MATCH
```

## `salted_commitment.py`: doing it properly

Commit to `H(salt || message)` with a random salt you keep secret, publish only the digest,
and reveal the salt and the message together later. Without the salt, guessing the message
no longer lets anyone confirm a guess.

```
$ python3 salted_commitment.py "my secret paper title"
```

## Chapters

- `00:00` Cold Open — Did Anthropic Break Encryption? (No.)
- `02:08` Primer: Lattices, LWE, Rings & Quasi-Polynomial Time
- `05:20` Day One of Cryptography: Salt Your Hashes
- `08:32` Git Commits, Secret Workshops & the CIRGRG Circus
- `11:15` Why It Matters: Anthropic's 2026 Cryptanalysis Track Record
- `14:11` Exploit Timeline: When Could This Crack Anything? + Verdict

## Sources

- Episode examples: [title verification](verify_title.py) and [salted commitment](salted_commitment.py).
- Lattice Frontier commit referenced in the timeline: https://github.com/zkpstandard/latticefrontier/commit/3c054e8
- NIST FIPS 203, Module-Lattice-Based Key-Encapsulation Mechanism Standard: https://csrc.nist.gov/pubs/fips/203/final
