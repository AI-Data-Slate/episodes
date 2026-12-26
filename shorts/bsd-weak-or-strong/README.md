# OpenAI's BSD Proof: Weak or Strong?

Video: https://youtube.com/shorts/Zw7E-7GtD2I

OpenAI says it has proved weak BSD. Weak says how flat the function lands, strong also says how steep, and the $1 million prize is for the weak one.

Published: 2026-12-26

[Timestamped transcript](transcript.md) · [All videos](../../)

## Summary

The curve is 389.a1, rank two. Both sides of the strong formula come to 0.75931650028842677023 if its Sha is trivial, which is assumed here, not proved.

Reading the transcript without the pictures? These details are only on screen:

- **The curve:** y² + y = x³ + x² − 2x, called 389.a1.
- **The five pieces:** loops 4.98042512, spacing 0.15246018, a correction of 1, one point that only goes round in circles (the one at infinity), and Sha = 1. Multiply them with [all their digits](../../ep18-openai-bsd/lab/formula.json), divide by the number of circling points squared, and you get 0.75931650. Sha = 1 means that there are no ghosts, and here it is assumed, not proved.
- **The ghostly equation:** 3x³ + 4y³ + 5z³ = 0, with x, y and z not all zero. It is Ernst Selmer's from 1951 and belongs to another curve.
- **Open in general:** this is about curves over the fractions. There, OpenAI also reports the full formula at rank zero and one, and it reports it over function fields.

## Related

- [EP18: OpenAI's BSD Proof, Explained: The $1M Math Problem](../../ep18-openai-bsd/), and [its lab](../../ep18-openai-bsd/lab/): small programs that recompute the numbers in the pictures, both sides of the strong formula included.

## Sources

- Andrew Wiles, official problem, page 2: https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf
- OpenAI's README ("undetermined in general"): https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md
- The curve: https://www.lmfdb.org/EllipticCurve/Q/389/a/1
- Machine checks: https://math.mit.edu/~drew/openai-bsd/

## Disclosure

Synthetic hosts & AI voices. The maths pictures are computed and drawn by code.
