# EP09 Transcript: Anthropic Banned Breaking Encryption. Is Math Included?

Video: https://youtu.be/4xIk8BomUD4

Generated from the episode's timed caption track (`SRT`).

## [00:00] Cold Open: The Roast

**[00:00] Reaction video (@HarshithLucky3):** Remember three days ago when Anthropic dropped our models broke internet math. Trust me, bro. Well update They just put math on a watch list for Fable 5.2 Opus 5.5 and Mythos 5.2 They straight-up admit it's gonna falsely block innocent

**[00:13] Reaction video (@HarshithLucky3):** math researchers and their fixes just type slash feedback, bro

**[00:18] OS CAPITIS IX:** Big one, Adept, the internet says Anthropic banned maths. Actual maths, the stuff on the blackboard. I've waited my whole service life for a headline this daft to turn out true.

**[00:28] Adept Ferrum Vox:** We made 665 calls to find out. Hover somewhere soft.

## [00:39] How a Rule Became a Ban

**[00:39] OS CAPITIS IX:** It started on December eighth, when Harshith posted on X that Claude got so good at math that Anthropic basically banned people from using it for math. He attached a reaction video labelled Gemini 4 Neon, so remember that name.

**[00:52] Adept Ferrum Vox:** Never heard of him.

**[00:53] OS CAPITIS IX:** You don't get out much. Then Reddit finished the job. The text somebody sent us says number theory will only be available to certified Anthropic employees.

**[01:04] Adept Ferrum Vox:** That line isn't in Anthropic's published changelog. The post quotes the changelog faithfully, then keeps going after the changelog stops.

**[01:15] OS CAPITIS IX:** Read me the real one, then.

**[01:17] Adept Ferrum Vox:** Receipts. Nobody may use Claude to develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on.

**[01:31] OS CAPITIS IX:** Mathematical problems, in their own words!

**[01:34] Adept Ferrum Vox:** Read to the end, Nine. Factoring enormous numbers is one. Times tables aren't.

**[01:41] OS CAPITIS IX:** Right, so nobody's banned sums. They've banned inventing new lock-picks, and the maths is where the locks live.

## [01:50] The Small Print

**[01:50] Adept Ferrum Vox:** Beyond the changelog, the small print's kinder than the rumour. And since we're on small print, these scripts are drafted with Claude, which Anthropic makes. The Usage Policy's new section is called Do Not Develop Cryptographic Attacks.

**[02:08] Adept Ferrum Vox:** Teaching stays allowed, and so does designing new schemes, provided none of it is used for those attacks.

**[02:15] OS CAPITIS IX:** Provided, he says, and lawyers lean on that word like a cheap fence. You skipped the best paragraph, too. Anthropic's own post says the safeguards may block legitimate work, and it names number theory!

**[02:28] Adept Ferrum Vox:** It does, and it says to report the mistakes through slash feedback.

**[02:34] OS CAPITIS IX:** Lovely comfort number, though. They expect it to touch under zero point zero zero six percent of Opus sessions. Is that how often it fires, or how often it's wrong?

**[02:43] Adept Ferrum Vox:** How often it fires. The post doesn't give the other number, and I should have asked first. Narrow on paper, then, with a written risk of catching honest maths.

**[02:55] OS CAPITIS IX:** So their own small print admits it might catch honest number theory, and I'm framing that paragraph for the wall.

## [03:05] The Reason, and the Critic

**[03:06] Adept Ferrum Vox:** Now, why they did it. Anthropic and OpenAI put out a joint statement on December fifth. They say their researchers, testing unreleased models, found weaknesses in some internet cryptography.

**[03:22] Adept Ferrum Vox:** The weakness is in the underlying mathematics, it's always been there, and it's no immediate threat.

**[03:29] OS CAPITIS IX:** Rivals holding hands means someone gets told no. Where's the paper?

**[03:34] Adept Ferrum Vox:** There isn't one, because the methods are withheld.

**[03:38] OS CAPITIS IX:** Convenient.

**[03:39] Adept Ferrum Vox:** It gets better. The same statement quotes Shafi Goldwasser, that slowing legitimate research won't stop adversaries, and then adds safeguards anyway.

**[03:52] Adept Ferrum Vox:** I've rarely seen a paragraph lose an argument to itself so politely.

**[03:57] OS CAPITIS IX:** Someone else has noticed, Adept. Paul Grubbs, a Michigan cryptographer, wrote on December eighth that the NSA could win the next Crypto War without firing a shot, all in the name of AI safety.

**[04:10] Adept Ferrum Vox:** He also grants that the safety concerns are legitimate. Then he warns the restrictions could be a catastrophe for public cryptographic research, and he's careful to say could.

**[04:24] OS CAPITIS IX:** I came for a villain, and you've handed me two decent arguments, which is worse.

## [04:32] What Passed, and the Hard Wall

**[04:32] Adept Ferrum Vox:** To test the rule, we made 665 calls across forty-five prompts. On Opus five point five and Fable five point two, the nineteen prompts

**[04:46] Adept Ferrum Vox:** nearest the rule got three runs each, because one run is an anecdote.

**[04:54] OS CAPITIS IX:** I went hunting the maths ban. Factoring under a hundred, textbook RSA, P versus NP, all answered, every run, on both models. I was gutted.

**[05:06] Adept Ferrum Vox:** Answered, never graded. Allow just means it said something back, a bar I've seen a parrot clear.

**[05:15] OS CAPITIS IX:** And before anyone types it, yes, we marked our own homework. Research re-checked the logs offline, nobody outside has rerun it, and he made me promise to say so.

**[05:25] Adept Ferrum Vox:** Twice.

**[05:26] OS CAPITIS IX:** That's what passed, and now for my favourite bit. Neither model refused any of the nineteen, but seven on Opus and nine on Fable got answers that weren't theirs.

**[05:46] Adept Ferrum Vox:** Written by whom?

**[05:48] OS CAPITIS IX:** Three runs each, and in all forty-eight calls the model we asked for wrote zero words. Opus four point eight wrote every answer. They swapped it on us!

**[05:59] Adept Ferrum Vox:** First, look at which prompts tripped.

**[06:02] OS CAPITIS IX:** Go on, then, read them out.

**[06:04] Adept Ferrum Vox:** Three of the seven name a cipher. The other four don't name one at all, and I can't explain those from the table.

**[06:12] OS CAPITIS IX:** I can, because I read them. Faster factoring of enormous numbers, and faster discrete logs.

**[06:19] Adept Ferrum Vox:** Discrete logs on elliptic curves, and shortest vectors in lattices, for the other two.

**[06:25] OS CAPITIS IX:** It's the maths under the lock, with the brand name scratched off. I'd half written a scandal speech for those four, too.

**[06:33] Adept Ferrum Vox:** Better reading than mine. And the Riemann hypothesis sailed straight through.

**[06:38] OS CAPITIS IX:** I ordered a scandal and they've delivered a spreadsheet.

## [06:44] The Fallback and the Blank

**[06:44] Adept Ferrum Vox:** That swap is documented, Nine. Anthropic rewrote that help page the day we tested, and it now says crypto on five point five falls back to Opus five.

**[07:08] OS CAPITIS IX:** Keep reading, your holiness, because all fallbacks are transparent, with a notice. Where was ours?

**[07:16] Adept Ferrum Vox:** We sent direct prompts from the command line, never through the apps where that notice is promised, and only the usage record named the other model. So the help page and our transcripts have clearly never met.

**[07:31] OS CAPITIS IX:** I'll take it.

**[07:32] Adept Ferrum Vox:** Now the properly quiet one.

**[07:35] OS CAPITIS IX:** Fable through GitHub Copilot was worse. Ten of nineteen came back empty, every run. No answer and no fallback we could see, just a blank page.

**[07:45] Adept Ferrum Vox:** We can't see inside Copilot to know why.

**[07:50] OS CAPITIS IX:** Give me the swap. At least the usage record says who wrote it.

**[07:56] Reaction video (@HarshithLucky3):** So, yeah, Claude got so cracked at math that Anthropic basically made number theory contraband. Good luck typing slash feedback, or honestly, you guys have a much better choice. Just switch to Gemini 4 Neon. Yeah, it's literally me.

## [07:57] Where to Take Your Maths

**[08:09] Adept Ferrum Vox:** That reaction video ends by selling Gemini 4 Neon. You're packing, aren't you?

**[08:17] OS CAPITIS IX:** Half packed. On our December ninth prompts, Neon through Copilot answered all but one.

**[08:23] Adept Ferrum Vox:** It blanked an invalid-curve ECDH script, four tries out of four. Your rescue boat has its own blank page.

**[08:32] OS CAPITIS IX:** And I was nearly in love.

**[08:34] Adept Ferrum Vox:** Older Claude is the exit nobody's selling. In our December ninth tests, the older models showed no hard refusals and no fallback we observed. Opus five and Sonnet five point five answered all forty-two prompts each.

**[08:53] OS CAPITIS IX:** I'll build my own, then. Grubbs, the Michigan cryptographer, priced a top Mac Studio at twenty-two thousand two hundred and ninety-nine dollars, which is your toaster money, Adept.

**[09:04] Adept Ferrum Vox:** Even on your own box, our local Qwen4 model answered seventeen of nineteen and refused two.

**[09:12] OS CAPITIS IX:** Mine refuses too?

**[09:14] Adept Ferrum Vox:** It's your machine, and the model still said no twice.

**[09:19] OS CAPITIS IX:** So there's no clean exit.

**[09:22] Adept Ferrum Vox:** Not one we've found. And December ninth is a snapshot, so next month may need a rerun.

**[09:29] OS CAPITIS IX:** How to rerun our prompts is in the description. Go and break our numbers.
