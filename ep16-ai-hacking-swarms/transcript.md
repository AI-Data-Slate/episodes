# EP16 Transcript: AI Hacking Swarms & ARTEX: Did They Break the Internet?

Video: https://youtu.be/p_zonhPw898

Generated from the timed caption track (`SRT`); speaker timestamps are the caption start of each speaker turn, floored to whole seconds.

## [00:00] Three Headlines, One Myth

**[00:00] Os Capitis IX:** Adept, three late-2026 headlines and the whole feed thinks AI hacking swarms just broke the internet. GreyNoise logged hundreds of agents hitting PaperCut. Infrawatch claimed government server hits. Now Cloudflare slid amid breach rumors.

**[00:13] Adept Ferrum Vox:** Slow down a second, Nine.

**[00:16] Os Capitis IX:** How's anyone supposed to keep up with that?

**[00:18] Adept Ferrum Vox:** GreyNoise documented fast attacks on neglected software. Cloudflare's drop is real, while its cause isn't established. Tonight we check the receipts and make our twelve-month call.

## [00:35] PaperCut, ARTEX & Tech Debt

**[00:37] Os Capitis IX:** Start with PaperCut. GreyNoise says hundreds of agents went from an empty workspace to remote code execution in under four hours.

**[00:45] Adept Ferrum Vox:** Across that August 31 campaign, GreyNoise counted at least four hundred forty instances across three hundred ninety-five organizations.

**[00:56] Os Capitis IX:** How deep did they actually get?

**[00:59] Adept Ferrum Vox:** GreyNoise saw domain-admin access at twelve organizations by its cutoff. The actor hadn't followed up on every victim, so that isn't a success rate.

**[01:10] Os Capitis IX:** Why were so many boxes exposed?

**[01:12] Adept Ferrum Vox:** Huntress tracked a separate pool of roughly twenty-five hundred PaperCut installs. Release 2 extended fixes to the v24 branch, leaving forty-seven percent on v23 or older, unpatched then.

**[01:30] Os Capitis IX:** Same legacy problem with NemesIIS, on Microsoft's IIS servers.

**[01:34] Adept Ferrum Vox:** Microsoft patched it December 8. On December 10, Censys reported roughly one point four nine million exposed classic ASP.NET hosts. Among build-revealing servers, only a low single-digit share showed a fix the day after the patch.

**[01:55] Os Capitis IX:** Infrawatch claims eighty-one U.S. government servers were hit in under thirteen hours. Pretty bleak.

**[02:02] Adept Ferrum Vox:** Their reconstruction says the actor likely used ARTEX, an open-source AI agent framework. Not agency-confirmed, and we haven't independently verified it.

**[02:14] Os Capitis IX:** How stealthy is ARTEX in actual logs?

**[02:17] Adept Ferrum Vox:** Huntress logged one ARTEX-linked agent firing over two hundred seventy commands in under an hour. CISA says these frameworks accelerate known techniques.

**[02:30] Os Capitis IX:** Kicking down forgotten doors and making a racket, if anyone's listening.

**[02:34] Adept Ferrum Vox:** Brian Krebs called it margin calls on tech debt. Organizations ignore peripheral legacy boxes, then act startled when loud software notices first.

**[02:48] Os Capitis IX:** All that racket, and nobody's watching the box?

## [02:52] OpenAI's NGINX Demo

**[02:55] Adept Ferrum Vox:** That's what happened on old software. Enabler one is adaptation while the program is running. OpenAI's December 15 demonstration tested NGINX.

**[03:08] Os Capitis IX:** What happened on the test server?

**[03:10] Adept Ferrum Vox:** On their loaded Rocky Linux test server, the static exploit failed every observed run. OpenAI says its adaptive GPT-6 Cyber version succeeded every observed run.

**[03:24] Os Capitis IX:** Hold on, I checked the fine print! They handed it the toolkit and the blueprint.

**[03:29] Adept Ferrum Vox:** Working exploit components and local NGINX source code. The vendor patch was already public, and their web-chaining example is strictly hypothetical.

**[03:40] Os Capitis IX:** And they claimed every run while pitching Daybreak, yet the post never says how many runs!

**[03:46] Adept Ferrum Vox:** No cost per run or replay harness in the reviewed post either. It doesn't establish open-internet scale. Claiming every run without a denominator keeps arithmetic out of a product launch.

**[04:01] Os Capitis IX:** Hand it the lockpick and blueprint, and it jiggles the pin live when the lock sticks?

**[04:06] Adept Ferrum Vox:** It adapted with the supplied toolkit.

## [04:11] Harnesses, CVEs & Limits

**[04:14] Os Capitis IX:** Now add swappable models, the vulnerability backlog, and automated rebuilds. Can't Western labs just block offensive prompts?

**[04:22] Adept Ferrum Vox:** ARTEX is the framework running the agents. The FBI's synthesis says it has no model of its own and plugs into Claude, GPT, or models like DeepSeek.

**[04:35] Os Capitis IX:** Cobalt Strike with swappable engines.

**[04:39] Adept Ferrum Vox:** Google Threat Intelligence Group compared their abuse to Cobalt Strike. Swap the API key, keep the harness.

**[04:47] Os Capitis IX:** Meanwhile the vulnerability backlog keeps burying defenders.

**[04:52] Adept Ferrum Vox:** On April 15, NIST shifted to prioritized analysis after submissions jumped two hundred sixty-three percent from 2020 to 2025. NIST still lists submitted CVEs, with a goal to analyze CISA's known-exploited entries within one business day.

**[05:14] Os Capitis IX:** ProjectDiscovery counted about eighteen thousand flaws in 2018. Nearly fifty thousand in 2025. AI flood?

**[05:23] Adept Ferrum Vox:** Raw counts. Changes in how Linux vulnerabilities were recorded added thousands. Blaming Linux paperwork on chatbots flatters the bots.

**[05:34] Os Capitis IX:** Fast exploitation predated ARTEX, right?

**[05:38] Adept Ferrum Vox:** Mandiant studied one hundred thirty-eight vulnerabilities disclosed in 2023 and known exploited. Excluding fifteen outliers, average time to exploit was five days, versus forty-seven days unadjusted.

**[05:56] Os Capitis IX:** Then there's automated rebuilding. Anthropic caught that in one of its disrupted misuse cases, where agents rebuilt malware whenever security tools flagged it.

**[06:06] Adept Ferrum Vox:** Designed to iterate, not universal evasion or model training. Humans still picked the targets and reviewed the stolen data.

**[06:17] Os Capitis IX:** So what happens when you add more agents?

**[06:19] Adept Ferrum Vox:** Kim and colleagues tested tasks outside cybersecurity. Against a single agent, relative performance rose eighty point eight percent on parallel finance tasks and fell seventy point zero percent on sequential planning.

**[06:39] Os Capitis IX:** And the mistakes?

**[06:40] Adept Ferrum Vox:** Errors multiplied seventeen point two times with independent agents, versus four point four with centralized coordination. Those descriptive non-cyber tests suggest coordination costs can offset parallelism, though live intrusions remain untested.

**[07:01] Os Capitis IX:** So defenders still get buried, but a bigger swarm isn't automatically a better one.

**[07:07] Adept Ferrum Vox:** Near enough.

## [07:09] Cloudflare & SEC Rules

**[07:11] The Scum Master:** Scum Master here, Mars! Forget patching and buy WarpLLM! Remember Cloudflare? Down seven percent December 9, nearly eighteen percent from December 8 to December 11 amid breach rumors! Pair that with the SEC's four-day rule and load puts!

**[07:24] Os Capitis IX:** Pull the breaker on WarpLLM.

**[07:26] The Inquisitor:** Leave his line open. I'm taking over this feed.

**[07:30] The Scum Master:** Who let the hall monitor onto my feed?

**[07:33] The Inquisitor:** Trefis found no confirmed cause.

**[07:36] Os Capitis IX:** Hold on, who sent you into our studio?

**[07:40] The Inquisitor:** And no confirmed breach. Secondary press reported that Cloudflare's finance chief denied the rumors on December 9.

**[07:48] The Scum Master:** You're killing my pitch here...

**[07:49] Adept Ferrum Vox:** Downdetector posted user complaints starting at seven oh six PM Eastern on December 9, after regular trading closed.

**[08:00] The Inquisitor:** And Cloudflare got a court ruling that same day.

**[08:03] Adept Ferrum Vox:** Cloudflare lost a Delaware charter-vote ruling that same day. That doesn't measure the price impact, though it leaves the rumor-only story unproven.

**[08:13] The Inquisitor:** His four-day clock? Disclosure under SEC Item 1.05 is generally due four business days after materiality is determined, not intrusion, with written Attorney General delays for national security or public safety.

**[08:28] The Scum Master:** Hackers traded breaches before...

**[08:31] The Inquisitor:** Channel locked.

**[08:32] Adept Ferrum Vox:** What's actually on the SEC docket?

**[08:35] The Inquisitor:** The SEC alleged human theft of nonpublic earnings information in the Ieremenko and Westbrook cases.

**[08:42] Adept Ferrum Vox:** Civil allegations, not convictions. Neither release establishes autonomous AI breach-shorting, or proves zero cases elsewhere.

**[08:54] The Inquisitor:** Strike any inference of guilt or AI shorting. Civil allegations of human earnings theft only.

**[09:02] Os Capitis IX:** She muted him and never gave a name. Still, Cloudflare dropped beside a same-day court loss with no confirmed breach, and those SEC files don't establish AI breach-shorting.

## [09:13] NSPM-19 & 12-Month Call

**[09:16] Adept Ferrum Vox:** Nine?

**[09:17] Os Capitis IX:** Enough about the ticker. What were defenders actually told to do? On December 11, White House NSPM-19 flagged aging critical infrastructure and gave covered federal civilian agencies thirty days to inventory their internet-facing systems.

**[09:33] Adept Ferrum Vox:** And keep that list current across IT and operational technology. A directive isn't proof it's finished, though you can't patch a box you don't know you own.

**[09:45] Os Capitis IX:** Give me the twelve-month verdict. Do defenders lose?

**[09:49] Adept Ferrum Vox:** Our conditional judgment, not a measured forecast. If old servers stay exposed, attacks on known flaws can keep getting faster while patching lags.

**[10:02] Os Capitis IX:** And the live adaptation?

**[10:03] Adept Ferrum Vox:** With working components supplied, it may save attackers porting time. Automated rebuilding keeps pressure on monitoring.

**[10:13] Os Capitis IX:** So where's the unstoppable swarm?

**[10:16] Adept Ferrum Vox:** The supplied-component demonstration doesn't establish unattended zero-day discovery across a fleet. Those SEC releases don't establish AI breach-shorting.

**[10:30] Os Capitis IX:** Knowing what's plugged in wins.

**[10:32] Adept Ferrum Vox:** Unfashionable, Nine.

**[10:35] Os Capitis IX:** We run the code, knock out the hype.

**[10:38] Adept Ferrum Vox:** That's the path of the Machine Spirit.
