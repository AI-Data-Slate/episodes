# Mistral 5 Nano vs DeepSeek: Cheaper Tokens, Bigger Bill?

Video: https://youtube.com/shorts/oSEmOT6EZIo

Published: 2026-12-21

Mistral 5 Nano lists cheaper input and output tokens than DeepSeek-V4.1-Flash-1214. In a small coding replay it also used more of them: at direct list prices, its modeled cost per passed task was 9.9¢, against 3.6¢ off-peak or 7.3¢ peak for DeepSeek.

[Timestamped transcript](transcript.md) · [All videos](../../)

## Results

Three hard coding tasks. The sample is too small to rank the models or call a tie.

| | Mistral 5 Nano | Mistral 5 Flash | DeepSeek-V4.1-Flash-1214 |
|---|---|---|---|
| Runs | 6 | 6 | 3 (earlier test) |
| Strict passes | 5/6 | 6/6 | 3/3 |
| Mean output tokens | 40.4 thousand | 28.5 thousand | 23.2 thousand |
| Mean API calls | 44.3 | 26.8 | 22.0 |
| Mean run time | 374 s | 477 s | 224 s |
| Modeled direct cost per strict pass | 9.9¢ | 10.2¢ | 3.6¢ off-peak, 7.3¢ peak |

- Nano's one miss hit the 60-turn cap. A further Rust rerun passed 3 of 4.
- OpenRouter's half-price Mistral preview brings the modeled cost down to 4.9¢ for Nano and 5.1¢ for Flash.

## Caveats

- The DeepSeek runs came from an earlier test. Their original per-run logs are not available, and the protocol match is unconfirmed.
- Costs are modeled from token counts, not invoices.
- Run times come from different dates and providers and are skewed by the Rust task.
- Nano hit HTTP 429 rate limits during the runs.
- Nano's 57.1 GB size is a weights-only estimate. We did not run it on a 64 GB machine.

## Sources

- https://mistral.ai/news/mistral-5/
- https://docs.mistral.ai/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/
- https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md
- https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/main/README.md
- https://openrouter.ai/mistralai/mistral-5-nano/llms.txt
- https://openrouter.ai/mistralai/mistral-5-nano
- https://openrouter.ai/mistralai/mistral-5-flash/llms.txt
- https://openrouter.ai/mistralai/mistral-5-flash
- https://api-docs.deepseek.com/news/news261214/
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214/raw/main/README.md
- https://api-docs.deepseek.com/quick_start/pricing.md

## Disclosure

The script is AI-written and the voices are AI-synthesized. Adept Ferrum Vox and the cyber-skull Os Capitis IX are original synthetic characters. Non-monetized archivist record.
