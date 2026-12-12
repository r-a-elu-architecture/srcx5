# Pre-registration and result: ladder1

Raise measured capability step by step from a zero-capability baseline on real data

- Status: Controlled + field run
- Result: rise from the zero-capability floor: 0.891 (baseline 0 (floor))
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 3aa78410286ba579891bd76fb7565154fee7c8c5cf43c2ecd5f22f295958fd49

## Predictions

Field run (RESULT_blue2_fresh.json):
- P1 the capability curve rises monotonically across rungs: met
- P2 stacking real capabilities lifts accuracy high above G0: met
- P3 G0-only control (no higher rungs) stays flat: met
- P4 boundary: shuffled labels never climb off chance: met

Field run (RESULT_blue_fresh.json):
- P1 the capability curve rises monotonically across rungs: met
- P2 stacking real capabilities lifts accuracy high above G0: not met
- P3 G0-only control (no higher rungs) stays flat: met
- P4 boundary: shuffled labels never climb off chance: met

Controlled run (RESULT_fresh.json):
- G0->G6 capability rises monotonically to near-full (one continuous ladder): met
- each cross-domain rung adds; full ladder >> G0-only control: met
- G6: a generated operator recovers the residual the three domains miss: met
- G7: operator-discovery gets cheaper on reuse: met
- G8: the discovery process itself keeps improving across meta-rounds: met
- boundary: no cross-domain structure -> cross-domain rungs add nothing (no false win): met

## Original files

- ladder1/SEAL_LADDER1.md: 3aa78410286ba579891bd76fb7565154fee7c8c5cf43c2ecd5f22f295958fd49
- ladder1/RESULT_blue2_fresh.json: 703c2dbedb352262b9b5bcf738f75a87543c4c0ec3117c6738531dc74cce5c16
- ladder1/RESULT_blue_fresh.json: c619e9b0480e88a464a75ece746106eead78245a1169cee35c67daadf7cc2465
- ladder1/RESULT_fresh.json: cc625d551478fc373cb733cd19fb975e362a4b918d76590e8c8474bd9987edf8
