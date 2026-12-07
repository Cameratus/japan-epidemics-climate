"""Stats for one run and diff between two runs (step 8). Usage: run_stats.py RUN1 [RUN2]"""
import json, sys, collections
def load(d):
    L = {}
    for l in open(f"{d}/records.jsonl"):
        x = json.loads(l); L[x["entry_id"]] = x
    return L
def key_fields(r):
    rec = r["record"]
    terms = sorted((t.get("termin_verbatim") or "", t.get("pozycja") or "") for t in rec.get("terminy") or [] if isinstance(t, dict))
    places = sorted(m.get("nazwa_verbatim") or "" for m in rec.get("miejsca") or [] if isinstance(m, dict))
    return {"wypis": rec.get("wypis_verbatim"), "rok": rec.get("rok_zachodni"), "miesiac": rec.get("miesiac"),
            "terminy": terms, "miejsca": places, "zasieg": rec.get("zasieg"), "dotyczy_ludzi": rec.get("dotyczy_ludzi"),
            "werdykt": (r.get("verifier") or {}).get("werdykt_ogolny"), "grounded": r["grounded"]}
def stats(L, name):
    R = [r for x in L.values() for r in x["results"]]
    by = collections.defaultdict(lambda: collections.Counter())
    for x in L.values():
        k = x["entry_id"].split("_")[0] + ("_" + x["entry_id"].split("_")[1] if x["entry_id"].startswith("ogashima") else "")
        by[k]["entries"] += 1; by[k]["zero_records"] += x["n_records"] == 0; by[k]["C_parse_error"] += bool(x["parse_error"])
        for r in x["results"]:
            by[k]["records"] += 1; by[k]["grounded"] += r["grounded"]
            by[k]["D:" + str((r.get("verifier") or {}).get("werdykt_ogolny"))] += 1
            by[k]["D_ocr_flag"] += bool((r.get("verifier") or {}).get("czy_blad_ocr"))
    issues = collections.Counter(i["field"] for r in R for i in r["grounding_issues"])
    print(f"== {name}: entries {len(L)}, records {len(R)}")
    for k, c in by.items(): print("  ", k, dict(c))
    print("   grounding issues by field:", dict(issues))
def diff(A, B):
    common = sorted(set(A) & set(B)); out = collections.Counter(); rows = []
    for i in common:
        a, b = A[i]["results"], B[i]["results"]
        if len(a) != len(b): out["n_records differs"] += 1; rows.append((i, "n_records", len(a), len(b))); continue
        if not a: out["both zero"] += 1; continue
        same = True
        for ra, rb in zip(a, b):
            fa, fb = key_fields(ra), key_fields(rb)
            for f in fa:
                if fa[f] != fb[f]: out[f"field differs: {f}"] += 1; same = False; rows.append((i, f, fa[f], fb[f]))
        out["entry identical (key fields)" if same else "entry unstable"] += 1
    print("== diff:", len(common), "common entries;", dict(out))
    return rows
if __name__ == "__main__":
    A = load(sys.argv[1]); stats(A, sys.argv[1])
    if len(sys.argv) > 2:
        B = load(sys.argv[2]); stats(B, sys.argv[2]); rows = diff(A, B)
        json.dump(rows, open(sys.argv[2] + "/diff_vs_" + sys.argv[1].rstrip("/").split("/")[-1] + ".json", "w"), ensure_ascii=False, indent=0, default=str)
