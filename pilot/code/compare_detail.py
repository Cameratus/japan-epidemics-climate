import json, glob, collections
P = "/mnt/project-files/pilot/step6"
E = {e["entry_id"]: e for e in map(json.loads, open("/mnt/project-files/pilot/step4/entries.jsonl"))}
M = {}
for f in sorted(glob.glob(f"{P}/C_*.jsonl")):
    for l in open(f):
        r = json.loads(l); M.setdefault(r["model"].split("/")[1][:12], {})[r["entry_id"]] = r
ids = json.load(open("/mnt/project-files/pilot/step6_ids.json"))
def recs(r):
    p = r.get("parsed")
    if isinstance(p, list): return [x for x in p if isinstance(x, dict)]
    if isinstance(p, dict): return [p] if "wypis_verbatim" in p else (p.get("rekordy") or p.get("records") or [])
    return []
lines = []
year_ok = collections.Counter(); year_n = collections.Counter()
for i in ids:
    ys = E[i]["year_structural"]
    lines.append(f"\n## {i}  (rok ze struktury: {ys})\n本文: {E[i]['body_verbatim'][:80]}")
    for m, R in M.items():
        if i not in R: continue
        rs = recs(R[i])
        desc = []
        for x in rs:
            terms = ",".join(f"{t.get('termin_verbatim')}[{(t.get('pozycja') or '')[2:5]}]" for t in (x.get("terminy") or []) if isinstance(t, dict))
            desc.append(f"rok={x.get('rok_zachodni')}({x.get('rok_pewnosc')}) zasieg={x.get('zasieg')} terminy={terms} wypis={str(x.get('wypis_verbatim'))[:30]}")
            if ys: 
                year_n[m] += 1; year_ok[m] += (x.get("rok_zachodni") == ys)
        lines.append(f"  {m}: n={len(rs)} " + (" || ".join(desc) if desc else f"(none) {R[i].get('parse_error') or ''}"))
lines.insert(0, "rok_zachodni == rok ze struktury: " + ", ".join(f"{m} {year_ok[m]}/{year_n[m]}" for m in M))
open(f"{P}/detail.md", "w").write("\n".join(lines))
print(lines[0])
