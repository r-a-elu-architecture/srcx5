# Evolution of the mechanisms responsible for evolution

Field: Evolutionary computation

Evolve the representation itself — a basis that makes the data sparser — rather than evolving only solutions.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| evolve1 | Evolve the data representation itself (a sparsifying basis), not only candidate solutions | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Controlled + field run |
| ladder1 | Raise measured capability step by step from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Controlled + field run |
| node4b | Symbolic regression on real data: proposals verified by every node, credit attributed by prior knowledge | best error on real data (RMSE / std) | 1.0 (the mean) | 0.6976 | 7/7 | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.
- Science work: improvement lineage: Science submissions that name the formula they improve upon. Pass threshold: lineage graph acyclic; every child strictly better than its parent in error or size. Decided by: one pre-registered experiment. Basis: Attribution by prior knowledge.
- Comparison with published methods (open): Comparison against the strongest published methods on the same tasks; needs a pre-registered comparison protocol.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
