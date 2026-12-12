# Pre-registration and result: guard2

Prevent credit to duplicated credentials and idle collusion

- Status: Controlled + field run
- Result: credit to an idle collusion ring: 0 (baseline 200,000)
- Pre-registered: commit 909c22bd5a3330e046f1f0cbbcec5b850e6ca2fb (2026-12-10 05:23 UTC); file SHA-256 08094ad977cc8540126bcfd80a59f65f338975f7422da7cc01e94a1f9094848c

## Predictions

Controlled run (RESULT_fresh.json):
- personhood: one human -> one credential (ON), many (OFF): met
- credential non-transferable (use-by-another rejected): met
- collusion collapses: idle ring earns 0 with dependency-proof ON, > 0 OFF: met
- honest contributor unaffected (ON == OFF, > 0): met
- credit cannot exist without backing work (honest: credit == work): met

## Original files

- guard2/SEAL_GUARD2.md: 08094ad977cc8540126bcfd80a59f65f338975f7422da7cc01e94a1f9094848c
- BLUE_SCOREBOARD.md: 50e172c5e395bf28df904b148fb3097364dd823557466c92636491c621e61480
- transport2/DEPLOY_LOG.md: 2632c94265fe578fa06839a493354f0b2b8b62de4549bce36eafeda8cc588e00
- guard2/RESULT_fresh.json: ad25f0adfca085570dd79bad25632980bbdb5a124d29d6abbd728c079cadd0b1
