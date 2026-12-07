"""Reconstruct table rows of the Fujikawa 1912 smallpox chronology (PID 833367) from NDL OCR line boxes.
No text normalisation anywhere: contenttext is copied byte-for-byte; box ids are kept for provenance.
Vertical writing: one printed table row = one x-band; reading order = decreasing x.
Thresholds were read off frames 65-67 and are documented assumptions (v0.1)."""
import json, re, sys

VERSION = "fujikawa_rows v0.1"
Y_PROSE_MAX = 1000          # prose lines start at y~935-960; table cells start >=1030
BANDS = [("era", 1020, 1270), ("koki", 1340, 1520), ("ce", 1600, 1790), ("src", 1840, 1900)]
MARGIN_X = (650, 3450)      # running heads and page numbers sit outside this x range
ROW_TOL = 32                # max |x - anchor x| for a cell to belong to an era anchor
HEADER_RE = re.compile(r"〔(年次|紀元|西暦|備考)〕")

def col(b):
    for name, lo, hi in BANDS:
        if lo <= b["ymin"] < hi:
            return name
    return "rem"

def load(unz, f):
    boxes = json.load(open(f"{unz}/833367_{f:07d}.json"))
    seen, out, dups = set(), [], []
    for b in boxes:   # NDL JSON contains exact duplicate boxes (same text + coords); drop, but log
        k = (b["contenttext"], b["xmin"], b["ymin"], b["xmax"], b["ymax"])
        (dups if k in seen else out).append(b); seen.add(k)
    return out, [d["id"] for d in dups]

def run(unz, frames):
    rows, log, state, prev = [], [], "prose", None
    for f in frames:
        end_x = -1
        boxes, dups = load(unz, f)
        if dups: log.append(f"frame {f}: dropped duplicate boxes {dups}")
        boxes = [b for b in boxes if MARGIN_X[0] <= b["xmin"] <= MARGIN_X[1]]
        boxes.sort(key=lambda b: (-b["xmin"], b["ymin"]))
        for b in boxes:
            t = b["contenttext"]
            if HEADER_RE.fullmatch(t):
                if state == "prose": log.append(f"frame {f}: TABLE START at box {b['id']} {t}")
                state = "table"; continue
            if state != "table":
                continue
            if b["ymin"] < Y_PROSE_MAX and len(t) > 3:
                log.append(f"frame {f}: TABLE END at box {b['id']} (prose line starts y={int(b['ymin'])}): {t[:20]}")
                state = "after"; end_x = b["xmin"]; continue
            if re.fullmatch(r".{1,4}時代", t) and col(b) == "koki":
                rows.append({"frame": f, "period_header": t, "box": b["id"]}); continue
            if col(b) == "era":
                prev = {"frame": f, "x": b["xmin"], "era": t, "koki": [], "ce": [], "src": [], "rem": [], "box_ids": [b["id"]], "flags": []}
                rows.append(prev); continue
        # second pass: assign cells to nearest era anchor on this frame
        anchors = [r for r in rows if r.get("frame") == f and "era" in r]
        if state == "after" and not anchors and prev is None:
            continue
        for b in boxes:
            if state == "prose" or col(b) == "era" or HEADER_RE.fullmatch(b["contenttext"]): continue
            if b["ymin"] < Y_PROSE_MAX: continue
            if b["xmin"] <= end_x: continue   # after the table-end line on this frame
            if re.fullmatch(r".{1,4}時代", b["contenttext"]): continue
            near = min(anchors, key=lambda r: abs(r["x"] - b["xmin"]), default=None)
            if near and abs(near["x"] - b["xmin"]) <= ROW_TOL:
                tgt = near; c = col(b)
            else:
                # continuation line: belongs to the closest row to its RIGHT (higher x), possibly previous frame
                right = [r for r in rows if "era" in r and (r["frame"] < f or r["x"] > b["xmin"])]
                if not right: continue
                tgt = right[-1] if all(r["frame"] < f for r in right) else min([r for r in right if r["frame"] == f], key=lambda r: r["x"] - b["xmin"])
                c = "rem"; tgt["flags"].append(f"continuation box {f}:{b['id']}")
            tgt[c].append(b["contenttext"]); tgt["box_ids"].append(b["id"])
    return rows, log

DIG = {c: i for i, c in enumerate("〇一二三四五六七八九")}
def kanji_digits(cells):
    """Positional kanji numerals like 一三九五 -> 1395; None if any char is not a digit (no repair)."""
    t = "".join(cells)
    return int("".join(str(DIG[c]) for c in t)) if t and all(c in DIG for c in t) else None

def check_dates(r):
    k, c = kanji_digits(r["koki"]), kanji_digits(r["ce"])
    r["koki_int"], r["ce_int"] = k, c
    if k is None: r["flags"].append("koki unparsable")
    if c is None: r["flags"].append("ce unparsable")
    if k is not None and c is not None and k - 660 != c:
        r["flags"].append(f"DATE MISMATCH koki-660={k-660} vs ce={c}")

if __name__ == "__main__":
    unz, out = sys.argv[1], sys.argv[2]
    rows, log = run(unz, [65, 66, 67])
    print("\n".join(log))
    with open(out, "w") as fh:
        for r in rows:
            r["parser_version"] = VERSION
            if "era" in r: check_dates(r)
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
