# SRC-X.5 in one page

SRC-X.5 is a computation system that proves itself: it does real work, predicts each hour what it will achieve, checks every result before it counts, rebuilds itself from its own records, and lets anyone re-run any hour.

- Every result was fixed before it ran: its predictions and pass thresholds were committed first, and the run's random draws come from that commit. Every hour the system seals its next expectations, timestamps them (OpenTimestamps, then Bitcoin), keeps its misses, and anyone can re-run that hour with one file.
- Every run is deterministic: running it again gives the same digest, byte for byte, and the evidence chains do so on Linux, macOS and Windows; every hour nine sealed experiments are re-run and match their sealed digests.
- It ranks its own right answers above its wrong ones: AUC 0.954, where chance is 0.50.
- It infers a transformation from examples and applies it to digits it never saw: 0.17% error, where the best fixed method on the same digits makes 86.9%.
- It keeps 99.8% of earlier tasks while learning new ones, and pooling three domains that each see part of the data gives 1.83× better reconstruction.
- It uses no pretrained AI model and no external AI API: every result is computed from scratch by plain code, so every step can be re-run and checked end to end, on spare capacity already paid for. Results computed once are read back by address: on a 3,000,000-element array, 1,489,589× fewer operations than summing each range again, every answer exact. Wasted work earns nothing.
- It rebuilds itself byte for byte from any 3 of its 10 fragments, rebuilds its own node from the network every hour, and accepts none of the forged keys sent to it.

## How each result is produced
1. A pre-registration fixes measures, pass thresholds, code fingerprint and run command.
2. It is committed and timestamped (OpenTimestamps, anchored in Bitcoin).
3. The run's random draws come from that commit, so the run cannot precede it; it runs once.
4. The result carries a run digest; rerunning gives the same digest. Misses are reported as misses.

## Results

| Experiment | Measured | Result | Status |
|---|---|---|---|
| **Capability** | Infer, transfer, retain and estimate its own competence, on real data. | | |
| Operator inference on unseen cases (id reason1) | Error on unseen digit images for an inferred transformation | error on unseen digits: 0.17% (baseline: 86.88%) | Controlled + field run |
| Self-competence estimation (id arch1) | Accuracy of the system's estimate of its own competence | self-competence (AUC): 0.954 (baseline: 0.5 (chance)) | Controlled + field run |
| Cross-domain transfer (id loop1) | Error across three domains with and without transfer between them | cross-domain transfer factor: 1.83× (baseline: 1× (each alone)) | Controlled + field run |
| Retention as tasks accumulate (id collective1) | Retention of earlier tasks as new tasks are added | all-pairs addressing gap: 0.407 (baseline: 0 (no separation)) | Controlled + field run |
| Capability gain from a zero baseline (id ladder1) | Capability gain from a zero-capability baseline on real data | rise from the zero-capability floor: 0.891 (baseline: 0 (floor)) | Controlled + field run |
| Few-shot acquisition on real data (id discover1) | Few-shot acquisition of new cases on real image data | acquisition against the law's own component: 0.661 (baseline: 0) | Controlled + field run |
| Representation search (sparsity vs random) (id evolve1) | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis: 1.31× (baseline: 1× (random)) | Controlled + field run |
| **Verification** | Every contribution becomes a verifiable, attributable, reproducible record. | | |
| Formula discovery on real data, verified at the source (id node4b) | Best verified error of formulas found for real datasets; credit to copies | best error on real data (RMSE / std): 0.6976 (baseline: 1.0 (the mean)) | Controlled + field run |
| Science work through any one-file node (id scicap) |  | Science work through any one-file node | Controlled + field run |
| Independent client agrees with the node (id sdk) | Agreement between the node and an independently written client | records where node and independent client agree: 49 of 49 (baseline: —) | Controlled + field run |
| Signing only by whole identities (node v3) (id cap3) | A node in which only a whole identity can sign | the node refuses every key of small or mixed order (8 of 8 forged keys and a shifted second id accepted by v2, refused by v3); same verdict on all 35,298 real records; v2 and v3 nodes converge; no cost | Controlled run |
| Deterministic evidence chain 1 (Linux, macOS, Windows) (id det1) | Evidence chain 1 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 27 (baseline: —) | Controlled run |
| Deterministic evidence chain 2 (Linux, macOS, Windows) (id det2) | Evidence chain 2 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 16 (baseline: —) | Controlled run |
| Deterministic evidence chain 3 (Linux, macOS, Windows) (id det3) | Evidence chain 3 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 16 (baseline: —) | Controlled run |
| Deterministic evidence chain 4 (Linux, macOS, Windows) (id det4) | Evidence chain 4 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 27 (baseline: —) | Controlled run |
| Deterministic evidence chain 5 (Linux, macOS, Windows) (id det5) | Evidence chain 5 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 67 (baseline: —) | Controlled run |
| Deterministic evidence chain 6 (Linux, macOS, Windows) (id det6) | Evidence chain 6 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows: 301 (baseline: —) | Controlled run |
| **Regeneration** | Records and the software that reads them are rebuilt from what survives. | | |
| Byte-identical regrowth from records (id dna1) | Byte-identical regrowth of all sealed work from records, and re-run of its sealed results | all sealed work (16,196 files) regrown byte-identical from records; 35/35 sealed results re-run from the regrown copy | Field run |
| Regrowth from any 3 of 10 fragments (id dna3) | Regrowth of all sealed work from any 3 of 10 fragments; checks from a single fragment | any 3 of 10 fragments regrow 422,488,684 bytes byte-identical; each single fragment carries the decoder program and the map of all 139 parts; 37/37 sealed results re-run from the regrown copy | Field run |
| Structure regrowth on unseen hosts (id genome4) | Regrowth of the seed's structure on unseen hosts by one router | one router regrows the seed's structure on every junction of 40 unseen hosts per row, on 5 fresh seeds | Controlled run |
| Single-file node rebuilt from the network (id seed2) | Size of a complete node rebuilt from the network's records and run with the standard library only | one file, a complete node, standard library only: 20,456 bytes (baseline: —) | Controlled + field run |
| Service regrowth from the core ledger (id whole5) | Regrowth of every network service from the core's ledger alone, including by content address | every network service regrown from the core's ledger alone, including one archive fetched by content address | Field run |
| Public seed that verifies every part on arrival (id pub1) | A public seed that verifies every part of the work on arrival without naming it | a 68 KB public seed (a plain-language specification, the decoder programs, and a map by hash only) verifies every part of the record on arrival without naming it | Controlled run |
| Public seed in engineering terms, code unchanged (id pub2) | The public seed, rewritten in engineering terms with its code proven unchanged | the public seed in engineering wording: every worked example recomputed independently; decoders' code equal to the sealed code; 0 internal terms in any prose | Controlled run |
| Public seed with node v3, signed and published (id pub3) | The public seed with the version-3 node, signed and published | the public seed with the version-3 node, signed by the author (fda991d66e34643e) and held by both seeds; same map; rebuilds the whole record set from 3 fragments | Controlled run |
| **Coordination** | Independent nodes converge, hold computation once, and credit only verified work. | | |
| Held computation: read by address instead of recompute (id proto1) | Cost per query with and without stored results, on a real CPU | operations per query: 1,489,589× fewer (baseline: full recompute) | Controlled + field run |
| Ledger survives removal of the central node (id decentral) | Ledger copies held after the central node is removed | copies of every record after the central node is killed: 4 of 4 nodes (baseline: lost with the node) | Controlled + field run |
| Replication across home and mobile NATs (id f1) | Ledger replication across home and mobile NATs | Ledger replication across home and mobile NATs | Controlled + field run |
| One ledger across two clouds and a mobile NAT (id live1) | One ledger across two cloud providers and a peer behind a mobile carrier NAT | records in one ledger on AWS, Hetzner and a NAT peer: 1,028 (baseline: —) | Field run |
| Ledger consistency across processes (id netd) | Ledger consistency across several real processes | Ledger consistency across several real processes | Controlled + field run |
| Credit without moving money (id node1) | Money moved by the system while credit is earned and spent | money moved by the network: 0 (baseline: —) | Controlled + field run |
| Records accepted only when every node can verify them (id node3) | Records accepted only when every node can verify them | records a capped node declines, by its own choice: 7 (baseline: —) | Controlled + field run |
| Convergence across separate machines (id transport2) | Ledger convergence across separate machines | Ledger convergence across separate machines | Controlled + field run |
| Operation after all bootstrap nodes are removed (id seedless) | Network operation after all bootstrap nodes are removed | Network operation after all bootstrap nodes are removed | Controlled + field run |
| Settlement along lineage (id econ1) | Settlement of money and work along lineage; copies and one-sided exchanges paid | Settlement of money and work along lineage; copies and one-sided exchanges paid | Controlled run |
| Fair split resistant to copying and padding (id g3) | Credit to copied and padded contributions in a fair split | pool split exactly (micro-units): 1,000,000 (baseline: —) | Controlled run |
| No credit for invalid or wasted computation (id net1) | Credit given to invalid or wasted computation | credit to proof-of-work burn and cheats: 0 (baseline: 200,000) | Controlled + field run |
| No credit to fake identities and collusion (id guard1) | Credit given to fake identities, collusion and make-work | credit to fake identities: 0 (baseline: 30,000) | Controlled + field run |
| No credit to duplicated credentials (id guard2) | Credit given to duplicated credentials and idle collusion | credit to an idle collusion ring: 0 (baseline: 200,000) | Controlled + field run |
| Tracking rule changes with fewer evaluations (id compliance2) | Rule evaluations needed to track regulatory changes | rule evaluations vs a caching monitor: 17.2× fewer (baseline: 1×) | Controlled + field run |
| Licensed sign-off before any money moves (id adapters1) | Credit conversions held for licensed human sign-off; money moved | money doors held for a licensed sign-off: 20 of 20 (baseline: —) | Controlled + field run |

## What is open
Open or pre-registered: independent_replication, ipfs_archive, lineage, sci_all_datasets, sci_p2p, general_real_tasks, novelty_vs_field, real_users. Independent replication by outside parties has not happened yet; every status is the author's own controlled and field runs.

## How to check
- Evidence and hashes: https://r-a-elu-architecture.github.io/srcx5/record/evidence.html and https://r-a-elu-architecture.github.io/srcx5/record/data/record.json
- Every seal in time order: https://r-a-elu-architecture.github.io/srcx5/record/timeline.html
- Join the network (one file, Python 3): https://r-a-elu-architecture.github.io/srcx5/record/network.html
- Live, every hour (servers re-prove their results each hour, timestamped in Bitcoin; any hour re-runnable): https://46-62-252-108.sslip.io/
- Re-run any hour: https://r-a-elu-architecture.github.io/srcx5/record/download/replay_round.py

The record states measurements, not conclusions.
