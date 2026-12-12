# AI Data Slate: episodes

Transcripts, sources, and reproducible code examples from [AI Data Slate](https://www.youtube.com/@AIDataSlate) episodes.
One folder per episode. Each folder has a README with chapters/sources and a full timestamped transcript (`transcript.md`), plus runnable code where applicable.

| Folder | Episode | Video | Contents |
|---|---|---|---|
| [`ep01-ternary-bonsai/`](ep01-ternary-bonsai/) | EP01: Bonsai 2.5 on an RTX 3080? 27B Ternary Tested vs Inkling & Qwen | [YouTube](https://youtu.be/JnkBDJFLqNc) | transcript |
| [`ep02-unsalted-hash-leak/`](ep02-unsalted-hash-leak/) | EP02: Did Anthropic Break Encryption? No. Quantum Lattices & the Unsalted Hash Leak | [YouTube](https://youtu.be/WInfu3jWTUs) | runnable + transcript |
| [`ep03-riemann-hypothesis/`](ep03-riemann-hypothesis/) | EP03: Did AI Prove the Riemann Hypothesis? The Einstein Test | [YouTube](https://youtu.be/VY23E3ouSck) | transcript |
| [`ep04-anthropic-model-delay/`](ep04-anthropic-model-delay/) | EP04: Anthropic Delays Its Next Model. Here's What It Proposes | [YouTube](https://youtu.be/2Gap-bwwR7c) | transcript |
| [`ep06-ai-slop-factories/`](ep06-ai-slop-factories/) | EP06: AI Slop Factories: Are You Paying for Their Tokens? | [YouTube](https://youtu.be/FEvX1bsebmI) | transcript |
| [`ep07-chrome-2027-encryption-cutoff/`](ep07-chrome-2027-encryption-cutoff/) | EP07: Chrome's Ides of March 2027 Encryption Cutoff. Is RSA Safe? | [YouTube](https://youtu.be/44RK18QI2u8) | transcript (see also cracking-rsa/) |
| [`ep08-abc-conjecture-lean/`](ep08-abc-conjecture-lean/) | EP08: Claude's abc Conjecture & Lean Proofs? We Compiled Them | [YouTube](https://youtu.be/tiCQupbeyxQ) | transcript |
| [`ep09-ban-math/`](ep09-ban-math/) | EP09: Anthropic Banned Breaking Encryption. Is Math Included? | [YouTube](https://youtu.be/4xIk8BomUD4) | lab + transcript |
| [`ep11-gaberil-secret-language/`](ep11-gaberil-secret-language/) | EP11: Gaberil: Can a Linguist Read Anthropic's Secret Language? | [YouTube](https://youtu.be/zfp0p5j51wc), [Dr. Z Short](https://youtube.com/shorts/NhzgYcAnf3s) | transcript + sources |
| [`cracking-rsa/`](cracking-rsa/) | Cracking RSA: Home CPU vs Colab GPU Credits (Field Slate 07 & COOKED 101 #04) | [Field Slate 07](https://youtube.com/shorts/3n5n9FEydio), [COOKED 101 #04](https://youtube.com/shorts/f_2OajrK-w4) | runnable |

*Note: EP05 and EP10 were not released.*

## Website

The episode archive is published at [ai-data-slate.github.io](https://ai-data-slate.github.io/) by [`AI-Data-Slate/ai-data-slate.github.io`](https://github.com/AI-Data-Slate/ai-data-slate.github.io). Nothing to do here beyond pushing: a new `epNN-*` folder with a `README.md` containing `Video: https://youtu.be/<id>` and a `transcript.md` on `main` triggers a site rebuild (via `repository_dispatch` if `SITE_DISPATCH_TOKEN` is configured; otherwise the site's daily 06:17 UTC build picks it up). The generated post carries the embed, chapters, sources, lab links and the full transcript automatically.

## Conventions

- Every episode folder includes at least a `README.md` and a full timestamped `transcript.md` generated from the episode's caption track.
- Code examples are small, self-contained and runnable. Python examples use the standard library unless the folder README says otherwise.
- Nothing here needs our lab: no private hosts, addresses, tokens or keys. Anything environment-specific is a placeholder you set yourself.
- Outputs shown in a README are real outputs from running the code in that folder.
