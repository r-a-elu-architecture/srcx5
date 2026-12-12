# Pre-registration and result: transport2

Converge one ledger across separate machines over HTTP

- Status: Controlled + field run
- Result: : passed (baseline -)
- Pre-registered: commit 50dd8c07996d5331b59fa6373ec66ba18eb8fdc3 (2026-12-10 13:53 UTC); file SHA-256 a8aa8fae35bc425ecfa38d9d3f79ba3179889d946aa0d3c0547ee9508a046357

## Predictions

Controlled run (RESULT_fresh.json):
- P1 all nodes converge to one identical ledger digest (order-independent): met
- P2 completeness: every honest entry present on every node: met
- P3 tamper-evidence: corrupted record rejected and absent everywhere: met
- P4 equivocation flagged on every node; no credit; credits conserved & identical: met

## Original files

- transport2/SEAL_TRANSPORT2.md: a8aa8fae35bc425ecfa38d9d3f79ba3179889d946aa0d3c0547ee9508a046357
- transport2/DEPLOY_LOG.md: 2632c94265fe578fa06839a493354f0b2b8b62de4549bce36eafeda8cc588e00
- transport2/RESULT_fresh.json: 016e0eea84bbaf6b32f254e13fe3b41d01e1c3112694dbea7b38a17ca5508f38
