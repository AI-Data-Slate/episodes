# Gemini Helium vs Claude Sonnet 5.5: 32¢ or 43¢ per Fix?

Video: https://youtube.com/shorts/FLxaPKDNdC4

Published: 2026-12-21

Gemini Helium's per-token list price is 25% below Claude Sonnet 5.5's. In the same coding harness, it worked out at 32¢ per accepted patch against 43¢, counting failed runs. Helium had 9 of 9 patches accepted and Sonnet 7 of 9, a gap too small to be statistically significant at this sample size.

[Timestamped transcript](transcript.md) · [All videos](../../)

## Results

Nine paired runs across three bug-fix repositories, using Hermes Agent v1.0.7 over the paid OpenRouter API.

| | Gemini Helium | Claude Sonnet 5.5 |
|---|---|---|
| Accepted | 9/9 | 7/9 |
| List-price cost per accepted patch | 32¢ | 43¢ |
| Median run time | 353 s | 397 s |
| Faster run in the pair | 4/9 | 5/9 |
| Median final diff | 484 lines | 404 lines |

- **Acceptance:** two Sonnet CI jobs failed replay on a missing Python module. Both of its final replies said CI had not been run. Fisher exact p = 0.47.
- **Vague tickets:** on three ambiguous, ungraded tasks, Sonnet hedged more and cost about half as much ($0.55 against $1.03).
- **Google's speed claim:** up to twice as fast is measured against Hydrogen, which we did not test.

## Caveats

- Nine runs per model repeat only three repositories.
- The runs shared a host, so run times include other load.
- Costs are list-price estimates. Metered spend on the API key was $9.32 against a $7.46 list total for 24 runs, and it includes smoke tests and one discarded attempt.

## Sources

- Google Blog (Helium launch): https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
- Google Cloud Helium model: https://docs.cloud.google.com/gemini/platform/models/gemini/helium
- Google Cloud Helium guide: https://docs.cloud.google.com/gemini/platform/models/guides/gemini-helium
- Antigravity Helium post: https://antigravity.google/blog/gemini-helium-in-google-antigravity/
- Anthropic Sonnet 5.5: https://www.anthropic.com/claude-sonnet-5-5
- Claude Platform Sonnet 5.5: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- Claude Platform pricing: https://platform.claude.com/docs/en/about-claude/pricing

## Disclosure

The script is AI-written and the voices are AI-synthesized. Adept Ferrum Vox and the cyber-skull Os Capitis IX are original synthetic characters. Non-monetized archivist record.
