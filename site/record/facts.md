# SRC-X.5 in one page

An open, pre-registered research record and the network that carries it. Every result was fixed before it ran, timestamped, run once, and published with the hashes needed to check it.

## How each result is produced
1. A pre-registration fixes measures, pass thresholds, code fingerprint and run command.
2. It is committed and timestamped (OpenTimestamps, anchored in Bitcoin).
3. The run's random draws come from that commit, so the run cannot precede it; it runs once.
4. The result carries a run digest; rerunning gives the same digest. Misses are reported as misses.

## Results

| Experiment | Measured | Result | Status |
|---|---|---|---|
| adapters1 | Credit conversions held for licensed human sign-off; money moved | money doors held for a licensed sign-off: 20 of 20 (baseline: —) | Controlled + field run |
| arch1 | Accuracy of the system's estimate of its own competence | self-competence (AUC): 0.954 (baseline: 0.5 (chance)) | Controlled + field run |
| collective1 | Retention of earlier tasks as new tasks are added | all-pairs addressing gap: 0.407 (baseline: 0 (no separation)) | Controlled + field run |
| compliance2 | Rule evaluations needed to track regulatory changes | rule evaluations vs a caching monitor: 17.2× fewer (baseline: 1×) | Controlled + field run |
| decentral | Ledger copies held after the central node is removed | copies of every record after the central node is killed: 4 of 4 nodes (baseline: lost with the node) | Controlled + field run |
| det1 | Evidence chain 1 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 27 (baseline: —) | Controlled run |
| det2 | Evidence chain 2 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 16 (baseline: —) | Controlled run |
| det3 | Evidence chain 3 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 16 (baseline: —) | Controlled run |
| det4 | Evidence chain 4 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 27 (baseline: —) | Controlled run |
| det5 | Evidence chain 5 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 67 (baseline: —) | Controlled run |
| det6 | Evidence chain 6 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 301 (baseline: —) | Controlled run |
| discover1 | Few-shot acquisition of new cases on real image data | acquisition against the law's own component: 0.661 (baseline: 0) | Controlled + field run |
| dna1 | Byte-identical regrowth of all sealed work from records, and re-run of its sealed results | all sealed work (16,196 files) regrown byte-identical from records; 35/35 sealed results re-run from the regrown copy | Field run |
| dna3 | Regrowth of all sealed work from any 3 of 10 fragments; checks from a single fragment | any 3 of 10 fragments regrow 422,488,684 bytes byte-identical; each single fragment carries the kernel and the map of all 139 parts; 37/37 sealed results re-run from the regrown copy | Field run |
| econ1 | Settlement of money and work along lineage; copies and one-sided exchanges paid | Settlement of money and work along lineage; copies and one-sided exchanges paid | Controlled run |
| evolve1 | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis: 1.31× (baseline: 1× (random)) | Controlled + field run |
| f1 | Ledger replication across home and mobile NATs | Ledger replication across home and mobile NATs | Controlled + field run |
| g3 | Credit to copied and padded contributions in a fair split | pool split exactly (micro-units): 1,000,000 (baseline: —) | Controlled run |
| genome4 | Regrowth of the seed's structure on unseen hosts by one router | one router regrows the seed's structure on every junction of 40 unseen hosts per row, on 5 fresh seeds | Controlled run |
| guard1 | Credit given to fake identities, collusion and make-work | credit to fake identities: 0 (baseline: 30,000) | Controlled + field run |
| guard2 | Credit given to duplicated credentials and idle collusion | credit to an idle collusion ring: 0 (baseline: 200,000) | Controlled + field run |
| ladder1 | Capability gain from a zero-capability baseline on real data | rise from the zero-capability floor: 0.891 (baseline: 0 (floor)) | Controlled + field run |
| live1 | One ledger across two cloud providers and a peer behind a mobile carrier NAT | records in one ledger on AWS, Hetzner and a NAT peer: 1,028 (baseline: —) | Field run |
| loop1 | Error across three domains with and without transfer between them | cross-domain transfer factor: 1.83× (baseline: 1× (each alone)) | Controlled + field run |
| net1 | Credit given to invalid or wasted computation | credit to proof-of-work burn and cheats: 0 (baseline: 200,000) | Controlled + field run |
| netd | Ledger consistency across several real processes | Ledger consistency across several real processes | Controlled + field run |
| node1 | Money moved by the system while credit is earned and spent | money moved by the network: 0 (baseline: —) | Controlled + field run |
| node3 | Records accepted only when every node can verify them | records a capped node declines, by its own choice: 7 (baseline: —) | Controlled + field run |
| node4b | Best verified error of formulas found for real datasets; credit to copies | best error on real data (RMSE / std): 0.6976 (baseline: 1.0 (the mean)) | Controlled + field run |
| proto1 | Cost per query with and without stored results, on a real CPU | operations per query: 1,489,589× fewer (baseline: full recompute) | Controlled + field run |
| pub1 | A public seed that verifies every part of the work on arrival without naming it | a 68 KB public seed (primer, kernels, map by hash only) verifies every part of the record on arrival without naming it | Controlled run |
| reason1 | Error on unseen digit images for an inferred transformation | error on unseen digits: 0.17% (baseline: 86.88%) | Controlled + field run |
| scicap | Contribute and verify science work from any one-file node, with no route to a science server | Contribute and verify science work from any one-file node, with no route to a science server | Controlled + field run |
| sdk | Agreement between the node and an independently written client | records where node and independent client agree: 49 of 49 (baseline: —) | Controlled + field run |
| seed2 | Size of a complete node rebuilt from the network's records and run with the standard library only | one file, a complete node, standard library only: 20,456 bytes (baseline: —) | Controlled + field run |
| seedless | Network operation after all bootstrap nodes are removed | Network operation after all bootstrap nodes are removed | Controlled + field run |
| transport2 | Ledger convergence across separate machines | Ledger convergence across separate machines | Controlled + field run |
| whole5 | Regrowth of every network service from the core's ledger alone, including by content address | every network service regrown from the core's ledger alone, including one archive fetched by content address | Field run |

## What is open
Open or pre-registered: independent_replication, ipfs_archive, lineage, sci_all_datasets, sci_p2p, general_real_tasks, novelty_vs_field, real_users. Independent replication by outside parties has not happened yet; every status is the author's own controlled and field runs.

## How to check
- Evidence and hashes: https://r-a-elu-architecture.github.io/srcx5/record/evidence.html and https://r-a-elu-architecture.github.io/srcx5/record/data/record.json
- Every seal in time order: https://r-a-elu-architecture.github.io/srcx5/record/timeline.html
- Join the network (one file, Python 3): https://r-a-elu-architecture.github.io/srcx5/record/network.html
- Live system: https://46-62-252-108.sslip.io/

The record states measurements, not conclusions.
