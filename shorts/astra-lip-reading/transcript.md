# Transcript: Can GPT-6.3 Astra Read Lips? (5/120 vs 109/120 w/ Tools)

Video: https://youtube.com/shorts/sIgr6z3MELo

Generated from the timed caption track (`SRT`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] Hook & context: Newsweek & Peter Gostev's blind test

**[00:00] The Scum Master:** Chat, can GPT-6.3 Astra really read lips?

**[00:04] Os Capitis IX:** No audio. Just pixels.

**[00:07] The Scum Master:** Welcome to Cooked One-Oh-One. Watch this 34-second silent Cheeky Pint clip. Newsweek hadn't verified viral president clips, and Peter Gostev's blind test got about a third right.

## [00:10] Muted Cheeky Pint clip (can you read his lips?)

**[00:19] Adept Ferrum Vox:** We ran two tests on this 120-word clip.

## [00:24] Arm 1: Astra alone over the API (5–11 of 120)

**[00:24] The Scum Master:** First, Astra alone over the API across four runs. Full frame and mouth crops got 5 to 11 of 120 words right. That's a 91 to 96 percent error rate.

**[00:35] Os Capitis IX:** Mostly unreadable.

## [00:37] Arm 2: Astra in Codex + RTX 3080 (109 of 120)

**[00:37] The Scum Master:** Next, we ran Astra in Codex on an RTX 3080. It grabbed three public lip-reading models and combined them, hitting 109 of 120 words right with a 10.8 percent error rate.

**[00:48] Adept Ferrum Vox:** Still garbled key words.

## [00:51] Verbatim misses & original clip audio reveal

**[00:51] The Scum Master:** Auto-AVSR turned DRAM into "video apps," and Astra guessed "VRAM." MuAViC spat out "american bulls" and "slap tv." Here's the real clip.

**[01:04] Sam Altman (original clip, Cheeky Pint):** “the world's limited supply of DRAM sitting in their own computer and being used five percent of the time”

## [01:10] Caveats & Auto-AVSR mouth-crop score (91 of 120)

**[01:10] Adept Ferrum Vox:** One catch. Astra recognized Sam Altman by face, and this clip made news, so memory or context could help its combined guess. None of the three specialist lip-reading decoders produced "local inference," and we didn't test ChatGPT web.

**[01:30] Os Capitis IX:** Auto-AVSR still nailed 91 of 120 from mouth crops alone, given no speaker identity.

## [01:39] Muting your mic & closing joke

**[01:38] The Scum Master:** Wait, does muting my mic even protect me if an agent has a GPU?

**[01:43] Os Capitis IX:** Not completely.

**[01:44] The Scum Master:** Relax, chat. Worst case, they'll think I'm pitching "american bulls" on "slap tv."

**[01:51] Os Capitis IX:** We run the code, knock out the hype.

**[01:54] Adept Ferrum Vox:** That's the path of the Machine Spirit.
