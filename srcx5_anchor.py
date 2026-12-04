#!/usr/bin/env python3
"""SRC-X.5 anchors (v1.6): the log head and every seal on Bitcoin through OpenTimestamps.

v1.4.1 stamped the head on demand. v1.6 adds what was asked for on the forum (4 Dec 2026):
  * every new head is stamped: on each admission at a node (environment SRCX5_ANCHOR_DIR), with `admit --anchors DIR`,
    or by `watch`, which stamps any unstamped head and upgrades pending proofs;
  * a record can carry its seal's own anchor (seal.anchor: the OpenTimestamps proof of the seal file, with the Bitcoin
    heights it attests), so anyone can check, without trusting any node, that the prediction existed before the run.
Status comes from the proof itself: confirmed only when it holds a Bitcoin block-header attestation.

  python srcx5_anchor.py stamp  --log log --dir anchors          stamp the current head (if not yet stamped), then upgrade
  python srcx5_anchor.py status --dir anchors                    upgrade every proof and report pending / confirmed
  python srcx5_anchor.py watch  --log log --dir anchors [--every 600] [--once]
  python srcx5_anchor.py seal   <record.json> <seal_file.ots>    write seal.anchor into the record and re-finalize its id
  python srcx5_anchor.py verify-record <record.json> [--explorer URL]
        online: each attested height's merkle root from a block explorer, and the block time before run.started_at
"""
import argparse, base64, glob, json, os, subprocess, sys, time, urllib.request
from datetime import datetime, timezone
import srcx5 as core

EXPLORER = "https://mempool.space/api"

def state(ots_file):
    subprocess.run(["ots", "upgrade", ots_file], capture_output=True, text=True)
    att = core.ots_parse(open(ots_file, "rb").read())[1]
    return "confirmed" if any(k == "bitcoin" for k, _, _ in att) else "pending"

def record(d, head, count):
    base = os.path.join(d, head); st = state(base + ".ots")
    rec = {"head": head, "count": count, "network": "bitcoin", "method": "opentimestamps", "proof": head + ".ots", "status": st}
    json.dump(rec, open(base + ".json", "w"), indent=1); return rec

def stamp(log, d):
    os.makedirs(d, exist_ok=True); head = log.head(); base = os.path.join(d, head)
    if head == "0" * 64: return None
    if not os.path.exists(base): open(base, "w").write(head + "\n")
    if not os.path.exists(base + ".ots"): subprocess.run(["ots", "stamp", base], check=True, capture_output=True)
    return record(d, head, len(log.entries))

def status(d):
    out = []
    for f in sorted(glob.glob(os.path.join(d, "*.json"))):
        r = json.load(open(f))
        if os.path.exists(os.path.join(d, r.get("proof", ""))): out.append(record(d, r["head"], r.get("count")))
    return out

def watch(log_dir, d, every=600, once=False):
    """Stamp every head that is not yet stamped, upgrade every pending proof; repeat."""
    while True:
        L = core.Log(log_dir); had = os.path.exists(os.path.join(d, L.head() + ".ots")); stamp(L, d); st = status(d)
        print(json.dumps({"utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "head": L.head(), "stamped": not had and L.entries != [],
                          "confirmed": sum(r["status"] == "confirmed" for r in st), "pending": sum(r["status"] == "pending" for r in st)}), flush=True)
        if once: return st
        time.sleep(every)

def seal_anchor(rec, ots_path):
    """Put the seal file's OpenTimestamps proof into seal.anchor and re-finalize the record (its id changes)."""
    b = open(ots_path, "rb").read(); digest, att = core.ots_parse(b)
    rec = dict(rec); rec.pop("id", None); s = dict(rec["seal"])
    s["anchor"] = {"network": "bitcoin", "method": "opentimestamps", "proof": base64.b64encode(b).decode(),
                   "block_heights": sorted({h for k, h, _ in att if k == "bitcoin"})}
    rec["seal"] = s; R = core.seal_anchor_reasons(s)
    if R: raise ValueError("; ".join(R))
    return core.finalize(rec)

def _get(url):
    with urllib.request.urlopen(url, timeout=20) as r: return r.read().decode()

def verify_record(rec, explorer=EXPLORER):
    """Online check of seal.anchor: each Bitcoin attestation's merkle root equals the block's, and the earliest attested
    block is older than run.started_at (the prediction provably existed before the run)."""
    s = rec.get("seal") or {}; R = core.seal_anchor_reasons(s)
    if R: return {"ok": False, "reasons": R}
    a = s.get("anchor")
    if not a: return {"ok": False, "reasons": ["no seal.anchor"]}
    _, att = core.ots_parse(base64.b64decode(a["proof"])); blocks = []
    for k, h, root in att:
        if k != "bitcoin": continue
        bh = _get(f"{explorer}/block-height/{h}").strip(); b = json.loads(_get(f"{explorer}/block/{bh}"))
        blocks.append({"height": h, "merkle_ok": b["merkle_root"] == root, "time": b["timestamp"]})
    if not blocks: return {"ok": False, "reasons": ["the proof holds no Bitcoin attestation yet (pending)"], "blocks": []}
    reasons = [f"merkle root mismatch at height {x['height']}" for x in blocks if not x["merkle_ok"]]
    first = min(x["time"] for x in blocks); run = core.ts((rec.get("run") or {}).get("started_at"))
    if run is not None and not first < run.timestamp(): reasons.append("the earliest attested block is not before run.started_at")
    return {"ok": not reasons, "reasons": reasons, "blocks": blocks,
            "seal_on_bitcoin_by": datetime.fromtimestamp(first, timezone.utc).isoformat(), "run_started_at": (rec.get("run") or {}).get("started_at")}

def main(argv=None):
    ap = argparse.ArgumentParser(prog="srcx5_anchor"); sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stamp"); s.add_argument("--log", required=True); s.add_argument("--dir", default="anchors")
    t = sub.add_parser("status"); t.add_argument("--dir", default="anchors")
    w = sub.add_parser("watch"); w.add_argument("--log", required=True); w.add_argument("--dir", default="anchors")
    w.add_argument("--every", type=int, default=600); w.add_argument("--once", action="store_true")
    a = sub.add_parser("seal"); a.add_argument("record"); a.add_argument("ots")
    v = sub.add_parser("verify-record"); v.add_argument("record"); v.add_argument("--explorer", default=EXPLORER)
    A = ap.parse_args(argv)
    if A.cmd == "stamp": print(json.dumps(stamp(core.Log(A.log), A.dir), indent=1))
    elif A.cmd == "status": print(json.dumps(status(A.dir), indent=1))
    elif A.cmd == "watch": watch(A.log, A.dir, A.every, A.once)
    elif A.cmd == "seal": print(json.dumps(seal_anchor(json.load(open(A.record)), A.ots), indent=1, ensure_ascii=False))
    elif A.cmd == "verify-record":
        r = verify_record(json.load(open(A.record)), A.explorer); print(json.dumps(r, indent=1)); return 0 if r["ok"] else 1

if __name__ == "__main__":
    sys.exit(main())
