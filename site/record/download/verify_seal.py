#!/usr/bin/env python3
"""Verify one SRC-X.5 seal JSON (or all of them) on any machine. Python 3 standard library only; no trust in the author.
  python3 verify_seal.py seal.json            checks that need nothing but the file
  python3 verify_seal.py seal.json --live     also the live certificates (fetches the public nodes and datasets)
  python3 verify_seal.py --all <seals dir or base URL> [--live]
Checks (each prints PASS, FAIL or NOTE):
  1 self      the JSON's own sha256 (over its canonical form without "self_sha256") equals the stated value
  2 proof     the embedded OpenTimestamps proof commits to exactly the seal's sha256; Bitcoin attestation: block height read
              from the proof (a full check of the block needs a Bitcoin node or `ots verify`; the command is printed)
  3 seed      where the run's seed is derived from the seal commit: int(sha256(commit)[:8], 16) equals the run's seed
  4 cert      the certificate: public files' hashes, the live nodes' digests, or a formula's error recomputed on its dataset
The steps are plain arithmetic (SHA-256, base64, JSON), so they can be ported to any language."""
import base64, hashlib, json, math, os, sys, urllib.request
def H(b): return hashlib.sha256(b).hexdigest()
def canon(o): return json.dumps(o, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
def get(u, timeout=20): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "srcx5-verify"}), timeout=timeout).read()
def load(src):
    return json.loads(get(src) if src.startswith("http") else open(src, "rb").read())
def ots_digest_and_block(b):
    if not b.startswith(b"\x00OpenTimestamps\x00\x00Proof\x00"): return None, None
    i = 31 + 1 + 1                                                     # header, version byte, file-hash op (0x08 = sha256)
    dig = b[i:i + 32].hex() if b[32] == 0x08 else None
    j = b.find(bytes.fromhex("0588960d73d71901")); blk = None
    if j >= 0:
        k = j + 9; v, sh = 0, 0
        while True:
            x = b[k]; v |= (x & 0x7f) << sh; k += 1; sh += 7
            if not x & 0x80: break
        blk = v
    return dig, blk
# --- a small, safe evaluator for the formula language (numbers, x1..xk, + - * / ^, sin cos exp log sqrt abs)
import ast
FUN = {"sin": math.sin, "cos": math.cos, "exp": math.exp, "log": math.log, "sqrt": math.sqrt, "abs": abs}
def evaluate(expr, row):
    def ev(n):
        if isinstance(n, ast.Expression): return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)): return float(n.value)
        if isinstance(n, ast.Name) and n.id.startswith("x") and n.id[1:].isdigit(): return row[int(n.id[1:]) - 1]
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)): return -ev(n.operand) if isinstance(n.op, ast.USub) else ev(n.operand)
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            return {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b, ast.Div: lambda: a / b, ast.Pow: lambda: a ** b}[type(n.op)]()
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUN and len(n.args) == 1: return FUN[n.func.id](ev(n.args[0]))
        raise ValueError("not in the formula language")
    return ev(ast.parse(expr.replace("^", "**"), mode="eval"))
def formula_error(expr, csv_text):
    L = [list(map(float, l.split(","))) for l in csv_text.strip().split("\n")[1:]]
    y = [r[-1] for r in L]; m = sum(y) / len(y); sd = math.sqrt(sum((v - m) ** 2 for v in y) / len(y)) or 1.0; se = 0.0
    for r in L:
        try: f = evaluate(expr, r[:-1]); se += (f - r[-1]) ** 2
        except Exception: return None
    return math.sqrt(se / len(y)) / sd
def check(src, live=False, base=None):
    s = load(src); out = []; P = lambda k, ok, msg: out.append((("PASS" if ok else "FAIL") if ok is not None else "NOTE", k, msg))
    if s.get("v") == "srcx5-round/1":                                   # an hourly round: every formula is a certificate
        host = src.split("/lab/")[0] if src.startswith("http") and "/lab/" in src else (base or "")
        P("chain", None, f"round {s['round']}, previous round sha256 {str(s.get('previous_round_sha256'))[:16]}… (compare with the previous round file's sha256)")
        if not live or not host: P("cert", None, "run with --live and the round's URL (https://<seed>/lab/round_N.json) to recompute every formula"); return s, out
        for n, t in s.get("snapshot", {}).items():
            if not t.get("formula"): continue
            try: e = formula_error(t["formula"], get(host + s.get("api", "/science/api") + "/dataset/" + t["dataset_id"]).decode())
            except Exception as ex: P("cert", None, f"{n}: dataset not fetched ({ex.__class__.__name__})"); continue
            P("cert", e is not None and abs(e - t["best_error"]) < 1e-6, f"{n}: formula recomputed here {e if e is None else round(e, 6)} vs sealed {t['best_error']}")
        return s, out
    body = {k: v for k, v in s.items() if k != "self_sha256"}; P("self", H(canon(body)) == s.get("self_sha256"), "JSON sha256 over its canonical form")
    t = s.get("timestamp", {}); pr = t.get("ots_proof_b64")
    if pr:
        dig, blk = ots_digest_and_block(base64.b64decode(pr)); P("proof", dig == s["seal"]["sha256"], f"proof commits to the seal sha256 {s['seal']['sha256'][:16]}…")
        if blk: P("bitcoin", None, f"Bitcoin block {blk} (full check: save the proof and run `ots verify -d {s['seal']['sha256']} proof.ots` against a Bitcoin node)")
        else:
            got = None
            if live:
                for u in t.get("upgraded_copies") or []:                       # the servers keep an upgraded copy of every proof
                    try:
                        b = get(u); d2, b2 = ots_digest_and_block(b)
                        if d2 == s["seal"]["sha256"] and b2: got = (u, b2); break
                    except Exception: pass
            if got: P("bitcoin", None, f"Bitcoin block {got[1]} in the upgraded copy of this proof ({got[0]}); it commits to the same seal sha256")
            else: P("bitcoin", None, "calendar-pending in this file; with --live the upgraded copy on the servers is read (`ots upgrade` adds the attestation)")
    elif t.get("proof_mismatch_digest"): P("proof", None, f"the committed proof file commits to {t['proof_mismatch_digest'][:16]}…, not to this seal; disclosed, not used")
    else: P("proof", None, "no timestamp proof published for this seal")
    sd = s.get("run", {}).get("seed")
    if sd and sd.get("commit") and sd.get("value") is not None:
        d = int(H(sd["commit"].encode())[:8], 16)
        P("seed", d == sd["value"] if sd.get("derived_from_commit") else None, f"int(sha256(commit {sd['commit'][:12]})[:8],16) = {d}; run seed {sd['value']}" + ("" if sd.get("derived_from_commit") else " (seal declares a fixed seed)"))
    c = s.get("certificate", {}); ty = c.get("type")
    if ty == "public_files":
        b = base or c.get("base", "")
        for f, h in c.get("files", {}).items():
            try: P("cert", H(get(b + f)) == h, f"{f} sha256")
            except Exception as e: P("cert", None, f"{f}: not fetched ({e.__class__.__name__}); compare its sha256 with {h[:16]}…")
    elif ty == "commitments":
        P("cert", None, c.get("statement", "") + " " + json.dumps(c.get("values", {}))[:200])
    elif ty == "live_network" and live:
        ds = []
        for u in c.get("nodes", []):
            try: st = json.loads(get(u + "/seed/state")); ds.append(st.get("digest")); P("cert", None, f"{u}: {st.get('count')} records, digest {str(st.get('digest'))[:16]}…")
            except Exception as e: P("cert", None, f"{u}: unreachable ({e.__class__.__name__})")
        if len([d for d in ds if d]) >= 2: P("cert", len(set(d for d in ds if d)) == 1, "every reachable node holds exactly the same records (equal digests); a difference clears at the next union")
    elif ty == "live_formula" and live:
        try:
            api = c["api"]; st = json.loads(get(api + "/state")); front = st.get("front", {}); n = 0
            for did, fs in list(front.items())[:3]:
                f = sorted(fs, key=lambda z: z["error"])[0]; e = formula_error(f["expr"], get(api + "/dataset/" + did).decode())
                P("cert", e is not None and abs(e - f["error"]) < 1e-6, f"dataset {did[:12]}…: formula recomputed here, error {e if e is None else round(e, 6)} vs node {f['error']:.6f}"); n += 1
            if not n: P("cert", None, "no formula on the front yet")
        except Exception as e: P("cert", None, f"live formula check not completed ({e.__class__.__name__})")
    elif ty in ("live_network", "live_formula"): P("cert", None, f"{ty}: run with --live to check against the public nodes")
    else: P("cert", None, c.get("statement", "hash and timestamp; a full rerun becomes possible when this experiment's replication kit is released"))
    return s, out
def main():
    a = sys.argv[1:]; live = "--live" in a; a = [x for x in a if x != "--live"]
    if a and a[0] == "--all":
        src = a[1]; idx = load(src.rstrip("/") + "/index.json") if src.startswith("http") else json.load(open(os.path.join(src, "index.json")))
        srcs = [(src.rstrip("/") + "/" + e["file"]) if src.startswith("http") else os.path.join(src, e["file"]) for e in idx["seals"]]
    else: srcs = a[:1]
    if not srcs: print(__doc__); return
    tot = {"PASS": 0, "FAIL": 0, "NOTE": 0}
    for p in srcs:
        s, out = check(p, live); print(f"== {s.get('id') or ('round ' + str(s.get('round')))} · {s.get('display', '')}")
        for v, k, m in out: tot[v] += 1; print(f"  [{v}] {k}: {m}")
    print(f"\nSUMMARY: {tot['PASS']} PASS, {tot['FAIL']} FAIL, {tot['NOTE']} NOTE over {len(srcs)} seal(s)")
    sys.exit(1 if tot["FAIL"] else 0)
if __name__ == "__main__": main()
