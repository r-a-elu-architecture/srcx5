# Pre-registration and result: evolve1

Evolve the data representation itself (a sparsifying basis), not only candidate solutions

- Status: Controlled + field run
- Result: sparsity vs a random basis: 1.31× (baseline 1× (random))
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 d72d9ad61bf0c4397f65640a7caa3c034f6f4214ce9dc67c8997a0ced941a9f6

## Predictions

Field run (RESULT_blue_fresh.json):
- P1 evolved basis sparsifies real digits, beats a random basis: met
- P2 evolution improves the representation over iterations (vs random init): met
- P3 boundary: per-image shuffle -> evolution cannot sparsify (no false structure): met

Controlled run (RESULT_fresh.json):
- self-evolution recovers the hidden structure (error ~ 0): met
- beats fixed structure+representation: met
- both axes matter (beats structure-only and representation-only): met
- recursive growth: compounds as it explores (non-increasing, ends << starts): met
- boundary: no hidden structure -> cannot be driven to zero (no false win): met

## Original files

- evolve1/SEAL_EVOLVE1.md: d72d9ad61bf0c4397f65640a7caa3c034f6f4214ce9dc67c8997a0ced941a9f6
- evolve1/RESULT_blue_fresh.json: cdeb906b29d7bcbe0477a1db89605e8ec02a725bcd057d136a2cde19282ea8ee
- evolve1/RESULT_fresh.json: b8e9ee3eda11c7bccf594865302524fc156ed2aa2b6ccbede1193f34eae3fda1
