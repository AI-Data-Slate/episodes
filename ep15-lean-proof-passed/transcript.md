# EP15 Transcript: The Lean Proof Passed. Did It Prove the Right Thing?

Video: https://youtu.be/bo6JNsaiQ_k

Generated from the timed caption track (`SRT`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] Cold Open: Put the Seal Down

**[00:00] Adept Ferrum Vox:** Scientific American's December 14, 2026 headline reports Anthropic's math results independently verified. MIT's Andrew Sutherland says all 41 published statements passed every completed check with zero failures.

**[00:20] Os Capitis IX:** Put that CONJECTURE SOLVED stamp down, Adept!

**[00:25] Adept Ferrum Vox:** I read the table, Nine.

**[00:27] Os Capitis IX:** Read his last bullet, Adept.

**[00:28] Adept Ferrum Vox:** Fine. Lean's the proof assistant checking those files, and Sutherland writes, "These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled here."

**[00:46] Os Capitis IX:** Lower the stamp.

**[00:47] Adept Ferrum Vox:** Fair. Neither of us alleges an error, and we didn't review the math ourselves. Let's separate what passed from the headline.

## [00:59] From Placeholders to Proofs

**[01:01] Os Capitis IX:** What changed by December 14? Scientific American reports that on December 12 OpenAI's Dan Roberts posted, then Alpöge contacted Sutherland. Harvard's Lauren Williams likened it to "two teenage boys trying to one-up each other."

**[01:16] Adept Ferrum Vox:** That's their reporting and Williams's opinion. Sutherland's MIT pages for OpenAI's extended Riemann and abc stay off this ledger.

**[01:28] Os Capitis IX:** Rewind to December 7. Alpöge's homepage lists Anthropic. He posted eight numbered items with an anonymous colleague "heavily heavily using Claude," and all 41 archive files use Lean's placeholder, sorry.

**[01:43] Adept Ferrum Vox:** Eight items aren't eight proved theorems.

**[01:47] Os Capitis IX:** I found the proof archives. What did Sutherland get?

**[01:49] Adept Ferrum Vox:** Fourteen proof tarballs arrived December 12 and unpacked into 15 Lean projects. Sutherland checked them with Claude Code, updating December 14.

**[02:03] Os Capitis IX:** Webpages can change.

**[02:05] Adept Ferrum Vox:** On December 13, DigiCert and Sectigo timestamped cryptographic fingerprints for those 14 archives, logs, and exports.

**[02:16] Os Capitis IX:** Like two notaries stamping fingerprints.

**[02:19] Adept Ferrum Vox:** That dates fingerprints rather than first publication or truth, and we didn't rebuild them. Still, hashed tarballs beat placeholders.

**[02:32] Os Capitis IX:** By December 15, neither Alpöge's post nor MIT's index linked a paper explaining those 41 statements. MIT linked 14 tarballs. OpenAI posted twelve manuscripts December 12 including abc and extended Riemann.

**[02:47] Adept Ferrum Vox:** Alpöge's November 20 Riemann proof ran about 17 million lines across 175,187 files. Five days later Luke Sernau and colleagues released two editions, roughly 300,000 lines readable and 76,000 compact. Michael Rubinstein added a 61-page outline and 265-page working draft.

## [03:18] What Lean Actually Checked

**[03:20] Os Capitis IX:** Next, let's inspect what Lean checked, since I found crashes under that green banner. Some external checkers, separate from Lean's own kernel, stopped on 15 of 41 statements across 9 projects. Nanoda overflowed a 16-gigabyte stack. *[modem screech, censored]*

**[03:37] Adept Ferrum Vox:** Language, Nine.

**[03:38] Os Capitis IX:** And lean4lean timed out on Vojta. That's staying on the card.

**[03:42] Adept Ferrum Vox:** Sutherland classifies those stops as tool limits rather than proof rejections, and 6 projects report every check passed.

**[03:52] Os Capitis IX:** Then leave the limits up. What actually passed?

**[03:55] Adept Ferrum Vox:** Fifteen Lean projects cover 41 published statements, 15 through named parts. That's not necessarily 41 distinct conjectures.

**[04:07] Os Capitis IX:** I found the December 7 files in his checklist.

**[04:10] Adept Ferrum Vox:** Sutherland compared the proof targets against those December 7 statement files. All 41 matched and passed Lean's own kernel using only standard axioms, with zero failures in his December 14 summary.

**[04:27] Os Capitis IX:** Project-11's proof code ran in a box with no network.

**[04:32] Adept Ferrum Vox:** Sutherland reports networkless sandboxes on 192-core AWS machines. In project-11, he built the December 7 file plus the named, unproved target against a clean copy of Mathlib. He ran Lean's default and paranoid kernels and replayed the proof dependencies fresh.

**[04:56] Os Capitis IX:** Sealed room, clean textbook. Fewer ways to change the rules.

**[05:00] Adept Ferrum Vox:** All 41 passed Lean's kernels and statement comparisons on standard axioms, while some external tools hit limits on 15.

## [05:12] Valid Proof vs. Intended Math

**[05:15] Os Capitis IX:** Now for the split between valid proof and intended math. Lean accepted the proofs, so did the files ask the right questions? That's first on Kevin Buzzard's four-question list.

**[05:26] Adept Ferrum Vox:** General advice about proof assistants.

**[05:29] Os Capitis IX:** I found separate December 7 AI-written notes at Waterloo. They say several of the 41 files define classical notions by hand, and the notes admit they didn't check those definitions against standard ones.

**[05:41] Adept Ferrum Vox:** Treating a green compiler badge as a contract review is a quick way to sign unread. That caution isn't evidence of an error. Lean's manual warns that the challenge statements and everything they import must be trusted or checked by hand.

**[06:00] Os Capitis IX:** Show that without touching Alpöge's code.

**[06:02] Adept Ferrum Vox:** This invented two-box toy is labelled aloud and on screen as invented only. It's never a finding about Alpöge. One box holds zero items while the other holds two. The customer asks if every box holds two, while the file asks if every nonempty box does.

**[06:24] Os Capitis IX:** What did Lean return?

**[06:26] Adept Ferrum Vox:** Lean accepted our proof of the weaker nonempty claim and proved the customer's stronger claim false using the empty box. With two items in both boxes as a control, both claims passed.

**[06:42] Os Capitis IX:** You promised two widgets per crate, slipped nonempty into the invoice, and shipped an empty crate past the auditor.

## [06:50] Rational ABC and Its Bridge

**[06:53] Adept Ferrum Vox:** Enough invented boxes. Let's open one real file from the 41, rational abc. The statement file runs to 51 lines, though short doesn't prove faithful.

**[07:07] Os Capitis IX:** Walk me through the math.

**[07:08] Adept Ferrum Vox:** Start with coprime positive whole numbers a and b. Their sum is c. The file uses the product of distinct prime factors and a height-3 power tower at 12 n plus 90. For each natural n, epsilon is 1 divided by the quantity n plus 1.

**[07:29] Os Capitis IX:** Did rational abc hit any checker limits?

**[07:33] Adept Ferrum Vox:** Sutherland reports every check passed for this target, and lake comparator printed "Your solution is okay!"

**[07:42] Os Capitis IX:** Does it match anybody else's abc?

**[07:45] Adept Ferrum Vox:** Sutherland's ABCBridge.lean, written with Claude Code, proves that a copied and recast version of DeepMind's Formal Conjectures abc statement follows from Alpöge's statement on the proofs' Mathlib.

**[08:00] Os Capitis IX:** One-way ticket. This theorem doesn't prove the reverse.

**[08:04] Adept Ferrum Vox:** Sutherland writes, "A bridge relates statements. It is not a check of any proof." That's positive evidence, not proof of equivalence or a natural-language ruling. Formal Conjectures' README warns unproved statements need human review.

**[08:21] Os Capitis IX:** Read the fine print. Different Lean and Mathlib versions. The bridge copies two definitions and recasts three statements instead of importing upstream. On December 15, Sutherland's page covered just 2 of the 41 published statements. *[modem screech, censored]*

**[08:37] Adept Ferrum Vox:** Thirty-nine aren't covered on MIT's bridge page. For rational abc, that one-way connection on the proofs' Mathlib is still real evidence.

## [08:50] Four Questions for Any Proof

**[08:52] Os Capitis IX:** Now try reading the proof. Rational abc's target is w072955.w765667. December 14, Elliot Glazer wrote the code "appears systematically obfuscated," while Daniel Litt called it "Anti-scientific behavior from Anthropic, IMO."

**[09:13] Adept Ferrum Vox:** Hanul Jeon wrote he didn't know if "Alpöge and his collaborators, Anthropic, or both" chose that, calling deliberate obfuscation "a profound betrayal of our collective intellectual heritage."

**[09:29] Os Capitis IX:** Alpöge described Saturday in his reply: "get green light, gotta get to Drew, programmatic replacement ensures externalizability asap". Discussing a timestamp from when they decided to hold on Thanksgiving, he mentioned "weird garbage" and preparing a Z. K. P.

**[09:44] Adept Ferrum Vox:** For context, CNBC dates Anthropic's I. P. O. to November 19, six days before Pentagon official Kirsten Davies signed her stock disclosure. A March 3 Pentagon risk designation drew a March 9 lawsuit. A September appeals ruling upheld one designation. On December 5 the labs disclosed federal cooperation on encryption.

**[10:15] Os Capitis IX:** Or consider simpler possibilities: Saturday time pressure, Z. K. P. cleanup, even confusion over whose release this was.

**[10:23] Adept Ferrum Vox:** Neither record settles why the files arrived renamed without a paper, and Lean checks w072955.w765667 strictly.

**[10:37] Os Capitis IX:** Fine for Lean. What four questions stay?

**[10:41] Adept Ferrum Vox:** One, did Lean accept all 41 on standard axioms, noting external tool limits on 15? Two, what statements in statements_only.tar.gz did they prove?

**[10:57] Os Capitis IX:** Three, MIT's December 15 page bridges just 2, leaving 39 outside with extended Riemann scoped down. Four, do they match intended math? Lean can't answer that.

**[11:08] Adept Ferrum Vox:** Anything else?

**[11:10] Os Capitis IX:** CONJECTURE SOLVED stamp back in the drawer?

**[11:13] Adept Ferrum Vox:** Back in the drawer, Nine.
