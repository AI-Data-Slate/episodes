# Amazon Ergo on 9 Real PRs: 8/9 and a Slow First Run

Video: https://youtube.com/shorts/wHfyQ2764tM

Amazon Ergo 1.0 (OpenRouter, Pareto Inference) passed 8 of 9 real merged-PR replays in Field Slate 05, logged 2026-12-05. Rust RT-01 and the AU-01 audit card both passed. The one miss was real: BC-02 left a stale uv.lock and its own check failed. No fallback model.

Published: 2026-12-05

[Timestamped transcript](transcript.md) · [All videos](../../)

## Related

- [GLM-5.4 on 9 Real PRs: 7/9, but 352K Output Tokens](../glm-54/)
- [MiniMax M4: 9/9 on Real Coding PRs (After We Crashed Our Own Server)](../minimax-m4/)

## Sources

- AI Data Slate benchmark, as documented in the [video description](https://youtube.com/shorts/wHfyQ2764tM). Nine merged-PR replays in 4,957 seconds. BC-02 left a stale lockfile. The two latency measurements used the same route; neither is a provider-wide estimate.
