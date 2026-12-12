#!/usr/bin/env python3
"""SEED CAPSULE v3: one file that is a complete node of an open, verifiable record network.

WHAT THIS FILE IS
  A node keeps a grow-only set of records, verifies every record itself, and exchanges records with any peer it can
  reach. Any copy of this file can start a node; any full copy of the network's records contains this file and can
  rebuild it. The file needs only a Python 3 interpreter (standard library only).

RECORDS
  A record is a JSON object. Its "hash" is sha256 of the canonical JSON of every other field (keys sorted, separators
  "," and ":", UTF-8). Canonical JSON is the only byte form ever hashed or signed.
  Signed record:   {"kind": str, "body": object, "pub": base64url(Ed25519 public key, 32 bytes),
                    "sig": base64url(Ed25519 signature over canonical {"kind","body"}), "hash": ...}
  Signer id:       sha256(pub as text)[:16] (hex). Identity is the hash of a key, never a name.
  Whole identity:  a key exists only as a point of the whole prime-order group: q·A = identity and A != identity
                   (q = 2^252 + 27742317777372353535851937790883648493). A key of small or mixed order is no
                   identity, so nothing it signs verifies (v3; every other rule is unchanged from v2).
  Chunk record:    {"kind": "chunk", "body": {"part": sha256(bytes), "data": base64url(bytes)}, "hash": ...}
                   (content-addressed piece of a larger file; needs no signature)
  A record of a kind this node does not understand is still verified (signature, hash), kept and forwarded unchanged.
  Nothing valid is rejected for being new.

KINDS THIS CORE UNDERSTANDS
  door      {"addr": "http://host:port"}            an entry point; any node may publish its own
  capsule   {"blob": sha256, "parts": [sha256...], "size": int}   this file, as chunks in the ledger
  release   {"module", "version", "level", "blob", "parts"?, "kinds": [str...]}
            a layer published by an author. level "public": content travels as chunks; any other level
            (for example "commercial"): content is served only to holders named in a licence record.
  licence   {"module", "holder": signer id}          signed by the module's author
  note      {"text": str}                            a plain message

MERGE
  The state is the set of valid records. Merging two nodes is set union. Union never waits for a reply, needs no
  clock and no coordinator, so any link works: internet, radio, satellite, a file carried on a drive. Order, where a
  layer needs it, comes from what a record had seen, never from wall time.

LAYERS
  A node follows a list of author ids (its own choice). For a release signed by a followed author whose content
  hash matches, the node loads the layer: Python source defining KINDS (list of kinds) and read(body) -> dict.
  A release from an author not followed, or content that does not match its hash, is kept visible and never loaded.
  The core never changes; growth arrives as layers.

USE
  python3 capsule.py run --data DIR [--port 8800] [--host 127.0.0.1] [--announce http://me:8800] [--peer URL ...]
                         [--follow AUTHOR_ID ...]
  python3 capsule.py export DIR FILE      write every record to a bundle file (one record per line)
  python3 capsule.py import DIR FILE      add a bundle file's valid records
  python3 capsule.py rebuild FILE OUT     rebuild this capsule file from a bundle or record file
  python3 capsule.py spec                 print this text
HTTP: GET /records  GET /digest  GET /hashes  GET /state  GET /capsule  GET /blob/<sha>?pub=&sig=
      POST /get {"hashes": [...]}  POST /ingest {record} or {"records": [...]}
Sync with a peer is union both ways. Version 2 first compares one digest (GET /digest): equal, the round ends; otherwise
it reads the peer's list of record hashes and moves only the records one side lacks; with a version-1 peer (no /hashes) it falls back to the whole record set. Version-1 nodes keep working.
A node is started by whoever runs it and stops when they stop it. It never copies itself anywhere.
"""
import base64, hashlib, json, os, sys, threading, time, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

VERSION = "seed-capsule/3"
MAX_RECORD = 65536
CHUNK = 12288
FOLLOW = ["147f03dbe469256d"]  # default authors this capsule follows: the author (public key
                                # 6mMyF7LBCC0yAyzD_QGtmJRt0yaKMdtPcGyvVuN6Hjw=); a node may add its own with --follow
REFUSE = ["fda991d66e34643e"]   # authors never followed, even if named with --follow: the original author key was exposed
                                # on 12 Dec 2026 and retired; its records stay held (grow-only) and are never loaded

# ---------------------------------------------------------------- Ed25519 (RFC 8032, pure Python)
_p = 2 ** 255 - 19
_q = 2 ** 252 + 27742317777372353535851937790883648493
def _inv(x): return pow(x, _p - 2, _p)
_d = -121665 * _inv(121666) % _p
_I = pow(2, (_p - 1) // 4, _p)
def _add(P, Q):
    A, B = (P[1] - P[0]) * (Q[1] - Q[0]) % _p, (P[1] + P[0]) * (Q[1] + Q[0]) % _p
    C, D = 2 * P[3] * Q[3] * _d % _p, 2 * P[2] * Q[2] % _p
    E, F, G, H = B - A, D - C, D + C, B + A
    return (E * F % _p, G * H % _p, F * G % _p, E * H % _p)
def _mul(s, P):
    Q = (0, 1, 1, 0)
    while s > 0:
        if s & 1: Q = _add(Q, P)
        P = _add(P, P); s >>= 1
    return Q
def _eq(P, Q): return (P[0] * Q[2] - Q[0] * P[2]) % _p == 0 and (P[1] * Q[2] - Q[1] * P[2]) % _p == 0
def _rx(y, sign):
    if y >= _p: return None
    x2 = (y * y - 1) * _inv(_d * y * y + 1) % _p
    if x2 == 0: return None if sign else 0
    x = pow(x2, (_p + 3) // 8, _p)
    if (x * x - x2) % _p: x = x * _I % _p
    if (x * x - x2) % _p: return None
    if (x & 1) != sign: x = _p - x
    return x
_gy = 4 * _inv(5) % _p; _gx = _rx(_gy, 0); _G = (_gx, _gy, 1, _gx * _gy % _p)
def _enc(P):
    zi = _inv(P[2]); x, y = P[0] * zi % _p, P[1] * zi % _p
    return int.to_bytes(y | ((x & 1) << 255), 32, "little")
def _dec(s):
    y = int.from_bytes(s, "little"); sign = y >> 255; y &= (1 << 255) - 1
    x = _rx(y, sign)
    return None if x is None else (x, y, 1, x * y % _p)
def _expand(sk):
    h = hashlib.sha512(sk).digest(); a = int.from_bytes(h[:32], "little")
    return (a & ((1 << 254) - 8)) | (1 << 254), h[32:]
def _hq(b): return int.from_bytes(hashlib.sha512(b).digest(), "little") % _q
def ed_public(sk): return _enc(_mul(_expand(sk)[0], _G))
def ed_sign(sk, msg):
    a, pre = _expand(sk); A = _enc(_mul(a, _G)); r = _hq(pre + msg); R = _enc(_mul(r, _G))
    return R + int.to_bytes((r + _hq(R + A + msg) * a) % _q, 32, "little")
_WHOLE = {}
def _whole(pub, A):
    """A key is an identity only if it lies in the whole prime-order group (q·A = identity, A != identity)."""
    w = _WHOLE.get(pub)
    if w is None:
        O = (0, 1, 1, 0); w = not _eq(A, O) and _eq(_mul(_q, A), O)
        if len(_WHOLE) < 100000: _WHOLE[pub] = w
    return w
def ed_verify(pub, msg, sig):
    if len(pub) != 32 or len(sig) != 64: return False
    A, R = _dec(pub), _dec(sig[:32])
    if A is None or R is None: return False
    if not _whole(pub, A): return False
    s = int.from_bytes(sig[32:], "little")
    if s >= _q: return False
    return _eq(_mul(s, _G), _add(R, _mul(_hq(sig[:32] + pub + msg), A)))

# ---------------------------------------------------------------- canonical form, identity
def H(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def b64e(b): return base64.urlsafe_b64encode(b).decode()
def b64d(s): return base64.urlsafe_b64decode(s.encode())
def ident(pub): return H(pub.encode())[:16]

class Key:
    def __init__(self, secret=None):
        self.sk = secret or os.urandom(32); self.pub = b64e(ed_public(self.sk)); self.id = ident(self.pub)
    @staticmethod
    def stored(path):
        if os.path.exists(path): return Key(b64d(open(path).read().strip()))
        k = Key(); fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w") as f: f.write(b64e(k.sk))
        return k
    def record(self, kind, body):
        r = {"kind": kind, "body": body, "pub": self.pub, "sig": b64e(ed_sign(self.sk, canon({"kind": kind, "body": body})))}
        r["hash"] = H(canon(r)); return r

def chunk_records(data):
    out = []
    for i in range(0, max(len(data), 1), CHUNK):
        piece = data[i:i + CHUNK]; body = {"part": H(piece), "data": b64e(piece)}
        r = {"kind": "chunk", "body": body}; r["hash"] = H(canon(r)); out.append(r)
    return out

def reasons(r):
    """Empty list = the record verifies."""
    try:
        if not isinstance(r, dict) or not isinstance(r.get("kind"), str) or not isinstance(r.get("body"), dict): return ["shape"]
        if len(r["kind"]) > 64 or len(canon(r)) > MAX_RECORD: return ["size"]
        if r.get("hash") != H(canon({k: v for k, v in r.items() if k != "hash"})): return ["hash"]
        if r["kind"] == "chunk":
            if set(r) != {"kind", "body", "hash"} or set(r["body"]) != {"part", "data"}: return ["chunk shape"]
            return [] if H(b64d(r["body"]["data"])) == r["body"]["part"] else ["chunk content"]
        if set(r) != {"kind", "body", "pub", "sig", "hash"}: return ["fields"]
        return [] if ed_verify(b64d(r["pub"]), canon({"kind": r["kind"], "body": r["body"]}), b64d(r["sig"])) else ["signature"]
    except Exception:
        return ["unreadable"]

# ---------------------------------------------------------------- the node
class Node:
    def __init__(self, data, key=None, follow=(), capsule_bytes=None, max_records=500000):
        self.data, self.lock, self.max = data, threading.RLock(), max_records
        os.makedirs(data, exist_ok=True)
        self.key = key or Key.stored(os.path.join(data, "node.key"))
        self.follow = sorted((set(FOLLOW) | set(follow)) - set(REFUSE))
        self.records, self.parts, self.layers, self.blobs, self.dropped = {}, {}, {}, {}, {}
        self.path = os.path.join(data, "records.jsonl")
        if os.path.exists(self.path):
            for line in open(self.path):
                try: self.absorb(json.loads(line), persist=False)
                except ValueError: pass
        self.capsule = capsule_bytes if capsule_bytes is not None else open(os.path.abspath(__file__), "rb").read()
        self.capsule_sha = H(self.capsule)
        self.publish_capsule()

    # --- records
    def absorb(self, r, persist=True):
        with self.lock:
            if isinstance(r, dict) and r.get("hash") in self.records: return "dup"
            why = reasons(r)
            if not why and len(self.records) >= self.max: why = ["capacity"]
            if why:
                self.dropped[why[0]] = self.dropped.get(why[0], 0) + 1; return "dropped: " + why[0]
            self.records[r["hash"]] = r
            if r["kind"] == "chunk": self.parts[r["body"]["part"]] = r["hash"]
            if persist:
                with open(self.path, "a") as f: f.write(json.dumps(r, sort_keys=True) + "\n")
            return "added"
    def add(self, kind, body): r = self.key.record(kind, body); self.absorb(r); return r
    def publish_capsule(self):
        rs = chunk_records(self.capsule)
        for r in rs: self.absorb(r)
        body = {"blob": self.capsule_sha, "parts": [r["body"]["part"] for r in rs], "size": len(self.capsule)}
        if not any(r["kind"] == "capsule" and r["body"] == body and r.get("pub") == self.key.pub for r in self.records.values()):
            self.add("capsule", body)
    def assemble(self, parts, blob):
        with self.lock:
            if not all(p in self.parts for p in parts): return None
            b = b"".join(b64d(self.records[self.parts[p]]["body"]["data"]) for p in parts)
        return b if H(b) == blob else None
    def of_kind(self, kind):
        with self.lock: return sorted((r for r in self.records.values() if r["kind"] == kind), key=lambda r: r["hash"])
    def doors(self): return sorted({r["body"].get("addr") for r in self.of_kind("door") if isinstance(r["body"].get("addr"), str)})

    # --- layers
    def licensed(self, module, author):
        return any(r["body"].get("module") == module and r["body"].get("holder") == self.key.id and ident(r["pub"]) == author
                   for r in self.of_kind("licence"))
    def adopt(self, fetch=None):
        """Load every layer this node may load. fetch(sha, pub, sig) -> bytes or None (served content)."""
        for r in self.of_kind("release"):
            b, author = r["body"], ident(r["pub"])
            mod = b.get("module"); key = f"{mod}@{b.get('version')}"
            st = self.layers.setdefault(key, {"module": mod, "version": b.get("version"), "level": b.get("level"),
                                              "author": author, "release": r["hash"], "adopted": False, "reason": ""})
            if st["adopted"]: continue
            if author not in self.follow: st["reason"] = "author not followed"; continue
            if b.get("level") == "public": src = self.assemble(b.get("parts") or [], b.get("blob"))
            elif not self.licensed(mod, author): st["reason"] = "no licence for this holder"; continue
            else:
                src = self.blobs.get(b.get("blob"))
                if src is None and fetch:
                    sig = b64e(ed_sign(self.key.sk, canon({"blob": b.get("blob")})))
                    got = fetch(b.get("blob"), self.key.pub, sig)
                    src = got if got is not None and H(got) == b.get("blob") else None
            if src is None: st["reason"] = "content missing or does not match its hash"; continue
            ns = {}
            try:
                exec(compile(src.decode(), f"layer:{key}", "exec"), ns)
                kinds = list(ns["KINDS"]); ns["read"]
            except Exception as e:
                st["reason"] = "layer does not load: " + type(e).__name__; continue
            st.update(adopted=True, reason="", kinds=kinds, ns=ns)
    def understands(self, kind):
        return kind in ("chunk", "door", "capsule", "release", "licence", "note") or \
               any(kind in st.get("kinds", []) for st in self.layers.values() if st["adopted"])
    def read(self, r):
        for st in self.layers.values():
            if st["adopted"] and r["kind"] in st["kinds"]: return st["ns"]["read"](r["body"])
        return None
    def hold_blob(self, data): self.blobs[H(data)] = data          # content this node may serve under licence
    def serve_blob(self, sha, pub, sig):
        """Content for a holder named in a licence for a release with this blob, signed by that release's author."""
        if sha not in self.blobs or not ed_verify(b64d(pub), canon({"blob": sha}), b64d(sig)): return None
        holder = ident(pub)
        for r in self.of_kind("release"):
            if r["body"].get("blob") == sha:
                author, mod = ident(r["pub"]), r["body"].get("module")
                if any(l["body"].get("module") == mod and l["body"].get("holder") == holder and ident(l["pub"]) == author
                       for l in self.of_kind("licence")): return self.blobs[sha]
        return None

    # --- state, bundles
    def digest(self):
        with self.lock: return H(canon(sorted(self.records)))
    def state(self):
        with self.lock:
            kinds = {}
            for r in self.records.values(): kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
            try:
                import resource; rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            except Exception: rss = None
            return {"version": VERSION, "id": self.key.id, "count": len(self.records), "digest": self.digest(),
                    "capsule": self.capsule_sha, "capsule_size": len(self.capsule), "doors": self.doors(), "follow": self.follow,
                    "kinds": dict(sorted(kinds.items())),
                    "held_not_understood": sorted(k for k in kinds if not self.understands(k)),
                    "layers": {k: {x: v[x] for x in ("module", "version", "level", "author", "adopted", "reason")}
                               for k, v in sorted(self.layers.items())},
                    "dropped": dict(sorted(self.dropped.items())), "max_rss_kb": rss}
    def export(self, path):
        with self.lock, open(path, "w") as f:
            for x in sorted(self.records): f.write(json.dumps(self.records[x], sort_keys=True) + "\n")
    def import_file(self, path):
        n = 0
        for line in open(path):
            try: n += self.absorb(json.loads(line)) == "added"
            except ValueError: pass
        return n

def rebuild(records):
    """This capsule's bytes from any collection of records (the first capsule record whose content assembles)."""
    parts = {r["body"]["part"]: r for r in records if r.get("kind") == "chunk" and not reasons(r)}
    for c in sorted((r for r in records if r.get("kind") == "capsule" and not reasons(r)), key=lambda r: r["hash"]):
        b = c["body"]
        if all(p in parts for p in b.get("parts", [])):
            data = b"".join(b64d(parts[p]["body"]["data"]) for p in b["parts"])
            if H(data) == b.get("blob"): return data
    return None

# ---------------------------------------------------------------- network
NET = {"bytes_in": 0}
def _get(url, timeout=20):
    b = urllib.request.urlopen(url, timeout=timeout).read(); NET["bytes_in"] += len(b); return b
def _post(url, obj, timeout=30):
    b = urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(obj).encode(),
                               headers={"Content-Type": "application/json"}), timeout=timeout).read(); NET["bytes_in"] += len(b); return b
def http_fetch(peers):
    def fetch(sha, pub, sig):
        for p in peers():
            try: return _get(f"{p}/blob/{sha}?pub={pub}&sig={sig}")
            except Exception: pass
        return None
    return fetch

def serve(node, host, port, announce=None, peers=(), interval=3.0):
    if announce and announce not in node.doors(): node.add("door", {"addr": announce})
    def known(): return [p for p in sorted(set(peers) | set(node.doors())) if p != announce]
    def loop():
        while True:
            for p in known():                                       # union both ways: pull what we lack, send what they lack
                try:
                    try:
                        d = json.loads(_get(p + "/digest"))                 # equal digests: nothing to move either way
                        if d.get("digest") == node.digest(): continue
                        hs = json.loads(_get(p + "/hashes")); have = set(hs)
                        with node.lock: want = sorted(h for h in have if h not in node.records)
                        for i in range(0, len(want), 500):
                            for r in json.loads(_post(p + "/get", {"hashes": want[i:i + 500]})): node.absorb(r)
                    except urllib.error.HTTPError:                      # a version-1 peer: the whole record set
                        theirs = json.loads(_get(p + "/records")); have = set()
                        for r in theirs:
                            node.absorb(r)
                            if isinstance(r, dict): have.add(r.get("hash"))
                    with node.lock: missing = [r for x, r in sorted(node.records.items()) if x not in have]
                    for i in range(0, len(missing), 200):
                        _post(p + "/ingest", {"records": missing[i:i + 200]})
                except Exception: pass
            node.adopt(http_fetch(known))
            time.sleep(interval)
    class Hd(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def send(self, body, ctype="application/json", code=200):
            if not isinstance(body, bytes): body = json.dumps(body).encode()
            self.send_response(code); self.send_header("Content-Type", ctype); self.send_header("Content-Length", str(len(body)))
            self.send_header("Access-Control-Allow-Origin", "*"); self.end_headers(); self.wfile.write(body)
        def do_GET(self):
            path, _, qs = self.path.partition("?")
            if path == "/records":
                with node.lock: self.send(list(node.records.values()))
            elif path == "/state": self.send(dict(node.state(), sync_bytes_in=NET["bytes_in"]))
            elif path == "/digest": self.send({"digest": node.digest(), "count": len(node.records)})
            elif path == "/hashes":
                with node.lock: self.send(sorted(node.records))
            elif path == "/capsule": self.send(node.capsule, "text/x-python")
            elif path.startswith("/blob/"):
                q = dict(x.split("=", 1) for x in qs.split("&") if "=" in x)
                b = node.serve_blob(path[6:], q.get("pub", ""), q.get("sig", ""))
                self.send(b, "application/octet-stream") if b is not None else self.send({"error": "not served"}, code=403)
            else: self.send({"error": "not found"}, code=404)
        def do_POST(self):
            n = int(self.headers.get("Content-Length", "0"))
            if self.path not in ("/ingest", "/get") or n > MAX_RECORD * 210: return self.send({"error": "no"}, code=400)
            try: b = json.loads(self.rfile.read(n))
            except ValueError: return self.send({"result": "dropped: unreadable"})
            if self.path == "/get":
                hs = b.get("hashes", []) if isinstance(b, dict) else []
                with node.lock: return self.send([node.records[h] for h in hs[:500] if isinstance(h, str) and h in node.records])
            if isinstance(b, dict) and isinstance(b.get("records"), list) and len(b["records"]) <= 200:
                return self.send({"results": [node.absorb(r) for r in b["records"]]})
            self.send({"result": node.absorb(b)})
    threading.Thread(target=loop, daemon=True).start()
    ThreadingHTTPServer((host, port), Hd).serve_forever()

def main(argv):
    if not argv or argv[0] == "spec": print(__doc__); return
    cmd, a = argv[0], argv[1:]
    if cmd == "run":
        opt = {"--data": None, "--port": "8800", "--host": "127.0.0.1", "--announce": None}; peers, follow = [], []
        i = 0
        while i < len(a):
            if a[i] == "--peer": peers.append(a[i + 1].rstrip("/"))
            elif a[i] == "--follow": follow.append(a[i + 1])
            else: opt[a[i]] = a[i + 1]
            i += 2
        node = Node(opt["--data"], follow=follow)
        serve(node, opt["--host"], int(opt["--port"]), opt["--announce"], peers)
    elif cmd == "export": Node(a[0]).export(a[1])
    elif cmd == "import": print(Node(a[0]).import_file(a[1]), "added")
    elif cmd == "rebuild":
        data = rebuild([json.loads(l) for l in open(a[0]) if l.strip()])
        if data is None: print("no complete capsule in", a[0]); sys.exit(1)
        open(a[1], "wb").write(data); print(H(data))
    else: print(__doc__)

if __name__ == "__main__":
    main(sys.argv[1:])
