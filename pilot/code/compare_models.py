"""Step 6 comparison: parse rate, record counts, grounding failures with character substitutions (normalisation detector), years, cost."""
import json, glob, sys, collections
sys.path.insert(0, "/mnt/project-files/pilot/code")
from grounding import check
P = "/mnt/project-files/pilot/step6"
rows = []
for f in sorted(glob.glob(f"{P}/C_*.jsonl")):
    L = [json.loads(l) for l in open(f)]
    model = L[0]["model"] if L else f
    n_rec, n_ground_fail, subs, parse_err, cost, secs, empty = 0, 0, collections.Counter(), 0, 0.0, 0.0, 0
    fails = []
    for r in L:
        cost += (r.get("usage") or {}).get("cost") or 0; secs += r.get("secs") or 0
        if r["parse_error"]: parse_err += 1; continue
        recs = r["parsed"] if isinstance(r["parsed"], list) else (r["parsed"].get("rekordy") or r["parsed"].get("records") or [r["parsed"]]) if isinstance(r["parsed"], dict) else []
        if not recs: empty += 1
        for rec in recs:
            if not isinstance(rec, dict): continue
            n_rec += 1
            iss = check(rec, r["input_text"])
            if iss:
                n_ground_fail += 1
                for i in iss:
                    for a, b in i["subs"]: subs[(a, b)] += 1
                    fails.append((r["entry_id"], i["field"], i["value"], i["subs"]))
    rows.append({"model": model, "entries": len(L), "parse_errors": parse_err, "empty_outputs": empty, "records": n_rec,
                 "records_with_grounding_fail": n_ground_fail, "top_substitutions(model→source)": subs.most_common(15),
                 "cost_usd": round(cost, 4), "mean_secs": round(secs / max(1, len(L)), 1), "fails": fails})
json.dump(rows, open(f"{P}/comparison.json", "w"), ensure_ascii=False, indent=1)
for r in rows:
    print({k: v for k, v in r.items() if k != "fails"})
    for x in r["fails"][:12]: print("    ", x)
