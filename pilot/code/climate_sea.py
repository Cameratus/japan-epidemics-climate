"""Step 9: superposed epoch analysis (SEA) of event years vs central-Japan tree-ring d18O.

Event year = year_structural (decided by Adam 2026-12-07), taken from entries for which
at least one record has a grounded excerpt (no wypis_verbatim grounding issue).
Primary set: entries that qualify in BOTH runs. Sensitivity: union of runs; no-reject variant.
d18O: Nakatsuka et al. 2020 (CP 16:2153), NOAA file japan2020d18o-noaa.txt, anomalies vs 1961-1990.
Low-frequency component of the simple composite is not reliable (age trends, offsets), so the
series is high-passed: value minus centred 31-yr running mean.
"""
import json, random, statistics as st, sys, collections
P = "/mnt/project-files/pilot"
SCOPE = (698, 1467)
WIN = range(-5, 6)
NRAND = 10000
random.seed(20261207)

def load_d18o():
    d = {}
    for l in open(f"{P}/raw/noaa/japan2020d18o-noaa.txt"):
        if l[0] == "#" or l.startswith("age"):
            continue
        y, v = l.split("\t")
        d[int(y)] = float(v)
    hp = {}
    for y in d:
        w = [d[k] for k in range(y - 15, y + 16) if k in d]
        if len(w) >= 25:
            hp[y] = d[y] - st.mean(w)
    return d, hp

def entry_ok(e, no_reject=False):
    for r in e["results"]:
        if not r["record"]:
            continue
        if any(i.get("field") == "wypis_verbatim" for i in r["grounding_issues"] if isinstance(i, dict)):
            continue
        if no_reject and (r.get("verifier") or {}).get("werdykt_ogolny") == "odrzucic":
            continue
        return r["year_structural"]
    return None

def group(k):
    return "fujikawa" if k.startswith("fuj") else k.split("_")[1]

def event_years():
    runs = [{json.loads(l)["entry_id"]: json.loads(l) for l in open(f"{P}/{r}/records.jsonl")} for r in ("run1", "run2")]
    sets = collections.defaultdict(dict)
    for variant in ("both_runs", "either_run", "both_no_reject"):
        acc = collections.defaultdict(set)
        for k in runs[0]:
            nr = variant == "both_no_reject"
            ya, yb = entry_ok(runs[0][k], nr), entry_ok(runs[1][k], nr)
            y = (ya if ya is not None and yb is not None else None) if variant != "either_run" else (ya or yb)
            if y is not None and SCOPE[0] <= y <= SCOPE[1]:
                acc[group(k)].add(y)
        for g, s in acc.items():
            sets[g][variant] = s
    # Fujikawa table rows are epidemic years by the compiler's own table (structural, model-independent)
    fj = set()
    for l in open(f"{P}/step4/entries.jsonl"):
        e = json.loads(l)
        if e["entry_id"].startswith("fuj") and e.get("year_structural"):
            fj.add(e["year_structural"])
    sets["fujikawa"]["table_rows"] = {y for y in fj if SCOPE[0] <= y <= SCOPE[1]}
    return sets

def sea(years, series):
    years = sorted(y for y in years if all(y + l in series for l in WIN))
    comp = {l: st.mean(series[y + l] for y in years) for l in WIN}
    pool = [y for y in range(SCOPE[0], SCOPE[1] + 1) if all(y + l in series for l in WIN)]
    n = len(years)
    rnd = collections.defaultdict(list)
    for _ in range(NRAND):
        s = random.sample(pool, n)
        for l in WIN:
            rnd[l].append(st.mean(series[y + l] for y in s))
    p = {l: (sum(abs(x) >= abs(comp[l]) for x in rnd[l]) + 1) / (NRAND + 1) for l in WIN}
    return n, comp, p

def main():
    raw, hp = load_d18o()
    absd = {y: abs(v) for y, v in hp.items()}
    mabs = st.mean(absd[y] for y in range(SCOPE[0], SCOPE[1] + 1))
    absc = {y: v - mabs for y, v in absd.items()}  # centred |anomaly|: tests "extreme either way"
    sets = event_years()
    out = {"series": "japan2020d18o-noaa.txt high-passed (31-yr)", "sd_hp_698_1467": st.stdev(hp[y] for y in range(SCOPE[0], SCOPE[1] + 1)), "results": {}}
    lines = []
    for g in ("kikin", "jishin", "fujikawa"):
        for variant, ys in sorted(sets[g].items()):
            for sname, ser in (("signed", hp), ("abs", absc)):
                n, comp, p = sea(ys, ser)
                out["results"][f"{g}|{variant}|{sname}"] = {"n": n, "composite": comp, "p": p}
                lines.append(f"{g:8} {variant:15} {sname:6} n={n:3} " + " ".join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l]<0.05 else ' '}" for l in WIN))
    json.dump(out, open(f"{P}/step9/sea_results.json", "w"), indent=1)
    json.dump({g: {v: sorted(s) for v, s in d.items()} for g, d in sets.items()}, open(f"{P}/step9/event_years.json", "w"), indent=0)
    print("\n".join(lines))

if __name__ == "__main__":
    main()
