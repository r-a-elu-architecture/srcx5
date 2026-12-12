# A potential mechanism for developing increasingly general intelligence

Field: AGI research

Measure capability as a ladder that starts from a zero-capability floor and show it rising on real data.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| arch1 | Accuracy of the system's estimate of its own competence | self-competence (AUC) | 0.5 (chance) | 0.954 | 8/8 | Validated |
| collective1 | Retention of earlier tasks as new tasks are added | all-pairs addressing gap | 0 (no separation) | 0.407 | 11/12 | Validated |
| discover1 | Few-shot acquisition of new cases on real image data | acquisition against the law's own component | 0 | 0.661 | 11/12 | Validated |
| evolve1 | Sparsity of an evolved data representation versus a random one | sparsity vs a random basis | 1× (random) | 1.31× | 8/8 | Validated |
| ladder1 | Capability gain from a zero-capability baseline on real data | rise from the zero-capability floor | 0 (floor) | 0.891 | 13/14 | Validated |
| loop1 | Error across three domains with and without transfer between them | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Validated |
| proto1 | Cost per query with and without stored results, on a real CPU | operations per query | full recompute | 1,489,589× fewer | 8/8 | Validated |
| reason1 | Error on unseen digit images for an inferred transformation | error on unseen digits | 86.88% | 0.17% | 8/8 | Validated |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.
- Generality on real tasks (open): Generality on real, unconstrained tasks; needs a pre-registered evaluation protocol.
- Comparison with published methods (open): Comparison against the strongest published methods on the same tasks; needs a pre-registered comparison protocol.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
