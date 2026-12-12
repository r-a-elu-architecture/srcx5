# Pre-registration and result: discover1

Discover low-dimensional structure in data and acquire new cases against it with few examples

- Status: Controlled + field run
- Result: acquisition against the law's own component: 0.661 (baseline 0)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 b39342dab0aa88d629cb452965af84a871255361d61425702c06472f8e6bcf72

## Predictions

Field run (RESULT_blue2_fresh.json):
- P1 discovers real low-rank structure, generalises (<< random subspace): met
- P2 acquires a held-out image from few observed pixels (<< mean baseline 1.0): met
- P3 forecasts the masked gap-block (<< mean baseline 1.0): met
- P4 boundary: per-image permutation -> no false discovery: met

Field run (RESULT_blue_fresh.json):
- P1 discovers real low-rank structure, generalises (<< random subspace): met
- P2 acquires a held-out image from few observed pixels (<< mean baseline 1.0): not met
- P3 forecasts the masked gap-block (<< mean baseline 1.0): met
- P4 boundary: per-image permutation -> no false discovery: met

Controlled run (RESULT_fresh.json):
- discovers the shared law (generalises; << random subspace): met
- acquires an unseen domain from few samples (<< no-law baseline): met
- forecasts the gap (predicts the missing component; << mean baseline): met
- boundary: no shared law -> no discovery (high held-out err): met

## Original files

- discover1/SEAL_DISCOVER1.md: b39342dab0aa88d629cb452965af84a871255361d61425702c06472f8e6bcf72
- discover1/RESULT_blue2_fresh.json: 6ba0da9e977e7ba3914ebc9801cd549b10b18043aef1396c744e43b71e59b01f
- discover1/RESULT_blue_fresh.json: 59568caf5049a4bd5dfddedd597fc31f92e20a57ea84fa6257964f94d55b4802
- discover1/RESULT_fresh.json: e824084b6fcd0da73617c8bba38e86e724d58e891c055ffc88e6697c8d90da19
