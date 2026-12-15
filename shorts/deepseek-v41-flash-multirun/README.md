# DeepSeek V4.1 Flash Tested: 13 Cents Beats Astra?

Video: https://youtube.com/shorts/YHphV8eYc6c

DeepSeek-V4.1-Flash-1214 passed 9 of 9 across 3 isolated trials (median 11.2 min, $0.126 off-peak per 3-repo sweep)—2.5x faster than GPT-6.3 Astra (n=1) and 5.1x cheaper than DeepSeek-V4-Pro (n=1).

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../../)

## Validated n=3 benchmark summary

Measured across 3 isolated leak-free coding repositories (`BC-02` Python, `AU-01` Python, `RT-01` Rust; detached base-commit worktrees with zero git refs and unreachable fixes, 20-minute wall cap, 60-turn cap, exact model verified with zero fallback; costs computed on official DeepSeek Direct tariffs: Flash `$0.003` cache hit / `$0.15` uncached in / `$0.60` out per 1M off-peak, peak 2x):

- **DeepSeek-V4.1-Flash-1214 (`n=3`, 9 cards):** 9 of 9 passed (3/3 sweeps: `BC-02` 3/3, `AU-01` 3/3, `RT-01` 3/3). Sweep wall median `11.2 min` (`672.6 s`, range `10.8–12.8 min`), off-peak sweep cost median `$0.126` (range `$0.109–$0.209`; peak median `$0.252`; per-card median `4.4¢` off-peak), median `66` API calls (range `66–105`), `114` tools (range `107–140`), `1.73` median tools/call (range `1.02–2.12`, max batch `10`), `90.0%` median cache hit.
- **DeepSeek-V4.1-Flash-1017 (`n=3`, 9 cards):** 8 of 9 passed (2/3 sweeps: `BC-02` 3/3, `AU-01` 3/3, `RT-01` 2/3). Sweep wall median `15.9 min` (`956.5 s`, range `15.3–19.2 min`), off-peak sweep cost median `$0.133` (range `$0.133–$0.174`; peak median `$0.267`), median `125` API calls (range `121–135`), `184` tools (range `166–186`), `1.36` median tools/call (range `1.33–1.54`, max batch `5`), `94.6%` median cache hit.
- **1214 vs 1017 medians:** `47%` fewer API calls (`66` vs `125`) and `30%` lower wall time (`11.2 min` vs `15.9 min`).
- **`RT-01` Rust borderline confirmed on Flash-1017:** acceptance tests passed `3/3` trials, yet API calls hit `60` (T1 `rc=1` cap hit polishing docstring), `60` (T2 `rc=0`), and `54` (T3 `rc=0`). Flash-1214 cleared `RT-01` `3/3` in median `27` API calls (range `26–57`) and median `347.3 s`.
- **Single-run (`n=1`) competitor baselines on the same 3 repos:** DeepSeek-V4-Pro `3/3` in `38.3 min`, `126` calls, `$0.640` off-peak (`$1.280` peak; `5.1x` Flash-1214 median cost, `3.4x` slower); GPT-6.3 Astra `3/3` in `28.1 min` (`2.5x` slower); Gemini 4 Neon `3/3` in `37.5 min`; local Qwen4-35B-A3B `3/3` in `55.1 min`.

## Caveats

- Flash-1214 and Flash-1017 ran `n=3` (9 cards each); V4-Pro, Astra, Neon, and local Qwen4 baselines are single runs (`n=1`, variance unmeasured).
- Peak DeepSeek Direct hours double every Flash and Pro cost listed above.
- Rolling alias `deepseek-flash` emitted `reasoning_content` (`39` chars) in Stage 0 smoke tests where pinned `deepseek-v4.1-flash-1214` emitted zero; zero HTTP 400 continuation errors were observed. Pin dated snapshot IDs in production harnesses.
- Vendor Terminal-Bench and OSWorld claims were not re-run here.

## Sources

- api-docs.deepseek.com (DeepSeek Direct pricing): https://api-docs.deepseek.com/quick_start/pricing
- github.com (Hermes Agent): https://github.com/NousResearch/hermes-agent
