# OpenAI's BSD Proof and a 1,000-Year-Old Puzzle

Video: https://youtube.com/shorts/4h8E0eVenVU

If OpenAI's BSD proof holds, it settles a 1,000-year-old puzzle: which areas can a right triangle with fraction sides have? Two eggs give the answer, even for 157.

Published: 2026-12-26

[Timestamped transcript](transcript.md) · [All videos](../../)

## Summary

Jerrold Tunnell's test (1983): for an odd area with no square factor, count the whole-number points on two egg-shaped shells. If the first count is not exactly twice the second, there is no such triangle. Tunnell proved that. If it is exactly twice, the triangle exists as long as weak BSD is true, and OpenAI says that is proved now.

Reading the transcript without the pictures? These details are only on screen:

- **The two eggs:** 2x² + y² + 8z² = n and 2x² + y² + 32z² = n, where n is the area. Whole numbers include zero and the negative ones, and both eggs change their size with n.
- **Which areas:** odd ones with no square factor. Even areas have a pair of their own: these two would say no to 6, although the 3-4-5 triangle has area 6.
- **Yes and no:** every "no" is proved. A "yes" needs weak BSD, unless somebody finds the triangle itself, as for 5 and 157.

## Related

- [EP18: OpenAI's BSD Proof, Explained: The $1M Math Problem](../../ep18-openai-bsd/), and [its lab](../../ep18-openai-bsd/lab/): small programs that recompute the numbers in the pictures, the triangle with area 157 included.

## Sources

- Keith Conrad, the congruent number problem: https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf
- OpenAI's BSD paper, Corollary 16.7: https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/build/main.tex
- Machine checks of weak BSD: https://math.mit.edu/~drew/openai-bsd/

## Disclosure

Synthetic hosts & AI voices. The maths pictures are computed and drawn by code.
