# iOS Zero-Day Dropped on GitHub: What hotd0g Actually Does

Video: https://youtube.com/shorts/A5g87cfH0W8

Researcher `lostfnm` published `hotd0g` on GitHub claiming an iOS sandbox escape for iOS 15.0 through 27.3 RC, reported unpatched as of December 15, 2026. For this technique alone, a malicious app must already run locally on the device and cannot access Keychain, TCC, live Health data, or root. We did **not** test `hotd0g` locally, and this release includes zero exploit payloads or commands.

Published: 2026-12-15

[Timestamped transcript](transcript.md) · [All videos](../../)

## What the sources say

- **Claimed scope (`lostfnm` README):** `lostfnm` says a missed Shortcuts bookmark check can expose other apps' files and claims read/write access to mobile-owned files in Containers, Media, and Library.
- **Explicit limits (`lostfnm`, MacRumors, CyberInsider):** For this technique alone, a malicious app must already run locally on the device (not delivered remotely over a website or text), and it cannot access Keychain, TCC, live Health data, or root.
- **Disclosure timeline (`lostfnm`, Apple Security Bounty Guidelines):** `lostfnm` says they reported the flaw to Apple on July 24, 2026, saw the Fall 2026 fix estimate disappear, saw at least two others had it, and nearly five months on feared losing credit and a bounty under Apple's pre-fix disclosure rule.
- **Hacker News thread `50906571`:** `lostfnm` said they did not send follow-up nags and disclaimed any obligation; one commenter cited a 90-day disclosure norm while another said they personally would have followed up.
- **Tooling and in-the-wild status (Dec 15, 2026):** WQ Files integrates `hotd0g` while stating it has not been tested on 27.3 yet; CyberInsider notes a ForceDuo contributor reported using it on iOS 27.3 RC; MacRumors reported no known `hotd0g` attacks so far on December 15.
- **Practical takeaway (MacRumors & CyberInsider):** Avoid untrusted or sideloaded apps, and (per CyberInsider) install security updates as soon as they become available.

## Sources

- `lostfnm/hotd0g` README: https://raw.githubusercontent.com/lostfnm/hotd0g/main/README.md
- MacRumors (Dec 15, 2026): https://www.macrumors.com/2026/12/15/ios-zero-day-exploit-shared/
- CyberInsider (Dec 14, 2026): https://cyberinsider.com/hotd0g-ios-sandbox-escape-zero-day-exploit/
- Hacker News thread 50906571: https://news.ycombinator.com/item?id=50906571
- WQ Files README: https://raw.githubusercontent.com/kolbicz/WQFiles/main/README.md
- Apple Security Bounty Guidelines: https://security.apple.com/bounty/guidelines

## Disclosure

Hosts are synthetic characters (Adept Ferrum Vox, the cyber-skull Os Capitis IX, and The Scum Master) with AI-synthesized voices. Non-monetized archivist record; sources checked 2026-12-15 and `hotd0g` was not tested locally.
