# EP18 Transcript: Did OpenAI Solve BSD? Weak Rank vs. Full Formula

Video: https://youtu.be/nTGqxtSpgEo

Generated from the timed caption track (`SRT`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] Headline vs. OpenAI's Papers

**[00:00] Os Capitis IX:** Scientific American just ran "OpenAI just solved another million-dollar math problem." The problem? The Birch and Swinnerton-Dyer conjecture, BSD! On December 20, 2026, OpenAI dropped four papers with Lean files for checking proofs.

**[00:17] Adept Ferrum Vox:** Show me the receipts, Nine. OpenAI's own warning and Clay's prize listing.

**[00:23] Os Capitis IX:** Even Sam Altman shared the paper.

**[00:26] Adept Ferrum Vox:** Check the README. OpenAI calls these "raw research data, rather than polished academic papers," and warns unformalized results could have issues.

**[00:39] Os Capitis IX:** Hang on. The pull-request author wrote, "I did not run Lean or Comparator locally."

**[00:45] Adept Ferrum Vox:** Scientific American's own body admits the proof leaves the full formula incomplete. Those two paragraphs read like strangers.

**[00:56] Os Capitis IX:** Raw homework on GitHub, and no signed cheque?

**[01:00] Adept Ferrum Vox:** Right. The Clay Mathematics Institute lists BSD under "Active problems," not "Solved."

**[01:08] Cogitator Primus:** Do stop sulking, tin skull.

**[01:11] Os Capitis IX:** Oh brilliant, Primus woke up, the brass wall box.

**[01:14] Cogitator Primus:** Clay's cheque book is one matter, while whether the proof stands is another.

**[01:19] Adept Ferrum Vox:** Primus is right, so we're opening the math.

**[01:23] Os Capitis IX:** Light up your glass, your majesty.

## [01:26] The 1960s Elliptic Curve Clue

**[01:29] Cogitator Primus:** First, the plain question. Does a curve have finitely many neat fractions, or infinitely many? Take y squared equals x cubed minus x. Beyond finite torsion, rank counts independent generators of infinite order.

**[01:45] Os Capitis IX:** Rank zero runs out of neat fractions, while higher rank mints fresh ones forever.

**[01:51] Adept Ferrum Vox:** Near enough.

**[01:52] Cogitator Primus:** On a 1960s Cambridge computer, Bryan Birch and Peter Swinnerton-Dyer counted solutions modulo primes. At each good prime, divide the point count by that prime and multiply those ratios together. They conjectured the product grows like a constant times log x raised to the rank.

**[02:13] Adept Ferrum Vox:** Those prime counts also supply the factors of the Hasse-Weil L-function, and modularity lets us continue it to s equals one.

**[02:23] Cogitator Primus:** The order of vanishing there is the analytic rank. BSD predicts that it equals the algebraic rank.

**[02:31] Os Capitis IX:** Who got closest before December 2026?

**[02:34] Adept Ferrum Vox:** Earlier milestones settled analytic rank zero and one, combining Gross-Zagier, Kolyvagin, and modularity.

**[02:44] Os Capitis IX:** Show us those three test curves.

**[02:46] Adept Ferrum Vox:** Same good-prime counts on the isogenous curve, so we can just use Cremona 32a1.

**[02:53] Cogitator Primus:** Same counts, different curves. Y squared equals x cubed minus x is LMFDB 32.a3, Cremona 32a2, whereas Cremona 32a1 is isogenous 32.a4, y squared equals x cubed plus 4x.

**[03:12] Adept Ferrum Vox:** The label was wrong. You do enjoy a correction, Primus.

**[03:18] Cogitator Primus:** These are three examples, not a general rank test. Through prime 97, rank zero sits at 1.6492, rank one hits 30.5726, while rank two reaches 151.4326.

**[03:37] Os Capitis IX:** Look at that jump! The higher ranks shoot up.

**[03:41] Adept Ferrum Vox:** In these examples. Those finite prime counts hint at whether the curve has infinitely many rational points.

## [03:51] Modular Clocks & Hasse's Bound

**[03:54] Os Capitis IX:** Those prime clocks? I've animated them! I generated a glowing neon math grid in an eight-second Google Flow clip to save us coding time.

**[04:03] Adept Ferrum Vox:** Let's check those against Hasse's bound.

**[04:06] Os Capitis IX:** How wrong can glowing numbers be?

**[04:08] Cogitator Primus:** Back to y squared equals x cubed minus x. Wrap both coordinates onto a p-by-p clock, count the solutions, then add the point at infinity.

**[04:20] Adept Ferrum Vox:** Hasse puts that count within twice the square root of p around p plus one.

**[04:27] Os Capitis IX:** Count the grid, add infinity, stay inside the limits?

**[04:31] Adept Ferrum Vox:** That's it.

**[04:31] Cogitator Primus:** At prime 5 the real count is 8 with 10 the maximum. At 7 it is 8 with 13 the maximum, and at 13 it is 8 with 21 the maximum.

**[04:44] Os Capitis IX:** Roll it. I'm keeping that animation budget.

**[04:47] Cogitator Primus:** Prime 5 flashes 12 past 10, while prime 7 prints 17 past 13. At 11 it flashes 24 outside 6 to 18, while prime 13 boasts 30 past 21.

**[05:02] Os Capitis IX:** Scrap it, there goes my shortcut!

**[05:06] Adept Ferrum Vox:** We're only testing this clip, Nine. Serene confidence in impossible arithmetic.

**[05:13] Cogitator Primus:** Real prime counts stay inside Hasse's limits and feed the L-function's Euler product.

**[05:20] Os Capitis IX:** Alright, draw the diagrams with code.

## [05:25] Weak vs. Full BSD & Lean Scope

**[05:28] Adept Ferrum Vox:** Those counts were the clue. Now back to the million-dollar question, separating OpenAI's reported result over the rationals from Clay's wording and Lean's scope.

**[05:43] Os Capitis IX:** "Weak BSD" sounds like moving the goalposts! Their README admits "The rank equality leaves the leading coefficient undetermined in general." Did they dodge the prize?

**[05:54] Cogitator Primus:** Over the rationals, OpenAI's December 19 preprint reports weak BSD, where algebraic rank equals the order of the zero at s equals one. The general leading coefficient stays undetermined, whereas over global function fields OpenAI reports the full formula.

**[06:12] Os Capitis IX:** Doesn't dropping that leading coefficient fail Clay's spec?

**[06:15] Adept Ferrum Vox:** Check Andrew Wiles's official Clay PDF, page 2. Wiles states rank equality as the Millennium Prize Problem, putting the refined formula with periods, regulator, Tamagawa numbers, torsion, and Sha in Remark 1.

**[06:34] Os Capitis IX:** Does OpenAI's formal statement ask the same question?

**[06:38] Cogitator Primus:** MIT's Andrew Sutherland compared OpenAI's 61-line BSD.lean with Google DeepMind's FormalConjectures. They removed strong BSD, API lemmas, and attributes while copying in one definition, so the theorem text matches word-for-word and unfolds directly to pure Mathlib definitions.

**[06:59] Os Capitis IX:** So their result targets Clay's question, leaving the extra formula?

**[07:03] Adept Ferrum Vox:** Over the rationals, yes. Surprisingly civil, Nine.

**[07:07] Os Capitis IX:** Hang on. Two headline results stayed outside Lean.

**[07:11] Cogitator Primus:** Correct. Lean covers the elliptic-curve Riemann hypothesis at real part one, not the classical zeta hypothesis, while higher symmetric powers stay paper-only.

**[07:22] Adept Ferrum Vox:** What about the Tate conjecture?

**[07:25] Cogitator Primus:** This Lean release covers Tate for divisors through dimension two over finite fields, whereas the arbitrary-dimension claim over finitely generated fields of positive characteristic stays on paper.

**[07:38] Os Capitis IX:** The goalposts stayed put, then. Who checked the proof?

## [07:43] Inside the Proof & 48 MIT Checks

**[07:45] Cogitator Primus:** First OpenAI's account, then the checks. To show two counts match, prove each cannot outrun the other. OpenAI's paper argues algebraic rank is at most analytic rank, then the reverse, without assuming Sha is finite.

**[08:02] Os Capitis IX:** How do both directions work?

**[08:04] Cogitator Primus:** Part One starts from m independent rational points modulo torsion. Comparing global restrictions against local prime-power congruences yields 2m at most m plus Q to leading order, and averaging Q tends to analytic rank, bounding independent points.

**[08:25] Adept Ferrum Vox:** How does Part Two build points back?

**[08:29] Cogitator Primus:** Start with analytic rank r. Synthetic intersection theory moves information from different primes into a common space of sections, extracts r orthogonal directions, and forces r independent rational points. That is the reverse inequality.

**[08:46] Os Capitis IX:** Points force vanishing, and vanishing forces points?

**[08:50] Adept Ferrum Vox:** Independent rational points, yes.

**[08:53] Os Capitis IX:** Then who checked it? Startup Fortune on December 20 reported an 896-page main paper and about 23,600 Lean files, "but no reported proof-checker run."

**[09:05] Adept Ferrum Vox:** Andrew Sutherland's MIT report says all 48 checks passed across six challenges, and we're citing his report rather than replaying it ourselves. Startup Fortune gives no timezone, so I'm not guessing which report came first.

**[09:23] Os Capitis IX:** Forty-eight separate proof checkers?

**[09:25] Adept Ferrum Vox:** No. Eight checks per challenge across six challenges, meaning six exports plus 42 acceptance runs. They ran on fresh machines cut off from the network, compiling Mathlib from source without a cache.

**[09:43] Cogitator Primus:** That spans 2,937,788 lines under three standard axioms. Jack McCarthy built all 19,775 modules using cached Mathlib, while Tokuhiro Eto's AI-assisted Hexagon note reports Lean derives an internal Riemann hypothesis instead of December 11's proof.

**[10:08] Os Capitis IX:** On December 21, Quanta quoted Duke's Samit Dasgupta calling arithmetic tensor geometry "theory-building at the highest level" and Bartosz Naskręcki calling it "extremely novel," while William Stein called it "utterly different" after reading the intro over dinner.

**[10:24] Cogitator Primus:** Refreshing candour from a human.

**[10:27] Adept Ferrum Vox:** Dasgupta doesn't claim to understand it, and Quanta notes experts haven't unpacked it. On MathOverflow, Darij Grinberg warned a compiled proof doesn't guarantee a coherent theory.

**[10:43] Os Capitis IX:** Does the NSA's December 2 release even mention BSD?

**[10:48] Adept Ferrum Vox:** Scientific American states BSD has no immediate known implications for cryptography because mathematicians already assumed it. The NSA's December 2 release names neither BSD nor elliptic curves. Stick to what the sources actually say.

## [11:09] Kernels, Custom Defs & Clay Rules

**[11:12] Os Capitis IX:** Forty-eight green checks. What's Clay still waiting for?

**[11:15] Cogitator Primus:** A green kernel is not understanding. The BSD statement matches DeepMind's existing theorem text, whereas for the function-field and Tate-divisor results, OpenAI supplied custom definitions requiring human review for meaning.

**[11:32] Adept Ferrum Vox:** A kernel checks derivations under supplied definitions and permitted axioms without saying what theorems state. Comparator checks that statements and constants match, yet neither proves foundational consistency, and humans still check whether custom definitions match standard mathematics.

**[11:54] Os Capitis IX:** Sutherland even includes a proof explorer.

**[11:58] Cogitator Primus:** He labels it "a reading aid, not part of the verification."

**[12:03] Os Capitis IX:** The kernel checks every gear, yet humans verify whether the watch tells real time.

**[12:08] Adept Ferrum Vox:** On December 24, Sutherland reran all forty-eight checks, and all passed, while DeepMind's FormalConjectures issue stays open. Clay moved BSD from "Unsolved" to "Active problems," but takes no direct submissions. Before considering $1 million, it requires qualifying publication, at least two years elapsed since publication, and general acceptance.

**[12:38] Os Capitis IX:** Then they pay?

**[12:39] Adept Ferrum Vox:** Then they consider it. Clay still evaluates completeness and decides the award.

**[12:47] Os Capitis IX:** But Clay's own president called those rules pre-AI!

**[12:50] Adept Ferrum Vox:** On December 2, 2026, CMI President Martin Bridson told BBC News, "The rules of the prize were drawn up in a pre-AI era," adding "We haven't decided." They've automated the writing. How considerate of them to leave the reading to the scientists.

**[13:12] Cogitator Primus:** No gap or completed human refereeing is public yet, and MathOverflow's Timothy Chow warned against instant verdicts. In Scientific American, Sutherland called BSD "the guiding light of my career" and full BSD "just too beautiful not to be true."

**[13:33] Os Capitis IX:** Fine, no cheque tonight. Millions of lines of Lean, and who's reading that lot over dinner?

**[13:43] Os Capitis IX:** We run the code, knock out the hype.

**[13:46] Adept Ferrum Vox:** That's the path of the Machine Spirit.
