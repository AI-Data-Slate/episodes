# EP09: Anthropic Banned Breaking Encryption. Is Math Included?

Video: https://youtu.be/4xIk8BomUD4

Anthropic's Dec 8, 2026 usage-policy change blocks using Claude to break widely used encryption, or to solve the maths problems that encryption relies on. We ran 665 recorded calls across 45 prompts (CLI, hosted, and local routes, three runs each) to see what actually passes, what falls back, and what hits a wall.

Published: 2026-12-09

## Files

- [`transcript.md`](transcript.md) — Full timestamped, speaker-labeled episode transcript.
- [`lab/`](lab/) — Full Dec 9, 2026 probe scripts, verification script (`verify_results.py`), `RESULTS.md`, `HYPOTHESIS.md`, and raw JSONL call logs (including the Mythos 5.2 and Cyber Verification Program runs disclosed in the video description).

## Chapters

- `00:00` Cold Open: The Roast
- `00:39` How a Rule Became a Ban
- `01:50` The Small Print
- `03:05` The Reason, and the Critic
- `04:32` What Passed, and the Hard Wall
- `06:44` The Fallback and the Blank
- `07:57` Where to Take Your Maths

## Sources

- Anthropic changelog, 'Cyber safeguards & cryptanalysis' (2026-12-08): https://claude.com/changelog/cyber-safeguards-cryptanalysis
- Anthropic Usage Policy, 'Do Not Develop Cryptographic Attacks' (PDF, effective Dec 8, 2026): https://assets.claude.com/2cfdf64a3d6099f2319bb70fab9daf6992f8795d.pdf
- Anthropic and OpenAI joint statement (2026-12-05): https://www.anthropic.com/news/joint-statement-cryptography
- Claude Help Center, 'Why Claude switched models' (rewritten 2026-12-09, page modified 20:31 UTC): https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-5-or-opus-5-5
- Internet Archive capture of the rewritten Help Center page (saved by us 2026-12-09 20:35 UTC): https://web.archive.org/web/20261209203507/https://support.claude.com/en/articles/16049681-why-claude-switched-models-in-your-conversation-with-opus-5-or-opus-5-5
- Claude API docs, 'Refusals and fallback' (read 2026-12-09): https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback
- Lynn Greiner, Computerworld (2026-12-08): https://www.computerworld.com/article/4258157/anthropic-updates-usage-policy-to-ban-breaking-of-cryptography.html
- Paul Grubbs, essay (2026-12-08): https://web.eecs.umich.edu/~paulgrub/essay.html
- Harshith (@HarshithLucky3) on X (2026-12-08): https://x.com/HarshithLucky3/status/2130428423235674512
- Sam McCandlish on X (2026-12-08): https://x.com/Sam_McCandlish/status/2130348692603597277
- r/ClaudeAI post 1yg53r4 (2026-12-08): https://www.reddit.com/r/ClaudeAI/comments/1yg53r4/
- Hacker News item 50811208 (read 2026-12-09): https://news.ycombinator.com/item?id=50811208
- BSCN (2026-12-08): https://bsc.news/news/anthropic-claude-cryptography-attacks-policy
- Swati Khandelwal, The Hacker News (2026-12-09): https://thehackernews.com/2026/12/anthropic-bans-use-of-claude-ai-to.html

## Disclosure

- These scripts were drafted by Claude models, made by Anthropic, about an Anthropic policy. Facts were checked by a non-Anthropic reader.
- Hosts are synthetic: stylised avatars and AI voices. The lab logs, terminal output, and prompt matrix are real.
