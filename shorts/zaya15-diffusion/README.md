# ZAYA1.5-8B Diffusion on RTX 3080: Fast, but Can It Code?

Video: https://youtube.com/shorts/w-jg7C_Yb8E

ZAYA1.5-8B-Diffusion Q4_K_M runs at 143 to 88 tok/s in upstream llama.cpp on a 12 GB RTX 3080, but only in standard autoregressive mode—and scored 0 of 3 on our isolated coding repos.

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../../)

## Local benchmark summary

- **Model & engine:** `Zyphra/ZAYA1.5-8B-Diffusion-GGUF` (`Q4_K_M`, 5.6 GB) on upstream `llama.cpp` release `b13304` (`zaya1` arch from PR #32071), NVIDIA RTX 3080 12 GB, `$0` local spend.
- **Decoding mode:** Standard autoregressive (AR) only—Zyphra's model card confirms diffusion / multi-token decoding is not yet supported in `llama.cpp`. Vendor B200 diffusion (~1,200 tok/s / 2.1x) and SWE-bench Verified (61.1%) claims were not tested here.
- **AR decode speed (thinking off, 64K f16 KV, ~7.4 GB model VRAM):** 143 tok/s at 2K (126 tok/s on 13-tok reply), 104 tok/s at 8K, 102–114 tok/s at 32K, and 88 tok/s at 62K.
- **Tool calls & reasoning continuation:** 5 of 5 single-tool probes passed with `reasoning_content` preserved and re-injected, 0 HTTP 400 errors.
- **Isolated coding repos (BC-02, AU-01, RT-01; 20 min / 60-turn cap, n=1):** 0 of 3 passed in 27.4 min total, burning 111K output tokens (550K input tokens) on always-on thinking and narrating tool intent instead of editing code. Matched 3 of 3 baselines on the same 3 repos: local Qwen4-35B-A3B (55.1 min), GPT-6.3 Astra (28.1 min), Gemini 4 Neon (37.5 min).

## Caveats

- Single run per task (`n=1`); baselines ran on different hosts and executors.
- An 8B Q4 quant is much smaller than the 35B-A3B local baseline; matched 60-turn and 20-minute caps may disadvantage a verbose always-on thinking model.
- Needle passphrase retrieval over repetitive filler is not a long-context reasoning test.

## Sources

- huggingface.co (model card): https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- huggingface.co (GGUF weights): https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion-GGUF
- github.com (`llama.cpp` zaya1 support PR #32071): https://github.com/ggml-org/llama.cpp/pull/32071
- github.com (`llama.cpp` release b13304): https://github.com/ggml-org/llama.cpp/releases/tag/b13304
