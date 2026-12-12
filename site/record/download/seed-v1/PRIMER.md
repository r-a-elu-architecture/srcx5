# How to read this seed (primer)

This folder lets anyone, with or without the software it was written in, rebuild and check a large set of files (the
"DNA") from any surviving copy of its records or of 3 of its 10 fragments. Everything below is plain arithmetic on
bytes. Numbers are written in decimal unless marked 0x (hexadecimal).

## 1. Bytes, hashes, text
- A **byte** is a number 0..255. A file is a list of bytes.
- **sha256** is the hash function of FIPS 180-4 (US standard, 2015). It maps any list of bytes to 32 bytes, written
  as 64 hexadecimal digits. Check your implementation: sha256 of the 3 bytes "abc" (97, 98, 99) is
  `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad`; of no bytes it is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- **base64url** (RFC 4648 §5) writes bytes as text with the 64 symbols A–Z a–z 0–9 - _ (6 bits each) and "=" as
  padding. "hello" -> `aGVsbG8=`.
- **Canonical JSON**: objects with keys sorted, no spaces, separators "," and ":", text as UTF-8. Example:
  {"b":1,"a":[2,"x"]} -> `{"a":[2,"x"],"b":1}`. Only canonical JSON is ever hashed.

## 2. Records
The DNA is a set of records, one JSON object per line. Every record has a field "hash" = sha256 of the canonical JSON of
all its other fields.
- **chunk**: {"kind":"chunk","body":{"part": sha256 of the bytes, "data": base64url of the bytes}}. A piece of at
  most 12,288 bytes. Example: the chunk of "hello" has hash `aeec6155a5ed74df9cd7b133cdf736c9c7ec6de84d17005dbf733020817b3007`.
- **manifest** (kinds capsule, kernel, kernel2, kernel3, genome): body {"blob": sha256 of a whole file, "parts": the
  chunk "part" values in order, "size"}. Join the parts' bytes in order; the sha256 of the result must equal "blob".
- **gene**: same form; the joined bytes are a **gene index**: canonical JSON {"v":"gene/1","strand","gene","files":
  [[path, size, sha256, [parts…]], …]}. Each file = its parts joined; its sha256 must match.
- **dna**: lists every gene. Signed records also carry "pub" (an Ed25519 public key, RFC 8032) and "sig".
- A record or file whose hash does not match is never used. Nothing else needs to be trusted.

## 3. The public map (`PUBLIC_MAP.json`)
It lists every gene only by the sha256 of its gene index, with its size in bytes and number of files, and
`root_public` = sha256 of the canonical JSON of that sorted list. A gene that arrives is genuine if the sha256 of its
index is in the list. Names and contents stay unseen until the gene arrives.

## 4. Fragments: any 3 of 10
The whole record set (one line per record) is one long byte string A of S bytes. Cut it into k = 3 equal parts
D0, D1, D2 (pad with zero bytes). Fragment i carries share Ci = sum over j of g(i,j) · Dj, byte by byte, with the
arithmetic of the field GF(256) below. Rows 0..2 are the identity (Ci = Di); row i ≥ 3 is g(i,j) = 1 / (i XOR j)
(a Cauchy matrix), so any 3 rows are independent.
**GF(256)**: bytes are polynomials over {0,1} modulo x^8+x^4+x^3+x^2+1 (0x11d). Addition = XOR. Multiplication:
multiply as polynomials, reduce modulo 0x11d. Checks: 2·3 = 6; 87·131 = 49; the inverse of 83 is
140.
**To rebuild**: take any 3 fragments, form the 3×3 matrix of their rows, invert it (Gauss–Jordan in GF(256)),
multiply it by their shares; join D0 D1 D2 and keep the first S bytes. Worked example with k = 3, n = 5 on the 9
bytes "ABCDEFGHI": rows [[1, 0, 0], [0, 1, 0], [0, 0, 1], [244, 142, 1], [71, 167, 122]]; shares (hex) ["414243", "444546", "474849", "5adaa0", "d331f8"]; fragments 3, 4 and 1 give back
"ABCDEFGHI".
Each fragment file is: the 11 bytes "DNA-FRAG/1" + newline, one line of canonical JSON (k, n, i, row, size, the
archive's sha256, the share's sha256, the map, and the kernel's text in base64url), a newline, then the share.

## 5. The kernel
`kernel3.py` is all of the above as a program in Python 3 (standard library only): `python3 kernel3.py frag <3 or
more fragments> <out>` rebuilds everything; with one fragment it rebuilds itself and the map. `capsule.py` is the node
that keeps, checks and exchanges records with any other node; it rebuilds itself from records. If no Python exists,
sections 1–4 are enough to rebuild by hand or in any language.

## 6. What this seed commits to
`PUBLIC_MAP.json` "commitments": the root of the full DNA, the archive's sha256 and size, every fragment's sha256 and
size, the genome's sha256 and the sealed kernel's sha256. Anyone who later receives any of them can check it here.
