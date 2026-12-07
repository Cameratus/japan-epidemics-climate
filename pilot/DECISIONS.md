# Pilot decision log (Fujikawa 1912 smallpox + Ogashima famine/earthquake controls)

All times 2026-12-07 (Berlin). "Adam" = decision by Adam; "Claude" = working choice, reversible.

1. 08:1x Adam: use NDL Lab OCR (lab.ndl.go.jp fulltext) — no own OCR. Pilot limited to Fujikawa's smallpox table (no rows from the general 疫病年表).
2. Adam: network allowlist (lab.ndl.go.jp, www.ncei.noaa.gov, openrouter.ai) added to the personal cloud environment. Remote Control is off in the org.
3. Claude: canonical text = NDL line boxes (JSON); .txt verified identical to box concatenation; exact duplicate boxes dropped and logged.
4. Claude (step 3, approved by Adam): Fujikawa table detected by 左ノ如シ formula + 〔年次〕〔紀元〕〔西暦〕〔備考〕 headers + y-bands; ends at 以上、擧グルトコロハ… . Correction: table runs to 1838 on frame 67 (not 1342).
5. Adam: fix the Ogashima parser before going on (undated entries). v0.2: junk era clusters ignored; kōki OCR repairs in numeric field only, flagged; era arithmetic fills/flags. Undated: famine 15%→2.6%, earthquakes 10%→1.7%. 11 kōki conflicts flagged, unresolved.
6. Adam: OpenRouter dedicated key, 20 USD non-renewable (API says expires 2026-12-14). Claude: in-code cap 5 USD, raised to 10 USD for step 7 (Adam's choice on card).
7. Adam: model test with DeepSeek v4.1 flash, Claude Haiku 5.5, Qwen 3.8 max. Claude: Qwen run with reasoning effort "low" (default = ~6 min and 0.095 USD per entry).
8. Result step 6: no model changed characters inside excerpts; DeepSeek and Qwen "corrected" OCR'd source titles; Haiku 0 grounding failures but drops/splits entries. Prompt C asks for disease → unusable for control scrolls.
9. Adam: full run with Haiku; control scrolls use JP-EPI-EXT-CTL v0.1 (only "CO WYODRĘBNIAĆ" changed); all 1206 entries; two runs.
10. Claude: input format v0.3 — Fujikawa 出典 (source column) separated from 本文 (excerpt); grounding of wypis against 本文 only. Checker validated on 10 known cases (4 must pass, 6 must fail): 10/10.
11. Claude: run 1 restarted after ~100 entries because verifier outputs with trailing text were not parsed and raw D text was not saved (aborted output kept in pilot/run1_aborted_v1parser).
12. Open: Fujikawa rows with empty 本文 (source title only) get no record from the model (it refuses to invent an excerpt). Proposal: structural record in code, marked as such.
13. Adam: project under git, private GitHub remote, automatic commits at key points; raw scans/OCR zips and any key excluded.

- 2026-12-07 13:01 UTC — Adam raised in-code spend cap PILOT_BUDGET_USD from 10 to 12 USD so run 2 can finish (run 1 cost ~5 USD per OpenRouter /key; ledger undercounts ~0.3 USD). Key's own 20 USD limit unchanged. Run 2 resumed at 789/1206.

- 2026-12-07 13:30 UTC — Step 8 done (step8/summary.md). Finding: event-year sets stable only when year comes from structure (Jaccard 0.96–0.99) vs model rok_zachodni (0.76–0.87). Proposal for step 9: use year_structural; model year as cross-check. Awaiting Adam's OK for step 9.

- 2026-12-07 ~14:10 UTC — Step 9 first pass (step9/summary.md, code/climate_sea.py): SEA vs high-passed (31-yr) Nakatsuka 2020 d18O. Positive control (famine) fails; negative control similar. Likely cause: famine scroll dominated by 8th–9th c. per-province relief records. No further analysis without Adam's decision.

- 2026-12-07 ~14:30 UTC — Step 9 variant 2 (Adam's choice): still null. Step 10 report delivered as a slide deck (claude.ai artifact "Japan epidemics & climate — pilot report", https://claude.ai/artifact/UAcUYp8uWdjgfAnR8r5UZa). Recommendation in deck: do not scale; first build a famine control with severity/extent and test against humidity + temperature series. Total spend 9.86 USD.
