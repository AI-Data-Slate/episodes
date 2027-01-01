# EP20: OpenAI's Full BSD Claim: Why 20 Decimals Weren't Enough

Video: https://youtu.be/qXl0gOqo0nI

The match to twenty decimals assumed no ghosts. If the full BSD formula and OpenAI's bounds hold, they rule out a ghost for curve 389.a1.

Published: 2027-01-01

[Timestamped transcript](transcript.md) · [All videos](../)

## Chapters

- `00:00` The wager
- `00:44` A different equation
- `01:34` Two graphs
- `02:44` Why two twists?
- `04:19` Could two classes fit?
- `06:12` What MIT checked

## Summary

A ghost is a related equation that passes every local test but has no solution in fractions. We check the count and arithmetic, not the proof.

The example is elliptic curve 389.a1 over the rationals. The conjectural conclusion uses the authors’ arguments; we checked the small point count and arithmetic, not the bounds.

The odd-square argument and the positive-integer argument are alternatives. The second retains finiteness, the formula and both lower bounds.

The name and novelty of synthetic arithmetic cohomology are disputed, not decided here. The machine checks concern Lean statements, not this numerical calculation, and do not certify the manuscripts.

For background, the [EP18 numbers lab](https://github.com/AI-Data-Slate/episodes/tree/main/ep18-openai-bsd/lab) explores the same curve. It does not derive or verify the bounds compared in this episode.

## Sources

- 389.a1 and Sha · LMFDB
- https://www.lmfdb.org/EllipticCurve/Q/389/a/1
- https://www.lmfdb.org/knowledge/show/ag.tate_shafarevich
- OpenAI · Strong BSD, §22 and §23.3 · Dec 25
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/README.md
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-strong-Birch-and-Swinnerton-Dyer-conjecture-for-elliptic-curves-over-Q-December-25-2026/build/main.tex
- Synthetic arithmetic cohomology I & III
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/README.md
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/README.md
- Álvaro Lozano-Robledo · objections, Dec 27
- https://x.com/mathandcobb/status/2137287779046641682
- https://x.com/mathandcobb/status/2137251888173318652
- Checks · MIT and Waterloo
- https://math.mit.edu/~drew/full-bsd/
- https://mrubinst.github.io/openai-bsd-lean-check/
- https://www.math.uwaterloo.ca/~mrubinst/openai_bsd/
- Scope and proof files · OpenAI
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/ComparatorChallenges/StrongBSD.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/ComparatorChallenges/NumberFieldBSD.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/BSDSpec/Three89/Three89.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/BirchSwinnertonDyer/Three89Comparator.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/README.md
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-twists-and-the-equivariant-Birch-and-Swinnerton-Dyer-conjecture-December-25-2026/README.md
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/build/main.tex
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/OAI/NumberTheory/EllipticCurve/BSD/MinimalEquation.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/lean/ComparatorChallenges/FCStrongBSD.lean
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/history.md
- https://github.com/openai/math/pull/11
- https://raw.githubusercontent.com/openai/math/0364b3e06d1c3b91010358658966a9ae79491f15/README.md
- Definitions and background
- https://encyclopediaofmath.org/wiki/Principal_homogeneous_space
- https://encyclopediaofmath.org/wiki/Hasse_principle
- https://encyclopediaofmath.org/wiki/Diophantine_geometry
- https://mathworld.wolfram.com/TrivialGroup.html
- https://www.lmfdb.org/knowledge/show/ec.q.regulator
- https://en.wikipedia.org/wiki/Gram_matrix
- https://www.lmfdb.org/knowledge/show/ec.q.torsion_subgroup
- https://www.lmfdb.org/knowledge/show/ec.reduction_type
- https://www.lmfdb.org/knowledge/show/ec.twists
- https://arxiv.org/html/2311.02718v2
- https://encyclopediaofmath.org/wiki/Abelian_variety
- https://mathworld.wolfram.com/HolomorphicFunction.html
- https://www.lmfdb.org/knowledge/show/nf
- https://www.lmfdb.org/knowledge/show/ag.abelian_surface
- https://mathworld.wolfram.com/GroupDirectProduct.html
- https://www.lmfdb.org/knowledge/show/ec.q.lmfdb_label
- https://www.lmfdb.org/knowledge/show/ec.conductor

## Disclosure

Synthetic hosts & AI voices. The maths pictures are computed and drawn by code.
