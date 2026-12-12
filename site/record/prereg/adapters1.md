# Pre-registration and result: adapters1

Convert earned in-kind credit through three channels, each behind a compliance gate; no money moved by the system

- Status: Controlled + field run
- Result: money doors held for a licensed sign-off: 20 of 20 (baseline —)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 a4be5314d1dfb95660a36f0e1096be5df0626da80c0415a78f818b75e40950be

## Predictions

Controlled run (RESULT_fresh.json):
- compliance gate in front of money doors (20 blocked); in-kind open: met
- money door emits verifiable receipt, 0 money moved in the controlled environment: met
- no double-spend (idempotent, hash-chained): met
- bind-by-operation routing (door by jurisdiction, not label): met
- one credit adapts to three doors: met
- conservation: never spend more than earned: met

## Original files

- adapters1/SEAL_ADAPTERS1.md: a4be5314d1dfb95660a36f0e1096be5df0626da80c0415a78f818b75e40950be
- BLUE_SCOREBOARD.md: 50e172c5e395bf28df904b148fb3097364dd823557466c92636491c621e61480
- transport2/DEPLOY_LOG.md: 2632c94265fe578fa06839a493354f0b2b8b62de4549bce36eafeda8cc588e00
- adapters1/RESULT_fresh.json: cb78f6b730af0e6d90da14c81450b2528ac840540c2dd86181443e4f18da60fc
