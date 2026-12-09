# JP-EPI-TAG v0.2 — tagging scheme (2026-12-09)

Changes from v0.1, after Kuba Sypiański's review (cross-family test) and Prof. Honjō Fusako's source-critical categories
(English excerpt of her paper, sent to Adam 2026-12-09; paper at http://hdl.handle.net/2433/250098; categories credited to her).

v0.2 separates two questions that v0.1 merged into one "kind":
1. OUTBREAK: does the passage attest illness among many people at or near the entry's date?
   "yes" | "implied" (a rite or measure is said to be held BECAUSE OF current illness, e.g. 依疾疫, 爲疫癘, 以天下疫病) | "no" | "unclear".
2. RECORD TYPE (what the state or writer does), one or more of:
   - "A_emergency": Honjō Type A. Immediate relief on detection: food (賑給, shinkyū), physicians (遣醫), medicine (給醫藥, 給藥, 湯藥).
     The record date approximates the outbreak date.
   - "B_posthoc": Honjō Type B. After-the-fact relief or tax exemption (免調庸, 免租, 免出擧, 免除, 復). Outbreak date uncertain; illness may be
     only one cause of the distress.
   - "rite": sutra reading, offerings, purification, prayers, era change.
   - "forecast": measures against an illness predicted by divination (占, 卜, 陰陽寮, 可有疫氣, 三合, 未然). Honjō: first 758, routine from 796;
     such records say nothing about real outbreaks.
   - "report": a plain statement that illness occurred (国言疫, 是年天下疫), no measure.
   - "personal": named individuals.
   - "not_disease".
3. EXTENT: "named_places" | "capital" | "realm_vague" (天下 with no named province: Honjō warns these give only a tenuous view of scope) |
   "persons" | "unclear".
Other keys as v0.1 (verbatim evidence strings, disease_words, deaths, cited_source, gloss). Severity dropped (unstable across model families).

Applied on 2026-12-09 WITHOUT an API run (no budget): (a) structural rules in code over all 1,072 passages
(code/honjo_tags.py), (b) close reading of every pox-word mention by Claude in the working session (step16/pox_handtags_v0.1.jsonl).
