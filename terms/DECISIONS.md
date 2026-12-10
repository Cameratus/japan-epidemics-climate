# Terms study — decision log

- 2026-12-07 Adam: do a nosology-agnostic study of the sources' own disease terms over time, then compare with climate; avoid Fujikawa-driven selection bias.
- 2026-12-07 Claude (step 1): scoping of disease-neutral pools in terms/SCOPING.md. Ogashima 疫癘之部 verified to exist (PID 770752 fr 275–308). Kokushi taikei chronicles verified downloadable via NDL Lab. Awaiting Adam's pick of pool before bulk work.
- 2026-12-07 ~14:00 UTC Adam went to sleep (~9–10 h); coordinator: proceed with the most defensible pool, model-free only, log every choice, leave hard-to-reverse choices for the morning.
- Claude: primary pool = chronicle full text (Kokushi taikei 1901, NDL Lab OCR), starting with layer 1 (続日本紀 991092; 日本後紀/続日本後紀/文徳実録 991093; 三代実録 991094). Compiler lists (Ogashima 疫癘之部, Fujikawa 疫病年表) used only as comparison. Reversible.
- Claude: segmentation (code/segment.py): reading order from NDL boxes; headnotes = boxes entirely above the main text block (per-frame threshold); kunten-only columns (>50% kana) dropped from the matching stream. Verbatim characters kept.
- Claude: entries split at ○/〇 (Nihon kōki also 」/』, which that edition uses as item separators). Dating (code/entries.py): book headers 起…盡, era headings, bare N年+season headings, sexagenary-year check, 改…爲ERA元年. Glyph variants (寶/寳/賓…) used ONLY for detecting headings. Entries in blocks between missed headings get year..year_hi (year_sure=false). Era table to 889 from Claude's knowledge: to be checked against an authoritative table.
- Claude: term counting = ENTRIES containing a verbatim string (seed list v0.1 in code/term_counts.py; groups are reading aids, not a nosology). No normalization; variant glyphs are separate terms.
- Claude: candidate discovery without a model: all n-grams containing a sickness-radical character (U+7592–U+7675) — step3/candidate_ngrams_radical104.csv. Needs human confirmation.
- Claude: record-type tags (forecast/ritual/welfare/personal/event) by deterministic cue lists (code/record_types.py) — reading aid; only 'event' goes to climate tests.
- Claude: Ogashima 疫癘之部 parsed with a copy of the pilot parser (code/ogashima_eki.py: era cluster may carry a date tail). Fujikawa 疫病年表 parsed by heading regex (code/fujikawa_ekibyo.py). Pilot code/outputs untouched.
- Claude: layer 2 added: Nihon kiryaku 後篇 (991095 fr 395–602) and Hyakurenshō (991104 fr 7–180), dated by entries2.py v0.2 (best monotone path over year-heading candidates). v0.2 was worse than v0.1 on Shoku Nihongi (±1-year shifts), so layer 1 keeps v0.1.
- Claude: era table extended to 1260; validated against 112 era/year pairs from Ogashima and Fujikawa (3 disagreements = Fujikawa OCR digits).
- Claude: spine (code/spine.py) = one chronicle per period, to avoid double counting.
- Claude: climate test lag −1 looked at because famine showed it: post hoc; ~30 tests uncorrected. Exploratory only.
- OPEN for Adam: how to extend the pool after 1036 (Hyakurenshō is thin and abridged).
- 2026-12-08 Adam: go with NDL chronicles (A) AND try diaries (B). Card closed on his words.
- Claude: B access: container cannot reach wwwap.hi.u-tokyo.ac.jp; the built-in browser on Adam's Mac can. Direct calls to the site's search API return 403, so only the normal search UI, at human pace. Terms (faq/db.html): academic use only; no modification/redistribution of search results without permission; cite the DB. => raw hit lists stay in /mnt/project-files/terms/shiryo (gitignored); only derived counts go to git.
- Claude: DB text uses partly modern glyphs (e.g. 読経, not 讀經) → B terms must be searched in the DB's own forms; glyph-variant comparisons only within NDL pool.
- Claude: kokiroku denominators per 25 yr collected (terms/shiryo/denominators_kokiroku.json). Very uneven (1000–1024: 34 days; 1100–1124: 8,922).
- 2026-12-08 Adam: goal is NOT proving smallpox; goal = what the sources say about epidemics vs independent climate + an epidemic series with original terms and source attribution (for philological critique and term history). LLM context step = tagging, with a Japanologist collaborator.

## 2026-12-08 — B: diary yearly counts saved
- terms/shiryo/kokiroku_yearly_counts.json: per-western-year counts of diary day-records for 24 terms (derived counts only; raw hits not kept, per DB terms).
- Era→year conversion done with an era-start table 889–1492; post-1470 eras skipped; table for 1260–1467 to be validated against compiler pairs.
- 時行 flagged as frequently non-disease; not used as a disease series without KWIC check.

## 2026-12-08 — A: post-1036 NDL chronicles + step 7
- Segmented and dated 扶桑略記 (991096 fr 284–422), 本朝世紀 (991098 fr 6–499), 吾妻鏡 (991111/991112), 続史愚抄 (991108/991109), 後鑑 (991113/991114) with entries2 v0.2; era table extended to 1492 incl. both courts (explicit era end years 1331–1392).
- Dating v0.3 (runhead_fix.py): DP year kept if within ±1 of the page running-head year, else running-head year (year_sure=False). DP agreed with running heads (±1) for 99.6% (吾妻鏡 I), 99.8% (続史愚抄 I), 98.9% (後鑑 II), but only 35–40% for 本朝世紀/扶桑略記 (fragmentary texts) -> those rely on running heads.
- 後鑑 split by day headings too (no ○ separators).
- Seed list v0.2 adds terms found by radical n-gram discovery: 三日病, 赤班瘡/班瘡 (班 variant of 斑, kept separate), 痢病, 頓病, 病事, 天下病, 世間病, 病流行, 疫死, 疫饑, 病死.
- Spine v0.2 = v0.1 + 続史愚抄 1260–1467 (Edo-period compilation from court records: secondary for that period!). Other volumes are parallel sources.
- Output step7/epidemic_series_v0.2.csv = per-hit table (year, source, PID, frame, terms, tags, KWIC). ndl_url column follows the dl.ndl.go.jp/pid/<PID>/1/<frame> pattern; NOT verified from the container (domain blocked).
- Second climate series: Wang et al. 2018 GRL (doi 10.1029/2018GL080725), East Asia Apr–Sep temperature, multidecadal, NOAA eastasia2018temp.txt.
- climate7: all tests null (annual, wet/dry extremes, multidecadal), controls also null. Earlier 698–1259 rate result (ρ≈+0.13) does not replicate on binary event years 700–1467.

## 2026-12-08 — deliverables round 2
- Terminology analysis: terms/TERMINOLOGY.md (kanji, timeline, genre, false positives, open questions; confidence [S]/[L]/[H]). Claude Docs dropped at Adam's request (permission prompts).
- Deck (23 slides, all commentary on slides): https://claude.ai/artifact/U6MrahnfPzyQrfD8UTRhjR ; source files in terms/deck_round2/.

## 2026-12-08 (later) — DB improvements + per-term climate (Adam: "Please do")
- Added Ruijū kokushi bk 173 疾疫 (PID 950692 fr 546–554), own parser code/ruiju.py (topical work; fuzzy era match for OCR). 122 entries 702–872.
- Seed v0.3: kana words (もがさ/モガサ, あかもがさ, しはぶき, えやみ, わらはやみ, はしか…; only 7 hits: ハシカ 6, モガサ 1) and mass-mortality phrases (死者多, 死者衆, 頓死者, 死骸滿路, 死亡不少) as 'mortality' group counted as events.
- Fusō ryakki extended to fr 433 (to 1094). Fujikawa years: era text preferred over OCR'd CE (fixes 1217→1227, 1353→1362).
- Remaining compiler-only gaps: era-change chronologies (一代要記, 皇年代記) not in pool; Chūyūki diary misses to recheck; Fusō 1044 OCR garbled (孩歿殊蹙 = 疾疫殊盛).
- Per-term climate (code/climate_terms.py → step7/climate_terms.json): 12 terms × 6 tests = 72; 4 at p<0.05 (≈ chance), 2 survive BH-FDR (瘡 and 赤斑瘡 vs 31-y δ18O, r≈−0.4/−0.5) but vanish after linear detrending (r −0.01/−0.04): shared long-term trend, not a climate effect.
- Deck v2 with SVG figures (code/make_figs.py, make_figs2.py, svg.py); PNG copies in terms/figs/.

## 2026-12-08 (afternoon Tokyo) — era chronologies and the compiler-only years
- Added 日本逸史 Nihon isshi (991096 fr 11–232, pid tag 991096i, 792–833) to step7.
- New source type: era chronologies 一代要記 (改定史籍集覧1, NDL 3431168 fr 165–366), 皇代記 (群書類従2, NDL 1879433 fr 82–112), 皇年代畧記 (same, fr 113–149).
  Era-change reasons parsed with code/era_change.py v0.2, then **hand-adjudicated** in code/era_chron_v01.py -> step8/era_chron_illness_v0.1.csv (75 records, 35 secure years 901–1379).
  Kōnendai ryakki is a table; OCR mixes its columns -> several years flagged year_sure=False and excluded from series.
- Compiler-only years (60 in v0.2) classified by hand: step8/compiler_only_status_v0.1.csv (A recovered 14, B dating 3, C rule tags 9, D retrospective 4, E vocabulary 3, F other sources 20, G diary misses 6, H parse 1).
  B–E (19) are in texts we hold -> target for the LLM reading pass.
- Series v0.3 comparison: code/compare8.py -> step8/compare_698_1467_v0.3.json (compiler-only 60 -> 46). Climate: code/climate8.py -> step8/climate8.json.
  Era-change-for-illness years: same-year δ18O -0.22‰, p=0.07 (one of many tests; not significant). Union v0.3: null.
- Deck: meanings now inside figures (slides 15/18 per Adam); new slides 13 'erachron', 14 'misses'.
- Not yet: 帝王編年記, 栄花物語 (kana), late local chronicles (年代記抄節, 南方紀傳, 大乘院年代記, 立川寺年代記), Chūyūki/Entairyaku diary recheck.
- OpenRouter key missing after container restart: LLM tagging waits for re-upload.

## 2026-12-08 — multidecadal dig + first LLM reading pass
- Slide 25 follow-up (code/multidec_dig.py, step9/): 800–1100 anti-phase epidemics vs δ18O r=−0.24 (phase-surrogate p=0.40); epidemics vs documentation density r=+0.61; partial r given density +0.07 -> mostly documentation. Kinds per 50 y (code/epi_kinds.py v0.2): famine+epidemic entries 750–899 and after 1400.
- Diary denominators (shiryo/denominators_kokiroku.json) judged unusable (1000–1024 = 34 day-records); must be re-collected per year before any diary-only test.
- LLM tagging: Claude Haiku 5.5 via OpenRouter, prompt prompts/JP-EPI-TAG_v0.1.md, code/tag_llm.py (run A T=0, run B T=0.7, max_tokens 2500 after 21% truncation at 900), code/tag_merge.py keeps fields where A=B.
  1,072 passages; kind agreement 94%, grounded 98.5%; cost 1.33 USD (ledger 9.525 -> 10.854).
- Series v0.4 (code/series10.py): llm_outbreak 203 years, llm_severe 130, union_v0.4 283. Climate (code/climate10.py -> step10/climate10.json): all null.
- Reading table: step10/tagged_passages_v0.1.csv (passage, agreed kind, verbatim evidence, model gloss).

## 2026-12-08 — closing the pilot (Adam: "zamykamy"; do slides 30 and 33; packages for Kuba, Yoichi, Tim + Martin)
- Diary denominators recollected in 5-year bins via the normal UI in Adam's Mac browser: shiryo/denominators_kokiroku_5y.json (116 bins, 85,992 day-records; counts only). Old 25-y file superseded.
- Chūyūki check: DB holds 2 / 21 / 0 Chūyūki day-records for 1119 / 1127 / 1134 -> compiler citations not checkable in this DB (coverage, not a search miss).
- Step 11 diary-only climate test (code/climate11.py -> step11/climate11.json): 46 bins >= 500 day-records. All outbreak words rho +0.04 (p 0.84); sore words rho -0.34 (p 0.02) but -0.18 after detrending, carried by 1205-09 and 1440-44; famine control null; ~24 tests. Verdict: null.
- Severity-graded series already tested in step 10 (llm_severe): null. Not redone.
- Step 12 disease-history readings (code/disease_history.py -> step12/disease_history.json): pox-sore recurrence shortening is diary-driven (chronicles alone lengthen); season peak months 3-6 (reporting months); famine coupling weak; extent shifts provinces -> realm (genre); deaths-mentioned share falls 42% -> 6% (style); children: no usable evidence.
- Figures: code/make_figs6.py (f_diary, f_recur, f_season).
- Packages: deliver/kuba/PROJECT_KNOWLEDGE.md (+ tagged passages); three decks (sources in deliver/decks/, built by assemble.py from round-2 slides + new ones):
  Kuba https://claude.ai/artifact/7Ns4oAW3XsGLuxqiqpv8h1 (17), Yoichi https://claude.ai/artifact/5rXqjVgwYfT7eC2MJUTXmR (38), Tim+Martin https://claude.ai/artifact/LeUneoz1kLnDMCLWAdjK9f (16). All private until Adam shares.
- Japanese landscape survey (other thread): terms/JAPANESE_LANDSCAPE.md; summarised on 'landscape' slide and in PROJECT_KNOWLEDGE.md §5.
- 2026-12-08 Fujiki follow-up (coordinator request): five Fujiki-only years checked (code/fujiki_check5.py -> fujiki/check5_v0.1.json). All in texts we hold: 957 = LLM tag error (飢渴疫病 tagged personal); 961, 1044, 1132, 1225 = dating shifts of 1-2 y in Fusō ryakki / Hyakurenshō / Azuma kagami (1044, 1132, 1225 already in our era-chronology set, which the Fujiki comparison omitted). Shifts also create spurious years 960, 1042, 1130-31, 1224. Jaccard 0.48 -> 0.52 with era chron + fixes. 29 of 69 ours-only years lie within 2 y of an unmatched Fujiki year -> dating at +-1-2 y is the main remaining error [H]. Corrections NOT yet applied to series files (v0.5 to do).
- Fujiki slide added to all three decks; TL;DR card 2 and landscape slide updated; PROJECT_KNOWLEDGE.md §0/§5 updated.

## 2026-12-08 — Tim+Martin deck radically simplified (Adam's request)
- 17 -> 10 slides, one idea per slide; removed p-values, Jaccard, proxy names, chronicle titles ("annals"), kanji only with meanings.
- Simplified figures (4-category kinds %, 3-row recurrence). Fixed overclaiming title ("Most mentions are not outbreak reports" -> "Many mentions...").
- Published to artifact LeUneoz1kLnDMCLWAdjK9f; sources terms/deliver/decks/tm (tm2.py, tm2figs.py).

## 2026-12-08 — Smallpox block for Tim+Martin (Adam's request)
- Six slides replace the single smallpox slide: vocabulary figure, annal quotes, the 737 order (2), medieval pox list c. 1040, diagnosis (smallpox vs measles vs aDNA). Notes in step13/RUIJU_FUSENSHO_737.md.

## 2026-12-08 — Yoichi/Honjō (insider) deck: smallpox block
- Adam: insider deck (Yoichi, Honjō) vs outsider deck (Tim+Martin). Added 5 slides after 'smallpox' (verbatim OCR passages, 737 order x2, 皰瘡事 list, hypothesis with verified citations), retitled smallpox slide, 赤班瘡 earliest = 737 in sores table, new question row in next_y. Kuba package left unchanged (already sent). Builder: deliver/decks/yoichi/ypox.py.

## 2026-12-08 — Report for Prof. Honjō (English draft, for Adam's review)
- 7-page PDF (DOCUMENT style): purpose, why not the catalogues, how the record was built (texts, OCR, dating, words, model classification, weaknesses), what it shows on sources, smallpox/measles (737 order, 皰瘡事 list), climate in brief, the database, eight questions. Japanese translation after Adam approves.
- Shareable table: deliver/honjo/japan_epidemic_passages_698-1467_v0.1.{csv,xlsx} + README (chronicles only, no diary-DB material; known_issue_checked column with 10 hand-checked errors). code/share_export.py.
- 2026-12-08 v2.0 of Honjō report (Adam): first person singular; explicit division of labour (Adam: questions, sources, procedure, decisions, checks, interpretation; Claude: code, downloads, segmentation, dating, searches, LLM classification run, comparisons, figures, first draft). Section 8 (questions) removed for now. Section 4 now has 4 figures (responses/deaths by century = new resp.svg; kinds; Fujiki; chronicle vs diary words). 8 pages.
- 2026-12-08 Japanese translation of v2.0 (build_ja.py, です・ます; figures keep English labels, captions in Japanese; source quotes with 大意 = Claude's trial translation).

## 2026-12-09 — Kuba Sypiański's feedback: cross-family tagging + second OCR witness (Adam: "do 1 and 2"; correction app parked for a future Japanologist)
- Task 1 (code/tag_xfam.py, same prompt JP-EPI-TAG v0.1, T=0, same windows and grounding check): Gemini 3.7 Flash 1048/1072, Kimi K2.5 389, DeepSeek V4.1 Flash 350, Qwen 3.7 Plus 257 (runs stopped at the OpenRouter key limit; partial runs = earliest passages, 698–~960). Eval code/xfam_eval.py -> step14/xfam_eval_v0.1.json.
  Kind agreement with Haiku A: DeepSeek 96.9%, Gemini 91.0% (k 0.88), Qwen 89.5%, Kimi 79.2% (k 0.73); Haiku A vs B 94.1% (k 0.92). Where Haiku agreed with itself, Gemini disagrees on 6.2% (main: outbreak_now <-> rite_or_prayer for "rite performed because of pestilence" = category-definition issue). Verbatim evidence holds in all families (97.4–99.8%). Severity least stable (60–86%), deaths most stable (97–99%).
- Spend: real key usage 11.19 -> 18.93 USD (ledger undercounts; killed in-flight calls and reasoning tokens of Qwen/DeepSeek cost more than estimated). 0.98 USD left on the key (expires 2026-12-14). Lesson: watch /api/v1/key during runs, reasoning off for tagging, never kill/restart runs.
- Task 2: dl.ndl.go.jp blocked in cloud and in the device VM; page images fetched in the built-in browser on Adam's Mac, 209 target lines (20 frames: 8 with known errors, 12 rich in disease terms/era headers) cropped by NDL line boxes into 13 tiles (code/ocr_pick.py, ocr_layout.py, ocr_crops.py; step15/tiles, step15/lines). Lines taller than 900 px downscaled.
  Witnesses: PaddleOCR PP-OCRv6 small via onnxocr 4.0.0 (code/ocr_paddle.py v0.2, 60 px pad), Tesseract 5.5.5 jpn_vert psm 5 (ocr_tess.py v0.2), Qwen 3.7 Plus vision, prompt JP-OCR-VIS v0.1, reasoning off (ocr_vision.py; 0.02 USD). Compare: ocr_compare.py, ocr_keyterms.py -> step15/ocr_compare_v0.1.*, keyterms_v0.1.json.
  Median CER vs NDL (CJK only): Qwen-VL 4%, Paddle 8%, Tesseract 53%. Key terms vs Paddle=Qwen reference: NDL 95/99 疫, 22/22 瘡, 23/25 疾; Tesseract 23/99 疫, 0/22 瘡 (unusable). Era strings: NDL 49/62 (8 glyph variants 暦/曆 寛/寬 寳/寶; real misreads 夫向=大同, 仁壽 lost, 保保=長保, 嘉路=嘉禄, 東安=康安, 實德=寶德 x3).
  Visually confirmed NDL losses of 疫: Fusō 1044 (孩歿殊蹙 = 疾疫殊盛), Ruijū 812 (三年正月己丑遣使賑給京中疫病百姓, garbled), Ruijū 862 (攘尖疲 = 攘灾疫), 疫癘 -> 疫攘 (991094 fr70). Reference wrong too: 康安 read 張安 by both Paddle and Qwen; 寶德 read 安德; 長承 read 長水/長永. Qwen-VL silently normalises glyphs (万->萬) -> unfit as text of record; fit as flagger.
  Also found: 950692-00119 (864 加賀出雲兩國疾疫) has 疾|疫 split across NDL lines -> no disease term -> not in the 1,072 (segmentation, not OCR).

## 2026-12-09 (later) — Honjō Fusako's source categories (tagging scheme v0.2) and pox close reading (Adam: "Yes, please do it")
- Honjō replied to the report and sent an English excerpt of her paper (http://hdl.handle.net/2433/250098): Type A emergency relief (date ≈ outbreak), Type B post-hoc relief/tax exemption (date uncertain, illness maybe one cause), forecast rites (first 758, routine from 796), vague 天下 entries; reporting system decays from the early–mid 9th c.
- Scheme prompts/JP-EPI-TAG_v0.2.md (two-part: outbreak yes/implied/no + record type incl. Honjō A/B/forecast; extent realm_vague; severity dropped). NOT run through a model (key nearly empty; coordinator: don't spend Kuba's key).
- Applied (a) by rules: code/honjo_tags.py -> step16/honjo_tags_v0.1.jsonl (all 1,072); per-century series code/honjo_series.py -> step16/honjo_series_v0.1.json. Type A years: 700s 32, 800s 17, 900s 2, then ~0. First forecast-only year = 758 (= Honjō), cluster 842–886. (b) by hand: Claude read all 242 pox-word passages (KWIC, code/pox_kwic.py; tags step16/pox_hand_batch1-4.txt -> code/pox_hand.py -> step16/pox_handtags_v0.1.jsonl, summary pox_hand_summary_v0.1.json). 175 pox; 18 single sores/wounds; 3 idioms; 6 noise; 40 瘡病/瘡疾 fever-pattern or ambiguous.
- 瘡病 = OCR of 瘧病 (intermittent fever): verified on the scan for 3 passages (991108 fr214, fr297; 991095 fr568; images step16/check_nue/). All 40 瘡病 hits are NOT pox: the earlier "瘡病" term counts belong to fevers.
- Ruijū kokushi pox copies re-dated by hand (layer-1 years 740/751/785/850 -> 735–737, 790, 853).
- Deck: 4 slides added to https://claude.ai/artifact/GyQo5c2RzserqYnHbywZKX (honjo, honjo_fig, pox_close, pox_words).

## 2026-12-10 — Round 3: v0.2 tagging (3 models), second OCR on pox lines, talk deck + report
- Tagging v0.2 (prompt JP-EPI-TAG v0.2, Honjō categories) run on all 1,072 passages by Claude Haiku 5.5, DeepSeek V4.1 Flash (reasoning none) and Gemini 3.7 Flash (default reasoning; 'none' gives HTTP 400). Cost ≈ 0.32 + 0.18 + 3.98 USD. Files step17/tags_v02_*.jsonl; eval code/v02_eval.py -> step17/v02_eval_v0.1.json; DeepSeek∩Gemini per-century record types step17/consensus_by_century_v0.1.json.
- Agreement with Claude's close reading of 242 pox passages (outbreak κ): Gemini 0.96, DeepSeek 0.89, Haiku 0.69. Haiku over-tags report and Type B. Type B is the least stable category for all models. Rule adopted: keep tags where two families agree.
- Consensus Type A years: 700s 35, 800s 20, 900s 2, later 0; Type B peaks 800s (16); forecasts 800s (22). Confirms Honjō's decay of the reporting system.
- Second OCR (step18): 370 lines with pox/fever glyphs from 174 frames, images via built-in browser on Adam's Mac (code/ocr2_pick.py, ocr2_compare.py; tiles mapped by capture order, not mask matching). NDL has 瘡病 in 40 lines; Paddle reads 瘧病 in 21, Qwen in 13, both in 8. Scan check of 12 lines: all 瘧, including lines where all three machines read 瘡 (step18/syobyo_montage_12lines.png). Decision: never trust machine consensus on 瘡/瘧; scan or context decides; 瘡病 is not counted as pox.
- Framing (Adam, 2026-12-09): main result = pox terminology without retrospective diagnosis; climate null secondary. Literature anchors: Newfield, Duggan & Poinar 2022 (JRA), Mühlemann et al. 2020, Düx et al. 2020; Japanese side Hamano 2004, Fujiki chronology, Honjō 2022/2023.
- Deliverables: talk deck https://claude.ai/artifact/F1k4UjN2aRYL1rq5FgQsm3 (sources deliver/decks/talk1211/build.py) and 8-page report deliver/report1210/Pox_without_diagnosis_report_2026-12-10.pdf (make_report.py).

## 2026-12-10 round 4 (Adam 06:51/06:53 via coordinator): finish what can be done without a Japanologist
- Corpus v0.3 (code/corpus_v03.py -> step19/): 1,075 passages; 52 logged corrections (40 瘡病->瘧病, 13 scan-verified + 27 inferred; 6 dating fixes; Fusō 1044 text fix; 3 passages restored from Ruijū kokushi; 3 forced outbreak tags). Outbreak precedence: hand > forced > majority of 3 models. Series v0.5 = 233 chronicle outbreak years to 1467 (+46 / −16 vs v0.4). Meigetsuki = diary layer (1225, 1227, 1230, 1235); Nichiren = testimony, not counted.
- Other diseases per term family (code/families_v03.py -> step19/families_v0.1.json). Fever 瘧, 霍亂, 頓病: personal only, 0 outbreaks.
- "Society without plague" framed critically: Carolingian benchmark ~32 epidemics c.750–950 (Newfield 2010 PhD, McGill), Irish annals (Grace 2018, PRIA 118C). Japan's high 8th–9th c. frequency = state reporting (Honjō).
- No new model calls this round. Not done: full second OCR of all pages (IIIF images only via Adam's browser, screen by screen); kana texts; climate tests not yet re-run on v0.5.
- Deck updated in place (pipeline, others, rhythm, japanologist slides; 'data' slide removed). Report v0.2 (11 pp.), same path.
- 2026-12-10 (Adam: "Pkt 1 ... czemu tego nie sprawdzić"): climate re-run on v0.5 (code/climate19.py, step20/climate19.json, 68 tests, BH): null; 2 FDR hits (red, flux, multidecadal) = single-period artefacts. Famine->epidemic: same-year co-occurrence strong (49% vs 26%, Ogashima famine years), no t+1 lag; weakens without co-mention passages (famine19b.py). Interpreted as joint crisis reporting (Honjō Type B), causality undecidable. Kana kept as plan (no pilot). Deck climate slide replaced; clean deck PDF talk1211/Pox_without_diagnosis_talk_2026-12-11.pdf.
