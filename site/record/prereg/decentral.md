# Pre-registration and result: decentral

Keep the full ledger on every surviving node after the central node is removed

- Status: Controlled + field run
- Result: copies of every record after the central node is killed: 4 of 4 nodes (baseline lost with the node)
- Pre-registered: commit 71e1fcdb6a2c4b3c492e5b6855e85b9859eb0209 (2026-12-10 16:05 UTC); file SHA-256 661039c4d40204c0ea517ab46ef9487f2063698fac18648a15c2006f39b4cdd5

## Predictions

Controlled run (RESULT_fresh.json):
- P1 every node holds the full ledger (replicated, not central-only): met
- P2 no single point: every entry is on >= 2 nodes: met
- P3 central node killed -> survivors still hold the whole ledger: met
- P4 a new node bootstraps the full ledger from a SURVIVING peer (not the central): met

## Original files

- decentral/SEAL_DECENTRAL.md: 661039c4d40204c0ea517ab46ef9487f2063698fac18648a15c2006f39b4cdd5
- deploy/RESULTS_LIVE1.md: 477ccca225029f9cbaa1c15f77e37990745eeeb49a34c124d2e073e042d2f9d3
- decentral/RESULT_fresh.json: 5a3c2ac86bbd5884d0566c60565b8d66862208e88346e9ef1576875f7202fd82
