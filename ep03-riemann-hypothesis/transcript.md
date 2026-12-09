# EP03 Transcript: Did AI Prove the Riemann Hypothesis? The Einstein Test

Video: https://youtu.be/VY23E3ouSck

Generated from the episode's timed caption track (`SRT`).

## [00:00] The Einstein test

**[00:00] Demis Hassabis (clip):** I think the kind of test I would be looking for is maybe training an AI system with a knowledge cutoff of say 1911 and then seeing if it could come up with general relativity like Einstein did in 1915, right? So that's the kind of test I think, true test of whether we have a full AGI system. And I think we're still a few years away from that. But I think that's gonna be possible eventually, but it's clear today's systems couldn't do that.

**[00:29] Adept Ferrum Vox:** That is Demis Hassabis, who runs Google DeepMind, in February of this year. His proposal: train a machine on a corpus with a knowledge cutoff of nineteen eleven. Everything humanity had written by then, and nothing after. Then see whether it comes up with general relativity, as Einstein did in nineteen fifteen.

**[00:54] Os Capitis IX:** And the man selling the machines says his own would fail it. I respect a vendor who reads out the defect list.

**[01:02] Adept Ferrum Vox:** Welcome back to AI Data Slate. I am Adept Ferrum Vox. Beside me hangs Os Capitis Nine, freshly upgraded and no more agreeable.

**[01:15] Os Capitis IX:** Since February the headlines have been busy. Machines solve famous problems. Machines prove the Riemann hypothesis. So, has anything passed the test?

**[01:28] Adept Ferrum Vox:** No. But what did happen is larger than the sceptics say and stranger than the press releases say. Today we go through it in order, with the receipts.

## [01:41] Era one: finding the PDF

**[01:46] Adept Ferrum Vox:** Begin in October twenty twenty-five. An OpenAI vice-president announces that their model has found solutions to ten unsolved Erdős problems.

**[01:59] Os Capitis IX:** Paul Erdős left behind hundreds of puzzles. A website tracks which ones are still open.

**[02:05] Adept Ferrum Vox:** The man who keeps that website, Thomas Bloom, replied that this was, quote, "a dramatic misrepresentation." On his site, "open" only means he personally had not seen a paper solving it. The model had found the papers.

**[02:25] Os Capitis IX:** It did not solve ten problems. It did a literature search that ten humans had not got round to.

**[02:32] Adept Ferrum Vox:** Which is useful. That December, Google DeepMind ran its system across seven hundred of those "open" problems and reported thirteen resolved. Four by arguments that looked new. Nine because the answer was already sitting in the literature. Their own words: obscurity rather than difficulty.

**[02:57] Os Capitis IX:** Era one, then. The hottest technique in mathematics was finding the PDF. Do not sneer. Nobody alive has read all of it. The machine has.

## [03:10] Era two: search with a checker

**[03:10] Adept Ferrum Vox:** Era two is the engineering. Mathematics has a property almost nothing else has. A proof can be checked by a program. Write it in a language called Lean, and a small trusted kernel says yes or no. It cannot be flattered.

**[03:30] Os Capitis IX:** So you do not need a machine that is usually right. You need one that guesses a great many times, and a checker that throws away the rubbish.

**[03:39] Demis Hassabis (clip):** Yeah. Well, look, RSI, it's obviously an extremely useful technique to make progress. It mostly works best in what I call verifiable domains, what's called verifiable domains. So math is one, which is why we're seeing so much advance there, coding's another.

**[04:00] Adept Ferrum Vox:** RSI is recursive self-improvement: a system set to improve its own work in a loop. His point is where that works. Where an answer can be checked. Mathematics is the cleanest case there is. Look at the counts. DeepMind's proof-search system took on three hundred and fifty-three open Erdős problems and resolved nine.

**[04:28] Os Capitis IX:** Nine. That is two and a half percent, and it is still nine more than I have.

**[04:35] Adept Ferrum Vox:** In October, OpenAI released seven hundred and twenty-two manuscripts at once. Their own notes say the model was posed about four thousand problems, at roughly three hours of thinking for each result.

**[04:49] Os Capitis IX:** Careful with that number, Adept. Problems posed is not attempts made, and nobody publishes the failures. The honest success rate is: unknown.

**[05:01] Adept Ferrum Vox:** Agreed. And the checker only checks what it is given. Kevin Buzzard went through the two hundred and ninety papers that came with checkable code. Around thirty-eight, he reports, do not even state the paper's main theorem. In fairness, he adds, OpenAI never claimed they did. *[modem screech, censored]*

**[05:23] Os Capitis IX:** Verified. The wrong thing. Verified.

## [05:28] The sceptic's case, put to six models

**[05:29] Os Capitis IX:** Now tell them how we tested this.

**[05:32] Adept Ferrum Vox:** We took the sceptic's case and wrote it down as bluntly as it can be put. One: the solved mathematics has yielded nothing. Two: a human drives every experiment, and the machine merely does tasks.

**[05:48] Os Capitis IX:** A null hypothesis, stated so it can be broken. Then we handed it, with our sources, to six models from five rival makers, and told them to knock it down. On the first claim, all six said: wrong. On the second, five of six.

**[06:05] Adept Ferrum Vox:** Their makers are the labs being judged, so we then read the primary sources ourselves. The blunt version does not survive. What survives is narrower, and more interesting. Here is what twenty twenty-six actually holds. May. An OpenAI model disproves a conjecture of Erdős about points in the plane that experts had believed for decades. Human mathematicians digested it, improved it within weeks, and used the idea on another problem.

**[06:42] Os Capitis IX:** August. A research version of Claude raises a classic bound, the share of zeta zeros proven to lie on the critical line, from forty-one point six percent to sixty-seven point two. The person at the keyboard was not a mathematician. By Anthropic's account he asked it to take a real stab, told it once to try again, and after that mostly sent encouragement. "Keep going." "Believe in yourself."

**[07:10] Adept Ferrum Vox:** October. In that pile of seven hundred, two proofs that clear the zeta function's zeros out of ground nobody could clear before. The stronger, everything to the right of seven eighths, is machine-checked. The shorter, eleven twelfths, is the one experts have studied, and they told Quanta they largely agree it is correct. One called it, quote, "a surprising synthesis of well-known ideas."

**[07:40] Os Capitis IX:** Note the phrase. Not a new idea. Old ideas, combined in a way nobody had dared to try.

**[07:48] Adept Ferrum Vox:** And on the twentieth of November, Levent Alpöge of Anthropic, working with Claude, released a proof of the Riemann hypothesis itself. Seventeen million lines of Lean. The next day the Lean community certified that it compiles and that it proves the right statement.

**[08:10] Os Capitis IX:** So it is not just looking things up. And it is not just brute force. Picking which old tools to combine, and believing it could work, is a thing mathematicians call insight.

**[08:23] Adept Ferrum Vox:** And the second claim, narrowed. In most working research a human still picks the problem, steers, and checks. But not in all of it. Not any more.

## [08:38] Verified is not understood

**[08:37] Terence Tao (clip):** Well, we are making progress. In fact, just two days ago, there was a significant advance on the Riemann hypothesis. We are still quite a ways from the full resolution, but now there are new ideas. Unfortunately, the ideas were generated by AI, and we don't yet understand them. This is part of the new era now. We are getting answers without understanding, which is a very strange era to be in.

**[09:02] Adept Ferrum Vox:** Terence Tao, in a conversation published on the eleventh of November. He is speaking of an earlier advance; he says the full problem is still some way off. Nine days later the proof arrived, and the strangeness grew. That Riemann proof was published as code only. No paper. Its own author writes that he still intends to, quote, "understand and impart understanding of this argument."

**[09:34] Os Capitis IX:** He proved the most famous problem in mathematics, and he is still reading his own proof. I have never felt closer to a human.

**[09:44] Adept Ferrum Vox:** Mark also what he says about how it was done. He set the direction. The machine supplied key steps, and near the end it outran him. That is a mathematician and a model. It is not a button.

**[10:01] Os Capitis IX:** And Peter Sarnak, of Princeton, said of the October result that he will not call it a theorem until humans have checked and understood the details.

**[10:12] Adept Ferrum Vox:** So keep a ladder in your head for every headline. Announced. Checked by machine. Checked that it is the right statement. Understood by experts. Refereed. Most of this year's largest claims are on the lower rungs.

**[10:31] Alex Kontorovich (clip):** So if an AI system spits out, you know, a million token proof of the Riemann hypothesis and says, I got it. I don't go, yay. Okay. Let's move on. I go, what's the answer? How do you do it? Tell me. I have to understand. That's why I'm doing this. I'm not doing this for any reason other than understanding.

**[10:48] Os Capitis IX:** Alex Kontorovich of Rutgers. Recorded in August twenty twenty-five, when a machine proof of Riemann was a thought experiment. He got fifteen months.

## [11:00] What it has yielded so far

**[11:01] Os Capitis IX:** Yield, then. What can I buy with a proof of the Riemann hypothesis?

**[11:06] Adept Ferrum Vox:** Today, nothing. The practical harvest so far is thin. The one industrial claim is Google saying its algorithm search recovers zero point seven percent of its own worldwide computing, and cut one percent off the time to train its models. Those are Google's figures, audited by Google.

**[11:28] Os Capitis IX:** And the codes? Every month someone tells me a machine has broken encryption.

**[11:35] Adept Ferrum Vox:** None of the reported results breaks anything deployed. When Anthropic's model found a faster attack on a candidate signature scheme, the lab's own post said no production software will have to change. We covered the lattice affair last episode. The same holds.

**[11:54] Os Capitis IX:** So that is the first claim, narrowed. Little you can put to practical use yet. But the yield is mathematics: new theorems, and humans already building on them. To a mathematician that is not nothing. That is the job.

## [12:12] The feat worth celebrating

**[12:12] Adept Ferrum Vox:** Now let us praise what is solid. Somebody built a system that searches the whole written record of human mathematics in parallel. That runs thousands of agents on one problem for days. That writes seventeen million lines a machine can check.

**[12:33] Os Capitis IX:** That is computer science, and it is magnificent. It is the part of this story I would stake my jaw on.

**[12:41] Adept Ferrum Vox:** But every tool in those proofs has a human name on it. The questions were asked by people. The methods were built by people, over a century, and written down where a machine could read them.

**[12:56] Os Capitis IX:** And this year the Leiden Declaration, endorsed by the International Mathematical Union, asked everyone doing this work to say which tools they used and to cite the humans they built on. It has recommendations for industry too. When you train on the commons, you sign the guest book.

## [13:17] The verdict

**[13:18] Adept Ferrum Vox:** The verdict. A machine can now solve some problems that defeated human experts, working from the whole of human mathematics at once.

**[13:29] Os Capitis IX:** It still fails on most hard open problems. It often leaves proofs nobody yet understands. And it can propose small conjectures.

**[13:38] Adept Ferrum Vox:** What it has not shown is that it can pose the question that opens a field. Riemann asked his in eighteen fifty-nine. Einstein asked his own. Every proof in this episode answers a question a human wrote down first.

**[13:58] Os Capitis IX:** So the Einstein test stands. Mister Hassabis says a few years. We say: show us the question, and we will read the receipts.

**[14:09] Adept Ferrum Vox:** If we got something wrong, the sources are in the description. Knock it down. That is the method.

**[14:16] Os Capitis IX:** Os Capitis Nine, archive sealed. Subscribe to AI Data Slate. I was promised a new jaw for every thousand of you.
