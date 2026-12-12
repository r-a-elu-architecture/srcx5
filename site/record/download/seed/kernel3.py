#!/usr/bin/env python3
"""Decoder v3 (public text): From any fragment, rebuild every complete part of the record set byte-identical,
verify it, name every missing part by its hash and address, and predict what any missing part must be.
Standard library only; no network needed (a peer URL is optional).

V3 ADDS (below the v2 core, which is unchanged)
  fragment   b"DNA-FRAG/1\n" + canonical header + b"\n" + share. The header carries this decoder, the root map, k, n, the
             share's coefficient row and hashes. Any k of the n fragments rebuild the record archive (systematic
             Cauchy code over GF(256)); a single fragment rebuilds this decoder and the map, names every module as missing
             or present, and admits an arriving module only if its hash equals the map's.
  root map   {"v": "dna-map/2", "root", "strands": {s: digest}, "genes": {"s/g": [index sha, bytes, files]}, "seed",
             "table"}; group digest = sha256(canon(sorted [[module, index sha]])), root = sha256(canon(sorted
             [[group, digest]])). The same rule at every level: chunk -> file -> module -> group -> root.
  table      a property table of the record set's units: each unit placed by series and number from its name (unit5 ->
             series unit, number 5), with its properties; a missing unit's properties are predicted from its nearest
             neighbours in its series; empty cells (gaps and the next number of each series) are named with their
             predicted properties.
  sshsig     verify an OpenSSH Ed25519 file signature (namespace "file") with the Ed25519 above.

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
  python3 kernel3.py grow <records.jsonl | http://peer> <out_dir> [--author ID ...]
     --author: accept manifests only from these signer ids (Ed25519 verified here); default: any signer, hash-checked
  python3 kernel3.py frag <fragment> [<fragment> ...] <out_dir>   one fragment: decoder + map + what is missing;
                                                                  k or more: the archive, then every module
  python3 kernel3.py spec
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
FILES = {"genome": "genome.json", "capsule": "capsule.py", "kernel": "kernel.py", "kernel2": "kernel2.py", "kernel3": "kernel3.py"}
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
# ================================================================ v3
# ---- GF(256), polynomial 0x11d; multiply-by-constant tables are bytes.translate tables (C speed, stdlib)
_E = [0] * 512; _L = [0] * 256; _x = 1
for _i in range(255):
    _E[_i] = _x; _L[_x] = _i; _x <<= 1
    if _x & 256: _x ^= 0x11d
for _i in range(255, 512): _E[_i] = _E[_i - 255]
def gmul(a, b): return 0 if a == 0 or b == 0 else _E[_L[a] + _L[b]]
def ginv(a): return _E[255 - _L[a]]
_T = {}
def mulc(c, data):
    if c == 1: return data
    if c == 0: return bytes(len(data))
    t = _T.get(c)
    if t is None: t = _T[c] = bytes(gmul(c, v) for v in range(256))
    return data.translate(t)
def xor(a, b): return (int.from_bytes(a, "little") ^ int.from_bytes(b, "little")).to_bytes(len(a), "little")
def rows(k, n):
    """Systematic generator: rows 0..k-1 identity, rows k..n-1 Cauchy 1/(x_j + y_i), x_j = k + j, y_i = i."""
    return [[1 if i == j else 0 for i in range(k)] for j in range(k)] + [[ginv((k + j) ^ i) for i in range(k)] for j in range(n - k)]
def combine(coefs, shares):
    acc = None
    for c, d in zip(coefs, shares):
        if c == 0: continue
        m = mulc(c, d); acc = m if acc is None else xor(acc, m)
    return acc if acc is not None else bytes(len(shares[0]))
def ginvert(M):
    k = len(M); A = [list(r) + [1 if i == j else 0 for j in range(k)] for i, r in enumerate(M)]
    for c in range(k):
        p = next(r for r in range(c, k) if A[r][c]); A[c], A[p] = A[p], A[c]; iv = ginv(A[c][c]); A[c] = [gmul(iv, v) for v in A[c]]
        for r in range(k):
            if r != c and A[r][c]:
                f = A[r][c]; A[r] = [v ^ gmul(f, w) for v, w in zip(A[r], A[c])]
    return [r[k:] for r in A]
def encode(data, k, n):
    size = len(data); L = -(-size // k); data = data + bytes(L * k - size); parts = [data[i * L:(i + 1) * L] for i in range(k)]
    G = rows(k, n); return [parts[j] if j < k else combine(G[j], parts) for j in range(n)], G
def decode(frags, k, size):
    """frags: [(row, share)] of at least k fragments -> original bytes."""
    use = frags[:k]; inv = ginvert([r for r, _ in use]); sh = [s for _, s in use]
    return b"".join(combine(inv[i], sh) for i in range(k))[:size]
# ---- fragments
def frag_bytes(header, share): return b"DNA-FRAG/1\n" + canon(header) + b"\n" + share
def frag_read(b):
    assert b.startswith(b"DNA-FRAG/1\n"); nl = b.index(b"\n", 11); h = json.loads(b[11:nl]); s = b[nl + 1:]
    return h, s, H(s) == h.get("share")
def map_root(m):
    """Recompute group digests and the root from the map's module list (the same rule at every level)."""
    st = {}
    for tag, (sha, _, _) in m["genes"].items():
        s, g = tag.split("/", 1); st.setdefault(s, []).append([g, sha])
    sd = {s: H(canon(sorted(v))) for s, v in st.items()}
    return sd, H(canon(sorted([s, d] for s, d in sd.items())))
def from_fragment(b, out):
    """One fragment: rebuild this decoder and the map; check the map's own root; report the whole as named, missing."""
    h, s, good = frag_read(b); os.makedirs(out, exist_ok=True)
    k3 = b64d(h["kernel3"]); open(os.path.join(out, "kernel3.py"), "wb").write(k3)
    m = h["map"]; open(os.path.join(out, "dna_map.json"), "wb").write(canon(m))
    sd, root = map_root(m)
    return {"share_ok": good, "kernel3": H(k3), "root_ok": root == m["root"] == h["root"] and sd == m["strands"],
            "genes_named": len(m["genes"]), "k": h["k"], "n": h["n"], "i": h["i"]}
def admit(m, records, out):
    """Modules arriving at a node that holds only the map: a module manifest is admitted only if its index hash equals the
    map's for that address; everything else is refused before a byte is written."""
    keep, refused = [], set()
    for r in records:
        if isinstance(r, dict) and r.get("kind") == "gene":
            b = r.get("body", {}); tag = f'{b.get("strand")}/{b.get("gene")}'
            if m["genes"].get(tag, [None])[0] != b.get("blob"): refused.add(tag); continue
        keep.append(r)
    g = grow(keep, out); return sorted(g["genes"]), sorted(refused)
def from_fragments(bs, out, authors=()):
    hs = [frag_read(b) for b in bs]; hs = [(h, s) for h, s, good in hs if good]
    if not hs: return {"decoded": False, "reason": "no intact fragment"}
    h0 = hs[0][0]; same = [(h, s) for h, s in hs if h["archive"] == h0["archive"]]
    seen, use = set(), []
    for h, s in same:
        if h["i"] not in seen: seen.add(h["i"]); use.append((h["row"], s))
    info = from_fragment(frag_bytes(h0, hs[0][1]), out)
    if len(use) < h0["k"]: return dict(info, decoded=False, reason=f"{len(use)} of k={h0['k']} fragments")
    arc = decode(use, h0["k"], h0["size"])
    if H(arc) != h0["archive"]: return dict(info, decoded=False, reason="archive hash")
    recs = [json.loads(l) for l in arc.decode().splitlines() if l.strip()]
    g = grow(recs, out, authors); m = h0["map"]
    g["agree"] = all(m["genes"].get(t, [None])[0] == sha for t, sha in g["genes"].items()) and len(g["genes"]) == len(m["genes"])
    return dict(info, decoded=True, archive=H(arc), grown=len(g["genes"]), agree=g["agree"], bad=g["bad"], missing=g["missing"])
# ---- the property table
PROPS = ("needs_numpy", "has_seal", "has_results", "blue", "py_band")
def place(name):
    i = 0
    while i < len(name) and not name[i].isdigit(): i += 1
    j = i
    while j < len(name) and name[j].isdigit(): j += 1
    fam = name[:i].rstrip("_-") or name
    return (fam, int(name[i:j]), name[j:]) if j > i else (name, 0, "")
def props(files):
    """files: [(path, bytes)] of one unit -> its properties."""
    py = [d for p, d in files if p.endswith(".py")]
    n = len(py)
    return {"needs_numpy": any(b"import numpy" in d for d in py),
            "has_seal": any(p.split("/")[-1].startswith("SEAL_") for p, _ in files),
            "has_results": any(p.split("/")[-1].startswith("RESULTS_") for p, _ in files),
            "blue": any("blue" in p.lower() for p, _ in files), "py_band": 0 if n == 0 else 1 if n == 1 else 2 if n <= 3 else 3}
def predict(table, unit):
    """Nearest-neighbour rule: a unit's properties from the nearest members of its series (by number, then variant);
    a unit with no series member falls back to the whole table's majority."""
    fam, per, var = place(unit.split("/")[-1])
    near = sorted((abs(c["period"] - per), c["variant"] != var, u) for u, c in table.items() if c["family"] == fam and u != unit)
    pool = [table[u] for _, _, u in near[:2]] or [c for u, c in table.items() if u != unit]
    out = {}
    for p in PROPS:
        vals = [c["props"][p] for c in pool]; out[p] = max(sorted(set(vals), key=str), key=lambda v: (vals.count(v), -vals.index(v)))
    return out
def majority(table, unit=None):
    pool = [c for u, c in table.items() if u != unit]; out = {}
    for p in PROPS:
        vals = [c["props"][p] for c in pool]; out[p] = max(sorted(set(vals), key=str), key=vals.count)
    return out
def empty_cells(table):
    """Gaps between a series's numbers and its next number: each named with predicted properties."""
    fams = {}
    for u, c in table.items():
        if c["period"]: fams.setdefault((u.split("/")[0], c["family"]), set()).add(c["period"])
    out = []
    for (pre, fam), ps in sorted(fams.items()):
        if len(ps) < 2 and max(ps) < 2: continue
        for per in [p for p in range(min(ps), max(ps) + 2) if p not in ps]:
            name = f"{pre}/{fam}{per}"; probe = dict(table); probe[name] = {"family": fam, "period": per, "variant": "", "props": {}}
            out.append({"cell": name, "family": fam, "period": per, "kind": "gap" if per <= max(ps) else "next", "predicted": predict(probe, name)})
    return out
# ---- OpenSSH file signature (sshsig), Ed25519
def _ssh_str(b, i): n = int.from_bytes(b[i:i + 4], "big"); return b[i + 4:i + 4 + n], i + 4 + n
def _ssh_w(x): return len(x).to_bytes(4, "big") + x
def sshsig_verify(message, sig_text, pub_line, namespace=b"file"):
    try:
        raw = b64d_std("".join(l for l in sig_text.strip().splitlines() if not l.startswith("-----")))
        assert raw[:6] == b"SSHSIG"; i = 10
        pk, i = _ssh_str(raw, i); ns, i = _ssh_str(raw, i); _, i = _ssh_str(raw, i); halg, i = _ssh_str(raw, i); sig, i = _ssh_str(raw, i)
        t, j = _ssh_str(pk, 0); A, _ = _ssh_str(pk, j); st, j = _ssh_str(sig, 0); S, _ = _ssh_str(sig, j)
        kb = pub_line.split()[1]; pk2 = b64d_std(kb)
        if t != b"ssh-ed25519" or st != b"ssh-ed25519" or ns != namespace or pk2 != pk: return False
        hm = hashlib.new(halg.decode(), message).digest()
        signed = b"SSHSIG" + _ssh_w(ns) + _ssh_w(b"") + _ssh_w(halg) + _ssh_w(hm)
        return ed_verify(A, signed, S)
    except Exception: return False
def b64d_std(s): return base64.b64decode(s + "=" * (-len(s) % 4))
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["grow"] and len(a) >= 3:
        au = [a[i + 1] for i, x in enumerate(a) if x == "--author" and i + 1 < len(a)]
        r = grow(load(a[1]), a[2], au)
        print(json.dumps({"seed": r["seed"], "genes_grown": len(r["genes"]), "bad": r["bad"], "missing": r["missing"]}))
    elif a[:1] == ["frag"] and len(a) >= 3:
        bs = [open(p, "rb").read() for p in a[1:-1]]
        print(json.dumps(from_fragments(bs, a[-1]) if len(bs) > 1 else from_fragment(bs[0], a[-1])))
    else: print(__doc__)
