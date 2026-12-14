# EP07: Chrome's Ides of March 2027 Encryption Cutoff. Is RSA Safe?

Video: https://youtu.be/44RK18QI2u8

Post-quantum encryption just went from planning to deadline: Chrome picked the Ides of March (March 15, 2027) for its P-256 certificate-authority cutoff, the NSA says move now, and the question the shelf keeps asking is whether RSA is safe. Here is what the government actually said, and what it left blank.

Published: 2026-12-06

## Files

- [`transcript.md`](transcript.md) — Full timestamped, speaker-labeled episode transcript.

See [`../cracking-rsa/`](../cracking-rsa/) for runnable RSA factoring scripts and notebooks referenced across our RSA Shorts.

## Chapters

- `00:00` Cold Open: The Ides of March Cutoff
- `00:46` What the Government Actually Said
- `02:19` Chrome's P-256 Cutoff, and Why
- `04:12` The Exhibit: We Tested It Ourselves
- `06:08` Is RSA Safe? What Mozilla Infers
- `07:54` DeepMind's Receipts
- `10:28` Banks, VPNs and the Circus
- `12:05` The Circus, and the Blank

## Sources

- Chrome Security Team (Google) (2026-12-03): https://blog.google/security/keeping-https-connections-safe-in-chrome/
- Chrome Root Program, CCADB public list (2026-12-03): https://groups.google.com/a/ccadb.org/g/public/c/E4M_IG6VT_o
- ONCD, NSA, CISA joint statement (2026-12-02): https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- NSA press release (2026-12-02): https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- NSA Cybersecurity Advisory PP-26-4956 (2026-12-02): https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF
- Dennis Jackson & John Schanck, Mozilla (2026-12-03): https://blog.mozilla.org/en/mozilla/post-quantum-transition/
- Filippo Valsorda (2026-12-02): https://words.filippo.io/nsa-advisory/
- Decrypt citing FT interview with NCSC CTO Ollie Whitehouse (2026-12-03): https://decrypt.co/384540/your-coins-are-fine-openai-anthropic-havent-broken-encryption
- CIRG Statement 1 (2026-11-30): https://cirg.org/statements/1
- Cloudflare (2026-12-01): https://blog.cloudflare.com/pq-is-still-safe/
- Google DeepMind, Faster Affine Root working paper (2026-11-05): https://storage.googleapis.com/deepmind-media/papers/Faster_Affine_Root_and_a_1024bit%20Computation.pdf
- Google DeepMind, Fan Factories working paper (2026-11-05): https://storage.googleapis.com/deepmind-media/papers/Fan_Factories_Multiple_Number_Fields_in_Factorization_Factories_and_Batch_NFS.pdf
- Cordoval Media (2026-11): https://media.cordoval.co.uk/a/deepmind-ai-agents-legacy-rsa-1024-measured-vs-estimated
- BankingNewsAI (2026-12-04): https://www.bankingnewsai.com/issues/2026-12-04
- BankingNewsAI (2026-12-04): https://www.bankingnewsai.com/post-quantum-banking
- NYDFS industry letter (2026-12-03): https://www.dfs.ny.gov/industry-guidance/industry-letters/il20261203-transitioning-to-post-quantum-cryptography
- FDIC, Federal Register (2026-12-01): https://www.federalregister.gov/documents/2026/12/01/2026-24372/request-for-information-regarding-information-technology-exams
- Skimwire (2026-12-04): https://www.skimwire.com/chrome-p256-certificate-warning-march-2027-sites-affected/
- arewepostquantum.com (2026-12-04): https://arewepostquantum.com/github.com
- i10X News (2026-12-04): https://i10x.ai/news/chrome-p-256-ca-distrust-march-2027-ai-sites-certificate-check
- Jason A. Donenfeld, WireGuard mailing list (2026-12-02): https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html
- The Next Web, citing Reuters (2026-12-03): https://thenextweb.com/news/nsa-encryption-guidance-elliptic-curves-rsa-bitcoin
- Cointelegraph, citing Yahoo Finance (2026-12-04): https://cointelegraph.com/news/gemini-weighs-shift-cloudflare-quantum-security-controversy
- Bitcoin.com News (2026-12-04): https://news.bitcoin.com/technology/saylor-quantum-panic-guerrilla-marketing-anthropic-cloudflare/

## Disclosure

- Recorded on December 5 2026, one location; the discovery named in the joint statement was still unnamed at recording and is re-checked before publish.
- Hosts are synthetic: stylised avatars and AI voices. What is real: the openssl terminal run, the Google/CCADB and Mozilla figures, and the linked sources.
