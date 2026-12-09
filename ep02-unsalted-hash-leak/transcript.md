# EP02 Transcript: Did Anthropic Break Encryption? No. Quantum Lattices & the Unsalted Hash Leak

Video: https://youtu.be/WInfu3jWTUs

Generated from the episode's timed caption track (`SRT`).

## [00:00] Cold Open — Did Anthropic Break Encryption? (No.)

**[00:00] Adept Ferrum Vox:** Did Anthropic just use Claude to shatter all encryption on the internet? No. Your bank is fine, your SSH keys are fine, and Bitcoin did not evaporate over Thanksgiving dinner.

**[00:14] Os Capitis IX:** Tell that to Twitter. Elon Musk announced he heard Anthropic cracked twenty-forty-eight-bit RSA, the New York Post ran a front-page doom headline, and the CEO of Coinbase had to go on camera begging everyone to breathe into a paper bag.

**[00:33] Adept Ferrum Vox:** Welcome back to AI Data Slate. I am Adept Ferrum Vox, and hovering beside me is Os Capitis Nine—my skull of unblinking skepticism. Today, we have an emergency cryptographic dispatch from the outer web.

**[00:51] Os Capitis IX:** Because nothing summons an archivist faster than twenty-one famous cryptographers launching a secret-sounding incident committee while everyone else panics about the wrong algorithm.

**[01:03] Adept Ferrum Vox:** So let us start with what this unreleased Anthropic paper is NOT. It is not a break of RSA twenty-forty-eight. It does not crack AES, TLS, Signal, Bitcoin, or Ethereum today. Applied cryptographer Nadim Kobeissi called the RSA rumors silly from the start, MIT's Yael Tauman Kalai confirmed current encryption is not threatened, and Scott Aaronson stated plainly there is zero imminent danger to deployed systems.

**[01:39] Os Capitis IX:** Wait—so if the internet is not on fire tonight, why did half of MIT's cryptography department suddenly look like they saw a ghost?

**[01:47] Adept Ferrum Vox:** Because the leaked title targets the exact mathematical foundation we were supposed to migrate TO next: post-quantum lattice cryptography. And the funniest part? We only know the title because two insiders forgot Day One of Cryptography 101.

## [02:08] Primer: Lattices, LWE, Rings & Quasi-Polynomial Time

**[02:08] Adept Ferrum Vox:** Before we roast the circus, let us decode the actual thirty-dollar words in the leaked title: Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings.

**[02:26] Os Capitis IX:** Bless you. Now translate that into mortal English before my auditory sensors seize up.

**[02:33] Adept Ferrum Vox:** Gladly. Today's internet relies on RSA and elliptic curves, which break the instant someone builds a large fault-tolerant quantum computer running Shor's algorithm. To prepare for that day, NIST spent years standardizing post-quantum replacements built on lattices.

**[02:56] Os Capitis IX:** Think of a lattice as an endless crystal grid of points—except instead of two dimensions on graph paper, it lives in five hundred or a thousand dimensions.

**[03:08] Adept Ferrum Vox:** Exactly. If I hand you a clean perpendicular basis, navigating that grid is trivial. If I scramble that basis into long, skewed vectors and drop you near a point with a pinch of random noise, finding the shortest vector or removing that noise—a problem called Learning With Errors, or L-W-E—was supposed to stay exponentially hard even for a quantum computer.

**[03:36] Os Capitis IX:** Except pure unstructured L-W-E has a hideous engineering problem: the keys are gigantic. Shipping plain L-W-E in every TLS handshake feels like mailing a grand piano to send a postcard.

**[03:52] Adept Ferrum Vox:** So cryptographers made a classic Faustian bargain for speed. Instead of unstructured grids, NIST's flagship standards—M-L-KEM, formerly Kyber, and M-L-D-S-A, formerly Dilithium—build small-rank module lattices over power-of-two cyclotomic rings. That extra polynomial symmetry shrinks key sizes dramatically and lets you use fast Fourier-style multiplication.

**[04:24] Os Capitis IX:** Notice how every single word in that leaked title—module lattices, small rank, power-of-two cyclotomic rings—maps straight onto Kyber and Dilithium's mathematical skeleton. Back in twenty twenty-two, Scott Aaronson literally asked NIST why they were dancing on the ledge instead of just accepting larger unstructured keys.

**[04:47] Adept Ferrum Vox:** And the first word in the title—quasi-polynomial—is the dagger. An exponential algorithm takes longer than the age of the universe. A polynomial algorithm is fast. Quasi-polynomial sits in the middle: n to the polylog of n. Even with ugly constant factors, dropping a quantum lattice problem from exponential down to quasi-polynomial blows a hole straight through its asymptotic post-quantum safety margin.

## [05:20] Day One of Cryptography: Salt Your Hashes

**[05:20] Os Capitis IX:** Now for the comedy hour. Anthropic has not even published the paper yet. So how on earth is the exact, character-for-character title floating all over Hacker News and Scott Aaronson's blog?

**[05:33] Adept Ferrum Vox:** Because of the ancient Twitter ritual known as the vaguepost commitment. Two briefed insiders—Cardano founder Charles Hoskinson and applied cryptographer Nadim Kobeissi—wanted to prove they knew the secret early without breaking embargo. So Hoskinson posted a Shah two-fifty-six hash of the title and challenged everyone to check it after publication. Kobeissi posted a Shah-three two-fifty-six hash of the exact same title.

**[06:07] Os Capitis IX:** A cryptographic hash is one-way, right? You cannot invert Shah two-fifty-six. Unless... wait. Did they actually forget to add a random salt?

**[06:20] Adept Ferrum Vox:** Neither of them salted it. Not sixteen bytes of randomness. Not a single nonce. Just raw hash of the plain sentence-case title. Zero bits of salt.

**[06:34] Os Capitis IX:** Oh, glorious machine spirit. A paper title in lattice cryptanalysis is a tiny, predictable dictionary of academic jargon! Security researcher Michael DeBono did not invert Shah two-fifty-six—he just pointed AI models, including Gemini and Fable, at the problem to churn out plausible paper titles, hashed each guess, and boom—matched all sixty-four hex characters of BOTH hashes within hours.

**[07:00] Adept Ferrum Vox:** We verified it ourselves right here in the lab with five lines of Python. Hash that exact sentence-case title with Shah two-fifty-six, and you get c-f-b-a-f-seven-five-b—Charles Hoskinson's tweet down to the final nibble. Run the exact same string through Shah-three two-fifty-six, and you get five-six-zero-two-nine-six-b-three—Nadim Kobeissi's tweet to the last bit.

**[07:34] Os Capitis IX:** Look, junior web engineers in two thousand nine forgot to salt password databases. That happens. Cryptographers? Putting a random salt inside a commit-reveal hash—H of salt concatenated with message—is Day One, Lecture One, Slide Two of Cryptography 101!

**[07:56] Adept Ferrum Vox:** Which leaves you with two possibilities, and frankly both of them are deliciously suspicious. Either two prominent cryptography figures got so intoxicated by secret-keeper clout on Twitter that they forgot textbook commitment hygiene—or at least part of the hype machine did not exactly mind if someone guessed the title while their hands stayed technically clean of the NDA.

**[08:23] Os Capitis IX:** Either way, getting your secret cryptography flex brute-forced by an LLM guessing your own vocabulary is peak twenty twenty-six comedy.

## [08:32] Git Commits, Secret Workshops & the CIRGRG Circus

**[08:32] Adept Ferrum Vox:** Of course, the unsalted hashes were merely the grand finale of a two-week Streisand Effect masterclass. Let us trace the actual public receipts.

**[08:43] Os Capitis IX:** Exhibit A: November sixteenth and seventeenth, an invitation-only Lattice Frontier Workshop convenes at MIT CSAIL with NIST post-quantum specialists in the room. In public GitHub commit three-c-zero-five-four-e-eight, an organizer adds a Tuesday noon panel titled: Understanding the Anthropic results.

**[09:05] Adept Ferrum Vox:** Then on November twenty-ninth, at fifteen thirty-three UTC—right as rumors start boiling—commit f-c-six-seven-one-d-d quietly edits the schedule, scrubbing Anthropic's name and renaming the panel to a bland single word: Discussion. Nothing says move along, nothing to see here quite like an emergency git revert on a public syllabus.

**[09:32] Os Capitis IX:** Exhibit B: the exact same weekend, twenty-one legendary cryptographers—Dan Boneh, Matthew Green, Vinod Vaikuntanathan, including fourteen of the seventeen people named on that MIT workshop program—launch the Cryptography Incident Review Group at C-I-R-G dot org, with an ominous blank placeholder reading: Forthcoming statement.

**[09:57] Adept Ferrum Vox:** Then Anthropic engineer Steve Weis tweets a bare link to the site—racking up one hundred seventy thousand views—triggers a full-blown crypto market meltdown, and has to sprint back to clarify it is an independent group and definitely not an Anthropic announcement.

**[10:18] Os Capitis IX:** Naturally, internet shitposters responded within hours by registering C-I-R-G-R-G dot org—the Cryptography Incident Review Group Review Group. Their mission? Reviewing the review group. Their contact line? We would be glad to NOT hear from you. And under statements: Forthcoming statement, Fifthcoming statement, Third statement. Truly, civilization's finest hour.

**[10:43] Adept Ferrum Vox:** Meanwhile, poor Scott Aaronson spent Thanksgiving fielding panic calls from financial newsletters asking if Valiant's brand-new V-P not equal to V-N-P algebraic complexity proof meant V-P-Ns were broken. A D-Wave investor demanded UT Austin fire him, and the Financial Times called his blog post very annoying. You genuinely could not script a funnier disclosure fiasco.

## [11:15] Why It Matters: Anthropic's 2026 Cryptanalysis Track Record

**[11:14] Adept Ferrum Vox:** Now wipe the smirk off your skull, Os Capitis, because underneath the comedy lies something genuinely historic. Why are Boneh, Vaikuntanathan, and Aaronson treating this seriously?

**[11:28] Os Capitis IX:** Two reasons. First, if the paper survives peer review, it proves that adding neat algebraic structure to lattices—the very shortcut NIST used to keep M-L-KEM and M-L-D-S-A fast and compact—opened a quantum trapdoor.

**[11:42] Adept Ferrum Vox:** That would force the post-quantum world to reconsider its fallback bench: unstructured plain L-W-E schemes like FrodoKEM, code-based cryptography like Classic McEliece and H-Q-C, or stateless hash-based signatures like S-L-H-D-S-A. All of them stand untouched by cyclotomic ring structure—and all of them force engineers to swallow much larger keys and heavier handshakes.

**[12:14] Os Capitis IX:** And the second reason is bigger than any single theorem. Look at Anthropic's actual published paper trail over the last four months.

**[12:24] Adept Ferrum Vox:** On July twenty-eighth, Anthropic's Frontier Red Team showed Claude Mythos Preview finding a hidden lattice automorphism in HAWK—a third-round NIST post-quantum signature candidate that survived two full years of human review—halving its key strength in sixty hours, while breaking round-reduced AES two hundred to eight hundred times faster.

**[12:53] Os Capitis IX:** On September nineteenth, Steve Weis used Claude to port CADO-N-F-S to two thousand forty-eight GPUs and factor RSA eight-ninety-six—just sixteen days after RSA two-sixty fell. On October sixteenth, Claude cracked a twenty-five-year NSA mystery behind ECDSA curve origins using textbook L-L-L lattice reduction.

**[13:17] Adept Ferrum Vox:** And the exact same day—October sixteenth, alongside Harvard and QuEra—Anthropic published Claude designing drastically more efficient quantum circuits, shrinking the hardware gate counts needed for hard quantum algorithms. Now Nadim Kobeissi says this new quasi-polynomial lattice result was discovered entirely by prompting Claude.

**[13:43] Os Capitis IX:** Connect those two tracks. On one bench, AI models are discovering novel quantum cryptanalytic algorithms in weeks instead of decades. On the other bench, AI models are crushing the quantum circuit overhead required to run them. That is why twenty-one cryptographers built an incident review board. It is not about one paper. It is about what happens when AI becomes a repeatable cryptanalysis factory.

## [14:11] Exploit Timeline: When Could This Crack Anything? + Verdict

**[14:11] Adept Ferrum Vox:** So let us answer the only question a working systems engineer actually cares about: when—if ever—could this finding produce a real-world exploit or crack?

**[14:24] Os Capitis IX:** Today, in late twenty twenty-six? Zero. Four massive blast doors sit between a leaked title and an actual exploit.

**[14:33] Adept Ferrum Vox:** Blast door one: the paper is not even public yet, and peer review has not begun. Complex quantum lattice proofs have a notorious track record of subtle flaws—the entire field still remembers Yilei Chen's twenty twenty-four quantum lattice claim collapsing under scrutiny within days. Until the PDF drops and cryptographers check every lemma, treat the result as high-signal but unverified.

**[15:02] Os Capitis IX:** Blast door two: it is a quantum algorithm. It cannot run on RTX GPUs or cloud server farms. You still need a large, fault-tolerant quantum computer that does not exist yet. Blast door three: Aaronson reports the constant factors are currently so awful that even a quantum computer big enough to run Shor's algorithm on RSA could not practically run this attack.

**[15:26] Adept Ferrum Vox:** And blast door four: real-world deployments of M-L-KEM in Chrome, Cloudflare, Signal, and Apple iMessage run in hybrid mode—layered alongside classical elliptic-curve crypto—not naked by themselves.

**[15:43] Os Capitis IX:** Now zoom out. Over the next one to three years, expect two things: first, humans and AI models will attack those ugly constant factors relentlessly—constants almost always shrink. Second, cryptographers will tear the proof apart looking for any algebraic insight that leaks back into a classical attack.

**[16:04] Adept Ferrum Vox:** Over a five-to-fifteen-year horizon, the real risk is Harvest Now, Decrypt Later. If an organization is encrypting thirty-year secrets today and betting exclusively on standalone structured lattices to survive future fault-tolerant quantum machines, they just got an early warning shot. The engineering takeaway is not panic—it is crypto-agility, hybrid key exchange, and keeping non-lattice fallbacks ready in your stack.

**[16:37] Os Capitis IX:** The verdict? No, encryption did not die this weekend. Yes, AI-assisted cryptanalysis just crossed a threshold that matters deeply for the next decade of security standards. And for the love of all things holy—if you are a cryptographer flexing on Twitter, salt your hashes.

**[16:54] Adept Ferrum Vox:** Once the actual paper drops, we will read the math and bring you a grounded follow-up.

**[17:01] Os Capitis IX:** Os Capitis Nine archive sealed. Subscribe to AI Data Slate for real engineering without the Twitter apocalypse—and before Ferrum tries to hash his toaster receipts without a salt.
