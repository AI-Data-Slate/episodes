# EP18: Did OpenAI Solve BSD? Weak Rank vs. Full Formula

Video: https://youtu.be/nTGqxtSpgEo

OpenAI's weak BSD result matches Clay's rank question, not the full formula. MIT's Sutherland reports 48 passing Lean checks; Clay's 2-year rule stands.

Published: 2026-12-25

[Timestamped transcript](transcript.md) · [All videos](../)

## Chapters

- `00:00` Headline vs. OpenAI's Papers
- `01:26` The 1960s Elliptic Curve Clue
- `03:51` Modular Clocks & Hasse's Bound
- `05:25` Weak vs. Full BSD & Lean Scope
- `07:43` Inside the Proof & 48 MIT Checks
- `11:09` Kernels, Custom Defs & Clay Rules

## Summary

We open the December 19-24, 2026 record (openai/math commit 25d68c071b48), check three curves, and draw the line between a green kernel and understanding:
- Cold open: Scientific American headline vs. OpenAI's 'raw research data' README & PR #10
- 1960s clue: LMFDB 32.a3 (Cremona 32a2), 37.a1, 389.a1 partial products through p ≤ 97
- Hasse bound check: catching impossible counts (p=5→12, p=7→17, p=11→24, p=13→30) in an AI clip
- Weak vs. full BSD over Q, Wiles's Clay PDF, and Lean vs. paper-only scope (lean/docs/386.md)
- Two-way sketch and 48 MIT checks (rerun Dec 24); McCarthy build and Eto note; reactions (Quanta, Stein, MO); NSA Dec 2
- Trust boundary: custom defs, Clay moves BSD to 'Active' (Dec 23), Clay 2018 Rules (2-yr wait)

## Sources

- OpenAI (openai/math history.md) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/history.md
- GitHub (openai/math PR #10) (2026-12-20): https://github.com/openai/math/pull/10
- Andrew Sutherland, MIT (2026-12-20): https://math.mit.edu/~drew/openai-bsd/
- Dan Roberts (@danintheory), OpenAI (2026-12-20): https://x.com/danintheory/status/2134458685774876774
- Sam Altman (@sama), OpenAI (2026-12-20): https://x.com/sama/status/2134459705598894566
- Scientific American (Joseph Howlett) (2026-12-20): https://www.scientificamerican.com/article/openai-solves-million-dollar-math-problem-the-birch-and-swinnerton-dyer-conjecture/
- OpenAI (openai/math README.md) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/README.md
- OpenAI BSD preprint (build/main.tex §1) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex
- Clay Mathematics Institute (2026-12-20): https://www.claymath.org/millennium/birch-and-swinnerton-dyer-conjecture/
- Manjul Bhargava, Christopher Skinner, Wei Zhang (arXiv:1407.1826v2) (2014-07-17): https://arxiv.org/abs/1407.1826v2
- LMFDB (32.a3 / Cremona 32a2) (2026-12-20): https://www.lmfdb.org/EllipticCurve/Q/32/a/3
- LMFDB (32.a4 / Cremona 32a1) (2026-12-20): https://www.lmfdb.org/EllipticCurve/Q/32/a/4
- LMFDB (37.a1 / Cremona 37a1) (2026-12-20): https://www.lmfdb.org/EllipticCurve/Q/37/a/1
- LMFDB (389.a1 / Cremona 389a1) (2026-12-20): https://www.lmfdb.org/EllipticCurve/Q/389/a/1
- OpenAI (weak BSD preprint README) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md
- OpenAI (lean/docs/386.md) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/docs/386.md
- OpenAI (Elliptic RH preprint README) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/README.md
- OpenAI (Sha finiteness preprint README) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md
- OpenAI (ComparatorChallenges/BSD.lean) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/BSD.lean
- OpenAI (ComparatorChallenges/FunctionFieldBSD.lean) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/FunctionFieldBSD.lean
- OpenAI (ComparatorChallenges/TateDivisorsSurface.lean) (2026-12-19): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/TateDivisorsSurface.lean
- Startup Fortune (Judith Murphy) (2026-12-20): https://startupfortune.com/openai-says-its-model-proved-the-bsd-rank-conjecture-and-no-one-has-checked-it-yet/
- William Stein (williamstein on Hacker News, comment 50973560) (2026-12-20): https://news.ycombinator.com/item?id=50973560
- National Security Agency (Press Release) (2026-12-02): https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- Clay Mathematics Institute (2026-12-24): https://www.claymath.org/millennium-problems/
- Clay Mathematics Institute (Internet Archive copy, 19:43 UTC) (2026-12-23): https://web.archive.org/web/20261223194339/https://www.claymath.org/millennium-problems/
- Clay Mathematics Institute (Internet Archive copy, 03:44 UTC) (2026-12-23): https://web.archive.org/web/20261223034448/https://www.claymath.org/millennium-problems/
- Clay Mathematics Institute (2026-12-23): https://www.claymath.org/news/millennium-prize-problems-update-2/
- Clay Mathematics Institute (Rules) (2018-09-26): https://www.claymath.org/millennium-problems/rules/
- Clay Mathematics Institute (2026-12-02): https://www.claymath.org/news/podcast-interview-what-next-for-the-millennium-prizes/
- The Verge (Robert Hart) (2026-12-20): https://www.theverge.com/ai-artificial-intelligence/1059950/openai-solves-another-millennium-prize-mathematics-problem
- BBC News (quoting Martin Bridson, CMI President) (2026-12-02): https://www.bbc.co.uk/news/articles/c6wy0pe2g1jdo
- OpenAI (openai/math commits) (2026-12-24): https://github.com/openai/math/commits/main
- OpenAI (openai/math commit 25d68c0) (2026-12-20): https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2
- The Decoder (Manuel Uth) (2026-12-24): https://the-decoder.com/mathematicians-call-for-boycott-of-anthropic-researcher-over-millions-spent-on-supposedly-historic-proofs-they-dismiss-as-leanslop/
- MathDB (2026-12-24): https://mathdb.com/p/m2cceec934a6/birch-and-swinnerton-dyer-conjecture
- Quanta Magazine (Konstantin Kakaes) (2026-12-21): https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/
- Darij Grinberg (MathOverflow #519908) (2026-12-22): https://mathoverflow.net/questions/519908/what-the-heck-is-arithmetic-tensor-geometry
- Nikita Lvov quoting Andrew Wiles (MathOverflow #519889) (2026-12-21): https://mathoverflow.net/questions/519889/bsd-and-finding-a-basis-for-rational-solutions-on-an-elliptic-curve
- Alvaro Lozano-Robledo (YouTube) (2026-12-21): https://www.youtube.com/watch?v=gk1-Lct4caw
- Jack McCarthy (2026-12-20): https://jackmccarthy.org/bsd-check
- Tokuhiro Eto (Hexagon 2612.05339v1) (2026-12-21): https://hexagonmath.org/2612.05339v1
- DSHCorrectover (google-deepmind/formal-conjectures #11108) (2026-12-22): https://github.com/google-deepmind/formal-conjectures/issues/11108
- David Bryant and Paul Tupper (arXiv:2612.34058v1) (2026-12-21): https://arxiv.org/abs/2612.34058v1

## Disclosure

Synthetic hosts & AI voices. Dated public-record review (December 19–24, 2026, rechecked December 25, 2026); distinguishes formal proof-kernel acceptance from human semantic review. Not a declaration of a Clay award, community consensus, a cryptographic break, or universal safety of cryptography.
