# DeepSeek V4.1 Flash: Same Model, 2.4x Cost by Harness

Video: https://youtube.com/shorts/dY5eec03Us8

On the exact same model (`deepseek/deepseek-v4.1-flash-1214`) across 3 isolated repos, the coding harness alone swung wall time 2.7x (`11.2` to `30.3 min`) and off-peak cost 2.4x (`$0.126` median to `$0.303`).

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../../)

## 4-harness shootout summary

All 4 harnesses ran the exact same model (`deepseek/deepseek-v4.1-flash-1214`, zero fallback) on the same 3 isolated coding repos (`BC-02`, `AU-01`, `RT-01`, `1200 s` wall cap; official DeepSeek Direct off-peak tariffs `$0.003` cache hit / `$0.15` uncached in / `$0.60` out per 1M, peak 2x):

- **Arm A — Stock Hermes (`n=3`, 9 cards):** `9/9` passed (`3/3` sweeps: `BC-02` 3/3, `AU-01` 3/3, `RT-01` 3/3). Sweep wall median `11.2 min` (`672.6 s`, range `10.8–12.8 min`), off-peak median `$0.126` (range `$0.109–$0.209`; peak median `$0.252`; per-card median `4.4¢`), median `66` API calls (range `66–105`), `114` tools (range `107–140`), `1.73` tools/call (range `1.02–2.12`, max batch `10`), `90.0%` median cache hit.
- **Arm B — Full-Parallel Hermes (`n=3`, 9 cards; `HERMES_MAX_TOOL_WORKERS=24`, `HERMES_PARALLEL_TERMINAL=readonly`):** `8/9` passed (`2/3` sweeps: `BC-02` 2/3, `AU-01` 3/3, `RT-01` 3/3; T3 `BC-02` exited `agent_rc=0` in `183.5 s` yet missed the CI floor-proof check). Sweep wall median `13.5 min` (`809.1 s`, range `11.3–14.9 min`), off-peak median `$0.167` (range `$0.135–$0.213`; peak median `$0.335`; per-card median `5.7¢`), median `74` API calls (range `72–103`), `98` tools (range `80–164`), `1.36` tools/call (range `1.08–1.59`, max batch `7`), `86.3%` median cache hit.
- **Stock vs Full-Parallel statistics (`n=3` exact permutation tests):** ranges overlap on every sweep metric (wall ratio `1.20x`, `p=0.20`; cost ratio `1.33x`, `p=0.50`; API calls `p=0.60`; tools `p=0.80`; `AU-01` wall `p=0.10` with Arm B `184–237 s` vs Arm A `111–172 s`). Across `53` logged concurrent tool batches on Arm B (T1 `23`, T2 `22`, T3 `8`), `0 of 53` included a shell call, so cargo/pytest builds remained serial.
- **Claude Code (`n=1`, `--max-turns 60`):** `3/3` in `21.8 min` (`1.9x` Stock median), `99` calls, `177` tools (`1.79`/call, max batch `5`), `95.3%` cache hit, `261k` output tokens, `$0.230` off-peak (`7.7¢`/task, `$0.460` peak; `1.8x` Stock median).
- **DeepSeek CLI `dsh` (`n=1`, `maxParallelToolCalls=20`):** `3/3` in `30.3 min` (`2.7x` Stock median; wall includes startup), `174` calls, `228` tools (`1.31`/call, max batch `3`), `98.0%` cache hit, `316k` output tokens, `$0.303` off-peak (`10.1¢`/task, `$0.606` peak; `2.4x` Stock median)—high output tokens dominated total spend despite `98.0%` prompt caching.

## Caveats

- Hermes Stock and Full-Parallel ran `n=3` (9 cards each); Claude Code and `dsh` are single runs (`n=1`, variance unmeasured).
- Peak DeepSeek Direct hours double every cost listed above.
- Arm B tested `readonly` parallel shell mode (`0/53` batches triggered it); aggressive `all`-mode parallel shell execution was not tested.

## Sources

- api-docs.deepseek.com (DeepSeek Direct pricing): https://api-docs.deepseek.com/quick_start/pricing
- github.com (Hermes Agent): https://github.com/NousResearch/hermes-agent
- github.com (Claude Code): https://github.com/anthropics/claude-code
