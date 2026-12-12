# Pre-registration and result: compliance2

Hold regulatory obligations once and apply them by what an activity does, with decisions routed to a licensed human

- Status: Controlled + field run
- Result: rule evaluations vs a caching monitor: 17.2× fewer (baseline 1×)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 b008bf243ea4bdd0c2f66903f1d687cd5c9fa34d2e0458e5a0ef46ce4d7f2fd0

## Predictions

Controlled run (RESULT_fresh.json):
- cost-law: applies-eval factor > 1 vs caching arm: met
- cost-law: Law-4 send factor > 1 vs caching arm: met
- locate: every change named exact, 0 false positive: met
- bind by operation, not label: met
- no verdict; advisor on all: met
- human gate: blocked 10/10, self-sign refused, allowed after human: met

## Original files

- compliance2/SEAL_COMPLIANCE2.md: b008bf243ea4bdd0c2f66903f1d687cd5c9fa34d2e0458e5a0ef46ce4d7f2fd0
- BLUE_SCOREBOARD.md: 50e172c5e395bf28df904b148fb3097364dd823557466c92636491c621e61480
- transport2/DEPLOY_LOG.md: 2632c94265fe578fa06839a493354f0b2b8b62de4549bce36eafeda8cc588e00
- compliance2/RESULT_fresh.json: 9177aa0b27eee14dd5c082c209f1e864d2423a1c115a8858496444adeedac14c
