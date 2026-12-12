# A new architecture for recursively improving computation

Field: Computer science

Hold a result once, read it by address, never recompute it; and carry a solved structure into a larger instance.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| decentral | Ledger copies held after the central node is removed | copies of every record after the central node is killed | lost with the node | 4 of 4 nodes | 4/4 | Validated |
| dna3 | Regrowth of all sealed work from any 3 of 10 fragments; checks from a single fragment | pre-registered predictions | - | passed | passed | Field run |
| evolve1 | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Validated |
| f1 | Ledger replication across home and mobile NATs | pre-registered predictions | - | passed | 7/7 | Validated |
| genome4 | Regrowth of the seed's structure on unseen hosts by one router | pre-registered predictions | - | passed | passed | Controlled run |
| ladder1 | Capability gain from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Validated |
| live1 | One ledger across two cloud providers and a peer behind a mobile carrier NAT | records in one ledger on AWS, Hetzner and a NAT peer | — | 1,028 | passed | Field run |
| net1 | Credit given to invalid or wasted computation | credit to proof-of-work burn and cheats | 200,000 | 0 | 10/10 | Validated |
| netd | Ledger consistency across several real processes | pre-registered predictions | - | passed | passed | Validated |
| node1 | Money moved by the system while credit is earned and spent | money moved by the network | — | 0 | 5/5 | Validated |
| node3 | Records accepted only when every node can verify them | records a capped node declines, by its own choice | — | 7 | 6/6 | Validated |
| node4b | Best verified error of formulas found for real datasets; credit to copies | best error on real data (RMSE / std) | 1.0 (the mean) | 0.6976 | 7/7 | Validated |
| proto1 | Cost per query with and without stored results, on a real CPU | operations per query | full recompute | 1,489,589× fewer | 8/8 | Validated |
| scicap | Contribute and verify science work from any one-file node, with no route to a science server | pre-registered predictions | - | passed | passed | Validated |
| sdk | Agreement between the node and an independently written client | records where node and independent client agree | — | 49 of 49 | 8/8 | Validated |
| seed2 | Size of a complete node rebuilt from the network's records and run with the standard library only | one file, a complete node, standard library only | — | 20,456 bytes | passed | Validated |
| seedless | Network operation after all bootstrap nodes are removed | pre-registered predictions | - | passed | 5/5 | Validated |
| whole5 | Regrowth of every network service from the core's ledger alone, including by content address | pre-registered predictions | - | passed | passed | Field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.
- Science work: peer behind NAT: Science ledger digest on a peer behind NAT compared with both cloud nodes. Pass threshold: identical digests. Decided by: one deployment check, pre-registered before it runs.
- Comparison with published methods (open): Comparison against the strongest published methods on the same tasks; needs a pre-registered comparison protocol.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
