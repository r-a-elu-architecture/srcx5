# Erratum 1 to the genesis of 22 December 2026 (srcx5-genesis, tag genesis-1), 1 January 2027

The genesis's text and its code differ in one number and one wording, in §6.4 of the whitepaper ("States and joules:
the letters of work"). The code is what every reader runs; it governs. Nothing in the release is changed: it stays as
archived, and this note is stamped beside it.

| | The whitepaper, §6.4 | The released code | Reads as |
|---|---|---|---|
| Tolerance of a rerun | "within 10 per mille" | `confirmed(node, reruns=3, tol=100)` in kit/energy.py, `confirmed(reruns = 3, tol = 100)` in kit/energy.js; `confirmedc(j, 3, 100)` in kit/seek.c: **100 per mille** (10 per cent), the same in all three | 100 per mille, as the code says |
| What a rerun shows | the table's row: "another device repeats a joule measurement" | the rule counts reruns "by distinct signers other than the measurer" (§6.4's own sentence: "three other signers") | another **key**; the code cannot know, and does not claim, that a key is another device or person |

Any holder can ask for the tighter figure today, with no change to anything: a `condition` letter
`{"rule": "joule_confirmed", "joule": <id>, "reruns": 3, "tolerance_permille": 10}` reads true only when three other keys
agree within 10 per mille. Value never rests on reruns alone: an exchange holds only when every party has accepted it,
and each party decides whose reruns it trusts.

Fingerprints of what this note reads (sha256):
- WHITEPAPER.md  ddf168f66a42dd9fd47f2b50a9b7c6312399d88878b41b253bf671f4964273c1
- kit/energy.py  7d0781155e4684e8699369c08dcfbe6844ddc9872078607972efedd6ae51c901
- kit/seek.c  e201dbd7483ff180c409270c57eaead37be642c83980fb5f68015d3a5a668556
- kit/energy.js  ae337217230553d1367a4f2b727d349c69852b7666404255b72b722c160fde59

Found on 1 January 2027 by reading the released text against the released code. R. A. Elu.
