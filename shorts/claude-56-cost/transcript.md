# Transcript: Claude Sonnet 5.6: Same Price as 5.5, Twice the Cost?

Video: https://youtube.com/shorts/9TSQpoY1WjM

[Episode notes and sources](README.md)

**[00:00] Os Capitis IX:** MindStudio reported a stealth swap. Anthropic just dropped Claude five-six at the same list price. Real upgrade?

**[00:09] Adept Ferrum Vox:** Thirty-four isolated bug fixes, zero fallback. Both Sonnets solved twelve of twelve, and both Opuses solved five of five hard ones.

**[00:22] Os Capitis IX:** Any catch?

**[00:23] Adept Ferrum Vox:** Sonnet five-six appended extra tests to existing test files twice, ignoring our rule. Five-five stayed twelve for twelve rule-clean.

**[00:36] Os Capitis IX:** What about cost? Anthropic notes around ten percent more for Sonnet in Claude Code.

**[00:43] Adept Ferrum Vox:** Vendor-reported at default levels. Over twelve matched items each, at one-hour cache writes, our subscription API-equivalent hit two dollars twenty-eight versus one dollar one.

**[00:58] Adept Ferrum Vox:** That's two point two five times as much.

**[01:02] Os Capitis IX:** What about five-minute cache writes?

**[01:04] Adept Ferrum Vox:** On the same tokens, five-minute writes leave Sonnet at two point one nine times, and Opus at one point six two. Writes priced at read rates leave Sonnet at one point nine two,

**[01:18] Adept Ferrum Vox:** while Opus flips eight percent cheaper.

**[01:21] Os Capitis IX:** Why?

**[01:22] Adept Ferrum Vox:** Cache writes hit two point three nine times as much, four hundred thirty thousand versus one hundred eighty thousand on Sonnet. Opus halved calls, twenty-six versus fifty-four,

**[01:36] Adept Ferrum Vox:** finishing twenty-four percent shorter, four seventy versus six eighteen seconds. On our Go trace, it pulled three point four seven times the tool output, one hundred eight thousand characters versus thirty-one thousand.

**[01:51] Os Capitis IX:** Loops or safeguards?

**[01:54] Adept Ferrum Vox:** Loops hit zero on both five-five and five-six. Our pretraining prompt redirected Opus five-six to five-five. One run each, medium effort only.

**[02:09] Os Capitis IX:** We run the code, knock out the hype.

**[02:12] Adept Ferrum Vox:** That's the path of the Machine Spirit.
