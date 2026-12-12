# Pre-registration and result: net1

Credit only verified useful computation; reject cheats, duplicate claims and proof-of-work burn

- Status: Controlled + field run
- Result: credit to proof-of-work burn and cheats: 0 (baseline 200,000)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 9bed1071b7bc28b5b459875785dcf2d4661441ca6d3b52f3373d639eaafe54cf

## Predictions

Field run (RESULT_blue_fresh.json):
- P1 honest node earns exactly the ops it saved; nothing rejected: met
- P2 cheat node: every wrong answer rejected at source; earns only the correct ones: met
- P3 proof-of-work node burns cycles but earns 0 (useful != burnt): met
- P4 double-claim earns nothing extra (hash-chained ledger): met

Controlled run (RESULT_fresh.json):
- verified credit, hash-chained, idempotent (G1): met
- verify-at-source: forged certificate rejected: met
- runs on any device: read cost O(1), compute-independent: met
- earn = recompute saved (cost law): met
- not PoW/PoS: 0 wasted ops vs PoW baseline > 0: met
- credit != money: 0 auto-conversions, gated to human: met

## Original files

- net1/SEAL_NET1.md: 9bed1071b7bc28b5b459875785dcf2d4661441ca6d3b52f3373d639eaafe54cf
- net1/RESULT_blue_fresh.json: 3aeba05048aa638591ce72a459bef4fd834ded654b9e8aff88911f8970f25541
- net1/RESULT_fresh.json: c83b5d8b7c746c0259695af30d9ebbad47d0a135474d75031630b50b80aa2750
