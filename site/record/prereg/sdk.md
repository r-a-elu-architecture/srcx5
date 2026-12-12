# Pre-registration and result: sdk

An independent client written from the protocol text alone agrees with the node on every record

- Status: Controlled + field run
- Result: records where node and independent client agree: 49 of 49 (baseline —)
- Pre-registered: commit 5efc1e32b1ccd652ecf83ff86df9259ab37d8672 (2026-12-11 01:38 UTC); file SHA-256 f1f510f5692030031f071af71f54f1117b221605199ae6272ee91c06ca36a2df

## Predictions

Controlled run (RESULT_fresh.json):
- S1 spec parity: node and SDK agree on every work and signed record: met
- S2 centralized row: SDK replay == node state, on two nodes: met
- S3 forgeries are rejected on nodes and in the SDK; digests unchanged: met
- S4 subscribe: each verified record once; then exactly the new ones: met
- S5 archive row: offline load and a rebuilt node give the same ledger: met
- S6 decentralized row: libp2p fetch verifies to the f1node's digest: met
- S7 one ledger across rows: HTTP nodes, SDK and libp2p records agree: met
- S8 the SDK imports nothing from the node: met

## Original files

- sdk/SEAL_SDK.md: f1f510f5692030031f071af71f54f1117b221605199ae6272ee91c06ca36a2df
- deploy/RESULTS_LIVE1.md: 477ccca225029f9cbaa1c15f77e37990745eeeb49a34c124d2e073e042d2f9d3
- sdk/RESULT_fresh.json: f018c909c64cd07689cf7dcb63c460dde9fffd4aa5b48a1dc33c981dc77be7ee
