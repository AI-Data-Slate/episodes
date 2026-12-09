# EP08 Transcript: Claude's abc Conjecture & Lean Proofs? We Compiled Them

Video: https://youtu.be/tiCQupbeyxQ

Generated from the episode's timed caption track (`SRT`).

## [00:00] Cold Open: 41 Green Files, One Word

**[00:00] Os Capitis IX:** Forty-one theorem statements, Riemann included. All green. AI did maths, Adept.

**[00:08] Adept Ferrum Vox:** Green, yes. Every file also prints one word in the log.

**[00:15] Os Capitis IX:** What word?

**[00:16] Adept Ferrum Vox:** Sorry.

**[00:17] Os Capitis IX:** Polite of it.

**[00:19] Adept Ferrum Vox:** Lean's a language where a computer checks every step of a proof. Sorry marks a step nobody filled in.

**[00:28] Os Capitis IX:** Fine. Can AI invent the maths that builds the next AI?

**[00:33] Adept Ferrum Vox:** That's tonight. First, what's in the box.

## [00:40] The Post

**[00:41] Os Capitis IX:** Levent Alpöge, on X. Eight numbered items. One claims a new proof of the extended Riemann Hypothesis. Run it!

**[00:51] Adept Ferrum Vox:** Slow down. Riemann's the famous problem about prime numbers. Who's he?

**[00:58] Os Capitis IX:** His page lists a Harvard fellowship and published maths.

**[01:03] Adept Ferrum Vox:** Who did the work?

**[01:05] Os Capitis IX:** Him and a colleague he won't name yet. Heavily using Claude, he says.

**[01:11] Adept Ferrum Vox:** Who had which idea, then?

**[01:13] Os Capitis IX:** Post doesn't say.

**[01:15] Adept Ferrum Vox:** Heavy use could mean typing. It could mean the key idea.

**[01:20] Os Capitis IX:** Also, his homepage says he works at Anthropic.

**[01:24] Adept Ferrum Vox:** The company that makes Claude. It's a fact you'd want when a model gets the credit.

**[01:31] Os Capitis IX:** A viral explainer: "the craziest mathematical development in the history of humanity." Nine results, from "Anthropic employees".

**[01:42] Adept Ferrum Vox:** Two people. One at Anthropic, one unnamed. And Alpöge listed eight items, not nine.

**[01:52] Os Capitis IX:** It ends: "Levent Alpöge is the greatest mathematician to ever live."

**[01:58] Adept Ferrum Vox:** He writes he's certain other mathematicians got to some of it first. The author hedges harder than the hype.

**[02:07] Os Capitis IX:** Proofs out soon, he says. For now, forty-one files in an archive labelled statements only.

**[02:15] Adept Ferrum Vox:** A statement says exactly what's claimed. A proof is the argument that it's true. Picture an exam with every question printed and every answer blank.

**[02:28] Os Capitis IX:** He even says there's some garbage still in there.

**[02:32] Adept Ferrum Vox:** Honest of him.

**[02:33] Os Capitis IX:** There's a write-up on a Waterloo maths page. By Claude, checked by rival models Codex and Gemini.

**[02:42] Adept Ferrum Vox:** A model's homework, marked by two of its competitors. Its authors say they never checked the files in Lean.

**[02:52] Os Capitis IX:** So we check them.

**[02:54] Adept Ferrum Vox:** We did.

## [02:57] The Receipt: What the Compiler Said

**[02:57] Adept Ferrum Vox:** Receipts. His archive's fingerprint matched. We built every file in Lean, unchanged. Forty-one of forty-one compile.

**[03:08] Os Capitis IX:** Green. Clip it.

**[03:10] Adept Ferrum Vox:** Compiling means every line fits Lean's rules. It doesn't check that his definitions mean what mathematicians mean.

**[03:19] Os Capitis IX:** So Lean's a spell-checker for maths.

**[03:23] Adept Ferrum Vox:** Near enough. Then we asked what each statement rests on. Every one lists sorry-ax, an IOU. The manual says that means incomplete.

**[03:36] Os Capitis IX:** So the green light's lying.

**[03:39] Adept Ferrum Vox:** By default a sorry passes with a warning. We made warnings into errors, and Lean refused the file we tried.

**[03:49] Os Capitis IX:** Maybe your setup's broken.

**[03:51] Adept Ferrum Vox:** We ran a control. A real proof, one plus one is two, passed the same setting.

**[04:00] Os Capitis IX:** Tool works. Proofs aren't in the box.

**[04:03] Adept Ferrum Vox:** That's no evidence he's wrong. He said statements only. The abc file even writes out an exact bound.

**[04:13] Cogitator Primus:** Forgive the interruption, but a bound on what? Nobody has said what abc is.

**[04:20] Os Capitis IX:** Who plugged the posh microwave back in?

**[04:24] Cogitator Primus:** Primus. Do pay attention. Take two positive whole numbers that share no prime factor, a and b. Their sum is c.

**[04:34] Os Capitis IX:** Simple enough.

**[04:36] Cogitator Primus:** Now the radical. Take every prime dividing a, b or c, once each, ignore the powers, and multiply.

**[04:45] Os Capitis IX:** Real numbers, your majesty.

**[04:48] Cogitator Primus:** One plus eight is nine. Eight is two cubed, nine is three squared. So the primes are two and three. Their product is six, smaller than nine.

**[05:01] Os Capitis IX:** So c beats the radical. How often?

**[05:05] Cogitator Primus:** Infinitely often, provably. The conjecture says raise the radical to any power even slightly above one, and only finitely many still beat it.

**[05:17] Adept Ferrum Vox:** Very good, Primus. Why should anyone care?

**[05:21] Cogitator Primus:** Fermat's Last Theorem. Wiles proved it the hard way. abc would give it for every large enough exponent, but nobody could say where large enough starts without an explicit constant.

**[05:34] Adept Ferrum Vox:** His file writes one down. Stated, not proved.

**[05:39] Cogitator Primus:** Quite. You may resume the receipts.

**[05:42] Adept Ferrum Vox:** So far, forty-one precise targets. Not one proof supplied.

## [05:52] REQUIRES: Primes and a Signed Cheque

**[05:53] Os Capitis IX:** Say these get proved. What falls out?

**[05:57] Adept Ferrum Vox:** Label every outward link. Requires, resembles, or verified here. First, requires. A theorem on the books says if this is true, that follows.

**[06:13] Os Capitis IX:** A signed cheque. Waiting on the money.

**[06:16] Adept Ferrum Vox:** Near enough. Pick a cutoff, x. Count the primes up to it.

**[06:23] Os Capitis IX:** Two, three, five, seven...

**[06:27] Adept Ferrum Vox:** That count has a smooth estimate. The Riemann Hypothesis holds exactly when the count stays close to it.

**[06:36] Os Capitis IX:** How close?

**[06:38] Adept Ferrum Vox:** Within roughly the square root of x, times the log of x. For big x, that's a sliver of x itself. Prove Riemann, and that bound comes with it.

**[06:52] Os Capitis IX:** Didn't Lean's teams certify his Riemann proof in November?

**[06:56] Adept Ferrum Vox:** Ordinary Riemann, a different release. If it stands, that cheque's cashed.

**[07:03] Os Capitis IX:** Then what's new?

**[07:05] Adept Ferrum Vox:** The extended version, stretched past ordinary whole numbers to bigger number systems. Ordinary Riemann's one case. This proof isn't in the box.

**[07:18] Os Capitis IX:** Proof lands, more cheques clear.

**[07:21] Adept Ferrum Vox:** Some. Other results assume a broader hypothesis than any file here states. A cheque only pays what's written on it.

## [07:32] RESEMBLES: The Missing Definition

**[07:33] Os Capitis IX:** And resembles?

**[07:35] Adept Ferrum Vox:** Two ideas share a shape, and nothing proves they're linked yet. To get there, we need item six.

**[07:44] Os Capitis IX:** Item five. Effective Zilber-Pink for all mixed Shimura varieties. Item six. A plausible candidate notion of absolute shtuki. You're making these up.

**[07:57] Adept Ferrum Vox:** I'm not. Mathematicians did.

**[08:00] Os Capitis IX:** Zilber-Pink's a paint colour. Shtuki's a sneeze.

**[08:05] Adept Ferrum Vox:** Fair. Nobody should ever let mathematicians name things. Skip five. Six is the one this story hangs on.

**[08:14] Os Capitis IX:** Plain words. What's a shtuka?

**[08:17] Adept Ferrum Vox:** An old idea of Drinfeld's. Over a finite field, take a geometric bundle and twist its base coordinates by raising them to a prime power.

**[08:29] Os Capitis IX:** A thing and its funhouse mirror.

**[08:32] Adept Ferrum Vox:** Near enough. Compare the two everywhere except a few marked points, and study the warp.

**[08:39] Os Capitis IX:** And absolute?

**[08:41] Adept Ferrum Vox:** He calls the whole notion a candidate. This archive doesn't define it.

**[08:47] Os Capitis IX:** Show me the file.

**[08:49] Adept Ferrum Vox:** Not in this archive. It's the only item with no file.

**[08:54] Os Capitis IX:** Who came up with it?

**[08:56] Adept Ferrum Vox:** The post doesn't say.

**[08:59] Os Capitis IX:** And he reckons another group, Scholze and collaborators, got there first on six.

**[09:06] Adept Ferrum Vox:** His own belief. Either way, the idea this story hangs on can't be opened yet.

## [09:14] RESEMBLES: Test It or Reject It

**[09:15] Os Capitis IX:** Bet that shtuka idea works on neural nets.

**[09:19] Adept Ferrum Vox:** That's our resemblance. The post doesn't claim it transfers.

**[09:25] Os Capitis IX:** What's the test?

**[09:27] Adept Ferrum Vox:** Take the weights, the numbers inside a network. Propose an invariant, a score computed from them.

**[09:36] Os Capitis IX:** Like a fingerprint.

**[09:38] Adept Ferrum Vox:** Now shuffle or rescale the weights in ways that don't change what the network computes. The fingerprint has to stay the same.

**[09:48] Os Capitis IX:** Easy. Same score for everyone.

**[09:51] Adept Ferrum Vox:** A constant. It passes and tells you nothing. So it also has to tell unrelated models apart.

**[10:01] Os Capitis IX:** What about his last item, number eight? Skolem's problem. That's AI safety, surely.

**[10:08] Adept Ferrum Vox:** Take a list of whole numbers, each a fixed whole-number mix of the last few. Does it ever hit exactly zero?

**[10:17] Os Capitis IX:** Ever? Infinitely far out?

**[10:21] Adept Ferrum Vox:** Ever. And describe every place it does. The file only asserts a way to decide exists, with sorry where the proof should be.

**[10:32] Os Capitis IX:** Nets are numbers too.

**[10:35] Adept Ferrum Vox:** A net bends its signals, takes inputs, and rounds its arithmetic. This list is straight lines and exact whole numbers, with no inputs at all.

**[10:47] Os Capitis IX:** Close enough for a test?

**[10:49] Adept Ferrum Vox:** No. That transfer breaks on the assumptions, before you run a single experiment.

**[10:57] Os Capitis IX:** Spoilsport.

**[10:59] Adept Ferrum Vox:** Requires is real but waits on a proof. Resembles is a guess until a test.

## [11:10] VERIFIED HERE: Separate Cases

**[11:11] Adept Ferrum Vox:** Third kind, verified here. Someone checked the link on the target itself. Separate cases, none involving Alpöge.

**[11:21] Os Capitis IX:** First one?

**[11:23] Adept Ferrum Vox:** Google DeepMind's AlphaTensor hunted for faster ways to multiply grids of numbers. Its showpiece beat an old record for four-by-four grids, in a finite field.

**[11:37] Os Capitis IX:** Finite what?

**[11:38] Adept Ferrum Vox:** Arithmetic that wraps round, like a clock face. Real model weights don't wrap.

**[11:45] Os Capitis IX:** So the trick might not survive the trip.

**[11:49] Adept Ferrum Vox:** Right. Fewer multiplications can still lose on a real chip.

**[11:55] Os Capitis IX:** Has anything actually sped up training?

**[11:58] Adept Ferrum Vox:** Google says its AlphaEvolve system did. A kernel is one small piece of code that runs over and over. One kernel in Gemini's training got twenty-three percent faster.

**[12:12] Os Capitis IX:** Twenty-three percent smarter!

**[12:15] Adept Ferrum Vox:** Faster, on that one piece. The whole training run got about one percent shorter.

**[12:23] Os Capitis IX:** One percent. Rounding error.

**[12:27] Adept Ferrum Vox:** On a bill that size, it isn't nothing. Those figures don't measure smarter.

**[12:34] Os Capitis IX:** Who gets the credit? The machine?

**[12:38] Adept Ferrum Vox:** Depends on the case. Third case, in a knot theory paper, a model spotted a pattern and mathematicians proved the theorem.

**[12:48] Os Capitis IX:** Riemann to faster training. One big pipeline.

**[12:52] Adept Ferrum Vox:** There's no arrow between them. Verified means someone checked it on the target, one case at a time.

## [13:04] The Loop, Strictly Hypothetical

**[13:05] Os Capitis IX:** Say a discovery's real. How does anyone use it?

**[13:09] Adept Ferrum Vox:** Search both ways. Before you solve anything, start from a bottleneck and hunt for theory that might fix it.

**[13:17] Os Capitis IX:** Example.

**[13:18] Adept Ferrum Vox:** A made-up one, strictly hypothetical. A model spends ages on one repeated multiplication.

**[13:28] Os Capitis IX:** So find faster maths.

**[13:30] Adept Ferrum Vox:** First describe its structure and what success looks like. Then search for maths that fits.

**[13:39] Os Capitis IX:** Found one. Ship it.

**[13:41] Adept Ferrum Vox:** Test it. Check the output's still right, and time it on the real hardware.

**[13:47] Os Capitis IX:** Say it helps.

**[13:49] Adept Ferrum Vox:** Then the result is the next search. Where it helped, where it didn't. Find a second spot like it in existing models.

**[13:58] Os Capitis IX:** Like a zip file. Zip the problem, unzip the fix.

**[14:02] Adept Ferrum Vox:** As a picture, fine. Real fixes never come back out that cleanly.

**[14:08] Os Capitis IX:** Then what?

**[14:09] Adept Ferrum Vox:** Test that second spot fairly. Same hardware, same budget, unseen inputs. Time the whole model.

**[14:19] Os Capitis IX:** And if it does nothing?

**[14:21] Adept Ferrum Vox:** Write it down. Gain, loss or nothing, it all feeds the next round.

## [14:29] Reuse or Recursion, and Close

**[14:29] Os Capitis IX:** Each round feeds the next. That's recursive self-improvement. When do I get to say it?

**[14:36] Adept Ferrum Vox:** When someone shows it. Reuse is a growing toolbox the next team picks up.

**[14:44] Os Capitis IX:** And recursion?

**[14:46] Adept Ferrum Vox:** A successor that's better at the searching itself.

**[14:50] Os Capitis IX:** Anyone built that?

**[14:52] Adept Ferrum Vox:** One program-writing system does a small version. It saves useful pieces of code, and trains a guide that steers its next search.

**[15:04] Os Capitis IX:** How'd you test it?

**[15:05] Adept Ferrum Vox:** Our test. Start from the old pair. Swap in the new toolbox alone, then the new search alone, then both. Four runs, fresh problems, equal budget.

**[15:20] Os Capitis IX:** And if it wins?

**[15:22] Adept Ferrum Vox:** Then generation two. If the new search makes a further upgrade under the same rules, that's evidence of recursion.

**[15:31] Os Capitis IX:** And Alpöge's box?

**[15:34] Adept Ferrum Vox:** Documents none of that. No charge against anyone. It's what someone would need to show next.

**[15:42] Os Capitis IX:** So. Can AI invent the maths that builds the next AI?

**[15:47] Adept Ferrum Vox:** Maybe. It isn't evidence it happened here.

**[15:52] Os Capitis IX:** Short version, for the car.

**[15:54] Adept Ferrum Vox:** Precise targets, proofs still to come. Requires is real, once the proof lands. Analogies stay guesses until tested. A bigger toolbox isn't yet a better search.

**[16:10] Os Capitis IX:** What changes your mind?

**[16:12] Adept Ferrum Vox:** The definition in a file. Who proposed it. Proofs that compile without sorry. Then a successor that searches better because of it.

**[16:25] Os Capitis IX:** Invoice pending.
