#!/usr/bin/env python3
"""Generator for the SRC-X.5 goal drill-down (turquoise assembly: one script emits every per-field page from the
sealed values). Each page: the goal -> its sub-goals (sub-abstract) -> sub-sub directions -> seal rows that show the
CONTRIBUTION'S EFFECT as numbers (baseline -> with RSOS), each sealed and reproduced. No interpretive claims; the
record shows the change, the reader infers it. Public text is technical numbers only; internal level words are kept
out. Run: python3 build.py   (writes goals/*.html and relinks site/index.html goal rows)."""
import os, re, html

HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.dirname(HERE)

# Each row: (measure, baseline, with_rsos, note, seal). Values are the real sealed results; no row is invented.
GOALS = [
 ("Computer science", "A new architecture for recursively improving computation", "computation",
  "Hold a result once, read it by address, never recompute it; and carry a solved structure into a larger instance.",
  [("Held structure instead of recompute", "proto1 — the cost law on real CPU",
    [("operations per query", "full recompute", "1,489,589x fewer", "exact at 3,000,000 queries; 29,263x wall-clock", "sealed pre-run, fresh seed 98765432, reproduced"),]),
   ("Recursive cross-domain transfer", "loop1 — structure learned in one domain reused in another",
    [("transfer factor vs no-transfer", "1x (solve each alone)", "1.83x", "disjoint-block domains: no single domain sees the whole invariant", "sealed pre-run, reproduced"),])]),

 ("Artificial intelligence", "Autonomous growth of reasoning capabilities", "reasoning",
  "Infer a composed operation from examples and apply it to unseen cases; model its own competence and hold a declared budget.",
  [("Infer a composed operator", "reason1 — composed transform inferred from image pairs",
    [("error on unseen digits", "—", "0.17%", "operator composed, not trained per-case", "sealed pre-run, reproduced"),]),
   ("Self-model and budget", "arch1 — competence self-estimate + declared budget",
    [("self-competence (AUC)", "0.5 (chance)", "0.954", "budget held on unseen inputs", "sealed pre-run, reproduced"),])]),

 ("Machine learning", "Persistent cross-domain learning without conventional model retraining", "learning",
  "Add new abilities without forgetting old ones, and without retraining a model — by addressing structure, not fitting weights.",
  [("Continual learning without forgetting", "collective1 — add tasks, keep the rest",
    [("all-pairs addressing gap", "0 (no separation)", "0.407", "every pair stays separable as tasks accumulate", "sealed pre-run (v2), reproduced"),])]),

 ("Evolutionary computation", "Evolution of the mechanisms responsible for evolution", "evolution",
  "Evolve the representation itself — a basis that makes the data sparser — rather than evolving only solutions.",
  [("Evolve a sparsifying basis", "evolve1 — the representation is the thing evolved",
    [("sparsity vs random basis", "1x (random)", "1.31x", "basis selected by its effect, held through a dev miss", "sealed pre-run, reproduced"),])]),

 ("Cognitive science", "A computational model of developing reasoning capabilities", "cognition",
  "Build reasoning as a competence that estimates itself and improves on unseen cases, not as a fixed procedure.",
  [("Developing competence", "arch1 + reason1 (shared with AI / reasoning)",
    [("self-competence (AUC)", "0.5", "0.954", "paired with 0.17% unseen-case error on an inferred operator", "sealed pre-run, reproduced"),])]),

 ("Cybernetics", "Self-regulation and improvement across multiple interconnected systems", "cybernetics",
  "Credit only verified useful work, reject the rest, and keep the whole alive when any node is lost.",
  [("Credit for verified work only", "net1 — proof of useful held computation",
    [("credit for cheats / PoW / double-claims", "—", "0", "only verified useful work is credited", "sealed pre-run, reproduced"),]),
   ("No single point of failure", "decentral — kill any node, the ledger lives",
    [("ledger held after central node killed", "lost with the node", "full ledger on every survivor", "new node bootstraps from any survivor", "run_digest e8abaca4, reproduced"),])]),

 ("Information theory", "Transfer and transformation of reusable computational knowledge", "information",
  "Carry the answer as a small verifiable structure that reproduces identically anywhere, and reuse it across domains.",
  [("Verifiable, portable knowledge", "the deterministic layer (det1–det6, Apache-2.0)",
    [("evidence size vs the repository", "whole repo", "3,775x smaller", "byte-identical on Linux, macOS and Windows; no model", "signed head 7aec4807 on 4 machines"),]),
   ("Reuse across domains", "loop1 (shared with Computer science)",
    [("cross-domain transfer factor", "1x", "1.83x", "knowledge from one domain lowers the cost in another", "sealed pre-run, reproduced"),])]),

 ("Complexity science", "Emergence of higher-order capabilities through interacting domains", "complexity",
  "Let separate parts compose and discover each other, so the whole does what no part does alone.",
  [("Capability from interaction", "loop1 + collective1",
    [("cross-domain transfer factor", "1x", "1.83x", "no single domain sees the whole invariant", "sealed pre-run, reproduced"),]),
   ("Find the others from one contact", "disc1 — peer discovery",
    [("peers found from one seed", "1 (the seed only)", "all peers", "the network converges from any single contact", "run_digest 89da8705, reproduced"),])]),

 ("Scientific discovery", "Autonomous generation of new problem-solving mechanisms", "discovery",
  "Discover the structure in data and acquire it against the law it follows, not against a free-floating target.",
  [("Discover and acquire structure", "discover1 — acquisition measured against the law's own component",
    [("acquisition against the in-subspace law", "0", "0.661", "measured against the component the law can hold", "sealed pre-run (v2), reproduced"),])]),

 ("AGI research", "A potential mechanism for developing increasingly general intelligence", "general",
  "Measure capability as a ladder that starts from a zero-capability floor and show it rising on real data.",
  [("A capability ladder that rises", "ladder1 — rise from a zero-capability floor",
    [("rise from the zero-capability floor", "0 (majority-class floor)", "0.891", "measured where there is real room to rise", "sealed pre-run (v2), reproduced"),])]),
]

CSS = """*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
:root{--bg:#fbfbf9;--fg:#1c1d1f;--mut:#5d6168;--line:#e3e2dc;--ok:#1f7a4d;--acc:#0f6f86}
@media (prefers-color-scheme:dark){:root{--bg:#141517;--fg:#ececea;--mut:#a3a7ad;--line:#2b2d31;--ok:#5cc28f;--acc:#55c1d8}}
main{max-width:920px;margin:0 auto;padding:40px 20px 80px}h1{font-size:26px;margin:0 0 6px;letter-spacing:-.01em}
.lead{color:var(--mut);max-width:760px}.hint{color:var(--mut);font-size:13px}a{color:var(--acc)}
h2{font-size:18px;margin:34px 0 2px}h3{font-size:15px;margin:18px 0 2px;color:var(--mut);font-weight:600}
table{width:100%;border-collapse:collapse;margin-top:8px}th,td{text-align:left;padding:8px;border-top:1px solid var(--line);font-size:14px;vertical-align:top}
th{color:var(--mut);font-size:12.5px;font-weight:600}td.n{font-variant-numeric:tabular-nums}.with{color:var(--ok);font-weight:600}
code{font:12.5px ui-monospace,Menlo,Consolas,monospace;color:var(--mut)}"""

def esc(s): return html.escape(str(s))

def page(field, goal, sub_abstract, subs):
    rows_html = []
    for subgoal, subsub, rows in subs:
        rows_html.append(f'<h2>{esc(subgoal)}</h2><h3>{esc(subsub)}</h3>')
        rows_html.append('<table><thead><tr><th>Measure</th><th>Without</th><th>With RSOS</th><th>Note</th><th>Sealed · reproduced</th></tr></thead><tbody>')
        for measure, base, withr, note, seal in rows:
            rows_html.append(f'<tr><td>{esc(measure)}</td><td class="n">{esc(base)}</td><td class="n with">{esc(withr)}</td>'
                             f'<td>{esc(note)}</td><td><code>{esc(seal)}</code></td></tr>')
        rows_html.append('</tbody></table>')
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>SRC-X.5 · {esc(goal)}</title><style>{CSS}</style></head><body><main>
<p class="hint"><a href="../">SRC-X.5</a> › {esc(field)}</p>
<h1>{esc(goal)}</h1>
<p class="lead">{esc(sub_abstract)}</p>
{''.join(rows_html)}
<p class="hint" style="margin-top:28px">Every value was sealed before it ran and reproduced on a fresh run; each on real
measured data. We state no conclusion — the record shows the change, and you can recompute it. Method: the
<a href="../SPEC.md">specification</a> and the <a href="https://github.com/r-a-elu-architecture/srcx5/blob/main/SRCX5_V16_ADDENDUM.md">v1.6 addendum</a>.</p>
</main></body></html>"""

def main():
    os.makedirs(HERE, exist_ok=True)
    for field, goal, slug, sub_abstract, subs in GOALS:
        open(os.path.join(HERE, slug + ".html"), "w", encoding="utf-8").write(page(field, goal, sub_abstract, subs))
    # relink the index goal rows: <b>GOAL</b> -> <a href="goals/SLUG.html">GOAL</a>
    idx = os.path.join(SITE, "index.html"); t = open(idx, encoding="utf-8").read()
    for field, goal, slug, *_ in GOALS:
        t = t.replace(f'<td class="goal"><b>{goal}</b></td>', f'<td class="goal"><a href="goals/{slug}.html">{goal}</a></td>')
    open(idx, "w", encoding="utf-8").write(t)
    print("wrote", len(GOALS), "goal pages and relinked index.html")

if __name__ == "__main__": main()
