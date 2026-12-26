# The 1960s Computer Behind the $1M BSD Conjecture

Video: https://youtube.com/shorts/YRiKWSyfW3A

The BSD conjecture started with counting. In the early 1960s a Cambridge computer counted points on elliptic curves, and the totals climbed with the rank.

Published: 2026-12-26

[Timestamped transcript](transcript.md) · [All videos](../../)

## Summary

Points make points, rank counts the directions they run in, and a clock with five hours turns an endless search into a short count. Bryan Birch and Peter Swinnerton-Dyer saw the pattern in those counts.

The points and the clock use the curve 37.a1, y² + y = x³ − x. The slopes are for four example curves of rank 0 to 3 and primes to 200,000: 0.0, 1.1, 2.2 and 3.2. Four examples are evidence, not a proof.

Status on December 26, 2026: OpenAI says it has proved the rank statement, which is about the landing: how flat it is always equals the rank. All 8 machine checks of it passed, and people are still reading the proof. The climbing totals are what the computer saw, and the checks are not about them.

Reading the transcript without the pictures? The voice leaves out four things:

- **Points make points:** when the line through two points is vertical, the third point is the one at infinity.
- **The clocks:** the curve being counted is y² + y = x³ − x, called 37.a1. The product of the counts leaves out the few primes where a curve breaks down. For this curve that is only 37.
- **The slopes:** 0.0, 1.1, 2.2 and 3.2, measured on four example curves, 32.a3, 37.a1, 389.a1 and 5077.a1. Up is the log of the product, across is the log of the log of the prime, and the slope is that of the least-squares line through about 460 primes from 11 to 200,000, spread evenly on a log scale. Start at prime 1,000 and you get −0.1, 1.1, 2.0 and 3.0. [The calculation](../../ep18-openai-bsd/lab/climb.py) and [the points of the chart](../../ep18-openai-bsd/lab/climb.json) are in the lab.
- **Seen or proved:** the climb is what the computer saw. What OpenAI says it has proved, and what machines have checked, is the landing: how flat it is at the special point is exactly the rank. The climb for every curve was the first version of the conjecture, and it says more: it would also give the Riemann hypothesis for the curve. The way back, from those two to the climb, is known only up to a small set of exceptions ([Sheth, 2025](https://doi.org/10.1093/imrn/rnaf214)).

## Related

- [EP18: OpenAI's BSD Proof, Explained: The $1M Math Problem](../../ep18-openai-bsd/), and [its lab](../../ep18-openai-bsd/lab/): small programs that recompute the numbers in the pictures, the climb and the landing included.

## Sources

- Andrew Wiles, official problem: https://www.claymath.org/wp-content/uploads/2022/05/birchswin.pdf
- Clay's list, BSD still active: https://www.claymath.org/millennium-problems/
- The curve: https://www.lmfdb.org/EllipticCurve/Q/37/a/1
- Machine checks: https://math.mit.edu/~drew/openai-bsd/

## Disclosure

Synthetic hosts & AI voices. The maths pictures are computed and drawn by code.
