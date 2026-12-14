# EP12 Transcript: The AI Math War: Who Checks What Lean Can’t?

Video: https://youtu.be/X9q0ByEZqaw

Generated from the timed caption track (`SRT`).

## [00:00] The AI math war

**[00:00] Os Capitis IX:** Scientific American calls it a math war. OpenAI posted what the magazine calls purported proofs. Can I name a winner?

**[00:08] Adept Ferrum Vox:** What passed?

**[00:09] Os Capitis IX:** OpenAI claims a proof of the Riemann hypothesis, and two outside mathematicians ran the checks on the Lean code. Every check passed for both of them. How's that for verified?

**[00:20] Adept Ferrum Vox:** Neither check tells you whether the code says what the paper claims.

## [00:26] Who posted what?

**[00:28] Os Capitis IX:** New title. Anthropic said sorry and went quiet, OpenAI pushed the proofs.

**[00:34] Adept Ferrum Vox:** Let's take the posts in order. Who said sorry?

**[00:38] Os Capitis IX:** Levent Alpöge, a mathematician at Anthropic. December seventh, he lists results he and a colleague got, quote, heavily heavily using Claude. He says the proofs are coming soon.

**[00:49] Adept Ferrum Vox:** I don't remember an announcement from Anthropic.

**[00:53] Os Capitis IX:** We found none. He posted on his own account. His archive has forty-one Lean files and every one ends in sorry.

**[01:01] Adept Ferrum Vox:** That's Lean's placeholder for a missing proof. We compiled that archive last time, and it's just the statements.

**[01:09] Os Capitis IX:** An IOU, then.

**[01:11] Adept Ferrum Vox:** What arrived five days later?

**[01:14] Os Capitis IX:** OpenAI posted twelve manuscripts with Lean proofs. Their release note names Alpöge and links his statements. It says, we wanted to share our own approach. That's a whole war with a hyperlink.

**[01:25] Adept Ferrum Vox:** It doesn't accuse anybody of anything. It does give you the address.

**[01:31] Os Capitis IX:** December thirteenth, and Alpöge's posted again. So much for going quiet. He says he sent Lean to an expert and verified it compiled.

**[01:40] Adept Ferrum Vox:** He also mentions RFC 3161, the standard for trusted timestamps.

**[01:47] Os Capitis IX:** No certificate in the post, though. No proof link either.

**[01:51] Adept Ferrum Vox:** How much of your title's left?

**[01:53] Os Capitis IX:** I liked the comma.

## [01:56] Why “sorry” leaves a blank

**[01:57] Adept Ferrum Vox:** Still looking for a villain?

**[01:59] Os Capitis IX:** I've been reading what the mathematicians said. Daniel Litt at Toronto told Scientific American, I suppose spite has always been one of the factors that motivates people to produce interesting work.

**[02:10] Adept Ferrum Vox:** Whose spite, Nine?

**[02:12] Os Capitis IX:** Litt doesn't name anyone, but listen to Nestor Guillen at NYU. He compared the companies to people running away with stolen electronics in the middle of a riot.

**[02:22] Adept Ferrum Vox:** Companies, plural.

**[02:24] Os Capitis IX:** Go back to September. OpenAI says its Navier–Stokes effort began after a rumour it later tied to Alpöge. That sounds like a race to me.

**[02:33] Adept Ferrum Vox:** That's a fair reading, but there's another one. In December, OpenAI's README leaves credit and precedence to the maths community.

**[02:44] Os Capitis IX:** Disclaimers are free.

**[02:45] Adept Ferrum Vox:** They also call the manuscripts raw research data, rather than polished academic papers. Did anyone take them up on it?

**[02:55] Os Capitis IX:** Two outsiders started checking within hours.

**[02:57] Adept Ferrum Vox:** Then you've got a race worth following.

## [03:01] What does verified mean?

**[03:04] Os Capitis IX:** Can I put one green tick over the Riemann extension, abc and Schanuel?

**[03:08] Adept Ferrum Vox:** You've got three different tests there. Does the code pass its checks? Does the statement match the paper? Who's prepared to certify both the statement and the proof for that release?

**[03:22] Os Capitis IX:** On the code, can I say MIT checked Riemann?

**[03:25] Cogitator Primus:** A building checked nothing, so kindly name the mathematician.

**[03:30] Os Capitis IX:** That would be Andrew Sutherland. Who plugged Primus back in?

**[03:34] Adept Ferrum Vox:** Sutherland rebuilt OpenAI's Lean code for the extended Riemann hypothesis. His page says all checks finished and all pass. Who else tried it?

**[03:46] Os Capitis IX:** Michael Rubinstein at Waterloo, on different machines. Every check passed there too.

**[03:51] Cogitator Primus:** Eight hundred and twenty thousand five hundred and thirty-six declarations, each derived again from the axioms.

**[03:59] Os Capitis IX:** Redoing every sum from scratch. Call it most of a million.

**[04:04] Cogitator Primus:** I shall not.

**[04:05] Os Capitis IX:** Both men used Claude Code to run the checks. Anthropic's product helping mark OpenAI's homework.

**[04:11] Adept Ferrum Vox:** How's the rest of the homework looking?

**[04:14] Os Capitis IX:** I pulled up Sutherland's abc page. Three out of four challenges there pass, including abc itself. Comparator rejects the remaining one.

**[04:23] Adept Ferrum Vox:** That leaves Schanuel, also on Sutherland's site.

**[04:27] Os Capitis IX:** All nine challenges are marked passing. Hang on, the header still says running.

**[04:32] Cogitator Primus:** At the December twelfth update, one replay from scratch was still marked running. Their reports, mind. We did not run the build.

**[04:42] Os Capitis IX:** I'll need a smaller tick.

## [04:45] One rejected challenge vs. abc

**[04:45] Adept Ferrum Vox:** You've left a red mark on abc.

**[04:48] Os Capitis IX:** Two things bother me there. First, that rejection. What's Comparator comparing?

**[04:53] Cogitator Primus:** It checks a solution against a challenge. Sutherland traced this mismatch to a supporting theorem. Its statement is identical on both sides, but the proofs of that little theorem differ.

**[05:06] Os Capitis IX:** Is abc dead or isn't it?

**[05:08] Adept Ferrum Vox:** That mismatch doesn't refute abc. Comparator still rejects the challenge.

**[05:15] Os Capitis IX:** I'm leaving that red mark there.

**[05:17] Cogitator Primus:** I should hope so.

**[05:19] Os Capitis IX:** Here's the other thing, Adept. OpenAI's own files contain sorry. Sutherland counts eleven sorry warnings, so who's apologising now?

**[05:29] Adept Ferrum Vox:** How many errors?

**[05:30] Os Capitis IX:** Zero.

**[05:31] Adept Ferrum Vox:** Searching for a word isn't a proof technique, Nine.

**[05:36] Cogitator Primus:** Those warnings come from the challenge files. The proof is left blank there deliberately.

**[05:41] Os Capitis IX:** Like the space for my answer on an exam paper.

**[05:44] Adept Ferrum Vox:** Precisely. The solution must prove the same statement using only the permitted axioms.

**[05:52] Os Capitis IX:** Alpöge's December archive was the exam paper. OpenAI handed in answers too.

**[05:57] Cogitator Primus:** The answers are what get marked.

## [06:01] What Lean does not check

**[06:01] Adept Ferrum Vox:** Let's go back to the Riemann extension. Bar two is whether the statement matches the paper. Now the kernel showed that the Riemann hypothesis follows from the axioms, and

**[06:13] Cogitator Primus:** The kernel showed that a Lean statement follows from the axioms. Whether that statement is the Riemann hypothesis is for a reader to judge. A kernel holds no opinion on meaning.

**[06:25] Adept Ferrum Vox:** That's the more careful wording. Both checkers made that distinction.

**[06:31] Os Capitis IX:** I did find a gap in what got checked.

**[06:33] Adept Ferrum Vox:** Careful. An error or a limit on what was checked?

**[06:37] Os Capitis IX:** In the family that includes Schanuel, OpenAI says the Comparator statements don't cover the papers' general tensor bounds.

**[06:45] Adept Ferrum Vox:** Coverage, then. No mistake shown.

**[06:48] Os Capitis IX:** The machine marks the working, and a person checks it's the right question.

**[06:53] Cogitator Primus:** Tolerable.

**[06:54] Adept Ferrum Vox:** Bar three, then. Who certified both the statement and the proof?

**[06:59] Os Capitis IX:** Through December thirteenth, we found none for OpenAI's release. Look what I found in November.

**[07:05] Adept Ferrum Vox:** Who signed it?

**[07:06] Os Capitis IX:** The Lean FRO and the Mathlib Initiative. They certified Alpöge's statement and proof.

**[07:12] Cogitator Primus:** That was the classical Riemann hypothesis. The certificate does not transfer to December.

**[07:18] Os Capitis IX:** I'd been holding that sorry against him.

## [07:22] Can I do this at home?

**[07:24] Adept Ferrum Vox:** What's that you're pricing up?

**[07:26] Os Capitis IX:** A bigger model so I can do this at home. OpenAI reports an average of three hours of thinking compute per result. I've waited longer than that for a render.

**[07:37] Adept Ferrum Vox:** That's an internal model, and the README doesn't describe the full procedure. What did OpenAI use back in September?

**[07:48] Os Capitis IX:** About ten thousand agents at once, according to OpenAI.

**[07:51] Adept Ferrum Vox:** How long till they got a result?

**[07:54] Os Capitis IX:** About eighty-eight hours from launch.

**[07:56] Cogitator Primus:** For its August result, Anthropic describes an unreleased model dispatching about sixty subsidiary agents. Hostile reviewers worked blind to one another.

**[08:06] Os Capitis IX:** Over six hundred approaches in the first session. Not even a partial proof!

**[08:12] Cogitator Primus:** Failed searches and uneven effort. Hardly a download.

**[08:17] Os Capitis IX:** How much was the model and how much was the scaffolding?

**[08:20] Adept Ferrum Vox:** You can't separate them from those accounts.

**[08:23] Os Capitis IX:** Anthropic reports a separate experiment. Their researchers used three personal subscriptions. I can buy those.

**[08:30] Adept Ferrum Vox:** Fair find. With their own scaffold, they put a known theorem into Lean in three days. They didn't discover it.

**[08:39] Os Capitis IX:** Do the researchers come with the subscription?

## [08:44] What got faster?

**[08:46] Adept Ferrum Vox:** How quickly can they write checked code, and can we keep up with the reading?

**[08:52] Os Capitis IX:** Look at Fermat's Last Theorem. Kevin Buzzard's running a five-year project to put it into Lean. Guess how long Anthropic says it took them.

**[09:00] Adept Ferrum Vox:** Anthropic reports eleven days of formalization. You've stopped just before the bill, Nine. How does Buzzard finish that comparison?

**[09:11] Os Capitis IX:** But I do wonder if they spent more money.

**[09:14] Adept Ferrum Vox:** Their goals differed, and Anthropic built on existing libraries and projects. You can't measure a speedup from that comparison.

**[09:24] Os Capitis IX:** What about reading OpenAI's work? David Loeffler told Scientific American it didn't seem to use the methods of contemporary number theory. It's not a nice feeling, he said. Michael Harris wondered whether anyone would want to study the theory.

**[09:38] Adept Ferrum Vox:** Human review remains a bottleneck. Anthropic says understanding a new result well enough to trust it can take months, even years.

**[09:49] Os Capitis IX:** How close together were those Riemann releases?

**[09:52] Cogitator Primus:** Alpöge released his Riemann proof on November twentieth.

**[09:56] Os Capitis IX:** OpenAI's release was December twelfth. That's only weeks apart, Primus.

**[10:01] Cogitator Primus:** Shared tools and competitive timing are possible explanations. I have another suspicion.

**[10:07] Adept Ferrum Vox:** Label it, Primus.

**[10:09] Cogitator Primus:** Hypothesis. A shared threshold in what these systems can do.

**[10:14] Os Capitis IX:** I've got my title. Both Riemann replays passed. Checking what the statements mean still needs readers.

**[10:21] Adept Ferrum Vox:** OpenAI's contents page has another heading for you. Arithmetic tensor geometry, periods and transcendence.

**[10:31] Os Capitis IX:** You'll need a bigger wall.
