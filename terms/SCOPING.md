# Terms study — step 1: disease-neutral sampling pools (scoping)

2026-12-07. Goal: count the sources' own disease/pestilence terms over 698–1467 without letting a compiler's diagnosis decide which entries enter the sample.

Confidence tags: **[verified]** = checked today against NDL Lab API / downloaded text; **[lit]** = from general literature, not checked here; **[hyp]** = hypothesis.

## Why the Fujikawa disease chapters cannot be the pool
Each chapter (痘瘡, 麻疹, 赤痢 …) holds only entries Fujikawa assigned to that disease. Counting terms inside them measures his nosology, not the sources.

## Pools found

### A. Compilers' general pestilence lists (not disease-sorted, but still a compiler filter)
| Pool | NDL PID | Location | Status |
|---|---|---|---|
| Ogashima 1893/94, 第七巻 疫癘之部 (pestilence scroll), 68 pp. | 770752 | frames 275–308; pre-1467 part ≈ frames 275–286 (寛正/文明 on fr 286) | **[verified]** exists (NDL TOC + OCR), already downloaded in pilot/raw. ≈290 source citations to 1467 (rough count of bracketed sources) |
| Fujikawa 1912, 疫病 → 年表 (general epidemic table), pp. 8–58 | 833367 | frames 18–42; to 1467 ≈ frames 19–35 | **[verified]** exists, already downloaded. Lists epidemics of all kinds; diagnosed ones carry cross-refs like 〔痘瘡ノ條下ヲ見ヨ〕 ("see under smallpox") |

Bias left: both keep only what the compiler judged to be "pestilence" (疫). Individual illnesses, 咳病 of the court, etc. may be excluded. Advantage: two independent Meiji compilers, so their overlap measures compiler selection directly.

### B. Chronicles themselves (truly disease-neutral pool)
Kokushi taikei, 経済雑誌社 edition (1901 and 続 1905), all **[verified]** today: NDL Lab metadata + fulltext zip returns HTTP 200; Shoku Nihongi and Hyakurenshō downloaded and searched.

| Period | Chronicle | PID | Note |
|---|---|---|---|
| 697–791 | 続日本紀 Shoku Nihongi | 991092 | ≈5,300 entry markers (○/〇) |
| 792–858 | 日本後紀 + 続日本後紀 + 文徳実録 | 991093 | Nihon kōki survives only partly **[lit]** |
| 792–833 gap filler | 日本逸史 (Edo reconstruction) + 扶桑略記 | 991096 | |
| 858–887 | 日本三代実録 | 991094 | |
| to 1036 | 日本紀略 | 991095 | repeats Rikkokushi before 887 → dedup |
| 935–1153 (fragmentary) | 本朝世紀 | 991098 | |
| 968–1259 | 百錬抄 Hyakurenshō (books 1–3 lost) | 991104 | ≈5,500 entry markers |
| 1180–1266 | 吾妻鏡 Azuma kagami | 991111, 991112 | Kamakura-centred |
| 1259–1467 | 続史愚抄 (18th-c. compilation) | 991108, 991109 | general chronicle, not disease-sorted |
| 1333–1467 | 後鑑 (19th-c. compilation) | 991113, 991114 | shogunal chronicle |
| (category) | 類聚国史 (9th-c. thematic; has a 疾疫 section **[lit, unverified]**) | 950692 | contemporary category, useful as its own comparison |

First string counts (raw OCR, no normalization), Shoku Nihongi / Hyakurenshō: 疫 88/62, 疾疫 11/9, 疫疾 1/12, 疫癘 4/1, 疫病 2/2, 疱瘡 0/18, 赤斑瘡 0/7, 瘡 11/61, 痢 0/4, 病 78/283, 疾 73/142, 死 152/248. Terms clearly shift between periods.

Problems with B **[verified on sample pages]**: OCR reading order is scrambled in places; editorial headnotes (校注) are mixed into the main text and must be filtered by box position; chronicles overlap (needs dedup); later layers rest on Edo compilations (続史愚抄, 後鑑), which are a different kind of filter (completeness of the compiler, not diagnosis).

### Not used now
- Shiryōhensanjo databases (Dai Nihon shiryō, kokiroku): best for checking, but host not on the network allowlist; would need Adam to add it.
- 日本気象史料綜覧 (1943, NDL 1784231) turned up in search: documentary weather source, possibly useful later on the climate side.

## Recommendation [Claude]
Pool B as the primary sample, built period by period, starting with layer 1 (Rikkokushi, 698–887: PIDs 991092, 991093, 991094). Pool A (both compilers) used as the comparison: which chronicle entries with illness terms did Ogashima/Fujikawa keep or drop. That directly answers the selection-bias question. Denominator = all chronicle entries per year. Method: deterministic string matching on verbatim OCR; LLM only to propose new candidate terms from contexts, human-confirmed. Cost: no LLM spend for counting; maybe <1 USD for candidate proposals.
