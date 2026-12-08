# Fujiki chronology vs our epidemic series, 901–1467 (v0.1, 2026-12-08)

Source: 藤木久志編『日本中世気象災害史年表稿』 *Nihon chūsei kishō saigaishi nenpyō kō* ("Draft chronology of meteorological disasters in medieval Japan"). Edited by Fujiki Hisashi. PDF from the Shiryōhensanjo website (cmdjm-body.pdf), uploaded by Adam. The PDF was made with InDesign on 2022-11-02 and has 427 pages.
Code:
- terms/code/fujiki_parse.py: table extraction along the PDF's rule lines.
- terms/code/fujiki_compare.py.

Outputs:
- fujiki_rows_v0.1.csv: all rows.
- fujiki_epi_rows_v0.1.csv: epidemic-term rows, 901–1467.
- compare_fujiki_v0.1.json.

Both CSVs are kept out of git until the reuse terms are checked.

## Parse check
- **13,578 rows**, 901–1650 (Gregorian codes). 0 rows lost across page breaks. 1 row has empty text.
- Rows per century: 900s 1,006 · 1000s 975 · 1100s 1,394 · 1200s 1,864 · 1300s 1,394 · **1400s 3,665** · 1500s 2,617 · 1600s 662. Density rises steeply in the 15th c. (Daijōin diaries, regional chronicles).
- Columns: era+year, month, intercalary flag, day, Gregorian date code, region, record text, original source (原出典), edition cited (掲載書誌).
- 589 glyphs could not be mapped to Unicode by the PDF library. They are kept as `(cid:7661)` etc. (3 codes cover 588 of them). We have not resolved them, because guessing the characters would be normalisation.
- One Gregorian code typo: 明応9 has 1500718 for 15000718. It is fixed in the analysis and flagged `greg_fix`. One era typo: 健保 for 建保, also flagged.
- Year used for comparison = era start + era year − 1, as in our series. The Gregorian code puts late-lunar-year rows into the next year. 0 era names before 1492 were left unmatched.

## Epidemic rows
- Variant list used for matching (old and new glyph forms side by side; the stored text is not changed):
  疫 癘 瘡 疱 皰 痘 疹 咳 痢 瘧 霍乱/霍亂 時気/時氣 天行 + kana もがさ はしか しはぶき えやみ わらはやみ ("strict").
  "Broad" adds 病, 疾病, 流行, 死者多, 頓死 and similar.
- 901–1467: **1,058 strict rows**, falling in **247 years**. Broad: 1,356 rows.
- **Fujiki is not a verbatim source table throughout.**
  - About 13% of rows (134 of the strict rows) contain hiragana. These are modern Japanese paraphrases or headnotes taken from compilations (e.g. 975 「天皇、疱瘡を病み奉幣」, "the emperor fell ill with smallpox; offerings made"), not the source wording.
  - These paraphrases peak in the 1200s (47 rows).
  - The 掲載書誌 column shows the edition used. For early rows that is often 日本震災凶饉攷 *Nihon shinsai kyōkikō* ("Study of earthquakes, disasters and famines in Japan") or 大日本史料 *Dai Nihon shiryō*.
- Fujiki includes **individual illnesses**: 68 strict rows have personal cues (an emperor's or shōgun's 疱瘡, 痢病, 瘧病; deaths 薨 from smallpox).

## Year overlap, 901–1467 (strict Fujiki years = 247)

| Our / compiler set | years | in both | only Fujiki | only this set | Jaccard |
|---|---|---|---|---|---|
| Ours: chronicle term hits | 132 | 99 | 148 | 33 | 0.35 |
| Ours: LLM-tagged outbreak years | 122 | 101 | 146 | 21 | 0.38 |
| Ours: LLM severe | 82 | 73 | 174 | 9 | 0.29 |
| Ours: diary database years | 107 | 78 | 169 | 29 | 0.28 |
| **Ours: chronicles ∪ diaries** | 217 | 150 | 97 | 67 | **0.48** |
| Fujikawa 1912 | 131 | 116 | 131 | 15 | 0.44 |
| Ogashima 1894 | 89 | 81 | 166 | 8 | 0.32 |

Per century (number of years with any epidemic record):

| century | ours ∪ | Fujiki strict | Fujikawa | Ogashima |
|---|---|---|---|---|
| 900s | 38 | 39 | 27 | 26 |
| 1000s | 42 | 31 | 22 | 22 |
| 1100s | 37 | 43 | 19 | 11 |
| 1200s | 33 | 50 | 20 | 6 |
| 1300s | 39 | 51 | 26 | 8 |
| 1400s (to 1467) | 28 | 33 | 17 | 16 |

## What the differences are (first reading)

1. **Fujiki-only years (97).** Their sources:
   - Era chronologies (皇年代私記, 皇代記, 皇年代略記, 一代要記).
   - **Nichiren's letters (日蓮聖人遺文, 11 rows).** This is a source class we have not used at all.
   - Diaries outside our database query (園太暦, 花園天皇宸記, 玉葉, 明月記, 師守記, 中右記).
   - Regional chronicles (立川寺年代記, 常楽記).

   34 rows come from **chronicles that are in our pool**. Reading them shows three different causes:
   - **Retrospective mentions** dated to the record date, not the event year. Examples: 910 「依去八年旱、九年疫災」 ("because of the drought of year 8 and the epidemic disaster of year 9"); 916 「依去年疱瘡之災」 ("because of last year's smallpox disaster"). Fujiki counts the year of writing; we should count the event year.
   - **Individual cases**: emperor or shōgun illnesses, deaths of ministers from smallpox. We count only collective events.
   - **Genuine misses on our side to check**: 957 (疫病), 961 (疫疾, 扶桑略記), 1044 (疫疾尤盛、死骸満道路 "epidemic at its height, corpses fill the roads", 百錬抄), 1132 (疾疫発起, 百錬抄), 1225 (天下疫気流布, 吾妻鏡). Possible causes: our dating, OCR or the spine choice. **To check in the terms pipeline.**
2. **Our-only years (67).** Mostly 10th–12th c. These are years where our chronicle or diary hits have no Fujiki row (e.g. 918–922, 997, 1019, 1040–42). Possible reasons:
   - Fujiki's selection favours weather-linked items.
   - Our hits include ritual or forecast passages that are not outbreaks.

   Needs a row-level read (planned for the Japanologist stage).
3. **Shape over time.** Fujiki has more epidemic years than any compiler in the 1100s–1300s, where Fujikawa and especially Ogashima thin out. Our union is close to Fujiki in the 900s and 1300s but lower in the 1200s, where Fujiki draws on Azuma kagami, Meigetsuki and Nichiren. **The thinning of the 12th–13th c. in the compilers is a compiler artefact, not a drop in epidemics.** This is our strongest result so far that is independent of our own pipeline. [H, until the misses in point 1 are resolved]

## Caveats
- The strict variant list includes 瘡 and 咳, which can be individual. The broad list includes 病, which is noisy. Results for the broad list are in the JSON.
- Fujiki's coverage is uneven by design: it is a disaster chronology, and 15th-c. Nara diaries dominate.
- No row-level adjudication yet. All numbers are year presence, not severity.
