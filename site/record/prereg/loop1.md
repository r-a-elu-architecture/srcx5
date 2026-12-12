# Pre-registration and result: loop1

Transfer structure learned in one domain to reduce error in other domains, cycling A to B to C and back

- Status: Controlled + field run
- Result: cross-domain transfer factor: 1.83× (baseline 1× (each alone))
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 8bec2031bcd99939e05c92f7d314883f19a3874e44ae4bf17dab145182870dab

## Predictions

Field run (RESULT_blue2_fresh.json):
- P1 the A->B->C loop beats self-only on held-out all-domain data: met
- P2 increasing capability: error decreases A -> +B -> +C: met
- P3 cross-domain NECESSARY: self-only plateaus strictly above (equal budget): met
- P4 the final factor is material: not met

Field run (RESULT_blue3_fresh.json):
- P1 the A->B->C loop beats self-only on held-out full images: met
- P2 increasing capability: error decreases A -> +B -> +C: met
- P3 cross-domain NECESSARY: self-only (blind to B,C) plateaus above (equal budget): met
- P4 the final factor is material: met

Field run (RESULT_blue_fresh.json):
- P1 the A->B->C loop beats self-only on held-out all-domain data: met
- P2 increasing capability: error decreases A -> +B -> +C: met
- P3 cross-domain NECESSARY: self-only plateaus strictly above the loop (equal budget): met
- P4 the final factor is material: not met

Controlled run (RESULT_fresh.json):
- A' beats A after one A->B->C round-trip: met
- loop capability increases every generation: met
- cross-domain necessary: self-only plateaus above the loop (equal budget): met
- the loop ends materially better than self-only (factor > 2): met

## Original files

- loop1/SEAL_LOOP1.md: 8bec2031bcd99939e05c92f7d314883f19a3874e44ae4bf17dab145182870dab
- loop1/RESULT_blue2_fresh.json: 12e9f72736c926da1dbb98de3436d33332f6282754955e566727ffa1012b41c2
- loop1/RESULT_blue3_fresh.json: 2870f4c7266000f2ebaabf84071dc4d7ff44d2cd9f706f536c1dfb72d5d837ed
- loop1/RESULT_blue_fresh.json: 936f6cf2e6d87e369b8610e37d776e8658af76ad39d780102a0bdf62733302c3
- loop1/RESULT_fresh.json: 3b33ba824decc8e0825a5015fe7d2d5404735bc1b77f34cf59be89b1d9ac274e
