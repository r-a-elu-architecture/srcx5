# Pre-registration and result: node3

Self-verifying records: every node checks every record from its own contents (hash and two signatures)

- Status: Controlled + field run
- Result: records a capped node declines, by its own choice: 7 (baseline —)
- Pre-registered: commit 6f4587b5fc32ae568a8479a945be74aa5be664a8 (2026-12-10 23:03 UTC); file SHA-256 2ca101267b13ad170de7bce6987fb9e85bc594a501ac82b4246ad79ffb9a689e

## Predictions

Controlled run (RESULT_fresh.json):
- P1 every node holds the full ledger: met
- P2 every record is on >= 2 nodes: met
- P3 central node killed -> survivors hold the full ledger: met
- P4 a new node bootstraps the full ledger from a surviving peer: met
- P5 every forgery is rejected on every node; digest and credits unchanged: met
- P6 capped node holds exactly its cap; the rest are rejected: met

## Original files

- node3/SEAL_NODE3.md: 2ca101267b13ad170de7bce6987fb9e85bc594a501ac82b4246ad79ffb9a689e
- deploy/RESULTS_LIVE1.md: 477ccca225029f9cbaa1c15f77e37990745eeeb49a34c124d2e073e042d2f9d3
- node3/RESULT_fresh.json: 5e965d903d79a7de542f2f3686bb7f0ccc9c8b9e3df87b7a5297fd3f46fb4d20
