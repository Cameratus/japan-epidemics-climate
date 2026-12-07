"""Step 9 variant 2: famine years restricted by place names found verbatim in body_verbatim
(code string match, no model, no normalisation: variant spellings listed as separate patterns),
and SEA with null draws stratified by century (controls for changing recording density)."""
import json, random, statistics as st, collections, importlib.util
P = "/mnt/project-files/pilot"
s = importlib.util.spec_from_file_location("c", f"{P}/code/climate_sea.py"); c = importlib.util.module_from_spec(s); s.loader.exec_module(c)
random.seed(20261207)
# Provinces covering the d18O sampling area (Nara, Shiga, Aichi, Gifu, Nagano, Yamanashi) + Kinai + capital
CENTRAL = ["山城", "山背", "大和", "河內", "河内", "和泉", "攝津", "摂津", "近江", "尾張", "參河", "三河", "美濃", "飛驒", "飛騨", "信濃", "甲斐", "伊勢", "伊賀", "京師", "左右京", "畿內", "畿内"]
NATION = ["天下", "諸國", "諸国", "七道", "五畿"]
raw, hp = c.load_d18o()
ents = {json.loads(l)["entry_id"]: json.loads(l) for l in open(f"{P}/step4/entries.jsonl")}
runs = [{json.loads(l)["entry_id"]: json.loads(l) for l in open(f"{P}/{r}/records.jsonl")} for r in ("run1", "run2")]
sets = collections.defaultdict(set)
for k, e in ents.items():
    if not k.startswith("ogashima_kikin"):
        continue
    ya, yb = c.entry_ok(runs[0][k]), c.entry_ok(runs[1][k])
    if ya is None or yb is None or not (698 <= ya <= 1467):
        continue
    body = e["body_verbatim"] or ""
    sets["all"].add(ya)
    if any(p in body for p in CENTRAL): sets["central"].add(ya)
    if any(p in body for p in NATION): sets["nationwide"].add(ya)
    if any(p in body for p in CENTRAL + NATION): sets["central_or_nation"].add(ya)
absd = {y: abs(v) for y, v in hp.items()}; m = st.mean(absd[y] for y in range(698, 1468)); absc = {y: v - m for y, v in absd.items()}
def sea_strat(years, ser, N=10000):
    import numpy as np
    years = sorted(y for y in years if all(y + l in ser for l in c.WIN))
    lags = list(c.WIN)
    comp = {l: float(np.mean([ser[y + l] for y in years])) for l in lags}
    rng = np.random.default_rng(20261207)
    need = collections.Counter(y // 100 for y in years)
    acc = np.zeros((N, len(lags)))
    for cy, n in need.items():
        pool = [z for z in range(max(698, cy * 100), min(1467, cy * 100 + 99) + 1) if all(z + l in ser for l in lags)]
        M = np.array([[ser[z + l] for l in lags] for z in pool])
        idx = np.argsort(rng.random((N, len(pool))), axis=1)[:, :n]
        acc += M[idx].sum(axis=1)
    rnd = acc / len(years)
    mu = rnd.mean(axis=0)
    p = {l: float(((np.abs(rnd[:, i] - mu[i]) >= abs(comp[l] - mu[i])).sum() + 1) / (N + 1)) for i, l in enumerate(lags)}
    return len(years), comp, p
out = {}
for nm, ys in sets.items():
    for sn, ser in (("signed", hp), ("abs", absc)):
        n, comp, p = sea_strat(ys, ser)
        out[f"{nm}|{sn}"] = {"n": n, "composite": comp, "p": p, "years": sorted(ys)}
        print(f"{nm:18} {sn:6} n={n:3} " + " ".join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l] < 0.05 else ' '}" for l in c.WIN))
json.dump(out, open(f"{P}/step9/sea_v2_results.json", "w"), indent=1)

# Additional subsets: famine years after 900 (rarer records, more likely major events); earthquake control under same null
ev = json.load(open(f"{P}/step9/event_years.json"))
for nm, ys in (("famine_after900", {y for y in sets["all"] if y > 900}), ("jishin_control", set(ev["jishin"]["both_runs"]))):
    for sn, ser in (("signed", hp), ("abs", absc)):
        n, comp, p = sea_strat(ys, ser)
        out[f"{nm}|{sn}"] = {"n": n, "composite": comp, "p": p, "years": sorted(ys)}
        print(f"{nm:18} {sn:6} n={n:3} " + " ".join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l] < 0.05 else ' '}" for l in c.WIN))
json.dump(out, open(f"{P}/step9/sea_v2_results.json", "w"), indent=1)
