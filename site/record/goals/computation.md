# A new architecture for recursively improving computation

Field: Computer science

Hold a result once, read it by address, never recompute it; and carry a solved structure into a larger instance.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| decentral | Keep the full ledger on every surviving node after the central node is removed | copies of every record after the central node is killed | lost with the node | 4 of 4 nodes | 4/4 | Controlled + field run |
| dna3 | any 3 of 10 fragments regrow everything; every fragment holds the map | pre-registered predictions | - | passed | passed | Field run |
| evolve1 | Evolve the data representation itself (a sparsifying basis), not only candidate solutions | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Controlled + field run |
| f1 | Replicate the ledger across NAT: relay, hole punching, gossip, rebuild from an archive | pre-registered predictions | - | passed | 7/7 | Controlled + field run |
| genome4 | genome regrowth: one router, every junction, on unseen hosts | pre-registered predictions | - | passed | passed | Controlled run |
| ladder1 | Raise measured capability step by step from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Controlled + field run |
| live1 | Deployment test: two cloud providers and a peer behind a mobile carrier NAT hold one ledger | records in one ledger on AWS, Hetzner and a NAT peer | — | 1,028 | passed | Field run |
| net1 | Credit only verified useful computation; reject cheats, duplicate claims and proof-of-work burn | credit to proof-of-work burn and cheats | 200,000 | 0 | 10/10 | Controlled + field run |
| netd | Run the ledger across several real processes with independent replay | pre-registered predictions | - | passed | passed | Controlled + field run |
| node1 | Earn and spend in-kind credit with conservation; no money moved | money moved by the network | — | 0 | 5/5 | Controlled + field run |
| node3 | Self-verifying records: every node checks every record from its own contents (hash and two signatures) | records a capped node declines, by its own choice | — | 7 | 6/6 | Controlled + field run |
| node4b | Symbolic regression on real data: proposals verified by every node, credit attributed by prior knowledge | best error on real data (RMSE / std) | 1.0 (the mean) | 0.6976 | 7/7 | Controlled + field run |
| proto1 | Store a computed result once and serve repeated queries by content address instead of recomputing (measured on a real CPU) | operations per query | full recompute | 1,489,589× fewer | 8/8 | Controlled + field run |
| scicap | Contribute and verify science work from any one-file node, with no route to a science server | pre-registered predictions | - | passed | passed | Controlled + field run |
| sdk | An independent client written from the protocol text alone agrees with the node on every record | records where node and independent client agree | — | 49 of 49 | 8/8 | Controlled + field run |
| seed2 | Make one self-describing file a complete node, rebuildable from the records, that adopts later layers without changing | one file, a complete node, standard library only | — | 20,456 bytes | passed | Controlled + field run |
| seedless | Keep the network running after all bootstrap nodes are removed | pre-registered predictions | - | passed | 5/5 | Controlled + field run |
| whole5 | the core alone regrows every network row (ledger files, capsule, IPFS) | pre-registered predictions | - | passed | passed | Field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.
- Science work: peer behind NAT: Science ledger digest on a peer behind NAT compared with both cloud nodes. Pass threshold: identical digests. Decided by: one deployment check, pre-registered before it runs. Basis: Set-union convergence.
- Comparison with published methods (open): Comparison against the strongest published methods on the same tasks; needs a pre-registered comparison protocol.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
