#!/usr/bin/env python3
"""Re-run one hourly round yourself. Standard library only; one file.
  python3 replay_round.py https://46-62-252-108.sslip.io/lab/round_000012.json            # check
  python3 replay_round.py https://46-62-252-108.sslip.io/lab/round_000012.json --publish  # check, then sign your result into the network
Checks, each PASS or FAIL:
  code      every program the round names is fetched from the server by its file and hashes exactly as the round says
  chain     the round's previous_round_sha256 equals the sha256 of the previous round file
  formulas  every formula in the round, recomputed here on its public table, gives the error the round states (1e-6)
  outcome   the closed hour (improvement, foresight right, beats least squares, ahead) re-derived here from the two rounds
  stamp     the round's OpenTimestamps proof commits to the round's sha256 (the Bitcoin block is checked by `ots verify`)
--publish: signs {round, round_sha256, server, checks, all_pass, this script's sha256} with a key of your own (kept at
~/.srcx5/replay.key; its id is the hash of its public key) and posts it to the server's network node as a record of kind
"round-replay". The next hourly round counts the distinct signers who re-ran it."""
import ast, base64, hashlib, json, math, os, sys, urllib.request
def H(b): return hashlib.sha256(b).hexdigest()
def get(u, t=60): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "srcx5-replay"}), timeout=t).read()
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
def formula_error(expr, csv):
    L = [list(map(float, l.split(","))) for l in csv.strip().split("\n")[1:]]
    y = [r[-1] for r in L]; m = sum(y) / len(y); sd = math.sqrt(sum((v - m) ** 2 for v in y) / len(y)) or 1.0; se = 0.0
    for r in L:
        try: f = evaluate(expr, r[:-1]); se += (f - r[-1]) ** 2
        except Exception: return None
    return math.sqrt(se / len(y)) / sd
def main(url, publish):
    base = url.rsplit("/lab/", 1)[0]; raw = get(url); R = json.loads(raw); sha = H(raw); n = R["round"]; checks = {}
    print(f"round {n} · {R['sealed_utc']} · sha256 {sha}")
    code = R.get("code") or {}; okc = []
    for name, c in sorted(code.items()):
        if not c.get("file"): print(f"  NOTE code  {name}: committed by hash only ({c['sha256'][:16]}…)"); continue
        try: good = H(get(f"{base}/lab/{c['file']}")) == c["sha256"]
        except Exception: good = False
        okc.append(good); print(f"  {'PASS' if good else 'FAIL'} code  {name} {c['sha256'][:16]}…")
    checks["code"] = [sum(okc), len(okc)]
    prev = None
    if R.get("previous_round_sha256"):
        try: pr = get(f"{base}/lab/round_{n - 1:06d}.json"); good = H(pr) == R["previous_round_sha256"]; prev = json.loads(pr)
        except Exception: good = False
        checks["chain"] = good; print(f"  {'PASS' if good else 'FAIL'} chain previous round {R['previous_round_sha256'][:16]}…")
    ok = tot = 0
    for name, t in sorted(R.get("snapshot", {}).items()):
        if not t.get("formula"): continue
        tot += 1
        try: e = formula_error(t["formula"], get(f"{base}{R.get('api', '/science/api')}/dataset/{t['dataset_id']}").decode())
        except Exception: e = None
        good = e is not None and abs(e - t["best_error"]) < 1e-6; ok += good
        print(f"  {'PASS' if good else 'FAIL'} formula {name}: here {None if e is None else round(e, 9)} · round {t['best_error']}")
    checks["formulas"] = [ok, tot]
    o = R.get("outcome_of_previous")
    if o and prev:
        okd = totd = 0
        for name, row in o.get("per_table", {}).items():
            p, s = prev["snapshot"].get(name), R["snapshot"].get(name); f = prev.get("foresight", {}).get(name, 0.0)
            a = (p["best_error"] - s["best_error"]) / (p["best_error"] or 1.0)
            want = {"improvement": round(a, 6), "foresight_right": abs(a - f) <= max(0.5 * f, 0.002), "agent_ge_field": s["best_error"] <= s["ols_error"], "ahead": round(s["ols_error"] - s["best_error"], 6)}
            good = all(row.get(k) == v for k, v in want.items()); okd += good; totd += 1
        checks["outcome"] = [okd, totd]; print(f"  {'PASS' if okd == totd else 'FAIL'} outcome re-derived {okd}/{totd} tables")
    try:
        ots = get(url + ".ots"); good = len(ots) > 65 and ots[32] == 0x08 and ots[33:65].hex() == sha
    except Exception: good = None
    checks["stamp"] = good; print(f"  {'PASS' if good else ('NOTE' if good is None else 'FAIL')} stamp OpenTimestamps proof {'commits to this round' if good else 'not found or different'}")
    vals = [v for v in checks.values() if v is not None]
    allp = all((v[0] == v[1]) if isinstance(v, list) else v for v in vals)
    print(f"ALL PASS" if allp else "NOT ALL PASS")
    if publish:
        here = os.path.expanduser("~/.srcx5"); os.makedirs(here, exist_ok=True); kp = os.path.join(here, "replay.key")
        cap = get(f"{base}/lab/{code['capsule.py']['file']}"); assert H(cap) == code["capsule.py"]["sha256"], "capsule code differs"
        ns = {"__name__": "capsule_for_signing", "__file__": os.path.join(here, "capsule.py")}; exec(compile(cap, "capsule.py", "exec"), ns)
        k = ns["Key"].stored(kp)
        body = {"v": "round-replay/1", "round": n, "round_sha256": sha, "server": base, "checks": checks, "all_pass": allp, "replayer_sha256": H(open(os.path.abspath(__file__), "rb").read())}
        rec = k.record("round-replay", body)
        res = json.loads(urllib.request.urlopen(urllib.request.Request(base + "/seed/ingest", data=json.dumps({"records": [rec]}).encode(), headers={"Content-Type": "application/json"}), timeout=60).read())
        print(f"published as signer {k.id}: {res.get('results')}")
if __name__ == "__main__": main(sys.argv[1], "--publish" in sys.argv)
