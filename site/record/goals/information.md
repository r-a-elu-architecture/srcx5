# Transfer and transformation of reusable computational knowledge

Field: Information theory

Carry the answer as a small verifiable structure that reproduces identically anywhere, and reuse it across domains.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| decentral | Ledger copies held after the central node is removed | copies of every record after the central node is killed | lost with the node | 4 of 4 nodes | 4/4 | Validated |
| det1 | Evidence chain 1 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 27 | passed | Controlled run |
| det2 | Evidence chain 2 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 16 | passed | Controlled run |
| det3 | Evidence chain 3 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 16 | passed | Controlled run |
| det4 | Evidence chain 4 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 27 | passed | Controlled run |
| det5 | Evidence chain 5 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 67 | passed | Controlled run |
| det6 | Evidence chain 6 reproduced byte-identically on Linux, macOS and Windows | records reproduced byte-identically on Linux, macOS and Windows | — | 301 | passed | Controlled run |
| dna1 | Byte-identical regrowth of all sealed work from records, and re-run of its sealed results | pre-registered predictions | - | passed | passed | Field run |
| dna3 | Regrowth of all sealed work from any 3 of 10 fragments; checks from a single fragment | pre-registered predictions | - | passed | passed | Field run |
| econ1 | Settlement of money and work along lineage; copies and one-sided exchanges paid | pre-registered predictions | - | passed | passed | Controlled run |
| genome4 | Regrowth of the seed's structure on unseen hosts by one router | pre-registered predictions | - | passed | passed | Controlled run |
| loop1 | Error across three domains with and without transfer between them | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Validated |
| net1 | Credit given to invalid or wasted computation | credit to proof-of-work burn and cheats | 200,000 | 0 | 10/10 | Validated |
| node3 | Records accepted only when every node can verify them | records a capped node declines, by its own choice | — | 7 | 6/6 | Validated |
| proto1 | Cost per query with and without stored results, on a real CPU | operations per query | full recompute | 1,489,589× fewer | 8/8 | Validated |
| pub1 | A public seed that verifies every part of the work on arrival without naming it | pre-registered predictions | - | passed | passed | Controlled run |
| sdk | Agreement between the node and an independently written client | records where node and independent client agree | — | 49 of 49 | 8/8 | Validated |
| seed2 | Size of a complete node rebuilt from the network's records and run with the standard library only | one file, a complete node, standard library only | — | 20,456 bytes | passed | Validated |
| transport2 | Ledger convergence across separate machines | pre-registered predictions | - | passed | 4/4 | Validated |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.
- Archive rebuild from content identifier: Ledger rebuilt from the archive retrieved by its content identifier on a machine that never contacted the nodes. Pass threshold: digest identical to the nodes'. Decided by: one rebuild, pre-registered before it runs.
- Science work: peer behind NAT: Science ledger digest on a peer behind NAT compared with both cloud nodes. Pass threshold: identical digests. Decided by: one deployment check, pre-registered before it runs.
- Real users and partners (open): Adoption by real users and licensed partners; needs a defined, pre-registered adoption measure.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
