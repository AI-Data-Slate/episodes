# EP14 Transcript: Did AI Break Encryption? What the NSA & Labs Actually Said

Video: https://youtu.be/zkcCryW6-HE

Generated from the timed caption track (`json3`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] Some Cryptography

**[00:00] Os Capitis IX:** December 2, 2026. The NSA and CISA put out a joint statement. My feed says AI broke encryption.

**[00:08] Adept Ferrum Vox:** The statement says AI companies disclosed discoveries that impact the security of some cryptography currently in use. In consultation with those companies, the agencies assess no immediate and widespread threat to that cryptography.

**[00:28] Os Capitis IX:** Nobody in my feed got there.

**[00:30] Adept Ferrum Vox:** Both sentences were on the same page. Your feed stopped at the first.

## [00:37] The Chip Export Case

**[00:39] Os Capitis IX:** The other story in my feed? Smuggled Nvidia chips. Let's check the dates.

**[00:44] Adept Ferrum Vox:** Start with the announcement.

**[00:46] Os Capitis IX:** December 8, 2025. The Justice Department announced that a Houston company and its owner pleaded guilty to smuggling AI chips out of the United States.

**[00:56] Adept Ferrum Vox:** The pleas were entered on October 10, 2025. Prosecutors put the conduct between October 2024 and May 2025.

**[01:07] Os Capitis IX:** Right, and my feed says 160 million dollars of chips went straight to China.

**[01:13] Adept Ferrum Vox:** The receipt says at least 160 million dollars worth of export-controlled Nvidia H100s and H200s, and it covers exported chips and attempted exports. It's not a value delivered to China.

**[01:30] Os Capitis IX:** So it's a combined figure, not the delivery note.

**[01:33] Adept Ferrum Vox:** Near enough. Destinations are separate.

**[01:37] Os Capitis IX:** The Justice Department says China and Hong Kong, among other destinations.

**[01:41] Adept Ferrum Vox:** And the plea describes exports to places including Thailand and Taiwan before diversion.

**[01:48] Os Capitis IX:** Nvidia made the chips, and the release doesn't accuse Nvidia of anything. What about sentencing?

**[01:55] Adept Ferrum Vox:** The public docket we checked on December 14 shows sentencing scheduled for May 26, 2027.

## [02:05] Two Records, Two Dates

**[02:05] Os Capitis IX:** Come on. Smuggled AI chips, then holes in encryption. Can I draw the line?

**[02:10] Adept Ferrum Vox:** It's two dates on a page, not a line. The chip conduct ended in May 2025, and the labs say they found their weaknesses only in recent months while testing unreleased models.

**[02:24] Os Capitis IX:** Recent months could mean anything.

**[02:26] Adept Ferrum Vox:** That's the timing their statement gives. And the Justice Department release doesn't mention cryptography or encryption at all.

**[02:35] Os Capitis IX:** So what can we actually connect?

**[02:38] Adept Ferrum Vox:** The records we've cited don't establish a connection between those shipments and the cryptography research.

**[02:44] Os Capitis IX:** Fine, two folders, no arrows.

## [02:49] What the Government Said

**[02:51] Adept Ferrum Vox:** Back to December 2. There's the joint statement from the NSA, CISA and the Office of the National Cyber Director, and then the NSA's separate notice. The joint statement doesn't name a company or an algorithm.

**[03:09] Os Capitis IX:** The NSA's notice came out the same day, and the word in it is immediately. That's not a calm word.

**[03:15] Adept Ferrum Vox:** Read the whole sentence. It advises owners and vendors of national security systems to immediately accelerate the transition to post-quantum cryptography.

**[03:28] Os Capitis IX:** What's post-quantum when it's at home?

**[03:30] Adept Ferrum Vox:** The newer cryptography that NIST has published standards for. The advice is to move to it, faster.

**[03:38] Os Capitis IX:** Change the locks now, before the burglars show up.

**[03:41] Adept Ferrum Vox:** The NSA says adversaries are already collecting encrypted information to decrypt later. That's a standing warning, not evidence they have these findings.

**[03:54] Os Capitis IX:** So what's supposed to happen immediately?

**[03:56] Adept Ferrum Vox:** The government consulted the companies and assessed no immediate and widespread threat. It's the move to post-quantum cryptography they want accelerated.

## [04:09] What the Labs Said

**[04:10] Os Capitis IX:** December 5. Anthropic and OpenAI put out a joint statement. They say they found weaknesses in some cryptography protecting the internet.

**[04:18] Adept Ferrum Vox:** Separately, while testing unreleased models. They say the weaknesses are in the underlying mathematics and have always existed.

**[04:28] Os Capitis IX:** So the AI didn't make the hole, it found one.

**[04:31] Adept Ferrum Vox:** That's their claim, with three limits. They say the findings don't affect NIST's post-quantum standards, aren't an immediate public threat, and are unrelated to Anthropic's separate lattice cryptography papers.

**[04:47] Os Capitis IX:** Separately. Does that mean the same discovery twice?

**[04:51] Adept Ferrum Vox:** It only says each lab found weaknesses on its own, not that the methods match. They also say they've brought forward their own transition to post-quantum cryptography to the first half of 2027.

**[05:05] Os Capitis IX:** Great, so where's the actual paper?

**[05:07] Adept Ferrum Vox:** The statement says they're not publishing their methods or exact discovery timelines. It doesn't give us a method to check.

**[05:17] Os Capitis IX:** So it's a press release that says trust us.

## [05:22] The Researchers Push Back

**[05:25] Adept Ferrum Vox:** Now, who gets to use the models? On December 8 Anthropic changed Claude's usage rules to prohibit developing novel or improved techniques for solving the mathematical problems widely deployed cryptography relies on.

**[05:42] Os Capitis IX:** Can I still learn how locks work?

**[05:44] Adept Ferrum Vox:** Yes. That section permits learning, teaching published work, implementing or designing schemes, and unrelated maths, provided they don't serve the prohibited purposes. Anthropic also notes its safeguards may still block some legitimate work.

**[06:03] Os Capitis IX:** December 11. Cryptographers wrote an open letter to Anthropic and OpenAI, asking for access to state-of-the-art models under narrow safeguards against misuse. Axios reported more than 200 signatures on December 14.

**[06:17] Adept Ferrum Vox:** That's a big ask.

**[06:19] Os Capitis IX:** Their argument is adversaries can use other models to hunt for the same holes, so tying defenders' hands helps attackers.

**[06:26] Adept Ferrum Vox:** That's a fair argument to make, though it's an argument, not a finding.

**[06:32] Os Capitis IX:** Joan Daemen and Vincent Rijmen signed it. They designed Rijndael.

**[06:36] Adept Ferrum Vox:** They did. NIST selected it as the Advanced Encryption Standard in 2000.

## [06:44] Reported, Not Recorded

**[06:44] Os Capitis IX:** Who got told, and when? Axios reported December 14 that one unnamed person says government involvement delayed industry briefings by roughly six weeks.

**[06:54] Adept Ferrum Vox:** That's one unnamed person, so keep the label.

**[06:58] Os Capitis IX:** Six weeks, so can we date the discovery?

**[07:02] Adept Ferrum Vox:** That's a reported delay in briefing industry. Your calendar's doing rather more work than the source.

**[07:09] Os Capitis IX:** Same unnamed person, via Axios. Some outside experts first learned November 23, and large tech companies were briefed December 2 at Anthropic's headquarters.

**[07:19] Adept Ferrum Vox:** Axios did ask the NSA.

**[07:22] Os Capitis IX:** Axios says the NSA calls it protection, not a brake.

**[07:26] Adept Ferrum Vox:** Protection from what?

**[07:28] Os Capitis IX:** In a statement to Axios, NSA director General Joshua Rudd says foreign intelligence services are actively targeting the models, the research and the employees.

**[07:39] Adept Ferrum Vox:** And who checked the findings? Axios reports they've had little independent peer review.

**[07:46] Os Capitis IX:** And what about the forecast? Shangguan News reported three to six months on December 11.

**[07:52] Adept Ferrum Vox:** That's the reporter's summary. Zhejiang University associate professor Zhang Bingsheng judges the model gap at about three to six months, and researchers in China may find similar problems. His own quoted line, in our translation, is "So we have time to prepare."

**[08:14] Os Capitis IX:** So that's a forecast, not a sighting.

**[08:17] Adept Ferrum Vox:** Some briefing dates have been reported. The labs' statement withholds the methods and exact discovery timelines.

**[08:27] Os Capitis IX:** So we're missing those details.

**[08:29] Adept Ferrum Vox:** These are the events as documented in the public record.

**[08:33] Os Capitis IX:** And what happened behind closed doors?

**[08:36] Adept Ferrum Vox:** That remains outside the public record.
