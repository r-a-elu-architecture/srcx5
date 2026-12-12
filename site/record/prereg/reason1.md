# Pre-registration and result: reason1

Infer a composed transformation from example image pairs and apply it to unseen inputs

- Status: Controlled + field run
- Result: error on unseen digits: 0.17% (baseline 86.88%)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 02a506baa5ae198eef880511c5d1ba1edde9314453676ceb16987655e3b5b994

## Predictions

Field run (RESULT_blue_fresh.json):
- P1 inferred operator generalises to unseen real digits (low err, beats identity): met
- P2 the operator is non-trivial (identity fails): met
- P3 primitives-only cannot match the inferred operator: met
- P4 boundary: random pairs -> no universal operator: met

Controlled run (RESULT_fresh.json):
- infers + verifies the operator; it solves the whole class (universal): met
- the operator is genuinely new (not a primitive): met
- generation is necessary: primitives-only fails the class: met
- boundary: no shared law -> operator does not generalise (no false operator): met

## Original files

- reason1/SEAL_REASON1.md: 02a506baa5ae198eef880511c5d1ba1edde9314453676ceb16987655e3b5b994
- reason1/RESULT_blue_fresh.json: c5b457ce874a2e6d050c52b3bc5130e0cd6ca8cbabd57d9aaaedfab7340b569a
- reason1/RESULT_fresh.json: e96cd8b45f3d40959df4c91b39a04e3d69c6d23ac2982b039fc0fb257414d3df
