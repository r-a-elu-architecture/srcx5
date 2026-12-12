# A computational model of developing reasoning capabilities

Field: Cognitive science

Build reasoning as a competence that estimates itself and improves on unseen cases, not as a fixed procedure.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| arch1 | Estimate the system's own competence per input and keep a declared error budget | self-competence (AUC) | 0.5 (chance) | 0.954 | 8/8 | Controlled + field run |
| evolve1 | Evolve the data representation itself (a sparsifying basis), not only candidate solutions | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Controlled + field run |
| ladder1 | Raise measured capability step by step from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Controlled + field run |
| reason1 | Infer a composed transformation from example image pairs and apply it to unseen inputs | error on unseen digits | 86.88% | 0.17% | 8/8 | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
