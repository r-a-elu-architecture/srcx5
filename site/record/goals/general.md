# A potential mechanism for developing increasingly general intelligence

Field: AGI research

Measure capability as a ladder that starts from a zero-capability floor and show it rising on real data.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| arch1 | Estimate the system's own competence per input and keep a declared error budget | self-competence (AUC) | 0.5 (chance) | 0.954 | 8/8 | Controlled + field run |
| collective1 | Add tasks continually without forgetting earlier ones, by addressing stored structure rather than retraining | all-pairs addressing gap | 0 (no separation) | 0.407 | 11/12 | Controlled + field run |
| discover1 | Discover low-dimensional structure in data and acquire new cases against it with few examples | acquisition against the law's own component | 0 | 0.661 | 11/12 | Controlled + field run |
| evolve1 | Evolve the data representation itself (a sparsifying basis), not only candidate solutions | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Controlled + field run |
| ladder1 | Raise measured capability step by step from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Controlled + field run |
| loop1 | Transfer structure learned in one domain to reduce error in other domains, cycling A to B to C and back | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Controlled + field run |
| proto1 | Store a computed result once and serve repeated queries by content address instead of recomputing (measured on a real CPU) | operations per query | full recompute | 1,489,589× fewer | 8/8 | Controlled + field run |
| reason1 | Infer a composed transformation from example image pairs and apply it to unseen inputs | error on unseen digits | 86.88% | 0.17% | 8/8 | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.
- Generality on real tasks (open): Generality on real, unconstrained tasks; needs a pre-registered evaluation protocol.
- Comparison with published methods (open): Comparison against the strongest published methods on the same tasks; needs a pre-registered comparison protocol.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
