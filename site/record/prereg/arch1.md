# Pre-registration and result: arch1

Estimate the system's own competence per input and keep a declared error budget

- Status: Controlled + field run
- Result: self-competence (AUC): 0.954 (baseline 0.5 (chance))
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 1cd0e8f217bbf19c5c2b7511f42a55d06a1d9cf8d828c1734c562a866b592290

## Predictions

Field run (RESULT_blue_fresh.json):
- P1 self-model knows when it is right (margin AUC): met
- P2 abstaining improves accuracy on the confident 70%: met
- P3 enforces a declared error budget on unseen test (<=4%) while accepting >=20%: met
- P4 boundary: shuffled labels destroy self-knowledge (AUC ~ 0.5): met

Controlled run (RESULT_fresh.json):
- calibration improves (self-prediction gets accurate): met
- beats fixed-best and random (per-state selection adds value): met
- approaches oracle (regret small: within 10% of oracle gain): met
- self-error detection: 0 violations ON, >0 OFF (the check does real work): met

## Original files

- arch1/SEAL_ARCH1.md: 1cd0e8f217bbf19c5c2b7511f42a55d06a1d9cf8d828c1734c562a866b592290
- arch1/RESULT_blue_fresh.json: 41c3db952a870aed287fd7a2ae9adbe2ec00fcce198f1b9dff0e47323f7e9a1e
- arch1/RESULT_fresh.json: f3b0add05e85832b12a9503da80d993eb045cb9819c4ab8bac5bd8ceb2dc23f4
