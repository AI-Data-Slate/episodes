# EP07 Transcript: Chrome's Ides of March 2027 Encryption Cutoff. Is RSA Safe?

Video: https://youtu.be/44RK18QI2u8

Generated from the episode's timed caption track (`SRT`).

## [00:00] Cold Open: The Ides of March Cutoff

**[00:00] Os Capitis IX:** March the fifteenth, twenty twenty-seven. The Ides of March. RSA's got a funeral date, Adept.

**[00:09] Adept Ferrum Vox:** RSA isn't on the notice. Chrome intends to stop trusting certificate authority keys on P-256.

**[00:18] Os Capitis IX:** Who broke P-256?

**[00:21] Adept Ferrum Vox:** The December second joint statement doesn't say. The NSA, CISA and the National Cyber Director's office said American companies had disclosed discoveries that affect some cryptography in use.

**[00:36] Os Capitis IX:** Discoveries. Panic, then?

**[00:39] Adept Ferrum Vox:** Same statement. They assess it doesn't present an immediate and widespread threat.

## [00:46] What the Government Actually Said

**[00:49] Os Capitis IX:** Anthropic's late-November lattice papers broke post-quantum, Adept. And BankingNewsAI says the NSA told national-security-system operators to accelerate. Immediately.

**[01:01] Adept Ferrum Vox:** Papers first. They describe a quantum attack, and CIRG says it needs vastly more computation than previous attacks on deployed ML-KEM and ML-DSA.

**[01:14] Os Capitis IX:** A dearer way of not getting in.

**[01:16] Adept Ferrum Vox:** Near enough.

**[01:18] Os Capitis IX:** Then the papers were the disclosure. Same week, and they've got a title.

**[01:23] Adept Ferrum Vox:** That's a guess wearing a date. Same week isn't same thing.

**[01:29] Os Capitis IX:** Decrypt's got the FT quoting the NCSC's Ollie Whitehouse. A discovery, new and valid. And separate from those papers, apparently.

**[01:40] Adept Ferrum Vox:** Separate is the word I wanted. Now the statement. Read me the threat line. *[modem screech, censored]*

**[01:48] Os Capitis IX:** "Immediate."

**[01:50] Adept Ferrum Vox:** The whole sentence, please.

**[01:52] Os Capitis IX:** Ugh. "Do not present an immediate and widespread threat."

**[01:57] Adept Ferrum Vox:** Both halves. That wording doesn't rule out an immediate, narrow threat. And the statement names no algorithm, no method, no company.

**[02:09] Os Capitis IX:** That's what rattles you?

**[02:10] Adept Ferrum Vox:** I can argue with a claim, Nine. I can't argue with a blank, and I don't care for it.

## [02:19] Chrome's P-256 Cutoff, and Why

**[02:22] Adept Ferrum Vox:** From the fifteenth of March, Chrome intends to show a full-page warning on sites whose certificates chain to a P-256 certificate authority key.

**[02:32] Os Capitis IX:** Certificate authority key. In English?

**[02:36] Adept Ferrum Vox:** The key a certificate authority signs with when it vouches for a site.

**[02:41] Os Capitis IX:** The stamp in the passport.

**[02:44] Adept Ferrum Vox:** The stamp the passport office uses. Leaf certificates on P-256 aren't affected for now, only the CA keys.

**[02:57] Os Capitis IX:** Google's own figures, as of December second, say those stamps cover about a quarter of unexpired certificates. That's a break, Adept.

**[03:07] Adept Ferrum Vox:** On that snapshot, more than 99% of those certificates were due to expire before the date. Expiry's a chance to renew, but it isn't a guaranteed migration.

**[03:20] Os Capitis IX:** Then why the hurry?

**[03:22] Adept Ferrum Vox:** Authentication. Chrome's root program says a forged CA signature produces a certificate Chrome will trust. A worry, not a reported forgery.

**[03:34] Os Capitis IX:** Filippo Valsorda, the cryptographer, read the NSA advisory. Says get off 256-bit elliptic curves.

**[03:41] Adept Ferrum Vox:** That's his reading. As BankingNewsAI and Valsorda reproduce it, the list flags curves other than P-384 or P-521. RSA isn't on it.

**[03:54] Os Capitis IX:** RSA's fine, then. Thumbnail sorted.

**[03:58] Adept Ferrum Vox:** Being left off a list isn't a clean bill of health. The clause I don't like is Chrome's. It may move the date earlier, with less notice. *[modem screech, censored]*

## [04:12] The Exhibit: We Tested It Ourselves

**[04:10] Os Capitis IX:** Earlier. Brilliant.

**[04:13] Os Capitis IX:** The Exhibit. We pointed openssl at sites you use.

**[04:18] Adept Ferrum Vox:** One location, December fifth. Two questions. Which curve signs, and which key exchange protects the traffic. Google Search, YouTube and Gmail chain through Google Trust Services WE2, on P-256.

**[04:37] Os Capitis IX:** Outside checks, December fourth, the day before ours. i10X says 19 of the 40 big sites it sampled chained to a P-256 CA.

**[04:48] Adept Ferrum Vox:** Skimwire's December fourth sample found an alternate RSA chain already on every flagged site. Their certificates expire before the deadline anyway.

**[05:00] Os Capitis IX:** Other question, then. GitHub's insecure.

**[05:04] Adept Ferrum Vox:** I wouldn't say insecure. In our run github.com picked classical X25519 and refused a hybrid-only offer.

**[05:14] Os Capitis IX:** Meaning what, for me?

**[05:16] Adept Ferrum Vox:** Mozilla says the hybrid key exchange protects against harvest now, decrypt later, from quantum computers or further classical advances.

**[05:28] Os Capitis IX:** Tape it now, open it later.

**[05:30] Adept Ferrum Vox:** GitHub's front door still uses the classical exchange, in a dated sample. That matters for recorded traffic, and there's no evidence anything was harvested or decrypted.

**[05:44] Os Capitis IX:** And Chrome's deadline?

**[05:46] Adept Ferrum Vox:** A separate threat, about the certificate chain. GitHub's runs through Sectigo's DV E36, on P-256.

**[05:57] Os Capitis IX:** Hang on. Google's deadline catches Google's own CA.

**[06:01] Adept Ferrum Vox:** It takes a certain confidence to set a deadline your own intermediate has to meet.

## [06:08] Is RSA Safe? What Mozilla Infers

**[06:11] Os Capitis IX:** Thumbnail's done. Classical, confirmed.

**[06:16] Adept Ferrum Vox:** Confirmed by whom?

**[06:18] Os Capitis IX:** Mozilla, December third. Classical advance.

**[06:23] Adept Ferrum Vox:** Read the verb. Mozilla says it wasn't told the nature of the discoveries. It understands the advance to be classical, from outside the briefing.

**[06:33] Os Capitis IX:** So they're guessing.

**[06:34] Adept Ferrum Vox:** Inferring, and honestly. They assume a possible immediate but narrow threat to high-value targets, from well-resourced state actors.

**[06:46] Os Capitis IX:** Spies after the big fish. My bank login's fine.

**[06:50] Adept Ferrum Vox:** No. That's who they think is in range, not a promise about anybody's bank login.

**[06:57] Os Capitis IX:** BankingNewsAI, citing Reuters, has the PRA's Katharine Braddick on December first. "We had thought decryption was a risk arising from quantum computing. Now it seems it's a risk arising from frontier AI."

**[07:11] Adept Ferrum Vox:** Reported remarks, from a regulator. It isn't a disclosure.

**[07:17] Os Capitis IX:** So what's Mozilla actually doing?

**[07:20] Adept Ferrum Vox:** Firefox mostly signs with P-384 and RSA-4096, which Mozilla says aren't believed to be at immediate risk.

**[07:31] Os Capitis IX:** Bigger RSA. Since when?

**[07:35] Adept Ferrum Vox:** Per Mozilla, the minimum RSA size has risen before. 512 bits, then 1024 in 2012, then 2048 in 2014.

**[07:48] Os Capitis IX:** Thumbnail says understands, then. Small letters.

## [07:54] DeepMind's Receipts

**[07:55] Adept Ferrum Vox:** Receipts. Two public Google DeepMind working papers on RSA. What was run, and what was only estimated. *[modem screech, censored]*

**[08:07] Os Capitis IX:** AI agents cracked RSA in four days.

**[08:10] Adept Ferrum Vox:** Two cooperating AI agents designed, ran and debugged a computation in under four days. That part's true.

**[08:20] Os Capitis IX:** Cracked it, then.

**[08:22] Adept Ferrum Vox:** That's the abstract, read with great care, as far as the first comma.

**[08:28] Os Capitis IX:** I read past the comma.

**[08:30] Adept Ferrum Vox:** Then you saw it was a known 1024-bit RSA root computation, relying on an unrestricted signing oracle. Re-run in 391 CPU core-years of counted work, excluding GPU linear algebra and exploratory jobs. That's 3.5 times less than the original.

**[08:51] Os Capitis IX:** What's an oracle?

**[08:53] Adept Ferrum Vox:** A separate program, the only one holding the factorization. It signs whatever you ask it to.

**[09:01] Os Capitis IX:** You ask the safe to sign for you. How often?

**[09:05] Adept Ferrum Vox:** Billions of times. Just over four of them. *[modem screech, censored]*

**[09:12] Os Capitis IX:** Billions.

**[09:13] Adept Ferrum Vox:** It didn't recover the key, or demonstrate an exploit on a deployed hardware module.

**[09:21] Os Capitis IX:** The other paper says thirty times cheaper. That's cracked.

**[09:25] Adept Ferrum Vox:** That one's an estimate, at leading order under standard heuristics. After a precomputation costing one factorization, each further 1024-bit key could come out about thirty times cheaper than the previous method. The paper says no fan factory has been implemented.

**[09:47] Os Capitis IX:** Still sounds cracked at 2048.

**[09:50] Adept Ferrum Vox:** At 2048 bits the startup alone would cost about as much as factoring one key that size. At leading order, roughly two to the power 117 operations. Heuristic estimates, for this method.

**[10:07] Os Capitis IX:** Put RSA OK on the thumbnail, then.

**[10:11] Adept Ferrum Vox:** Both papers say these results don't threaten deployed 2048-bit and larger RSA. That's as far as I'll sign. BankingNewsAI's December fourth report still had the discovery unnamed.

## [10:28] Banks, VPNs and the Circus

**[10:31] Os Capitis IX:** Is my bank safe tonight, Adept?

**[10:35] Adept Ferrum Vox:** I won't certify anybody's bank. New York's regulator wrote on December third. Review the NSA advisory, use your required asset inventories, consider third-party risk.

**[10:49] Os Capitis IX:** Homework. Where's the deadline?

**[10:52] Adept Ferrum Vox:** There's no new calendar deadline, but it still asks for risk reduction now. The FDIC's asking questions, comments due January 15.

**[11:04] Os Capitis IX:** BankingNewsAI's December fourth test says 169 of 200 bank homepages already did the hybrid.

**[11:12] Adept Ferrum Vox:** Homepages, one vantage point, and we haven't rescanned. Behind Akamai, 66 of 68. With no CDN found, three of 22.

**[11:25] Os Capitis IX:** So the banks behind Akamai have the new locks.

**[11:29] Adept Ferrum Vox:** The scan saw where they sit, not who fitted them. Only for recorded traffic. Every certificate was still classical, and the hybrid does nothing against a forged signature.

**[11:42] Os Capitis IX:** My VPN?

**[11:44] Adept Ferrum Vox:** WireGuard's creator, Jason Donenfeld, says it supports a 256-bit pre-shared key. If it's distributed through secure offline means, security rests on that key rather than the asymmetric primitive.

**[12:02] Os Capitis IX:** Offline. Got it.

## [12:05] The Circus, and the Blank

**[12:06] Os Capitis IX:** Loudest takes of the week. It's marketing, Adept. Bitcoin.com reports Saylor said it feels like a very successful guerrilla marketing campaign for Anthropic and Cloudflare.

**[12:18] Adept Ferrum Vox:** And what's his interest?

**[12:20] Os Capitis IX:** He's a bitcoin man. His company's Strategy. And TNW, citing Reuters, says Bitcoin fell more than 9% on December third.

**[12:30] Adept Ferrum Vox:** Then he has an interest. It's his reported opinion, and it isn't evidence of a campaign.

**[12:37] Os Capitis IX:** Prince, then. Cloudflare's boss. Posted that he'd been briefed, the researchers were responsible, there's time. And "this is no longer a drill."

**[12:49] Adept Ferrum Vox:** The responsible-disclosure half reads fairly. He also has a gift for describing smoke.

**[12:56] Os Capitis IX:** Cointelegraph, citing Yahoo Finance, says Cloudflare closed up 13% that day. And Cloudflare moved its fully post-quantum target forward, from 2029 to 2027.

**[13:09] Adept Ferrum Vox:** Prices moved. That doesn't tell us why.

**[13:13] Os Capitis IX:** It's all a con, then.

**[13:15] Adept Ferrum Vox:** Let me make your case. The joint statement names no algorithm. The lattice attack needs vastly more computation. DeepMind's papers say their results don't threaten 2048-bit RSA.

**[13:29] Os Capitis IX:** Case closed.

**[13:31] Adept Ferrum Vox:** Now weigh the dates. Joint statement, December second. Chrome's notice and Mozilla's assessment, December third.

**[13:42] Os Capitis IX:** You think something's there.

**[13:44] Adept Ferrum Vox:** The government says discoveries were disclosed, and Whitehouse reportedly called one new and valid. The dates don't tell us what. The statement never named it.
