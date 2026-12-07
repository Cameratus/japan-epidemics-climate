# Disease terms in the chronicles, 698–1259 — first pass (2026-12-07, overnight)

## TL;DR
- **Selection bias is real and measurable.** In layer 1 (698–887) the chronicles have pestilence words in 94 years; Ogashima and Fujikawa each list 64 years, and only 49 overlap. **24 years have collective "event" reports that neither compiler lists** (e.g. 838: "five provinces in Kyushu … half died").
- **Ogashima and Fujikawa are not independent** for layer 1: 61 of 64 years are shared. Both also carry a likely **doublet** (699 = 703, same days and provinces).
- **Terms drift, and so does the way the state responded**: 給藥 (giving medicine) is 8th c. only; 賑給 (relief) peaks 750–799; 讀經/大祓 (sutra reading, great purification) dominate 900–1049. 皰瘡 → 疱瘡 spelling shift; 咳病 only 900–949; 天行 only 860s–870s.
- **Climate (exploratory)**: 疫-family entry rates correlate weakly with the *previous* year's δ18O (ρ = +0.13, p ≈ 0.03), like famine (ρ = +0.11, p ≈ 0.02); 瘡-family (eruptive) terms do not (ρ = +0.04); earthquakes (negative control) do not. This is the pattern PROJECT.md predicted, but the test is post hoc and uncorrected for ~30 tests. Treat as a lead, not a result.
- **The pool gets thin after 1036**: Hyakurenshō has ~400 entries per 50 years in 1050–1150 and is an abridgement. Rates across the change of chronicle are not comparable. Decision needed (below).

Everything model-free: no API money spent. Confidence tags: [verified] checked in text/data today; [lit] general literature, unchecked; [hyp] hypothesis.

## 1. Pool and method
- Pool ("spine", one chronicle per period so nothing is counted twice): 698–791 続日本紀 *Shoku Nihongi*; 792–857 日本後紀/続日本後紀/文徳実録; 858–887 日本三代実録 *Sandai jitsuroku*; 888–1036 日本紀略 後篇 *Nihon kiryaku*; 1037–1259 百錬抄 *Hyakurenshō*. All Kokushi taikei 1901, NDL Lab OCR. 27,599 dated entries.
- Entry = item between ○/〇 markers (Nihon kōki: 」/』). Editorial headnotes removed by position. Kunten-only columns removed.
- Dating: layer 1 by heading rules (anchors checked: 735/737 疫瘡, 853 疱瘡, 872 咳逆病 all in the right year [verified]); layer 2 by a best-path method over all year headings (checked against known epidemic years 915, 947, 974, 993–995, 998, 1020, 1025, 1077, 1175, 1256 [lit]: all land in the right year). Era table checked against 112 era/year pairs in Ogashima and Fujikawa: 112 agree, 3 disagree (all OCR digit errors in Fujikawa).
- Counting: an entry "has" a term if the exact string occurs. No character normalization: 皰瘡 and 疱瘡 are different terms.
- Known gaps: Nihon kōki lost books (800–803, 816–832); some entries carry a 2–3 year range where a heading was missed (flag `year_sure=false`); OCR loses characters (e.g. 698 越後國疫 was read as 越後國首くん).

## 2. What the compilers dropped (layer 1)
| | years |
|---|---|
| chronicle years with 疫-family words | 94 |
| Ogashima 疫癘之部 years | 64 |
| Fujikawa 疫病年表 years | 64 |
| Ogashima ∩ Fujikawa | 61 |
| chronicle "event" years in neither compiler | 24 |

Examples of omitted event reports (verbatim OCR, transliteration, translation):
- 838, 続日本後紀: 頻年遭疫。死亡者半 — *hinnen eki ni au, shibōsha nakaba* — "for years in a row they suffered pestilence; half died" (Chikuzen, Chikugo, Hizen, Bungo …).
- 879, 三代実録, Kazusa governor: 頃年疫。百姓多死 (OCR 顕年穴疫) — *keinen eki, hyakushō ōku shisu* — "in recent years pestilence; many commoners died".
- 865, 出雲 Izumo: 疫癘數發。稼穡不登 — *ekirei shibashiba hassu, kashoku minorazu* — "pestilence broke out repeatedly; the harvests failed".
Many other chronicle hits are forecasts (天行 *tengyō*, "a pestilence is due", from the Yin-yang Bureau), rituals, or retrospective mentions. They are tagged (forecast / ritual / welfare / personal / event) by fixed cue words, not by a model.

Compiler-only years: 822–832 (lost Nihon kōki books, the compilers used other sources) and 699/705/712/726/756/794/809/860. **699 [hyp, strong]**: both compilers give 文武三年 (699) "三月戊寅 信濃上野疫 … 五月丙午 相模疫" from 類聚國史; Shoku Nihongi has the same days and provinces under 大寶三年 (703). Probably one event counted twice.

## 3. How the terms change (entries per 1,000, 50-year bins; full table in step6/rate_per_1000_by_bin.csv)
| term | 700–49 | 750–99 | 800–49 | 850–99 | 900–49 | 950–99 | 1000–49 | 1150–99 | 1200–49 |
|---|---|---|---|---|---|---|---|---|---|
| 疫 *eki* pestilence | 18.9 | 13.8 | 16.7 | 15.7 | 7.7 | 5.0 | 8.7 | 1.0 | 0.8 |
| 疾疫 *shitsueki* | 0.5 | 2.2 | 2.2 | 2.1 | 3.8 | 3.7 | 6.1 | 0 | 0.4 |
| 疫癘 *ekirei* | 1.1 | 0.7 | 3.0 | 3.3 | 2.4 | 0.2 | 0.3 | 0 | 0 |
| 飢疫 *kieki* famine-pestilence | 1.1 | 1.5 | 2.6 | 1.7 | 0 | 0 | 0 | 0 | 0 |
| 皰瘡 *hōsō* (皮 radical) | 0 | 0 | 0 | 0.4 | 1.9 | 1.1 | 1.0 | 0 | 0 |
| 疱瘡 *hōsō* (疒 radical) | 0 | 0 | 0 | 0.8 | 0.5 | 0.4 | 0.3 | 4.8 | 2.5 |
| 赤斑瘡 *akamogasa* [reading lit] | 0 | 0 | 0 | 0 | 0 | 0.2 | 0 | 0 | 0.4 |
| 咳病 *gaibyō* cough-disease | 0 | 0 | 0 | 0 | 2.4 | 0 | 0 | 0 | 0 |
| 給藥 giving medicine | 6.3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 賑給 relief | 5.8 | 38.7 | 17.4 | 9.9 | 3.8 | 2.2 | 2.8 | 0 | 2.9 |
| 讀經 sutra reading | 1.6 | 1.5 | 9.3 | 6.0 | 33.5 | 39.2 | 35.6 | 14.3 | 13.8 |
Entries per bin: 1910, 2687, 2703, 4857, 2091, 4588, 3910, 1049, 2385 (1050–1149 has only 402 + 461: omitted).

Warning [verified]: in the overlap years 968–1036, Hyakurenshō has 358 entries against Nihon kiryaku's 7,126, a 疫 rate three times higher, and almost no ritual words. So the jump after 1036 is partly the change of chronicle, not the disease vocabulary. Only compare within one chronicle.

Sources name and gloss their own terms, e.g. 947 (Nihon kiryaku): 去延喜十五年有此瘡。世俗號曰皰瘡 — *sanuru Engi jūgo-nen kono kasa ari. sezoku gōshite hōsō to iu* — "in Engi 15 [915] there was this sore-disease; people commonly call it hōsō". 998: 疱瘡 / 稻目瘡 *inamegasa* / 赤斑瘡 *akamogasa* appear side by side [dating by parser; readings lit].

Candidate new terms (no model, all n-grams with a 疒-radical character): step3/candidate_ngrams_radical104.csv. Strong ones: 疹疾 (12×), 灾疫, 兵疫, 旱疫, 疫死, 寢疾, 痼疾, 篤疾, 癈疾 (welfare formula). Need a kanbun reader to confirm.

## 4. Climate, first pass (exploratory)
Annual share of entries with the term vs high-passed Nakatsuka 2020 δ18O (NOAA 28832), years with ≥20 dated entries (286 years, 698–1259), Spearman ρ, p from permutations within quarter-centuries. Higher δ18O is read as a drier summer [lit, Nakatsuka 2020].
| series | ρ, δ18O of previous year | p |
|---|---|---|
| 疫-family entries | +0.13 | 0.026 |
| any disease "event" entry | +0.11 | 0.049 |
| famine 飢/饑 (positive control) | +0.11 | 0.020 |
| 瘡-family (eruptive) | +0.04 | 0.33 |
| earthquake 地震/地動 (negative control) | −0.05 | 0.33 |
Same year and following year: nothing. Layer 2 alone (888–1259): nothing for famine either. In layer 1 alone the earthquake control was also "significant" (ρ = −0.18), so layer 1 alone is not trustworthy. Annual shares are compositional (a year full of earthquakes has a lower share of everything else).

## 5. Files
terms/step2 entries per chronicle; terms/step3 layer-1 counts, KWIC, candidate n-grams; terms/step4 compiler parses; terms/step5 layer-1 climate; terms/step6 full-spine counts, comparison, tags, climate. Code in terms/code. Decisions in terms/DECISIONS.md.
