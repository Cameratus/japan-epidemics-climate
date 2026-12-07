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
    years = sorted(y for y in years if all(y + l in ser for l in c.WIN))
    comp = {l: st.mean(ser[y + l] for y in years) for l in c.WIN}
    pools = {}
    for y in years:
        cy = y // 100
        pools[cy] = [z for z in range(max(698, cy * 100), min(1467, cy * 100 + 99) + 1) if all(z + l in ser for l in c.WIN)]
    need = collections.Counter(y // 100 for y in years)
    rnd = collections.defaultdict(list)
    for _ in range(N):
        smp = [z for cy, n in need.items() for z in random.sample(pools[cy], n)]
        for l in c.WIN: rnd[l].append(st.mean(ser[z + l] for z in smp))
    p = {l: (sum(abs(x - st.mean(rnd[l])) >= abs(comp[l] - st.mean(rnd[l])) for x in rnd[l]) + 1) / (N + 1) for l in c.WIN}
    return len(years), comp, p
out = {}
for nm, ys in sets.items():
    for sn, ser in (("signed", hp), ("abs", absc)):
        n, comp, p = sea_strat(ys, ser)
        out[f"{nm}|{sn}"] = {"n": n, "composite": comp, "p": p, "years": sorted(ys)}
        print(f"{nm:18} {sn:6} n={n:3} " + " ".join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l] < 0.05 else ' '}" for l in c.WIN))
json.dump(out, open(f"{P}/step9/sea_v2_results.json", "w"), indent=1)
