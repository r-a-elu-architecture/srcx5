# SRC-X.5

Results sealed before they ran, timestamped in Bitcoin, and re-proved every hour by two servers.

Latest hour, live: https://46-62-252-108.sslip.io/ (every hour as JSON: https://46-62-252-108.sslip.io/lab/rounds.json)

## The strongest result in each loop
- Capability: Operator inference on unseen cases — 0.17% error on unseen cases · best fixed transform 86.9% (predictions met 4/4)
- Capability: Self-competence estimation — knows when it is right: AUC 0.954 · chance 0.50 (predictions met 4/4)
- Capability: Cross-domain transfer — 1.83× from transfer across domains · each domain alone 1.00× (predictions met 3/4)
- Verification: Formula discovery on real data, verified at the source — error 0.698 on real data, every result recomputed by the node · the mean 1.0 (predictions met 7/7)
- Verification: Signing only by whole identities (node v3) — forged keys accepted 0 of 8 · the previous node version accepted 8 (predictions met 7/7)
- Verification: Independent client agrees with the node — an independent client agrees on 49 of 49 records (predictions met 8/8)
- Regeneration: Regrowth from any 3 of 10 fragments — 422,488,684 bytes rebuilt byte-identical from any 3 of 10 fragments (predictions met 13/13)
- Regeneration: Single-file node rebuilt from the network — a complete node in one 20,456-byte file, rebuilt from the network (predictions met 11/11)
- Regeneration: Public seed with node v3, signed and published — a signed public seed held by both servers; rebuilds everything from 3 fragments (predictions met 7/7)
- Coordination: Held computation: read by address instead of recompute — 1,489,589× fewer operations per query · full recompute (predictions met 3/3)
- Coordination: No credit to fake identities and collusion — credit to fake identities 0 · 30,000 without the laws (predictions met 5/5)
- Coordination: One ledger across two clouds and a mobile NAT — one ledger on AWS, Hetzner and a mobile NAT peer: 1,028 records, digests equal (predictions met 3/3)

All 41 results: https://r-a-elu-architecture.github.io/srcx5/record/results.md

## Check it yourself
- every seal: python3 verify_seal.py --all https://r-a-elu-architecture.github.io/srcx5/record/seals --live (https://r-a-elu-architecture.github.io/srcx5/record/download/verify_seal.py)
- one live hour: python3 replay_round.py https://46-62-252-108.sslip.io/lab/round_N.json --publish (https://r-a-elu-architecture.github.io/srcx5/record/download/replay_round.py)
