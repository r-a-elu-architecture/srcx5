# Operation after all bootstrap nodes are removed

Pre-registration and result · sealed id seedless

- Status: Controlled + field run
- Result: : passed (baseline -)
- Pre-registered: commit ba9fbc2644efa56818adc63063de63851e0d3d07 (2026-12-11 01:54 UTC); file SHA-256 b848abda10ef7ae09e2a161d505ea8c1c1057ff9f4e1dc103b0f1e96fac30a29

## Predictions

Controlled run (RESULT_seedless_fresh.json):
- Q1 five nodes, one ledger (15): met
- Q2 public node 3 learned by peer exchange, not configured: met
- Q3 both seeds gone: a new record still reaches every survivor (16): met
- Q4 a new peer joins with no seed, only a community node (19): met
- Q5 the community node is a full replica; the new peer reached a peer behind another NAT: met

## Original files

- f1/SEAL_SEEDLESS.md: b848abda10ef7ae09e2a161d505ea8c1c1057ff9f4e1dc103b0f1e96fac30a29
- deploy/RESULTS_LIVE1.md: 477ccca225029f9cbaa1c15f77e37990745eeeb49a34c124d2e073e042d2f9d3
- f1/RESULT_seedless_fresh.json: 93cef67f00465f04e0a7aa7e4a786ae89f050860db0cf77919315e56f8cd3de6
