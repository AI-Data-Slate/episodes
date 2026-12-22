# Claude Sonnet 5.6: Same Price as 5.5, Twice the Cost?

Video: https://youtube.com/shorts/9TSQpoY1WjM

Published: 2026-12-21

Claude Sonnet 5.6 has the same list price as 5.5. On 12 matched coding tasks, its estimated API-equivalent cost came out at 1.92 to 2.25 times as much, depending on how cache writes are priced. Both versions solved all 12.

[Timestamped transcript](transcript.md) · [All videos](../../)

## Results

34 isolated bug-fix runs in Go, Python and TypeScript, through Claude Code CLI 2.1.352 at medium effort, with no fallback model.

| | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 | Opus 5.5 |
|---|---|---|---|---|
| Matched tasks | 12 | 12 | 5 hard | 5 hard |
| Solved | 12/12 | 12/12 | 5/5 | 5/5 |
| Followed the "do not modify existing tests" rule | 10/12 | 12/12 | 4/5 | 4/5 |
| Est. cost, 1-hour cache writes | $2.28 | $1.01 | $2.31 | $1.29 |
| Est. cost, 5-minute cache writes | $1.63 | $0.74 | $1.61 | $0.99 |
| Est. cost, cache writes at the read rate | $0.60 | $0.31 | $0.48 | $0.52 |

- **Why it costs more:** both 5.6 models wrote about 2.39 times as many cache tokens. On Sonnet that was 430 thousand against 180 thousand.
- **Opus is a mixed result:** it cost more at normal cache-write prices and 8% less with writes at the read rate. It also halved its API calls (26 against 54) and took 24% less total time.
- **The rule breaks were additions:** the models appended extra tests to existing files. None deleted or weakened a test.
- **Anthropic's own figure:** around 10% more for Sonnet 5.6 at default levels in Claude Code (vendor-reported).

## Caveats

- One run per task per model, medium effort only.
- These were subscription runs. The costs are estimates from logged token counts, not invoices.
- The cache tiers reprice the same logged tokens. They are not separate runs.

## Sources

- Anthropic launch post: https://www.anthropic.com/news/claude-opus-5-6
- Anthropic Models Overview: https://platform.claude.com/docs/en/about-claude/models/overview
- Anthropic Safeguards post: https://www.anthropic.com/news/expanding-safeguards-ai-research
- Live OpenRouter catalog: https://openrouter.ai/api/v1/models
- MindStudio (Dec 8 pre-launch report): https://www.mindstudio.ai/blog/claude-opus-sonnet-5-6-stealth-upgrade

## Disclosure

The script is AI-written and the voices are AI-synthesized. Adept Ferrum Vox and the cyber-skull Os Capitis IX are original synthetic characters. Non-monetized archivist record.
