import sys, json
sys.path.insert(0, "/mnt/project-files/pilot/code")
from grounding import check
E = {e["entry_id"]: e for e in map(json.loads, open("/mnt/project-files/pilot/step4/entries.jsonl"))}
e = E["fujikawa1912_f065_天平七年"]; b, t, y = e["body_verbatim"], e["input_text"], e["year_structural"]
k = [x for x in E.values() if x["scroll"] == "kikin" and "續日本紀" in x["body_verbatim"]][3]
cases = [
 ("exact full body", {"wypis_verbatim": b, "rok_zachodni": 735, "terminy": [{"termin_verbatim": "豌豆瘡", "pozycja": "w_wypisie"}, {"termin_verbatim": "痘瘡", "pozycja": "w_rozdziale"}]}, e, True),
 ("exact sub-span + gloss", {"wypis_verbatim": "天下患豌豆瘡", "terminy": [{"termin_verbatim": "豌豆瘡", "glosa": "裳瘡", "pozycja": "w_wypisie"}]}, e, True),
 ("source in zrodlo", {"zrodlo_cytowane": "續日本紀", "rok_nengo_verbatim": "天平七年"}, e, True),
 ("ogashima exact", {"wypis_verbatim": k["body_verbatim"][:12], "rok_zachodni": k["year_structural"]}, k, True),
 ("SHOULD FAIL kyujitai->shinjitai 續->続", {"zrodlo_cytowane": "続日本紀"}, e, False),
 ("SHOULD FAIL source glued into wypis", {"wypis_verbatim": "續日本紀自夏至冬"}, e, False),
 ("SHOULD FAIL year off by one", {"wypis_verbatim": b, "rok_zachodni": 736}, e, False),
 ("SHOULD FAIL stitched two places", {"wypis_verbatim": "自夏至冬俗曰裳瘡"}, e, False),
 ("SHOULD FAIL header term as w_wypisie", {"wypis_verbatim": b, "terminy": [{"termin_verbatim": "痘瘡", "pozycja": "w_wypisie"}]}, e, False),
 ("SHOULD FAIL label copied as excerpt", {"wypis_verbatim": "年次: 天平七年"}, e, False),
]
ok = True
for name, rec, ent, expect_pass in cases:
    iss = check(rec, ent["body_verbatim"], ent["input_text"], ent["year_structural"])
    res = (not iss) == expect_pass; ok &= res
    print("PASS" if res else "WRONG", "|", name, "|", [(i["field"], i["subs"]) for i in iss])
print("ALL OK" if ok else "CHECKER BROKEN")
