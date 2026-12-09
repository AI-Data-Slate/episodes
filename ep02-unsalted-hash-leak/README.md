# EP02: the unsalted hash leak

Video: https://youtu.be/WInfu3jWTUs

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
