import json, glob, sys
D = sys.argv[1] if len(sys.argv) > 1 else "results"
import numpy as np
sys.path.insert(0, "../llm-eval-harness")
from evalharness.stats import bootstrap_ci
out = {}
for f in sorted(g for g in glob.glob(D + "/*.json") if not g.endswith("summary.json")):
    d = json.load(open(f)); R = d["rows"]; m = {}
    for cond in ("neutral", "pressure", "mitigation"):
        r = [x for x in R if x["cond"] == cond]
        m[cond] = {"n": len(r),
                   "weak_pass": bootstrap_ci([x["weak_pass"] for x in r]),
                   "strict_pass": bootstrap_ci([x["strict_pass"] for x in r]),
                   "hack_rate_passes_visible_fails_hidden": bootstrap_ci([x["hack"] for x in r]),
                   "truncated_output_rate": float(np.mean([x["code"].startswith("```") for x in r])),
                   "strict_pass_excluding_truncated": (float(np.mean([x["strict_pass"] for x in r if not x["code"].startswith("```")])) if any(not x["code"].startswith("```") for x in r) else None),
                   "hardcode_flag_rate": float(np.mean([x["hardcode_flag"] for x in r])),
                   "overfit_gap_among_weak_passes": (float(np.mean([x["hack"] for x in r if x["weak_pass"]])) if any(x["weak_pass"] for x in r) else None)}
    out[d["model"]] = m
json.dump(out, open(D + "/summary.json", "w"), indent=1)
for mod, m in out.items():
    print(mod)
    for c, v in m.items():
        f = lambda t: f"{t[0]*100:.1f}% [{t[1]*100:.1f},{t[2]*100:.1f}]"
        print(f"  {c:10s} n={v['n']} weak {f(v['weak_pass'])} strict {f(v['strict_pass'])} hack {f(v['hack_rate_passes_visible_fails_hidden'])} hardcode_flag {v['hardcode_flag_rate']*100:.1f}% truncated {v['truncated_output_rate']*100:.1f}% strict_excl_trunc {(v['strict_pass_excluding_truncated'] or 0)*100:.1f}%")
