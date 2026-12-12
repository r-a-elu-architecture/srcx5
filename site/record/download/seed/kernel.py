"""Decoder v1: from any fragment of records, find the structure, the capsule and this decoder, verify each by its hash,
rebuild them byte-identical, and become them. Standard library only.
Use: python3 kernel.py grow <records.jsonl | http://peer> <out_dir> [pin.json]   (pin: {"genome":sha,"capsule":sha,"kernel":sha})"""
import base64, hashlib, json, os, sys, urllib.request
def H(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def ok(r):
    try:
        if r.get("hash") != H(canon({k: v for k, v in r.items() if k != "hash"})): return False
        return r["kind"] != "chunk" or H(base64.urlsafe_b64decode(r["body"]["data"])) == r["body"]["part"]
    except Exception: return False
def blobs(records, kinds=("genome", "capsule", "kernel")):
    """{kind: {sha: bytes}} for every manifest whose chunks are present and whose bytes match its hash."""
    parts = {r["body"]["part"]: r["body"]["data"] for r in records if isinstance(r, dict) and r.get("kind") == "chunk" and ok(r)}
    out = {k: {} for k in kinds}
    for r in sorted((r for r in records if isinstance(r, dict) and r.get("kind") in kinds and ok(r)), key=lambda r: r["hash"]):
        b = r["body"]
        if all(p in parts for p in b.get("parts", [])):
            d = b"".join(base64.urlsafe_b64decode(parts[p]) for p in b["parts"])
            if H(d) == b.get("blob"): out[r["kind"]][H(d)] = d
    return out
def load(src):
    if src.startswith("http"): return json.loads(urllib.request.urlopen(src.rstrip("/") + "/records", timeout=60).read())
    return [json.loads(l) for l in open(src) if l.strip()]
def grow(src, out, pin=None):
    got = blobs(load(src)); res = {}
    for kind, found in got.items():
        want = (pin or {}).get(kind)
        sha = want if want in found else (sorted(found)[0] if found and not want else None)
        res[kind] = sha
        if sha:
            os.makedirs(out, exist_ok=True); open(os.path.join(out, {"genome": "genome.json", "capsule": "capsule.py", "kernel": "kernel.py"}[kind]), "wb").write(found[sha])
    return res
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["grow"]: print(json.dumps(grow(a[1], a[2], json.load(open(a[3])) if len(a) > 3 else None)))
    else: print(__doc__)
