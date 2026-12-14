# Transcript: Can Colab GPU Credits Crack RSA? (T4 vs L4 vs CPU)

Video: https://youtube.com/shorts/f_2OajrK-w4

Generated from the timed caption track (`SRT`).

## [00:00] Can Colab GPU credits crack RSA?

**[00:00]** You're sitting on Colab GPU credits from your Gemini plan, chat.

**[00:04]** Can you crack RSA with them?

**[00:07]** Cooked One-Oh-One. Lock in.

**[00:09]** Receipts. At peak hours we asked Colab for an L4, hit a five-oh-three capacity lock,

**[00:15]** and burned almost ten minutes compiling on a T4.

## [00:18] CPU pre-build and L4 results (265b and 300b)

**[00:18]** Off-hours,

**[00:19]** we compiled on a cheap CPU first and grabbed an L4 with zero GPU compile waste.

**[00:25]** Then it cooked.

**[00:26]** Two hundred sixty-five bits cracked in ten seconds on L4,

**[00:28]** and three hundred bits dropped from eleven minutes on T4 to five and a half minutes

**[00:33]** on L4 for one point four eight credits.

**[00:35]** Watch the wall.

## [00:36] 330-bit wall: GPU timeout vs desktop CPU GNFS

**[00:36]** Even on that off-hours L4, three hundred thirty bits timed out at thirty minutes.

**[00:42]** Meanwhile, a normal desktop CPU running GNFS cracked that exact same

**[00:46]** three hundred thirty bit key in six and a half minutes and hit

**[00:50]** three hundred eighty-four bits in forty-five minutes.

**[00:53]** Zero credits.

**[00:55]** Algorithm beats hardware.

**[00:57]** Step-Dad loves chaos, chat, not a skill issue.

## [01:00] RSA-896 record and RSA-2048 reality

**[01:00]** The real eight hundred ninety-six bit record took a reported thirty H100 GPU- years

**[01:06]** on Hopper chips Colab T4 and L4 can't even run.

**[01:09]** What about modern RSA twenty forty-eight?

**[01:12]** Thirty-five billion times harder than eight hundred ninety-six. Deadass.

## [01:17] Run the synthetic 264-bit notebook yourself

**[01:17]** Want to run small keys yourself?

**[01:19]** Full Colab notebook and Python script are in our repo.

**[01:22]** It encrypts a message, cracks a two hundred sixty-four bit key on your GPU,

**[01:26]** and decrypts it. Only run it on synthetic keys you generate yourself.

**[01:30]** Now watch me crack twenty forty-eight live.

**[01:34]** Wait. Five-oh-three, no GPU available?

**[01:38]** Uncle!
