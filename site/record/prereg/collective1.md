# Retention as tasks accumulate

Pre-registration and result · sealed id collective1

- Status: Controlled + field run
- Result: all-pairs addressing gap: 0.407 (baseline 0 (no separation))
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 f576e19d7a49e19c98c2e4e2cd585a55ba5810dd025d5d369b2127787d122a37

## Predictions

Field run (RESULT_blue2_fresh.json):
- P1 the pooled system covers more tasks than the best single node: met
- P2 the pooled system covers the whole (every task retained): met
- P3 the pooled system beats the forgetting baseline by a wide margin: met
- P4 addressed memory does not forget; naive store does (+ wrong-address control): met

Field run (RESULT_blue_fresh.json):
- P1 the pooled system covers more tasks than the best single node: met
- P2 the pooled system covers the whole (every task retained): met
- P3 the pooled system beats the forgetting baseline by a wide margin: met
- P4 addressed memory does not forget; naive store does (+ wrong-address control): not met

Controlled run (RESULT_fresh.json):
- the pooled system exceeds the best single node: met
- the pooled system covers the whole (every task, across all nodes): met
- coordination necessary: the pooled system beats an isolated node: met
- no catastrophic forgetting: old tasks retained (vs naive overwrite forgets): met

## Original files

- collective1/SEAL_COLLECTIVE1.md: f576e19d7a49e19c98c2e4e2cd585a55ba5810dd025d5d369b2127787d122a37
- collective1/RESULT_blue2_fresh.json: c22d67d2f4c98b375115667520c03d82ace33a6cdbeb01731327eae2148c8639
- collective1/RESULT_blue_fresh.json: 2f3bb65805d6cbcc99fc7bb0de5633ee5d48183441ab06c66f135930bc62f97a
- collective1/RESULT_fresh.json: 5d0f5571cfff4a78ce636e6496e527d15ef9ef1325a52c9fcd1a3748e3f0fd82
