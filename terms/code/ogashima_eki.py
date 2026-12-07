"""Segment Ogashima, Nihon saiishi (NDL PID 770752) scrolls into entries from NDL OCR line boxes.
No text normalisation: every contenttext is copied byte-for-byte, box ids kept for provenance.
Layout facts (read off frames 16 and 327, documented assumptions, v0.1):
  vertical writing, reading order = decreasing x; each entry = one column group.
  era band   y < ERA_Y_MAX   : reign/era name (often one box per character) + kōki year in a narrow column ~40px left
  date band  ERA_Y_MAX..1300 : month (famine) or lunar date + solar date pair ~30px apart (earthquakes)
  body       y >= 1300       : headline line, smaller excerpt lines, source tags "(續日本紀)", compiler notes "○按スルニ"."""
import json, re, sys

VERSION = "ogashima_entries v0.2 + eki scroll (terms study)"
SCROLLS = {  # frame ranges from NDL TOC; start_x = x of the scroll title on its first frame (entries are to its left)
    "kikin":  {"frames": range(15, 60),   "title": "飢饉之部", "era_y_max": 1050, "start": (15, 1960)},
    "eki":    {"frames": range(275, 309), "title": "疫癘之部", "era_y_max": 1050, "start": (275, 2034)},
    "jishin": {"frames": range(327, 412), "title": "地震之部", "era_y_max": 1000, "start": (327, 2000)},
}
BODY_Y = 1300
DATE_RE = re.compile(r"^[正一二三四五六七八九十廿卅翌閏]+月(?:[一二三四五六七八九十廿卅朔晦]+日)?$")
DATE_Y_REF = {"kikin": 1070, "eki": 1070, "jishin": 1034}
KOKI_RE = re.compile(r"^[-ー一二三四五六七八九十百千〇年下]+$")   # 下 / leading - : observed OCR misreadings of 千 / 一 (kept verbatim)
OCR_REPAIR = {"-": "一", "ー": "一", "下": "千", "チ": "千", "ニ": "二", "+": "十", "幹": "年", ".": ""}  # observed OCR confusions; numeric field only  # used ONLY for koki_int_repaired, never written back to verbatim fields
D = {c: i for i, c in enumerate("〇一二三四五六七八九")}

def koki_int(s):
    """一千三百六十二年 -> 1362. Returns None if not a clean numeral (no repair of OCR errors)."""
    s = s.rstrip("年")
    if not s or any(c not in "〇一二三四五六七八九十百千" for c in s): return None
    total, cur = 0, 0
    for c in s:
        if c in D: cur = cur * 10 + D[c] if False else D[c]
        else:
            unit = {"十": 10, "百": 100, "千": 1000}[c]
            total += (cur or 1) * unit; cur = 0
    return total + cur

NUMISH = set("〇一二三四五六七八九十百千年-ー下チニ+.")
def classify_era_cluster(txt):
    """koki: mostly numeral-like and contains a thousands/hundreds marker; era: plausible era/reign label; else junk."""
    if txt and sum(c in NUMISH for c in txt) / len(txt) >= 0.6 and any(c in txt for c in "千下チ百"):
        return "koki"
    if "之部" not in txt and re.match(r"^(?:.*天皇[·・]?)?[^\d\s]{2,4}?[元一二三四五六七八九十廿卅]+年.{0,8}$", txt) and not re.match(r"^[一二三四五六七八九十百千〇]+年$", txt):
        return "era"   # eki scroll: era cluster may carry a date tail (e.g. 延曆九年自夏); tail kept verbatim
    if len(txt) >= 3 and (txt.endswith("年") or "天皇" in txt or re.search(r"[元一二三四五六七八九十]年?$", txt)) and "之部" not in txt:
        return "era"
    return "junk"

ERA_RE = re.compile(r"^(?:.*天皇[·・]?)?(.+?)([元一二三四五六七八九十廿卅]+)年?$")
def era_parts(era):
    """('正平','四') -> ('正平', 4). None if not parseable. Verbatim field untouched."""
    if not era: return None
    m = ERA_RE.match(era) or ERA_RE.match(re.match(r"^(.*?[元一二三四五六七八九十廿卅]+年)", era).group(1) if re.match(r"^(.*?[元一二三四五六七八九十廿卅]+年)", era) else era)
    if not m or len(m.group(1)) < 2: return None
    n = m.group(2).replace("元", "一")
    v = koki_int(n) if all(c in "〇一二三四五六七八九十" for c in n) else None
    return (m.group(1), v) if v else None

def fill_from_era_arithmetic(entries, log):
    """Kōki base per era name = kōki - year number, from entries whose kōki parsed WITHOUT repair.
    Conflicting bases are flagged; missing kōki filled from the base (flagged, internal data of the compiler only)."""
    base = {}
    for e in entries:
        p = era_parts(e["era_verbatim"])
        if p and e["koki_int"]:
            base.setdefault(p[0], []).append(e["koki_int"] - p[1])
    good = {}
    for k, v in base.items():
        vals = sorted(set(v))
        if len(v) < 2: continue          # a base needs >=2 independent clean kōki readings
        if len(vals) == 1: good[k] = vals[0]
        else:
            mode = max(vals, key=v.count); good[k] = mode
            log.append(f"era {k}: conflicting koki bases {vals} (mode {mode} used)")
    for e in entries:
        p = era_parts(e["era_verbatim"])
        if not p or p[0] not in good: continue
        expect = good[p[0]] + p[1]
        k = e["koki_int"] or e["koki_int_repaired"]
        if k is None:
            e["koki_from_era_arith"] = expect; e["flags"].append(f"koki from era arithmetic {p[0]}+{p[1]} -> {expect}")
        elif k != expect:
            e["flags"].append(f"KOKI CONFLICT: column {k} vs era arithmetic {expect}")

def load(unz, f):
    boxes = json.load(open(f"{unz}/770752_{f:07d}.json"))
    seen, out, dups = set(), [], []
    for b in boxes:
        k = (b["contenttext"], b["xmin"], b["ymin"], b["xmax"], b["ymax"])
        (dups if k in seen else out).append(b); seen.add(k)
    for b in out:
        b["cx"] = (b["xmin"] + b["xmax"]) / 2; b["frame"] = f
    return out, [d["id"] for d in dups]

def cluster_x(boxes, tol):
    cl = []
    for b in sorted(boxes, key=lambda b: -b["cx"]):
        if cl and abs(cl[-1][-1]["cx"] - b["cx"]) <= tol: cl[-1].append(b)
        else: cl.append([b])
    return cl

def read_column_group(boxes):
    """Reading order inside one entry: group boxes whose x-ranges overlap into columns, right to left; top to bottom inside."""
    cols = []
    for b in sorted(boxes, key=lambda b: -b["xmax"]):
        for c in cols:
            ov = min(c["x1"], b["xmax"]) - max(c["x0"], b["xmin"])
            if ov > 0.5 * min(c["x1"] - c["x0"], b["xmax"] - b["xmin"]):
                c["boxes"].append(b); c["x0"] = min(c["x0"], b["xmin"]); c["x1"] = max(c["x1"], b["xmax"]); break
        else:
            cols.append({"x0": b["xmin"], "x1": b["xmax"], "boxes": [b]})
    cols.sort(key=lambda c: -(c["x0"] + c["x1"]) / 2)
    out = []
    for c in cols: out += sorted(c["boxes"], key=lambda b: (b["ymin"], -b["cx"]))
    return out

def role(t):
    if t.startswith("○"): return "compiler_note"
    if re.fullmatch(r"[\(（].{1,12}[\)）]+(?:[\(（].{1,12}[\)）])*", t) or re.fullmatch(r".{1,8}[\)）]", t): return "source_tag"
    return "text"

def segment(unz, scroll):
    cfg = SCROLLS[scroll]; ERA_Y = cfg["era_y_max"]
    entries, log, era_ctx = [], [], None
    for f in cfg["frames"]:
        boxes, dups = load(unz, f)
        if dups: log.append(f"frame {f}: dropped {len(dups)} duplicate boxes")
        if f == cfg["start"][0]: boxes = [b for b in boxes if b["xmax"] < cfg["start"][1]]
        # running heads: scroll title split into pieces, at page edges
        boxes = [b for b in boxes if not (b["contenttext"] in (cfg["title"], cfg["title"][0], cfg["title"][1:]) and b["ymin"] < BODY_Y)]
        # per-frame vertical calibration: some frames are scanned/printed with the date column higher up.
        # Reference = median ymin of boxes that look like a date ("…月…"), expected ~DATE_Y_REF.
        dy = [b["ymin"] for b in boxes if DATE_RE.match(b["contenttext"])]
        shift = 0
        if len(dy) >= 3:
            med = sorted(dy)[len(dy) // 2]
            if abs(med - DATE_Y_REF[scroll]) > 80: shift = med - DATE_Y_REF[scroll]; log.append(f"frame {f}: layout shift {int(shift)} px")
        era_b = [b for b in boxes if b["ymin"] < ERA_Y + shift]
        date_b = [b for b in boxes if ERA_Y + shift <= b["ymin"] < BODY_Y + shift]
        body_b = [b for b in boxes if b["ymin"] >= BODY_Y + shift]
        # era clusters: name column vs kōki column
        anchors = []
        for c in cluster_x(era_b, 14):
            txt = "".join(b["contenttext"] for b in sorted(c, key=lambda b: b["ymin"]))
            kind = classify_era_cluster(txt)
            if kind == "junk":
                log.append(f"frame {f}: ignored junk era-band cluster {txt!r} ids {[b['id'] for b in c]}"); continue
            anchors.append({"kind": kind, "cx": max(b["cx"] for b in c), "x1": max(b["xmax"] for b in c), "text": txt, "ids": [b["id"] for b in c]})
        dcl = cluster_x(date_b, 14)
        i = 0
        while i < len(dcl):  # pair lunar/solar dates (<=45px apart) into one anchor
            c = dcl[i]; txt = "".join(b["contenttext"] for b in sorted(c, key=lambda b: b["ymin"]))
            a = {"kind": "date", "cx": max(b["cx"] for b in c), "x1": max(b["xmax"] for b in c), "text": txt, "ids": [b["id"] for b in c], "solar": None}
            if scroll == "jishin" and i + 1 < len(dcl) and a["cx"] - max(b["cx"] for b in dcl[i + 1]) <= 45:
                n = dcl[i + 1]; a["solar"] = "".join(b["contenttext"] for b in sorted(n, key=lambda b: b["ymin"])); a["ids"] += [b["id"] for b in n]; i += 1
            anchors.append(a); i += 1
        anchors.sort(key=lambda a: -a["cx"])
        # walk anchors right->left, building entries
        cur = entries[-1] if entries else None
        frame_entries = []
        for a in anchors:
            if a["kind"] == "era":
                era_ctx = {"era_verbatim": a["text"], "koki_verbatim": None, "era_ids": a["ids"], "frame": f}
                cur = new_entry(scroll, f, era_ctx, a["cx"]); cur["anchor_x1"] = a["x1"]; entries.append(cur); frame_entries.append(cur)
            elif a["kind"] == "koki":
                if era_ctx: era_ctx["koki_verbatim"] = a["text"]; era_ctx["koki_ids"] = a["ids"]
                if cur and cur["koki_verbatim"] is None: cur["koki_verbatim"] = a["text"]
            else:  # date
                if cur and cur["date_verbatim"] is None and cur["frame"] == f and abs(cur["anchor_x"] - a["cx"]) < 60:
                    cur["date_verbatim"], cur["solar_date_verbatim"] = a["text"], a.get("solar")
                else:
                    cur = new_entry(scroll, f, era_ctx, a["cx"]); cur["anchor_x1"] = a["x1"]; cur["era_inherited"] = True
                    cur["date_verbatim"], cur["solar_date_verbatim"] = a["text"], a.get("solar")
                    entries.append(cur); frame_entries.append(cur)
        # body boxes -> nearest anchor on their right (same frame), else continuation of last entry of previous frame
        prev_last = [e for e in entries if e["frame"] < f][-1:] if entries else []
        for b in body_b:
            # body box belongs to the closest anchor whose right edge is not left of the box's right edge (15 px slack)
            right = [e for e in frame_entries if e["anchor_x1"] >= b["xmax"] - 15]
            tgt = min(right, key=lambda e: e["anchor_x1"]) if right else (prev_last[0] if prev_last else None)
            if tgt is None: log.append(f"frame {f}: orphan box {b['id']}"); continue
            if not right: tgt["flags"].append(f"continuation from frame {f}")
            tgt["_body"].append(b)
    for e in entries:
        ordered = read_column_group(e.pop("_body"))
        e["body_boxes"] = [{"frame": b["frame"], "id": b["id"], "role": role(b["contenttext"]), "text": b["contenttext"]} for b in ordered]
        e["entry_text"] = "".join(x["text"] for x in e["body_boxes"])
        e["has_compiler_note"] = any(x["role"] == "compiler_note" for x in e["body_boxes"])
        e["koki_int"] = koki_int(e["koki_verbatim"]) if e["koki_verbatim"] else None
        e["koki_int_repaired"] = None
        if e["koki_int"] is None and e["koki_verbatim"]:
            rep = "".join(OCR_REPAIR.get(c, c) for c in e["koki_verbatim"])
            rep = re.sub(r"^一十(?=[一二三四五六七八九]百)", "一千", rep)   # 一十四百… : 十 misread for 千
            e["koki_int_repaired"] = koki_int(rep)
            if e["koki_int_repaired"]: e["flags"].append(f"koki OCR-repaired {e['koki_verbatim']} -> {rep}")
        if not e["entry_text"]: e["flags"].append("empty body")
    fill_from_era_arithmetic(entries, log)
    for e in entries:
        k = e["koki_int"] or e["koki_int_repaired"] or e.get("koki_from_era_arith")
        e["ce_from_koki"] = k - 660 if k else None
        e["year_source"] = "koki_column" if e["koki_int"] else "koki_column_ocr_repaired" if e["koki_int_repaired"] else "era_arithmetic" if e.get("koki_from_era_arith") else None
        if k is None: e["flags"].append("koki missing or unparsable")
    return entries, log

def new_entry(scroll, f, era_ctx, cx):
    return {"compilation": "ogashima_1894", "scroll": scroll, "frame": f, "anchor_x": cx,
            "era_verbatim": era_ctx["era_verbatim"] if era_ctx else None,
            "koki_verbatim": era_ctx.get("koki_verbatim") if era_ctx else None,
            "date_verbatim": None, "solar_date_verbatim": None, "era_inherited": False, "flags": [], "_body": []}

if __name__ == "__main__":
    unz, scroll, out = sys.argv[1], sys.argv[2], sys.argv[3]
    entries, log = segment(unz, scroll)
    print("\n".join(log[:20]), f"\n... {len(log)} log lines" if len(log) > 20 else "")
    with open(out, "w") as fh:
        for n, e in enumerate(entries):
            e["entry_id"] = f"ogashima_{scroll}_{n:04d}"; e["parser_version"] = VERSION
            fh.write(json.dumps(e, ensure_ascii=False) + "\n")
    print(len(entries), "entries")
