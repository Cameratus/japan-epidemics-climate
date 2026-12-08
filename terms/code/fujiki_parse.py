"""Parse Fujiki Hisashi (ed.) 日本中世気象災害史年表稿 PDF (Shiryohensanjo, cmdjm-body.pdf)
into one CSV row per table row. Text kept exactly as extracted; (cid:NNNN) = glyph pdfplumber
could not map to Unicode (kept verbatim, counted in n_cid). Usage:
  python3 -I fujiki_parse.py cmdjm-body.pdf out.csv
"""
import sys, csv, re, pdfplumber

COLS = ["era", "month", "leap", "day", "greg", "region", "text", "orig_source", "edition"]
SET = {"vertical_strategy": "lines", "horizontal_strategy": "lines"}

def clean(c):
    return (c or "").replace("\n", "")

def main(pdf, out):
    rows, cont = [], 0
    with pdfplumber.open(pdf) as p:
        for pi, pg in enumerate(p.pages, start=1):
            for tb in pg.extract_tables(SET):
                for r in tb:
                    r = [clean(c) for c in r] + [""] * (9 - len(r))
                    r = r[:9]
                    if r[0] == "年号":
                        continue
                    if not r[0] and not r[4] and rows:
                        # continuation of a row broken across a page
                        prev = rows[-1]
                        prev["text"] += r[6]; prev["orig_source"] += r[7]; prev["edition"] += r[8]
                        prev["pages"] += f";{pi}"; cont += 1
                        continue
                    d = dict(zip(COLS, r)); d["pages"] = str(pi)
                    rows.append(d)
    for i, d in enumerate(rows, 1):
        d["rid"] = f"FJ{i:05d}"
        m = re.match(r"^(\d{7,8})$", d["greg"])
        d["greg_year"] = int(d["greg"][:-4]) if m else ""
        d["n_cid"] = len(re.findall(r"\(cid:\d+\)", d["text"] + d["orig_source"]))
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["rid"] + COLS + ["greg_year", "pages", "n_cid"])
        w.writeheader(); w.writerows(rows)
    print("rows", len(rows), "page-continuations merged", cont)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
