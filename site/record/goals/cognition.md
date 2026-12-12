# A computational model of developing reasoning capabilities

Field: Cognitive science

Build reasoning as a competence that estimates itself and improves on unseen cases, not as a fixed procedure.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| arch1 | Accuracy of the system's estimate of its own competence | self-competence (AUC) | 0.5 (chance) | 0.954 | 8/8 | Validated |
| evolve1 | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Validated |
| ladder1 | Capability gain from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Validated |
| reason1 | Error on unseen digit images for an inferred transformation | error on unseen digits | 86.88% | 0.17% | 8/8 | Validated |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
