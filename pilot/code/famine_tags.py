"""Famine tagging v0.1 (code only, no model, no normalisation of the text).
Tags are found by exact substring match in body_verbatim; variant spellings are listed as
separate patterns and only mapped to a common tag id for counting. Every match is stored with
its position so a reader can check it. Needs validation by a Japanologist (false positives:
e.g. 上野/下野 as place names vs words; 風 only in compounds).
Then: SEA of tagged famine years vs high-passed Nakatsuka 2020 d18O, century-stratified null."""
import json, collections, statistics as st, importlib.util
import numpy as np
P = "/mnt/project-files/pilot"
VERSION = "famine_tags v0.1"
s = importlib.util.spec_from_file_location("c", f"{P}/code/climate_sea.py"); c = importlib.util.module_from_spec(s); s.loader.exec_module(c)

CAUSE = {
 "drought": ["旱", "不雨"],
 "rain_flood": ["霖雨", "淫雨", "大雨", "大水", "洪水", "霖"],
 "wind_storm": ["大風", "暴風", "風雨", "颶風"],
 "cold": ["寒", "霜", "雪", "冷"],
 "insects": ["蝗", "蟲", "虫"],
 "epidemic": ["疫"],
}
RESPONSE = {"relief": ["賑"], "tax_exemption": ["免"]}
CROP = {"rice": ["稻", "稲", "米"], "five_grains": ["五穀"], "grain_generic": ["穀"], "millet": ["粟", "黍", "稗"], "wheat_barley": ["麥", "麦"], "beans": ["豆"]}
SCALE_WORDS = ["天下", "諸國", "諸国", "七道", "五畿", "畿內", "畿内", "京師", "左右京"]
PROV = {  # canonical id: spellings (old and new forms listed separately, nothing rewritten)
 "Yamashiro": ["山城", "山背"], "Yamato": ["大和"], "Kawachi": ["河內", "河内"], "Izumi": ["和泉"], "Settsu": ["攝津", "摂津"],
 "Iga": ["伊賀"], "Ise": ["伊勢"], "Shima": ["志摩"], "Owari": ["尾張"], "Mikawa": ["參河", "三河"], "Totomi": ["遠江"],
 "Suruga": ["駿河"], "Izu": ["伊豆"], "Kai": ["甲斐"], "Sagami": ["相模"], "Musashi": ["武藏", "武蔵"], "Awa_E": ["安房"],
 "Kazusa": ["上總", "上総"], "Shimosa": ["下總", "下総"], "Hitachi": ["常陸"], "Omi": ["近江"], "Mino": ["美濃"],
 "Hida": ["飛驒", "飛騨"], "Shinano": ["信濃"], "Kozuke": ["上野"], "Shimotsuke": ["下野"], "Mutsu": ["陸奧", "陸奥"],
 "Dewa": ["出羽"], "Wakasa": ["若狹", "若狭"], "Echizen": ["越前"], "Kaga": ["加賀"], "Noto": ["能登"], "Etchu": ["越中"],
 "Echigo": ["越後"], "Sado": ["佐渡"], "Tanba": ["丹波"], "Tango": ["丹後"], "Tajima": ["但馬"], "Inaba": ["因幡"],
 "Hoki": ["伯耆"], "Izumo": ["出雲"], "Iwami": ["石見"], "Oki": ["隱岐", "隠岐"], "Harima": ["播磨"], "Mimasaka": ["美作"],
 "Bizen": ["備前"], "Bitchu": ["備中"], "Bingo": ["備後"], "Aki": ["安藝", "安芸"], "Suo": ["周防"], "Nagato": ["長門"],
 "Kii": ["紀伊"], "Awaji": ["淡路"], "Awa_S": ["阿波"], "Sanuki": ["讚岐", "讃岐"], "Iyo": ["伊豫", "伊予"], "Tosa": ["土佐"],
 "Chikuzen": ["筑前"], "Chikugo": ["筑後"], "Buzen": ["豐前", "豊前"], "Bungo": ["豐後", "豊後"], "Hizen": ["肥前"],
 "Higo": ["肥後"], "Hyuga": ["日向"], "Osumi": ["大隅"], "Satsuma": ["薩摩"], "Iki": ["壹岐", "壱岐"], "Tsushima": ["對馬", "対馬"],
 "Dazaifu": ["大宰", "太宰"],
}
CENTRAL = {"Yamashiro", "Yamato", "Kawachi", "Izumi", "Settsu", "Omi", "Owari", "Mikawa", "Mino", "Hida", "Shinano", "Kai", "Ise", "Iga"}

def find(body, groups):
    hits = {}
    for tag, pats in groups.items():
        m = [(p, i) for p in pats for i in range(len(body)) if body.startswith(p, i)]
        if m: hits[tag] = m
    return hits

def tag_entries():
    runs = [{json.loads(l)["entry_id"]: json.loads(l) for l in open(f"{P}/{r}/records.jsonl")} for r in ("run1", "run2")]
    rows = []
    for l in open(f"{P}/step4/entries.jsonl"):
        e = json.loads(l)
        k, y = e["entry_id"], e["year_structural"]
        if not k.startswith("ogashima_kikin") or not y or not (698 <= y <= 1467): continue
        body = e["body_verbatim"] or ""
        prov = find(body, PROV)
        # drop rain_flood's bare 霖 if 霖雨 already matched at same place: keep simple, store all hits
        r = {"entry_id": k, "year_structural": y, "body_verbatim": body, "tagger": VERSION,
             "in_both_runs": c.entry_ok(runs[0][k]) is not None and c.entry_ok(runs[1][k]) is not None,
             "cause": find(body, CAUSE), "response": find(body, RESPONSE), "crop": find(body, CROP),
             "scale_words": [(p, i) for p in SCALE_WORDS for i in range(len(body)) if body.startswith(p, i)],
             "provinces": sorted(prov), "n_provinces": len(prov), "central": bool(set(prov) & CENTRAL)}
        r["nationwide"] = bool(r["scale_words"]) or r["n_provinces"] >= 3
        rows.append(r)
    return rows

def sea_strat(years, ser, N=10000):
    years = sorted(y for y in years if all(y + l in ser for l in c.WIN))
    lags = list(c.WIN)
    if not years: return 0, {}, {}
    comp = {l: float(np.mean([ser[y + l] for y in years])) for l in lags}
    rng = np.random.default_rng(20261208)
    need = collections.Counter(y // 100 for y in years)
    acc = np.zeros((N, len(lags)))
    for cy, n in need.items():
        pool = [z for z in range(max(698, cy * 100), min(1467, cy * 100 + 99) + 1) if all(z + l in ser for l in lags)]
        M = np.array([[ser[z + l] for l in lags] for z in pool])
        idx = np.argsort(rng.random((N, len(pool))), axis=1)[:, :n]
        acc += M[idx].sum(axis=1)
    rnd = acc / len(years); mu = rnd.mean(axis=0)
    p = {l: float(((np.abs(rnd[:, i] - mu[i]) >= abs(comp[l] - mu[i])).sum() + 1) / (N + 1)) for i, l in enumerate(lags)}
    return len(years), comp, p

if __name__ == "__main__":
    rows = tag_entries()
    with open(f"{P}/step9b/famine_tags.jsonl", "w") as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
    # checks before analysis
    cnt = collections.Counter()
    for r in rows:
        for g in ("cause", "response", "crop"):
            for t in r[g]: cnt[f"{g}:{t}"] += 1
        cnt["nationwide"] += r["nationwide"]; cnt["central"] += r["central"]; cnt["in_both_runs"] += r["in_both_runs"]
    print("entries", len(rows), "unique ids", len({r['entry_id'] for r in rows}))
    print(sorted(cnt.items()))
    print("n_provinces distribution", sorted(collections.Counter(r["n_provinces"] for r in rows).items()))
    raw, hp = c.load_d18o()
    sets = {
        "drought": {r["year_structural"] for r in rows if "drought" in r["cause"]},
        "rain_flood": {r["year_structural"] for r in rows if "rain_flood" in r["cause"]},
        "cold": {r["year_structural"] for r in rows if "cold" in r["cause"]},
        "wind_storm": {r["year_structural"] for r in rows if "wind_storm" in r["cause"]},
        "drought_not_rain": {r["year_structural"] for r in rows if "drought" in r["cause"] and "rain_flood" not in r["cause"]},
        "nationwide": {r["year_structural"] for r in rows if r["nationwide"]},
        "no_cause_tag": {r["year_structural"] for r in rows if not r["cause"]},
    }
    out = {"tagger": VERSION, "results": {}}
    for nm, ys in sets.items():
        n, comp, p = sea_strat(ys, hp)
        out["results"][nm] = {"n_years": n, "years": sorted(ys), "composite": comp, "p": p}
        print(f"{nm:17} n={n:3} " + " ".join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l] < 0.05 else ' '}" for l in c.WIN))
    json.dump(out, open(f"{P}/step9b/sea_by_cause.json", "w"), indent=1)

# v0.1b: cause tags from the compiler's headline only (text before the first source bracket),
# because long bodies mix months and years (e.g. 去年 kyonen "last year").
def headline(body):
    for i, ch in enumerate(body):
        if ch in "(（": return body[:i]
    return body
