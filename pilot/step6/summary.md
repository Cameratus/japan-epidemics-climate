# Step 6 — three models, prompt C JP-EPI-EXT v0.1, same 20 entries (2026-12-07)

Models: deepseek/deepseek-v4.1-flash-1017, anthropic/claude-haiku-5.5 (default reasoning), qwen/qwen3.8-max-0902
(reasoning effort "low": with default effort it used ~15k reasoning tokens and ~6 min per entry, 0.095 USD/entry).
temperature 0, max_tokens 16000. Input = entries.jsonl input_text (structural labels + 本文). Files: C_*.jsonl, detail.md, comparison.json.

| | Haiku 5.5 | DeepSeek v4.1 flash | Qwen 3.8 max (low) |
|---|---|---|---|
| JSON parse errors | 0 (after re-run of 2 truncated at 4k tokens) | 0 | 3 ("extra data") |
| records from 20 entries | 24 | 19 | 17 |
| verbatim fields not found in input (grounding) | **0** | 2 | 3 |
| character changes inside wypis_verbatim | 0 | 0 | 0 |
| source field "corrected" (級日本後紀 → adds 續日本後紀) | no | yes | yes |
| year = structural year (kōki−660) | 13/14 | 18/19 | 13/13 |
| splits one table entry into several records (violates JEDNOSTKA) | yes (837: 5 records) | no | no |
| drops entries prompt says to keep when in doubt | yes (763, 1361) | no | partly |
| earthquake entries extracted (prompt C asks for disease!) | 1/7 | 7/7 | 1/7 |
| cost for 20 entries, USD | 0.029 | 0.086 | 0.265 |
| mean seconds per entry | 12 | 38 | 36 |

Findings:
1. No model silently changed characters inside the excerpt. The only character-level departures are in zrodlo_cytowane:
   DeepSeek and Qwen added the corrected title 續日本後紀 next to the OCR form 級日本後紀 and joined titles with 、/・/；.
2. Prompt C is the wrong instrument for the controls: it asks for disease events, so Haiku/Qwen correctly return nothing
   for earthquakes; DeepSeek ignores the instruction and extracts anyway (rule-following problem, not a virtue).
3. Input-format bug (ours): for Fujikawa the source title and the excerpt are glued in 本文 (續日本紀自夏至冬…),
   so two models put the title inside wypis_verbatim. And one DeepSeek wypis copied our structural labels
   (紀年: … 皇紀: …) – it passes grounding only because the checker compares with the whole input_text.
   Fix: separate 出典 from 本文 in the input; ground wypis against 本文 only.
