"""Merge segmented rows into entries.jsonl (pilot scope 698-1467). No text normalisation.
input_text is exactly what the extractor model will receive; grounding is checked against it."""
import json, sys
P = "/mnt/project-files/pilot"
SEG_VERSION = "build_entries v0.3"
LO, HI = 698, 1467
SCOPE_FRAMES = {"kikin": range(15, 30), "jishin": range(327, 376)}  # frames where kōki years cross 1467 (step 4 profiling)

def layer(y):
    if y is None: return "unknown"
    return 1 if y < 887 else 2 if y < 1185 else 3

out = []
# Fujikawa smallpox table
for l in open(f"{P}/step3/fujikawa_rows_v0.1.jsonl"):
    r = json.loads(l)
    if "era" not in r: continue
    ce = (r["koki_int"] - 660) if r.get("koki_int") else r.get("ce_int")
    if ce is None or not (LO <= ce <= HI):
        if not (ce is None and r["frame"] <= 66): continue
    body = "".join(r["rem"])          # excerpt / remark column only
    src = "".join(r["src"])           # source column (典拠) kept apart
    input_text = "\n".join([f"章: 痘瘡", f"年次: {r['era']}", f"紀元: {''.join(r['koki'])}", f"西暦: {''.join(r['ce'])}", f"出典: {src}", f"本文: {body}"])
    out.append({"entry_id": f"fujikawa1912_f{r['frame']:03d}_{r['era']}", "compilation": "fujikawa_1912", "scroll": None,
                "chapter_verbatim": "痘瘡", "frames": [r["frame"]], "era_verbatim": r["era"], "koki_verbatim": "".join(r["koki"]),
                "ce_verbatim": "".join(r["ce"]), "date_verbatim": None, "body_verbatim": body, "source_verbatim": src, "input_text": input_text,
                "year_structural": ce, "layer": layer(ce), "seg_flags": [x for x in r["flags"]], "box_ids": r["box_ids"],
                "segmenter": r["parser_version"] + " / " + SEG_VERSION})
# Ogashima scrolls
for scroll, title in (("kikin", "飢饉之部"), ("jishin", "地震之部")):
    for l in open(f"{P}/step4/ogashima_{scroll}.jsonl"):
        e = json.loads(l)
        if e["frame"] not in SCOPE_FRAMES[scroll]: continue
        ce = e["ce_from_koki"]
        if ce is not None and not (LO <= ce <= HI): continue
        if not e["entry_text"]: continue  # empty bodies are logged separately (segmentation errors)
        date = e["date_verbatim"] or ""
        if e["solar_date_verbatim"]: date += f" / 陽曆 {e['solar_date_verbatim']}"
        input_text = "\n".join([f"章: {title}", f"紀年: {e['era_verbatim'] or ''}", f"皇紀: {e['koki_verbatim'] or ''}", f"月日: {date}", f"本文: {e['entry_text']}"])
        out.append({"entry_id": e["entry_id"], "compilation": "ogashima_1894", "scroll": scroll, "chapter_verbatim": title,
                    "frames": sorted({b["frame"] for b in e["body_boxes"]} | {e["frame"]}), "era_verbatim": e["era_verbatim"],
                    "koki_verbatim": e["koki_verbatim"], "ce_verbatim": None, "date_verbatim": date or None,
                    "body_verbatim": e["entry_text"], "input_text": input_text, "year_structural": ce, "layer": layer(ce),
                    "seg_flags": e["flags"] + (["era inherited from previous entry"] if e["era_inherited"] else []),
                    "has_compiler_note": e["has_compiler_note"], "box_ids": [b["id"] for b in e["body_boxes"]],
                    "segmenter": e["parser_version"] + " / " + SEG_VERSION})
with open(f"{P}/step4/entries.jsonl", "w") as fh:
    for e in out: fh.write(json.dumps(e, ensure_ascii=False) + "\n")
print(len(out))
