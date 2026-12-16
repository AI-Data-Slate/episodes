# EP15: The Lean Proof Passed. Did It Prove the Right Thing?

Video: https://youtu.be/bo6JNsaiQ_k

MIT checked 15 Lean projects covering 41 published statements built with Claude. All 41 passed Lean's kernels; whether they match intended math remains open.

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../)

## Chapters

- `00:00` Cold Open: Put the Seal Down
- `00:59` From Placeholders to Proofs
- `03:18` What Lean Actually Checked
- `05:12` Valid Proof vs. Intended Math
- `06:50` Rational ABC and Its Bridge
- `08:50` Four Questions for Any Proof

## Summary

Adept Ferrum Vox and Os Capitis IX check the dated public record around Levent Alpöge's 41 Lean statements and Andrew Sutherland's MIT verification:
- Dec 7 to Dec 14 ledger: Levent Alpöge's Dec 7 post (41 `sorry` statement files) to 14 tarballs (225 MB, 15 Lean projects, 100,327 modules, 14,577,554 lines above Mathlib) received Dec 12 and timestamped Dec 13 via DigiCert & Sectigo; separate from OpenAI's MIT pages.
- Passes vs tool limits: all 41 statements passed Lean's kernels on standard axioms (`propext`, `Classical.choice`, `Quot.sound`); external checkers hit tool limits on 15 of 41 across 9 projects (6 projects clean).
- Caveat & invented toy: Andrew Sutherland's Dec 14 caveat plus a clearly invented Lean v4.36.0 core two-box toy (not upstream math) showing how a valid proof can establish a weaker statement than a reader expects.
- Rational abc & one-way bridge: 51-line statement `AbcInequalityRationals.lean` (proof target `w072955.w765667`, 2,511 modules / 324,565 lines with imports) and `ABCBridge.lean` to a recast copy of DeepMind Formal Conjectures (`dafc97c4`); 2 of 41 statements on MIT's bridges page as of Dec 15, 39 outside.

## Sources

- Alpöge X post (oEmbed, 2026-12-07): https://x.com/__alpoge__/status/2130080183470411888
- Alpöge X post (FxTwitter, 2026-12-07): https://api.fxtwitter.com/__alpoge__/status/2130080183470411888
- Alpöge homepage: https://alpo.ge/
- MIT summary (Sutherland, 2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/index.html
- Waterloo AI notes (2026-12-07): https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/
- MIT OpenAI ERH (2026-12-12): https://math.mit.edu/~drew/erh/index.html
- MIT OpenAI abc (2026-12-15): https://math.mit.edu/~drew/abc/index.html
- MIT source page (2026-12-12): https://math.mit.edu/~drew/alpoge-anon-claude/source/index.html
- Scientific American (2026-12-14): https://www.scientificamerican.com/article/anthropics-game-changing-math-results-verified-by-independent-mathematician/
- MIT timestamps (2026-12-13): https://math.mit.edu/~drew/alpoge-anon-claude/timestamps/index.html
- MIT project-11 (2026-12-13): https://math.mit.edu/~drew/alpoge-anon-claude/project-11/index.html
- Daniel Litt X post (2026-12-14): https://x.com/littmath/status/2132604778156785948
- Glazer via Litt (FxTwitter, 2026-12-14): https://api.fxtwitter.com/littmath/status/2132604778156785948
- Alpöge reply (FxTwitter, 2026-12-14): https://api.fxtwitter.com/__alpoge__/status/2132615618272886987
- MIT project-05 (2026-12-13): https://math.mit.edu/~drew/alpoge-anon-claude/project-05/index.html
- MIT project-01 (2026-12-13): https://math.mit.edu/~drew/alpoge-anon-claude/project-01/index.html
- MIT project-02 (2026-12-13): https://math.mit.edu/~drew/alpoge-anon-claude/project-02/index.html
- MIT project-06 (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/project-06/index.html
- Lean 4 Manual (ValidatingProofs): https://lean-lang.org/doc/reference/latest/ValidatingProofs/
- Kevin Buzzard, Xena (2026-11-12): https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/
- AbcInequalityRationals.lean (2026-12-07): https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/AbcInequalityRationals.lean
- Project-11 abc judge log (2026-12-12): https://math.mit.edu/~drew/alpoge-anon-claude/project-11/logs/AbcInequalityRationalsProved.judge.log
- MIT bridges (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html
- MIT ABCBridge.lean (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/bridges/ABCBridge.lean
- MIT ABCBridge.log (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/bridges/ABCBridge.log
- DeepMind manifest (dafc97c4): https://raw.githubusercontent.com/google-deepmind/formal-conjectures/dafc97c4/lake-manifest.json
- DeepMind ABC.lean (dafc97c4): https://raw.githubusercontent.com/google-deepmind/formal-conjectures/dafc97c4/FormalConjectures/Wikipedia/ABC.lean
- DeepMind README (dafc97c4): https://raw.githubusercontent.com/google-deepmind/formal-conjectures/dafc97c4/README.md
- MIT ERHBridge.lean (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/bridges/ERHBridge.lean
- MIT ERHBridge.log (2026-12-14): https://math.mit.edu/~drew/alpoge-anon-claude/bridges/ERHBridge.log
- Waterloo GRH page (Michael Rubinstein, 2026-12-11): https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- OpenAI math history.md (2026-12-12): https://raw.githubusercontent.com/openai/math/0a7d702ba75d/history.md
- Hanul Jeon X post (FxTwitter, 2026-12-14): https://api.fxtwitter.com/hanuljeon95/status/2132606912575222056
- CNBC (Kirsten Davies / Anthropic, 2026-12-15): https://www.cnbc.com/2026/12/15/trump-kirsten-davies-anthropic-stock-pentagon-ban.html
- Anthropic joint statement on cryptography (2026-12-05): https://www.anthropic.com/news/joint-statement-cryptography

## Disclosure

Hosts are synthetic avatars with AI voices. Sources checked 2026-12-15; editorial review of public records only — we did not rebuild the submitted projects or review the mathematics, and we allege no error. AI models assisted with drafting (Google Gemini), listener/editor panel feedback (OpenAI), and independent script audit (OpenAI).
