# Can GPT-6.3 Astra Read Lips? (5/120 vs 109/120 w/ Tools)

Video: https://youtube.com/shorts/sIgr6z3MELo

Can GPT-6.3 Astra really read lips from silent video? We ran a two-arm lab test on a 34-second, 120-word silent clip (API alone: 5–11/120 words right, 90.8–95.8% WER; Codex + RTX 3080 with three public lip-reading models: 109/120 combined, 10.8% WER). Unmonetised non-commercial lab test.

Published: 2026-12-26

[Timestamped transcript](transcript.md) · [All videos](../../)

## Chapters

- `00:00` Hook & context: Newsweek & Peter Gostev's blind test
- `00:10` Muted Cheeky Pint clip (can you read his lips?)
- `00:24` Arm 1: Astra alone over the API (5–11 of 120)
- `00:37` Arm 2: Astra in Codex + RTX 3080 (109 of 120)
- `00:51` Verbatim misses & original clip audio reveal
- `01:10` Caveats & Auto-AVSR mouth-crop score (91 of 120)
- `01:39` Muting your mic & closing joke

## Summary

METHOD & LIMITATIONS:

- Single exploratory clip, not a preregistered benchmark.
- OpenRouter Responses API video_read (high) only — ChatGPT web / hosted upload was not tested.
- Arm 2 recognized Sam Altman by face and the clip made news, so memory or context could help Astra's combined guess. None of the three specialist decoders produced the exact phrase "local inference."
- Auto-AVSR scored 91/120 (30.0% WER) from 88x88 mouth-crop input alone with no supplied speaker identity.
- Saved Codex CLI command log recorded zero web_search events and downloads only for packages, models, repos, and licences (no separate OS packet capture saved).
- Real-audio reveal plays original clip voice with level matched to hosts (+2.11 dB, 40 ms edge fades) and zero synthetic speaker voice or imitation.

CLIP CREDIT
Clip: "Why Sam Altman is against a single superintelligence", Cheeky Pint (John Collison), published 29 Oct 2026, from 29:11.
https://www.youtube.com/watch?v=iMsUcCYNKqY&t=1751s
Short excerpt used for commentary and a lip-reading test. All rights remain with the original owners.

MODELS & LICENCES (unmonetised non-commercial channel):

- Auto-AVSR (Ma et al.) — Apache 2.0 code; RecoVox checkpoint tagged Apache 2.0 (dataset terms caution): https://raw.githubusercontent.com/mpc001/auto_avsr/main/LICENSE
- Meta AV-HuBERT Large + Self-Training — non-commercial research purposes only: https://raw.githubusercontent.com/facebookresearch/av_hubert/main/LICENSE
- Meta AV-HuBERT MuAViC English (audio zeroed) — CC BY-NC 4.0 (base AV-HuBERT non-commercial): https://raw.githubusercontent.com/facebookresearch/muavic/main/LICENSE
- Google MediaPipe Face Mesh v0.10.21 — Apache 2.0: https://raw.githubusercontent.com/google-ai-edge/mediapipe/v0.10.21/LICENSE

## Sources

- Cheeky Pint Substack transcript (2026-10-29): https://cheekypint.substack.com/p/why-sam-altman-is-against-a-single
- Cheeky Pint Transistor ep. 39 transcript (2026-10-29): https://cheekypint.transistor.fm/39/transcript
- OpenAI, Introducing GPT-6.3 Astra (2026-12-11): https://openai.com/index/introducing-gpt-6-3-astra/
- OpenAI API Changelog (2026-12-11): https://developers.openai.com/api/docs/changelog.md
- OpenAI GPT-6.3 Astra model docs (2026-12-11): https://developers.openai.com/api/docs/models/gpt-6.3-astra.md
- Newsweek (2026-12-18): https://www.newsweek.com/ai-lip-reading-videos-of-trump-obama-jfk-under-scrutiny-12840572
- Yahoo Tech syndication (2026-12-18): https://tech.yahoo.com/ai/chatgpt/articles/ai-lip-reading-videos-trump-183132647.html
- Peter Gostev blind test on X (2026-12-15): https://x.com/petergostev/status/2132986504251338972
- Spectrum AI Lab roundup (2026-12-19): https://spectrumailab.com/blog/gpt-6-3-astra-capabilities-2026

## Disclosure

Synthetic hosts & AI voices. The diagrams are drawn by code. The Cheeky Pint excerpt is the original recording, with its original sound; no voice in it is synthetic.
