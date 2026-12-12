# SRC-X.5

Results sealed before they ran, timestamped in Bitcoin, and re-proved every hour by two servers.

No AI model and no API: plain code on two small servers works around the clock on 17 real scientific datasets, using only spare processor capacity that is already paid for and would otherwise go to waste. Before each hour it writes down what it expects to achieve, hashes it and timestamps it in Bitcoin; after the hour it measures itself and marks every expectation met or missed. Every hour it re-runs nine sealed experiments, each reproducing its sealed result exactly.

Latest hour, live: https://46-62-252-108.sslip.io/ (every hour as JSON: https://46-62-252-108.sslip.io/lab/rounds.json)

## The strongest result in each loop
- Capability: Operator inference on unseen cases — 0.17% error on unseen cases · best fixed transform 86.9%. How: Infers an image transformation (rotate 20°, then shift one pixel) from example pairs of real handwritten digits, then applies it to digits it never saw. (predictions met 4/4)
- Capability: Self-competence estimation — knows when it is right: AUC 0.954 · chance 0.50. How: A digit classifier rates its own confidence on every answer; the AUC measures how well that rating separates its right answers from its wrong ones. (predictions met 4/4)
- Capability: Cross-domain transfer — 1.83× better from pooling three domains · any one domain alone 1.00×. How: Three domains each see a different part of the same real images; pooling what each learned reconstructs whole unseen images, which no single domain can. (predictions met 3/4)
- Verification: Formula discovery on real data, verified at the source — error 0.698 on real data, every result recomputed by the node · the mean 1.0. How: Anyone's browser searches formulas on public benchmark tables; the node recomputes every submitted formula on the table before it counts. (predictions met 7/7)
- Verification: Signing only by whole identities (node v3) — forged keys accepted 0 of 8 · the previous node version accepted 8. How: Signatures from keys outside the full prime-order group (the forgeable kind) are sent to the node; version 3 accepts none, every real record is unaffected. (predictions met 7/7)
- Verification: Independent client agrees with the node — an independent client agrees on 49 of 49 records. How: A second, independent implementation re-reads every record and checks each verdict against the node's. (predictions met 8/8)
- Regeneration: Regrowth from any 3 of 10 fragments — 422,488,684 bytes rebuilt byte-identical from any 3 of 10 fragments. How: The whole record set is cut into 10 coded fragments; any 3 of them rebuild it, byte for byte, with a decoder that each fragment carries. (predictions met 13/13)
- Regeneration: Single-file node rebuilt from the network — a complete node in one 20,456-byte file, rebuilt from the network. How: A node is one 20,456-byte Python file with no dependencies; a new node rebuilds that file from records it receives from the network. (predictions met 11/11)
- Regeneration: Public seed with node v3, signed and published — a signed public seed held by both servers; rebuilds everything from 3 fragments. How: A public starter set, signed by the author and held by both servers, from which anyone can rebuild and check the whole record set. (predictions met 7/7)
- Coordination: Held computation: read by address instead of recompute — 1,489,589× fewer operations per query · full recompute. How: On a 3,000,000-element array, range sums are read from a structure built once instead of recomputed; every answer is checked exact. (predictions met 3/3)
- Coordination: No credit to fake identities and collusion — credit to fake identities 0 · 30,000 without the laws. How: Credit counts only reads by distinct identities with real verified work, for needs posted in advance; fake identities and invented demand earn nothing. (predictions met 5/5)
- Coordination: One ledger across two clouds and a mobile NAT — one ledger on AWS, Hetzner and a mobile NAT peer: 1,028 records, digests equal. How: Nodes on AWS, Hetzner and behind a mobile-network NAT exchange records until their ledgers are identical, compared by digest. (predictions met 3/3)

All 41 results: https://r-a-elu-architecture.github.io/srcx5/record/results.md

## Check it yourself
- every seal: python3 verify_seal.py --all https://r-a-elu-architecture.github.io/srcx5/record/seals --live (https://r-a-elu-architecture.github.io/srcx5/record/download/verify_seal.py)
- one live hour: python3 replay_round.py https://46-62-252-108.sslip.io/lab/round_N.json --publish (https://r-a-elu-architecture.github.io/srcx5/record/download/replay_round.py)
