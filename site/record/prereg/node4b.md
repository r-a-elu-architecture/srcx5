# Pre-registration and result: node4b

Symbolic regression on real data: proposals verified by every node, credit attributed by prior knowledge

- Status: Controlled + field run
- Result: best error on real data (RMSE / std): 0.6976 (baseline 1.0 (the mean))
- Pre-registered: commit d1e2f308d3ccc71358fec65bba214ebf424fd179 (2026-12-11 04:15 UTC); file SHA-256 f4002b73a47670f076d43396b5351c61b33a4ca2045e08e068b16058bd4a93ff

## Predictions

Controlled run (RESULT_4b_fresh.json):
- N1 honest added; 14 hostile/forged are rejected on every node: met
- N2 order-free: 3 orders, one state: met
- N3 origin by knowledge: 10 copiers earn 0, original keeps credit, independent discoveries both earn: met
- N4 useful: best error <= 0.75 on real data, front >= 3: met
- N5 browser: >= 50 verified proposals, on the front, 0 rejected: met
- N6 gossip by URL converges: met
- N7 a copier via its own issuer: only a claim on that issuer: met

## Original files

- work2/SEAL_NODE4B.md: f4002b73a47670f076d43396b5351c61b33a4ca2045e08e068b16058bd4a93ff
- deploy/RESULT_SCILIVE2.json: 212b87592dc82c19b5fe3198f43270dcc5c36e0335eb3eaa6eb9893cbfb1c546
- work2/RESULT_4b_fresh.json: de47a539d626887cd8baa223a0092ac61d82941904f83b2b35cda4415213eb78
