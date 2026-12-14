# EP01: Bonsai 2.5 on an RTX 3080? 27B Ternary Tested vs Inkling & Qwen

Video: https://youtu.be/JnkBDJFLqNc

Testing PrismML's Ternary Bonsai 2.5 27B (1.76 bpw, 5.9 GB weights) on an RTX 3080 12GB at 32K context (10.8 GiB actual VRAM in use, 94 tok/s with MTP speculative decoding) and comparing it against Inkling 2 Mini and Qwen.

Published: 2026-11-30

## Files

- [`transcript.md`](transcript.md) — Full timestamped, speaker-labeled episode transcript.

## Chapters

- `00:00` 27B parameters on an RTX 3080?
- `01:40` What changed in Bonsai 2.5 (1.76 bpw ternary + MTP)
- `03:41` The 5.9 GB myth: real VRAM on RTX 3000-series cards
- `05:38` What it takes to run it, and three gotchas
- `07:27` Bonsai 2.5 vs Inkling 2 Mini vs Qwen
- `10:10` Verdict: who should run it

## Sources

- PrismML model card and quantizations: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- The RTX 3080 timings are AI Data Slate measurements, not vendor benchmarks.
