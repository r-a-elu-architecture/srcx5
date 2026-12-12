#!/usr/bin/env python3
"""Decoder v2: from any fragment of records, rebuild every complete part of the record set, byte-identical, and verify it.
Standard library only; no network needed (a peer URL is optional).

WHAT IT REBUILDS
  structure   kind "genome"  (manifest + chunks)        -> genome.json
  capsule  kind "capsule" (manifest + chunks)        -> capsule.py
  decoder   kind "kernel"  (manifest + chunks)        -> kernel.py      (v1)
  kernel2  kind "kernel2" (manifest + chunks)        -> kernel2.py     (this file: the decoder rebuilds itself)
  modules    kind "gene"    (manifest + chunks of a module index) -> <out>/<group>/<path> for every file of the module
  index    kind "dna"     names every module of a record-set version; used only to report what is missing

RECORDS (same form as the capsule; see capsule.py spec)
  hash = sha256(canonical JSON of every other field); chunk = {"part": sha256(bytes), "data": base64url(bytes)}
  A chunk is verified by its content (sha256 of its bytes = "part"); a manifest by its record hash (and, with
  --author, by its Ed25519 signature).
  module body  = {"strand", "gene", "blob": sha256(module index), "parts", "size", "files": n}
  module index = canonical {"v": "gene/1", "strand", "gene", "files": [[path, size, sha256, [part, ...]], ...]}
  Every file is chunked on its own (pieces of 12288 bytes from its start), so identical files share every chunk.
  A module is rebuilt when its index and every chunk of every file are present and every file matches its sha256.
  Anything less is reported, never written.

USE
  python3 kernel2.py grow <records.jsonl | http://peer> <out_dir> [--author ID ...]
     --author: accept manifests only from these signer ids (Ed25519 verified here); default: any signer, hash-checked
  python3 kernel2.py spec
"""
import base64, hashlib, json, os, sys, urllib.request
def H(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def b64d(s): return base64.urlsafe_b64decode(s.encode() if isinstance(s, str) else s)
# ---- Ed25519 verify (RFC 8032), pure Python
_p = 2 ** 255 - 19; _q = 2 ** 252 + 27742317777372353535851937790883648493
_d = -121665 * pow(121666, _p - 2, _p) % _p; _I = pow(2, (_p - 1) // 4, _p)
def _add(P, Q):
    A = (P[1] - P[0]) * (Q[1] - Q[0]) % _p; B = (P[1] + P[0]) * (Q[1] + Q[0]) % _p; C = 2 * P[3] * Q[3] * _d % _p
    D = 2 * P[2] * Q[2] % _p; E, F, G, K = B - A, D - C, D + C, B + A
    return (E * F % _p, G * K % _p, F * G % _p, E * K % _p)
def _mul(s, P):
    Q = (0, 1, 1, 0)
    while s > 0:
        if s & 1: Q = _add(Q, P)
        P = _add(P, P); s >>= 1
    return Q
def _eq(P, Q): return (P[0] * Q[2] - Q[0] * P[2]) % _p == 0 and (P[1] * Q[2] - Q[1] * P[2]) % _p == 0
def _rx(y, sign):
    if y >= _p: return None
    x2 = (y * y - 1) * pow(_d * y * y + 1, _p - 2, _p) % _p
    if x2 == 0: return None if sign else 0
    x = pow(x2, (_p + 3) // 8, _p)
    if (x * x - x2) % _p: x = x * _I % _p
    if (x * x - x2) % _p: return None
    if (x & 1) != sign: x = _p - x
    return x
def _dec(s):
    y = int.from_bytes(s, "little"); sign = y >> 255; y &= (1 << 255) - 1; x = _rx(y, sign)
    return None if x is None else (x, y, 1, x * y % _p)
_gy = 4 * pow(5, _p - 2, _p) % _p; _G = (_rx(_gy, 0), _gy, 1, _rx(_gy, 0) * _gy % _p)
def _hq(b): return int.from_bytes(hashlib.sha512(b).digest(), "little") % _q
def ed_verify(pub, msg, sig):
    if len(pub) != 32 or len(sig) != 64: return False
    A, R = _dec(pub), _dec(sig[:32])
    if A is None or R is None: return False
    s = int.from_bytes(sig[32:], "little")
    return s < _q and _eq(_mul(s, _G), _add(R, _mul(_hq(sig[:32] + pub + msg), A)))
def ident(pub): return H(pub.encode())[:16]
# ---- records
def ok(r):
    try:
        if r["kind"] == "chunk": return H(b64d(r["body"]["data"])) == r["body"]["part"]
        return r.get("hash") == H(canon({k: v for k, v in r.items() if k != "hash"}))
    except Exception: return False
def signed_by(r, authors):
    if not authors: return True
    try: return ident(r["pub"]) in authors and ed_verify(b64d(r["pub"]), canon({"kind": r["kind"], "body": r["body"]}), b64d(r["sig"]))
    except Exception: return False
def load(src):
    if src.startswith("http"): return json.loads(urllib.request.urlopen(src.rstrip("/") + "/records", timeout=120).read())
    return [json.loads(l) for l in open(src) if l.strip()]
def safe(path):
    return path and not path.startswith("/") and "\\" not in path and all(p not in ("", ".", "..") for p in path.split("/"))
FILES = {"genome": "genome.json", "capsule": "capsule.py", "kernel": "kernel.py", "kernel2": "kernel2.py"}
def grow(records, out, authors=()):
    authors = set(authors); good = [r for r in records if isinstance(r, dict) and ok(r)]
    parts = {r["body"]["part"]: r["body"]["data"] for r in good if r["kind"] == "chunk"}
    def join(b):
        if not all(p in parts for p in b.get("parts", [])): return None
        d = b"".join(b64d(parts[p]) for p in b["parts"]); return d if H(d) == b.get("blob") else None
    man = [r for r in good if r["kind"] != "chunk" and signed_by(r, authors)]
    res = {"seed": {}, "genes": {}, "bad": [], "missing": []}
    for kind, name in FILES.items():                       # seed files: lowest blob hash wins if several versions
        found = sorted((H(d), d) for r in man if r["kind"] == kind for d in [join(r["body"])] if d is not None)
        if found:
            os.makedirs(out, exist_ok=True); open(os.path.join(out, name), "wb").write(found[0][1]); res["seed"][kind] = found[0][0]
    gene_recs = sorted((r for r in man if r["kind"] == "gene"), key=lambda r: (str(r["body"].get("strand")), str(r["body"].get("gene")), r["hash"]))
    for r in gene_recs:
        b = r["body"]; tag = f'{b.get("strand")}/{b.get("gene")}'
        if tag in res["genes"]: continue
        idx = join(b)
        if idx is None: continue
        try:
            head = json.loads(idx); assert head.get("v") == "gene/1" and head.get("strand") == b["strand"] and head.get("gene") == b["gene"]
        except Exception: res["bad"].append(tag); continue
        files = []
        for path, size, sha, ps in head["files"]:
            if not safe(path): files = None; break
            if not all(p in parts for p in ps): files = []; break
            data = b"".join(b64d(parts[p]) for p in ps)
            if len(data) != size or H(data) != sha: files = None; break
            files.append((path, data))
        if files is None: res["bad"].append(tag); continue
        if len(files) != len(head["files"]): continue
        for path, data in files:
            p = os.path.join(out, b["strand"], *path.split("/")); os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "wb") as f: f.write(data)
        res["genes"][tag] = b["blob"]
    listed = {f"{g[0]}/{g[1]}": g[2] for r in man if r["kind"] == "dna" for g in r["body"].get("genes", [])}
    res["missing"] = sorted(t for t, w in listed.items() if res["genes"].get(t) != w)
    return res
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["grow"] and len(a) >= 3:
        au = [a[i + 1] for i, x in enumerate(a) if x == "--author" and i + 1 < len(a)]
        r = grow(load(a[1]), a[2], au)
        print(json.dumps({"seed": r["seed"], "genes_grown": len(r["genes"]), "bad": r["bad"], "missing": r["missing"]}))
    else: print(__doc__)
