"""Grounding checks against the EXACT text the model received. No normalisation of either side.
wypis_verbatim must be a contiguous substring of 本文 (body). Other verbatim fields: substring of the full input_text.
Numbers: rok_zachodni must equal the structural year (kōki-660) when both exist; numerals inside verbatim strings
are covered by the substring test (zero tolerance)."""
import difflib

def _subs(s, text):
    if not text: return [(s, "")]
    sm = difflib.SequenceMatcher(None, text, s, autojunk=False)
    m = max(sm.get_matching_blocks(), key=lambda b: b.size)
    lo = max(0, m.a - m.b - 5); window = text[lo: lo + len(s) + 10]
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, window, s, autojunk=False).get_opcodes():
        if tag == "replace": out.append((s[j1:j2], window[i1:i2]))
        elif tag == "insert": out.append((s[j1:j2], ""))
    return out[:6]

def verbatim_items(rec):
    items = []
    if isinstance(rec.get("wypis_verbatim"), str) and rec["wypis_verbatim"]: items.append(("wypis_verbatim", rec["wypis_verbatim"], "body"))
    for f in ("zrodlo_cytowane", "rok_nengo_verbatim", "rozdzial_verbatim"):
        if isinstance(rec.get(f), str) and rec[f]: items.append((f, rec[f], "input"))
    for t in rec.get("terminy") or []:
        if isinstance(t, dict):
            where = "body" if t.get("pozycja") == "w_wypisie" else "input"
            if t.get("termin_verbatim"): items.append(("terminy.termin_verbatim", t["termin_verbatim"], where))
            if t.get("glosa"): items.append(("terminy.glosa", t["glosa"], where))
    for m in rec.get("miejsca") or []:
        if isinstance(m, dict) and m.get("nazwa_verbatim"):
            items.append(("miejsca.nazwa_verbatim", m["nazwa_verbatim"], "body" if m.get("zrodlo") == "w_wypisie" else "input"))
    for r in rec.get("reakcja_panstwa") or []:
        if isinstance(r, dict) and r.get("verbatim"): items.append(("reakcja_panstwa.verbatim", r["verbatim"], "body"))
    return items

def check(rec, body, input_text, year_structural=None):
    issues = []
    for field, s, where in verbatim_items(rec):
        text = body if where == "body" else input_text
        if s not in text:
            issues.append({"field": field, "value": s, "against": where, "subs": _subs(s, text)})
    y = rec.get("rok_zachodni")
    if y is not None and year_structural is not None and y != year_structural:
        issues.append({"field": "rok_zachodni", "value": y, "against": "kōki-660", "subs": [(str(y), str(year_structural))]})
    return issues
