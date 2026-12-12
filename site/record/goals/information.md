# Transfer and transformation of reusable computational knowledge

Field: Information theory

Carry the answer as a small verifiable structure that reproduces identically anywhere, and reuse it across domains.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| decentral | Keep the full ledger on every surviving node after the central node is removed | copies of every record after the central node is killed | lost with the node | 4 of 4 nodes | 4/4 | Controlled + field run |
| det1 | Deterministic evidence chain 1: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 27 | passed | Controlled run |
| det2 | Deterministic evidence chain 2: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 16 | passed | Controlled run |
| det3 | Deterministic evidence chain 3: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 16 | passed | Controlled run |
| det4 | Deterministic evidence chain 4: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 27 | passed | Controlled run |
| det5 | Deterministic evidence chain 5: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 67 | passed | Controlled run |
| det6 | Deterministic evidence chain 6: byte-identical results on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 301 | passed | Controlled run |
| dna1 | all sealed work as records: regrows byte-identical and re-expresses 35 sealed results | pre-registered predictions | - | passed | passed | Field run |
| dna3 | any 3 of 10 fragments regrow everything; every fragment holds the map | pre-registered predictions | - | passed | passed | Field run |
| econ1 | Settle money and work from the records alone: two-signature exchanges, equal split along lineage, needs met first | pre-registered predictions | - | passed | passed | Controlled run |
| genome4 | genome regrowth: one router, every junction, on unseen hosts | pre-registered predictions | - | passed | passed | Controlled run |
| loop1 | Transfer structure learned in one domain to reduce error in other domains, cycling A to B to C and back | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Controlled + field run |
| net1 | Credit only verified useful computation; reject cheats, duplicate claims and proof-of-work burn | credit to proof-of-work burn and cheats | 200,000 | 0 | 10/10 | Controlled + field run |
| node3 | Self-verifying records: every node checks every record from its own contents (hash and two signatures) | records a capped node declines, by its own choice | — | 7 | 6/6 | Controlled + field run |
| proto1 | Store a computed result once and serve repeated queries by content address instead of recomputing (measured on a real CPU) | operations per query | full recompute | 1,489,589× fewer | 8/8 | Controlled + field run |
| pub1 | public seed: primer, kernels and a map that names nothing | pre-registered predictions | - | passed | passed | Controlled run |
| sdk | An independent client written from the protocol text alone agrees with the node on every record | records where node and independent client agree | — | 49 of 49 | 8/8 | Controlled + field run |
| seed2 | Make one self-describing file a complete node, rebuildable from the records, that adopts later layers without changing | one file, a complete node, standard library only | — | 20,456 bytes | passed | Controlled + field run |
| transport2 | Converge one ledger across separate machines over HTTP | pre-registered predictions | - | passed | 4/4 | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.
- Archive rebuild from content identifier: Ledger rebuilt from the archive retrieved by its content identifier on a machine that never contacted the nodes. Pass threshold: digest identical to the nodes'. Decided by: one rebuild, pre-registered before it runs. Basis: Content addressing.
- Science work: peer behind NAT: Science ledger digest on a peer behind NAT compared with both cloud nodes. Pass threshold: identical digests. Decided by: one deployment check, pre-registered before it runs. Basis: Set-union convergence.
- Real users and partners (open): Adoption by real users and licensed partners; needs a defined, pre-registered adoption measure.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
