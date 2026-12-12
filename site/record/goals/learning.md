# Persistent cross-domain learning without conventional model retraining

Field: Machine learning

Add new abilities without forgetting old ones, and without retraining a model — by addressing structure, not fitting weights.

## Results

| Experiment | Description | Measure | Baseline | Result | Predictions met | Status |
|---|---|---|---|---|---|---|
| collective1 | Add tasks continually without forgetting earlier ones, by addressing stored structure rather than retraining | all-pairs addressing gap | 0 (no separation) | 0.407 | 11/12 | Controlled + field run |
| discover1 | Discover low-dimensional structure in data and acquire new cases against it with few examples | acquisition against the law's own component | 0 | 0.661 | 11/12 | Controlled + field run |
| loop1 | Transfer structure learned in one domain to reduce error in other domains, cycling A to B to C and back | cross-domain transfer factor | 1× (each alone) | 1.83× | 14/16 | Controlled + field run |
| proto1 | Store a computed result once and serve repeated queries by content address instead of recomputing (measured on a real CPU) | operations per query | full recompute | 1,489,589× fewer | 8/8 | Controlled + field run |

## Pre-registered (not yet run)

- Independent replication: Run digest of each experiment rerun by an independent party on their own machine. Pass threshold: identical to the published run digest. Decided by: third-party rerun of the published suites. Basis: Determinism.

Status terms: Controlled run = deterministic, reproduced run; Field run = real data or deployed hosts; Controlled + field run = both, by the author; Independently replicated = rerun by an outside party with an equal run digest (none yet).
Every prediction and threshold was committed before its single run. Evidence hashes: data/record.json.
