# Step 8 — run 1 vs run 2 (Haiku 5.5, temperature 0, identical inputs and prompts)

Runs: run1/records.jsonl, run2/records.jsonl (1206 entries each). Full diff: run2/diff_vs_run1.json (code/run_stats.py).

## Per-run totals
| scroll | entries | records r1/r2 | grounded r1/r2 | zero-record entries r1/r2 |
|---|---|---|---|---|
| Fujikawa 痘瘡 | 37 | 11/8 | 9/7 | 27/29 |
| Ogashima 飢饉 | 156 | 230/258 | 198/231 | 5/4 |
| Ogashima 地震 | 1013 | 1011/1007 | 878/869 | 4/6 |

## Entry-level stability (key fields)
425/1206 entries identical; 715 differ in ≥1 key field (werdykt 342, grounded 165, rok 164, terminy 152, wypis 146, dotyczy_ludzi 80, miejsca 62, zasieg 59, n_records 35, miesiac 16).
Temperature 0 does not make Haiku deterministic.

## What matters for climate: set of event-years per scroll
| scroll | year source | years r1 | years r2 | in both | Jaccard |
|---|---|---|---|---|---|
| 飢饉 | model rok_zachodni (grounded records) | 113 | 114 | 98 | 0.760 |
| 飢饉 | structural year (records whose excerpt is grounded) | 142 | 144 | 142 | 0.986 |
| 地震 | model rok_zachodni | 261 | 254 | 239 | 0.866 |
| 地震 | structural year | 286 | 285 | 279 | 0.955 |
| Fujikawa | either | 8 | 7 | 7 | 0.875 |

Main source of instability: the model sets rok_zachodni = null in one run and a year in the other (null years: 飢饉 13/14, 地震 81/101). The grounding checker does not fail on null.

## Conclusion (for decision)
- The year must come from the segmenter (structure of the compilation), not from the model; model year = cross-check only.
- Excerpt presence is fairly stable; verdict fields (werdykt, dotyczy_ludzi) are not and need either majority vote over runs or human review.
- Fujikawa yields ~8 event-years from the model; the source-only rows (27/37) need a structural record created in code.
