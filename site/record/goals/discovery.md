# Autonomous generation of new problem-solving mechanisms

Field: Scientific discovery

Discover the structure in data and acquire it against the law it follows, not against a free-floating target.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| discover1 | Few-shot acquisition of new cases on real image data | acquisition against the law's own component | 0 | 0.661 | 11/12 | Validated |
| evolve1 | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Validated |
| node4b | Best verified error of formulas found for real datasets; credit to copies | best error on real data (RMSE / std) | 1.0 (the mean) | 0.6976 | 7/7 | Validated |
| reason1 | Error on unseen digit images for an inferred transformation | error on unseen digits | 86.88% | 0.17% | 8/8 | Validated |
| scicap | Contribute and verify science work from any one-file node, with no route to a science server | pre-registered predictions | - | passed | passed | Validated |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.
- Science work: improvement lineage: Science submissions that name the formula they improve upon. Pass threshold: lineage graph acyclic; every child strictly better than its parent in error or size. Decided by: one pre-registered experiment.
- Science work: all datasets: Best verified error per dataset, 13 public real-world datasets. Pass threshold: every dataset with a non-constant submission below error 1.0. Decided by: read once from the public state after 24 hours of open contribution.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
