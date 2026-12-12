# Pre-registration and result: guard1

Prevent credit to fake identities, collusion rings and make-work

- Status: Controlled + field run
- Result: credit to fake identities: 0 (baseline 30,000)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 915137609b8cd95988ad93a5e5476b1c1fad38afa9dc836ef97cfeec285d0811

## Predictions

Controlled run (RESULT_fresh.json):
- honest contributor unaffected by the guard (ON == OFF, > 0): met
- anti-sybil: 0 ON, > 0 OFF (no-standing readers excluded): met
- anti-ring: ON capped and < OFF (sub-linear in read volume): met
- demand valuation: make-work 0 ON, > 0 OFF: met
- any device / no waste: noisy old device earns, 0 bad credit, 0 wasted: met

## Original files

- guard1/SEAL_GUARD1.md: 915137609b8cd95988ad93a5e5476b1c1fad38afa9dc836ef97cfeec285d0811
- BLUE_SCOREBOARD.md: 50e172c5e395bf28df904b148fb3097364dd823557466c92636491c621e61480
- transport2/DEPLOY_LOG.md: 2632c94265fe578fa06839a493354f0b2b8b62de4549bce36eafeda8cc588e00
- guard1/RESULT_fresh.json: 8bb6fb787eeeb00d4f1c272d2a3ed9ba67a429c9da14e50bddb5622d69233327
