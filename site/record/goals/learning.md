# Persistent cross-domain learning without conventional model retraining

Field: Machine learning

Add new abilities without forgetting old ones, and without retraining a model — by addressing structure, not fitting weights.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| collective1 | Retention of earlier tasks as new tasks are added | all-pairs addressing gap | 0 (no separation) | 0.407 | 11/12 | Validated |
| discover1 | Few-shot acquisition of new cases on real image data | acquisition against the law's own component | 0 | 0.661 | 11/12 | Validated |
| loop1 | Error across three domains with and without transfer between them | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Validated |
| proto1 | Cost per query with and without stored results, on a real CPU | operations per query | full recompute | 1,489,589× fewer | 8/8 | Validated |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Validated = both.
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
