# Pre-registration and result: proto1

Store a computed result once and serve repeated queries by content address instead of recomputing (measured on a real CPU)

- Status: Controlled + field run
- Result: operations per query: 1,489,589× fewer (baseline full recompute)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 02d0892642af5b23c8fd10504f545169b43bc961861e2e41f19a73c0f835fa09

## Predictions

Field run (RESULT_blue_fresh.json):
- P1 per-query (marginal) operation factor >= 1e6 (hold cause once, read by address): met
- P2 every answer-by-address EXACT vs recompute (at 10^6 scale): met
- P3 real measured wall-clock speedup > 1e3 (overhead-bounded, not 1e6): met

Controlled run (RESULT_fresh.json):
- per-query factor vs recompute >= 1e6 (target 10^6, c_full/c_read): met
- stored reads exact on every arm: met
- whole-workload > 1 vs recompute (hold amortized): met
- beats caching when window space > cache: met
- wall-clock corroborates (read >> recompute): met

## Original files

- proto1/SEAL_PROTO1.md: 02d0892642af5b23c8fd10504f545169b43bc961861e2e41f19a73c0f835fa09
- proto1/RESULT_blue_fresh.json: e9f4f9659e0567bd5d0f29f0bddf173b197f91a896c49ceae6dcd0b85ef365a8
- proto1/RESULT_fresh.json: dbe35c18b3d85a033588506c8266d3dbf902862e9ded037b4a8d8fa9c9f12b93
