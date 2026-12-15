# Kimi K3.1 Free NIM vs Paid OpenRouter ($1.59) Bench

Video: https://youtube.com/shorts/nTlaZT4fCs0

Paid OpenRouter cut Kimi K3.1 Pro median latency 10x (45 s to 4.4 s) and lifted it from 0/3 on free NVIDIA NIM to 2/3 strict in 21.0 minutes for $1.59 metered—still 14.6x the off-peak cost of DeepSeek-V4.1-Flash-1214.

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../../)

## Benchmark summary

Measured on 3 isolated leak-free coding repositories (`BC-02`, `AU-01`, `RT-01`; 20-minute wall cap, 60-turn cap, detached HEAD with zero git history leak, exact model verified with zero fallback):

- **Paid OpenRouter Kimi K3.1 Pro (`moonshotai/kimi-k3.1-pro`):** passed 2 of 3 strict in 21.0 min for `$1.59` metered (`$0.53`/task average: `BC-02` PASS `$0.21` in 4.1 min, `AU-01` PASS `$0.25` in 2.4 min, `RT-01` FAIL strict `$1.13` in 14.5 min at 63 calls despite green tests). Across 227 upstream calls (5 runs + smoke, `$3.90` total metered): 0 upstream HTTP errors, 4.4 s median (`p50`) latency, 24.5 s `p95`, 158 s max, and 86.4% prompt cache hit.
- **Borderline `RT-01` multi-trial check (`n=3`):** because `RT-01` sat right on the 60-turn cap with passing acceptance tests, we ran 3 independent trials to separate cloud-provider variance from model capability. All 3 trials passed acceptance (3/3 green), 2/3 finished inside 60 turns (63, 59, 57 API calls), median wall time 14.9 min (range 14.5–16.0 min), median cost `$1.13` (range `$1.12–$1.18`). Primary strict scorecard stays 2/3.
- **Free NVIDIA NIM Kimi K3.1 Pro (`$0`):** 0 of 3 in 61.5 min across 27 API calls (45 s median latency, 199 s `p95`, 398 s max; 7x HTTP 429 and 10x HTTP 503 queue timeouts). `BC-02` acceptance was green in 8 calls when killed at the 20-minute wall cap; `RT-01` passed 5 of 7 probes in 11 calls.
- **Ling 3.2 Flash (`inclusionai/ling-3.2-flash`):** 2 of 3 in 43.1 min across 158 API calls for an estimated `$0.49` (`$0.16`/task at OpenRouter's `$0.30`/M input and `$0.90`/M output tariff); `RT-01` passed all 7 probes yet hit the 60-turn cap.
- **DeepSeek-V4.1-Flash-1214 baseline (same 3 repos):** 3 of 3 in 11.2 min across 66 API calls for `$0.11` (`$0.109`) off-peak Direct (`3.6` cents/task).
- **Parallel tool calling:** Paid Kimi averaged 1.59 tools per tool turn (330 tools across 208 tool turns, max batch 8); Free NIM hit 3.85 tools/call on short runs (104/27); DeepSeek Flash 1214 hit 2.12/call (140/66); Ling 3.2 Flash hit 0.77/call (122/158).

## Caveats

- Primary cards ran once (`n=1`); `RT-01` ran `n=3` to characterize turn-cap / provider variance.
- OpenRouter auto-routed 221 of 227 calls (97%) to Wafer plus 5 spillover providers on retries (DeepInfra, Fireworks, Inferact vLLM, InferenceNet, Morph); upstream provider choice can shift latency and cache hits.

## Sources

- openrouter.ai (Kimi K3.1 Pro): https://openrouter.ai/moonshotai/kimi-k3.1-pro
- openrouter.ai (Ling 3.2 Flash): https://openrouter.ai/inclusionai/ling-3.2-flash
- api-docs.deepseek.com (DeepSeek pricing): https://api-docs.deepseek.com/quick_start/pricing
