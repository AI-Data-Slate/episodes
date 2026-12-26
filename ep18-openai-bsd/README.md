# EP18: OpenAI's BSD Proof, Explained: The $1M Math Problem

Video: https://youtu.be/x8u-UQH62sI

OpenAI says it has proved the BSD conjecture, a $1M math problem. What BSD says, in pictures: rank, the landing at s = 1, weak vs. strong, and the new math.

Published: 2026-12-25

[Timestamped transcript](transcript.md) · [Lab](lab/) · [All videos](../)

## Chapters

- `00:00` The 1,000-Year-Old Question BSD Settles
- `01:14` Points Make Points: What Rank Counts
- `02:51` Count on a Clock
- `04:46` What the BSD Conjecture Says
- `06:06` Weak vs. Strong BSD
- `08:12` How the Proof Works: Two Arguments That Meet
- `09:13` What the Heck Is Arithmetic Tensor Geometry?
- `11:21` Is It Proved? Checked Is Not Understood
- `12:58` Two Eggs

## Summary

BSD is short for Birch and Swinnerton-Dyer. It links the fraction points on an elliptic curve to one function built from remainders, and it settles a question about triangles that is a thousand years old.

What you will see:

- What rank counts, and how two men and a computer found the pattern around 1960
- The landing at s = 1: the higher the rank, the flatter
- Weak BSD (how flat) vs. strong BSD (how steep), and the ghost called Sha
- Arithmetic tensor geometry, OpenAI's new method: a grid, a purse and a ruler
- What 48 machine checks do and do not tell us
- Two eggs that say which triangles exist

This new cut replaces our first BSD episode (December 25, 2026), which was misleading on two points:

- It left the impression that OpenAI reports the full BSD formula only over function fields. OpenAI also reports it over the rationals at rank zero and one.
- It quoted Clay's president saying "We haven't decided" as if it were about BSD. He was talking about the Riemann hypothesis prize.

Status on December 25, 2026: machine-checked, not yet refereed. Clay lists BSD as active, and nobody has been paid.

Reading the transcript without the pictures? The voices leave out three conditions:

- **Triangles and points:** the trade back to a triangle works for every fraction point on the curve except those with y = 0.
- **The clocks:** the curve being counted is y² + y = x³ − x, called 37.a1, and not the one from the area-five triangle. Hasse's limit and the product of the counts are for primes where the curve does not break down. For this curve, that is every prime except 37.
- **The two eggs:** whole numbers include zero and the negative ones here, and this pair is for odd areas with no square factor. Take square factors out first: area 4 is the same question as area 1. Even areas have a pair of their own.

## Sources

- OpenAI, BSD paper: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex
- OpenAI, README: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md
- OpenAI, Lean statement: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/lean/ComparatorChallenges/BSD.lean
- OpenAI, arithmetic tensor geometry: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex
- OpenAI, simultaneous comparison: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex
- Andrew Sutherland, MIT, checks: https://math.mit.edu/~drew/openai-bsd/
- Andrew Wiles, official problem: https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf
- Clay, list of problems: https://www.claymath.org/millennium-problems/
- Clay, statement of December 23: https://www.claymath.org/news/millennium-prize-problems-update-2/
- Clay, rules: https://www.claymath.org/millennium-problems/rules/
- Quanta: https://www.quantamagazine.org/updates/transformation/openai-claims-another-millennium-prize-problem/
- Scientific American: https://www.scientificamerican.com/article/openai-solves-million-dollar-math-problem-the-birch-and-swinnerton-dyer-conjecture/
- MathOverflow, what the heck is it: https://mathoverflow.net/questions/519908/what-the-heck-is-arithmetic-tensor-geometry
- Keith Conrad, triangles and Tunnell's test: https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf
- Andrej Dujella, rank records: https://web.math.pmf.unizg.hr/~duje/tors/rankhist.html
- BBC, Clay's president: https://www.bbc.co.uk/news/articles/c6wy0pe2g1jdo

## Disclosure

Synthetic hosts & AI voices. The maths pictures are computed and drawn by code ([slate-beam](https://github.com/AI-Data-Slate/slate-beam)). Public records checked on December 25, 2026. This is not a review of the proof itself.
