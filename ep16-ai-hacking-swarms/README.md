# EP16: AI Hacking Swarms: ARTEX, PaperCut & Cloudflare Checked

Video: https://youtu.be/p_zonhPw898

Late-2026 headlines warned that AI hacking swarms broke the web. The public record shows fast, noisy attacks on neglected software, a controlled runtime-adaptation demo with supplied components, and an unconfirmed Cloudflare breach rumor alongside a same-day court loss.

Published: 2026-12-20

[Timestamped transcript](transcript.md) · [All videos](../)

## Chapters

- `00:00` Three Headlines, One Myth
- `00:35` PaperCut, ARTEX & Tech Debt
- `02:52` OpenAI's NGINX Demo
- `04:11` Harnesses, CVEs & Limits
- `07:09` Cloudflare & SEC Rules
- `09:13` NSPM-19 & 12-Month Call

## Summary

Adept Ferrum Vox and Os Capitis IX check the dated public record around late-2026 AI hacking claims, legacy-software exposure, and market rumors:
- PaperCut, NemesIIS & Infrawatch: GreyNoise logged at least 440 PaperCut instances across 395 organizations in under four hours during an August 31 campaign (12 organizations reached domain-admin access by cutoff; unfinished follow-up means that count is not a success rate). Separately, Huntress tracked roughly 2,500 PaperCut installs and reported 47% remained on v23 or older after Release 2 extended fixes to v24. For NemesIIS (`CVE-2026-142748`, patched Dec 8), Censys reported ~1.49M exposed classic ASP.NET hosts on Dec 10, with only a low single-digit share showing a fix among build-revealing servers (exposed does not mean vulnerable). Infrawatch's reconstruction alleging 81 U.S. government servers across 65 entities were hit in under 13 hours (likely via ARTEX) is not agency-confirmed and has not been independently verified. Huntress separately logged one ARTEX-linked agent firing over 270 commands in under an hour; CISA notes these frameworks accelerate known techniques.
- OpenAI NGINX demo: on Dec 15, OpenAI reported that on its loaded Rocky Linux test server a static exploit failed every observed run while an adaptive GPT-6 Cyber version succeeded every observed run. The demonstration supplied working exploit components and local NGINX source code; the vendor patch (`CVE-2026-123007`) was already public Nov 18, web chaining is strictly hypothetical, and the reviewed post omits trial count, cost per run, and a replay harness while pitching Daybreak. It does not establish open-internet scale or unattended zero-day discovery.
- Harnesses, CVEs & limits: the FBI's synthesis reports ARTEX has no model of its own and plugs into Claude, GPT, or models like DeepSeek; Google Threat Intelligence Group (GTIG) compared abuse of these harnesses to Cobalt Strike. On April 15, NIST shifted NVD to prioritized analysis after submissions grew 263% from 2020 to 2025, keeping a one-business-day goal to analyze CISA KEV entries (not a patch deadline or SLA). ProjectDiscovery's raw counts (~18,000 in 2018 vs. nearly 50,000 in 2025) reflect changes in Linux vulnerability recording rather than a proven AI flood. Mandiant's 2023 disclosed, known-exploited cohort (138 vulnerabilities; 15 outliers excluded) showed a 5-day adjusted mean time to exploit versus 47 days unadjusted. Anthropic's disrupted misuse case described an automated rebuild loop designed to iterate on detection — not universal evasion or model training — with humans still choosing targets and reviewing stolen data. Kim et al.'s non-cyber tests suggest coordination costs can offset parallelism (against a single agent, +80.8% on parallel finance tasks, -70.0% on sequential planning; descriptive error multipliers of 17.2× for independent agents vs. 4.4× with centralized coordination), with live intrusions untested.
- Cloudflare rumor, court ruling & SEC rules: Cloudflare shares fell roughly 7% on Dec 9 and nearly 18% from Dec 8 to Dec 11 amid breach rumors. Trefis found no confirmed cause or breach; secondary press reported Cloudflare's CFO denied the rumors on Dec 9, Downdetector user complaints began at 7:06 p.m. Eastern after regular trading closed, and Cloudflare lost a Delaware Court of Chancery charter-vote ruling the same day (price impact unmeasured, leaving a rumor-only explanation unproven). SEC Item 1.05 cyber-incident disclosure is generally due four business days after a materiality determination — not intrusion — with written Attorney General delays allowed for national security or public safety. In `Ieremenko` and `Westbrook`, the SEC brought civil allegations of human theft of nonpublic earnings information; those are civil allegations, not convictions, and neither release establishes autonomous AI breach-shorting (nor proves zero cases exist elsewhere).
- NSPM-19 & conditional outlook: on Dec 11, White House NSPM-19 directed covered federal civilian agencies to build and maintain an inventory of internet-facing IT and operational technology systems within 30 days (a directive, not proof of completion). The closing 12-month verdict is an explicit conditional editorial judgment, not a measured forecast: if legacy servers remain exposed, attacks on known flaws can accelerate while patching lags, supplied-component adaptation may reduce porting time, and automated rebuilding keeps pressure on monitoring.

## Sources

- GreyNoise Global Observation Grid report (2026-09-09): https://www.greynoise.io/blog/ai-orchestrated-campaign-against-papercut-ng-mf
- CISA KEV release (2026-08-31): https://www.cisa.gov/news-events/alerts/2026/08/31/cisa-adds-two-known-exploited-vulnerabilities-catalog
- Huntress threat research (John Hammond, Andrew Brandt) (2026-08-27): https://www.huntress.com/blog/papercut-actively-exploited
- FBI FLASH-20261113-001 (2026-11-13): https://www.ic3.gov/CSA/2026/261113.pdf
- CISA Alert on Agentic Offensive Frameworks (2026-12-15): https://www.cisa.gov/news-events/alerts/2026/11/30/defending-against-malicious-use-agentic-offensive-frameworks
- MITRE / Microsoft CVE JSON 5.2 record (2026-12-08): https://cveawg.mitre.org/api/cve/CVE-2026-142748
- Censys ARC Research Team (2026-12-10): https://censys.com/blog/nemesiis-cve-2026-142748-technical-analysis/
- Infrawatch (Lloyd Davies, Christy Quinn) (2026-12-11): https://infrawatch.com/blog/artex-us-government-servers-nemesiis
- Huntress SOC report (Mark O'Halloran, Lindsey O'Donnell-Welch) (2026-12-07): https://www.huntress.com/blog/detecting-artex-intrusions
- Brian Krebs (Krebs on Security) (2026-12-15): https://krebsonsecurity.com/2026/12/ai-attack-tools-are-making-margin-calls-on-tech-debt/
- Downdetector (@downdetector on X via oEmbed) (2026-12-09): https://x.com/downdetector/status/2130453920841388418
- 24/7 Wall St. (Omor Ibne Ehsan) (2026-12-10): https://247wallst.com/investing/2026/12/10/a-crypto-rumor-just-knocked-7-off-cloudflare-stock/
- Trefis Team (2026-12-14): https://www.trefis.com/stock/net/articles/634575/why-did-cloudflare-stock-move-on-friday/2026-12-14
- Protos Staff (2026-12-14): https://protos.com/cloudflare-says-outage-rumors-had-zero-merit-as-shares-fall-19-4/
- Court of Chancery of the State of Delaware (V.C. Laster) (2026-12-09): https://courts.delaware.gov/opinions/download.aspx?id=404580
- U.S. Securities and Exchange Commission Press Release 2023-139 (2023-07-26): https://www.sec.gov/newsroom/press-releases/2023-139
- Ars Technica (Dan Goodin) (2023-11-16): https://arstechnica.com/security/2023/11/ransomware-group-reports-victim-it-breached-to-sec-regulators/
- U.S. Securities and Exchange Commission Press Release 2019-1 (2019-01-15): https://www.sec.gov/newsroom/press-releases/2019-1
- U.S. Securities and Exchange Commission Press Release 2024-153 (2024-09-27): https://www.sec.gov/newsroom/press-releases/2024-153
- The White House (2026-12-11): https://www.whitehouse.gov/presidential-actions/2026/12/national-security-presidential-memorandum-nspm-19/
- OpenAI (Dave Aitel) (2026-12-15): https://openai.com/index/dynamic-weird-machine-programming/
- NGINX security advisories (2026-11-18): https://nginx.org/en/security_advisories.html
- MITRE / F5 CVE JSON 5.2 record (2026-11-18): https://cveawg.mitre.org/api/cve/CVE-2026-123007
- NGINX mainline CHANGES (2026-11-18): https://nginx.org/en/CHANGES
- NGINX 1.30 stable CHANGES (2026-11-18): https://nginx.org/en/CHANGES-1.30
- Google Threat Intelligence Group / Mandiant (2026-10-30): https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks
- NIST official news release (2026-04-15): https://www.nist.gov/news-events/news/2026/04/nist-updates-nvd-operations-address-record-cve-growth
- VulnCheck (Patrick Garrity) (2024-05-20): https://www.vulncheck.com/blog/nvd-backlog-exploitation
- ProjectDiscovery (Prince Chaddha) (2026-06-18): https://projectdiscovery.io/blog/the-vulnerability-curve-bent-with-the-ai-curve
- Sonatype Q1 2026 press release (2026-04-14): https://www.sonatype.com/press-releases/sonatype-q1-2026-open-source-malware-index
- Mandiant (Casey Charrier, Robert Weiner) (2024-10-15): https://cloud.google.com/blog/topics/threat-intelligence/time-to-exploit-trends-2023
- Google Threat Intelligence Group (2026-03-05): https://cloud.google.com/blog/topics/threat-intelligence/2025-zero-day-review
- Anthropic Threat Intelligence Report (September 2026) (2026-09-01): https://www.anthropic.com/threat-intelligence-report-september-2026
- Kim et al. (arXiv:2512.08296v3 abstract page) (2026-04-08): https://arxiv.org/abs/2512.08296
- Kim et al. (Google Research, DeepMind, MIT; arXiv:2512.08296v3 PDF) (2026-04-08): https://arxiv.org/pdf/2512.08296

## Disclosure

Synthetic hosts & AI voices. Guest character voices are AI-generated. Guest bits are satire; cited filings, advisories, and vendor reports are public records. Sources checked 2026-12-16; editorial review of public records only — risk and defense analysis, not legal or financial advice, and not an independent breach or market-causality investigation.
