#!/usr/bin/env python3
"""v1.6 seal anchors and head stamping. Fixture: a real seal (SEAL_PROOF1_ERDOS_R3B.md, sha a24cefc2…) and its
OpenTimestamps proof with three Bitcoin attestations (978698, 978704, 978715). The record is CONF1 with that seal
file added as seal.seal_file: a test fixture, not a published record.
  python tests/v16/test_anchor_v16.py            offline checks
  python tests/v16/test_anchor_v16.py --online   also merkle roots and block times from mempool.space"""
import base64, copy, json, os, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "..", ".."))
import srcx5 as c, srcx5_anchor as a
OTS = os.path.join(H, "seal_r3b.md.ots"); SEAL_SHA = "a24cefc23bc112bfd7e63c9febc08bdb890c8a715b8551291e0bb0288686c4a3"
ok = fail = 0
def t(name, cond):
    global ok, fail; ok += bool(cond); fail += not cond; print(("PASS " if cond else "FAIL ") + name)

base = json.load(open(os.path.join(H, "..", "..", "records", "CONF1.json")))
def fixture(run_at="2026-12-05T00:00:00Z"):
    r = copy.deepcopy(base); r.pop("id", None)
    r["seal"]["files"].append({"path": "SEAL_R3B.md", "sha256": SEAL_SHA}); r["seal"]["seal_file"] = "SEAL_R3B.md"
    r["run"]["started_at"] = run_at; r["lineage"]["parents"] = []; return r

d, att = c.ots_parse(open(OTS, "rb").read())
t("parser: digest equals the seal file's sha256", d == SEAL_SHA)
t("parser: Bitcoin heights 978698, 978704, 978715", sorted(h for k, h, _ in att if k == "bitcoin") == [978698, 978704, 978715])
plain = c.finalize(fixture()); t("record without seal.anchor: unchanged rules", c.check(plain) == [] or print(c.check(plain)))
good = a.seal_anchor(fixture(), OTS); t("seal: anchor written, record admitted by check()", c.check(good) == [])
t("seal: block_heights taken from the proof", good["seal"]["anchor"]["block_heights"] == [978698, 978704, 978715])
bad = copy.deepcopy(good); bad.pop("id"); bad["seal"]["anchor"]["block_heights"] = [978698]; bad = c.finalize(bad)
t("wrong block_heights: quarantined", any("block_heights" in x for x in c.check(bad)))
other = fixture(); other["seal"]["files"][-1]["sha256"] = "0" * 64
o = copy.deepcopy(good); o.pop("id"); o["seal"]["files"] = other["seal"]["files"]; o = c.finalize(o)
t("proof of a different file: quarantined", any("different file" in x for x in c.check(o)))
g = copy.deepcopy(good); g.pop("id"); g["seal"]["anchor"]["proof"] = "bm90IGEgcHJvb2Y="; g = c.finalize(g)
t("garbage proof: quarantined", any("does not parse" in x for x in c.check(g)))
tam = copy.deepcopy(good); tam["seal"]["anchor"]["block_heights"] = [1]
t("tampered after finalize: id mismatch caught", c.check(tam) != [])

with tempfile.TemporaryDirectory() as tmp:
    L = c.Log(os.path.join(tmp, "log")); R0 = L.admit(good); t("log admits the anchored record", R0 == [] or print(R0))
    p = os.environ["PATH"]; os.environ["PATH"] = "/nonexistent"
    try:
        L2 = c.Log(os.path.join(tmp, "log2")); r = L2.admit(plain)
        try: a.stamp(L2, os.path.join(tmp, "anch"))
        except Exception: pass
        t("admission does not depend on the ots client", r == [] and len(L2.entries) == 1)
    finally: os.environ["PATH"] = p

if "--online" in sys.argv:
    v = a.verify_record(good); print(json.dumps(v, indent=1))
    t("online: merkle roots match, seal on Bitcoin before the run", v["ok"] and all(x["merkle_ok"] for x in v["blocks"]))
    early = a.seal_anchor(fixture("2026-11-25T12:37:13Z"), OTS); w = a.verify_record(early)
    t("online: run before the seal's block is refused", not w["ok"] and any("before run.started_at" in x for x in w["reasons"]))
print(f"{ok} passed, {fail} failed"); sys.exit(1 if fail else 0)
