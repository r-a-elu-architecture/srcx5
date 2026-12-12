# Autonomous generation of new problem-solving mechanisms

Field: Scientific discovery

Discover the structure in data and acquire it against the law it follows, not against a free-floating target.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| discover1 | Discover low-dimensional structure in data and acquire new cases against it with few examples | acquisition against the law's own component | 0 | 0.661 | 11/12 | Controlled + field run |
| evolve1 | Evolve the data representation itself (a sparsifying basis), not only candidate solutions | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Controlled + field run |
| node4b | Symbolic regression on real data: proposals verified by every node, credit attributed by prior knowledge | best error on real data (RMSE / std) | 1.0 (the mean) | 0.6976 | 7/7 | Controlled + field run |
| reason1 | Infer a composed transformation from example image pairs and apply it to unseen inputs | error on unseen digits | 86.88% | 0.17% | 8/8 | Controlled + field run |
| scicap | Contribute and verify science work from any one-file node, with no route to a science server | pre-registered predictions | - | passed | passed | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.
- Science work: improvement lineage: Science submissions that name the formula they improve upon. Pass threshold: lineage graph acyclic; every child strictly better than its parent in error or size. Decided by: one pre-registered experiment. Basis: Attribution by prior knowledge.
- Science work: all datasets: Best verified error per dataset, 13 public real-world datasets. Pass threshold: every dataset with a non-constant submission below error 1.0. Decided by: read once from the public state after 24 hours of open contribution. Basis: Least-squares projection bound.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
