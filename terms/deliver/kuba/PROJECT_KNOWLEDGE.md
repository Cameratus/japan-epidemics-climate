# Japanese epidemics and climate, 698–1467: everything the pilot learned

*A briefing for a reader who does not know Japan but knows AI pipelines and philology, and for that reader's own Claude. Written at the close of the pilot, 2026-12-08. Adam Izdebski (HumEco, UMK Toruń) led the pilot; Claude (Anthropic) did the processing.*

**How to use this file.** Give it to your assistant whole. It is meant to be the context for a conversation about method, data and next steps. It states what we did, what we found, what went wrong, and what we would do differently.

**Confidence tags** used throughout:
- **[S]** = checked in the source text or our data during the pilot.
- **[L]** = from the scholarly literature or general knowledge, not re-checked.
- **[H]** = our hypothesis.

---

## 0. TL;DR

1. **Goal.** We are building a *nosology-agnostic, philology-faithful* record of epidemics in Japanese sources from 698 to 1467. Every record keeps:
   - the source's own words, verbatim and never normalised;
   - the source and edition, with page or frame;
   - the date as the source gives it.

   We then compare the record with independent climate proxies. The goal is **not** to prove that a given disease (for example smallpox) was present.
2. **The standard modern catalogues are not neutral** (confirmed independently by Fujiki's 2007 disaster chronology, see §5). Fujikawa Yū (1912) and Ogashima Hatasu (1894) mostly copy each other in the early period: 61 of 64 years are shared in 698–887. Between them they miss 24 years with collective outbreak reports that the chronicles do contain. They also hold at least one doublet (699 = 703). Any database built on them inherits these problems; Hamano 2004 is one such database. **[S]**
3. **Vocabulary follows genre more than disease.** Court chronicles say *eki* 疫, "pestilence". Diaries talk about cough, flux, fever and named sore-diseases. The way the state responded also changes: medicine in the 8th century, relief in the 8th–9th, sutra-reading and rites from the 10th. Spelling shifts are real but small, for example 皰瘡 → 疱瘡 (same reading *hōsō*, different radical). **[S]**
4. **There is no robust climate signal.** We tested Nakatsuka 2020 central-Japan tree-ring δ18O (summer humidity) and Wang 2018 East Asian temperature against several series. Annual, wet/dry-extreme and multidecadal tests are all null, or are artifacts of trend or documentation.
   - The series tested: chronicle-based, diary-based, LLM-tagged, severity-graded, and per-term.
   - **The famine positive control also fails.** At this resolution and with these records, the design cannot detect even the effect it should detect. **[S]**
5. **Most apparent patterns come from documentation.** The "epidemic boom" around 1100 is driven by the diaries, whose coverage peaks then. Shorter gaps between smallpox-like episodes after 1000 also appear only when diaries are added; in chronicles alone the gaps grow longer. **[S]**
6. **The LLM did well on a narrow, checkable task.** We used an LLM (Claude Haiku 5.5) to classify 1,072 passages: outbreak now, retrospective, rite, forecast, personal illness, and so on.
   - Two independent runs agreed on 94% of passages.
   - 98.5% of the evidence strings it quoted were verbatim.
   - The run cost about 1.3 USD.
   - It works because every claim must quote the source and is checked mechanically. **[S]**

---

## 1. The sources, for a non-Japanologist

### 1.1 Genres

| Genre | What it is | Period here | Why it matters for epidemics |
|---|---|---|---|
| **Six National Histories** (六国史 *rikkokushi*) | Official court annals in classical Chinese (*kanbun*): 続日本紀 *Shoku Nihongi*, 日本後紀 *Nihon kōki*, 続日本後紀, 文徳実録, 三代実録 *Sandai jitsuroku* | 697–887 | Provinces report outbreaks to the court, and the court sends medicine or relief. This is the best "administrative" layer. Parts of *Nihon kōki* are lost. |
| **Later chronicles** | 日本紀略 *Nihon kiryaku* (abridged annals), 扶桑略記 *Fusō ryakki* (Buddhist-leaning), 百錬抄 *Hyakurenshō* (abridged, very thin), 本朝世紀 *Honchō seiki* (fragmentary) | 888–1259 | Capital-centred, with more rites. Density changes 20-fold between them. |
| **Warrior-house chronicle** | 吾妻鏡 *Azuma kagami* (Kamakura shogunate) | 1180–1266 | Eastern Japan; includes personal illness of lords. |
| **Edo-period compilations** | 続史愚抄 *Zoku shigushō*, 後鑑 *Nochikagami* (17th–19th c. compilations quoting medieval records) | 1260–1467 | Secondary. They quote diaries and documents, but their selection is an Edo choice. |
| **Court diaries** (古記録 *kokiroku*) | Daily journals of nobles: 小右記, 御堂関白記, 殿暦, 中右記, 明月記, 実隆公記… | c. 900–1470, with gaps | The most uniform genre. Many day-records mention illness. Coverage is very uneven (see §4.3). |
| **Era chronologies** (年代記 *nendaiki*) | Lists of reigns and era names with the reason for each era change: 一代要記, 皇代記, 皇年代畧記 | whole period | Eras were often changed because of epidemics (改元依疾疫). This is a coarse but independent signal. |
| **Modern compilers** | Ogashima 1894 『日本災異志』 (disasters by type); Fujikawa 1912 『日本疾病史』 (diseases by modern name; his smallpox table is a retrospective diagnosis) | — | Used by everyone, including McNeill, Farris and Jannetta. We treat them as objects of critique, not as data. |

### 1.2 Words (meanings only; readings follow standard dictionaries [L])
- **疫** *eki*: pestilence, epidemic (generic). Compounds: 疾疫, 疫癘, 疫病, 疫氣, 飢疫 ("famine and pestilence", one word), 疫死 ("died of pestilence").
- **疱瘡 / 皰瘡** *hōsō*: pox sores. Usually equated with smallpox [L]; the sources gloss it themselves, e.g. 947: "people commonly call it *hōsō*" [S]. Earlier forms: 豌豆瘡 ("pea sores"), 裳瘡/もがさ *mogasa*.
- **赤斑瘡 / 赤疱瘡 / 赤班瘡** *akamogasa*: red-spot sores. Often equated with measles [L]; 麻疹 and 稲目瘡 are also used.
- **咳病** *gaibyō*: cough-disease, possibly influenza-like [H]. **三日病**: "three-day illness" (14th–15th c.).
- **痢 / 赤痢**: flux / bloody flux (dysentery). **瘧** *warawayami*: intermittent fever (malaria-like) [L].
- **天行 / 時行**: "heaven's course / seasonal". Often a *forecast* of pestilence by the Yin-yang Bureau, or non-medical. This is a false-positive trap.
- Response words: 給藥 (give medicine, 8th c.), 賑給 (relief), 讀經 (sutra reading), 大祓 (great purification), 奉幣 (offerings).

### 1.3 Calendar
- Dates are given as era name + year + lunar month + day, often with sexagenary (干支) day or year signs.
- We convert to the Western year by an era table validated against 112 compiler pairs (3 disagreements, all OCR errors in Fujikawa) [S].
- Lunar months run roughly 1 month behind Gregorian; "spring" = months 1–3.
- Japanese year ≠ Western year at the edges (months 11–12 can fall in the next Western year). We use year resolution only.

---

## 2. Data pipeline (what we built)

### 2.1 Text acquisition
- **NDL Digital Collections, NDL Lab full-text API**: `https://lab.ndl.go.jp/dl/api/book/fulltext/<PID>` returns OCR as JSON lines, one per frame, with boxes. Most editions used are the 1901–05 Kokushi taikei (public domain). Key PIDs [S]:
  - 続日本紀 991092
  - 日本後紀 etc. 991093
  - 三代実録 991094
  - 日本紀略 991095
  - 扶桑略記 + 日本逸史 991096
  - 本朝世紀 991098
  - 百錬抄 991104
  - 吾妻鏡 991111/2
  - 続史愚抄 991108/9
  - 後鑑 991113/4
  - 類聚国史 950692
  - 一代要記 3431168
  - 皇代記 / 皇年代畧記 1879433
  - Ogashima 770752
  - Fujikawa 833367
- OCR quality is decent for printed kanbun but loses characters. Examples [S]:
  - 698 越後國疫 read as 越後國首くん.
  - 1044 疾疫殊盛 read as 孩歿殊蹙.
  - Kunten (reading marks) produce kana noise.
- **Shiryōhensanjo (Historiographical Institute, Univ. of Tokyo) kokiroku full-text DB.** Used for the diaries.
  - Access: only through the normal web UI at human pace (its API returns 403; the cloud container is blocked).
  - Terms: academic use; search results must not be redistributed or modified without permission. **We keep only counts, never raw hits.**
  - The DB uses partly modern glyphs.

### 2.2 Segmentation and dating (model-free)
- **Entries** are items between ○/〇 markers (other separators in some editions). Headnotes are removed by page position; kunten-only columns are dropped.
- **Dating, layer 1 (Six Histories):** rule-based on headings.
- **Dating, later texts:** a dynamic-programming "best monotone path" over candidate year headings, then checked against page running heads.
  - Agreement within ±1 year is 99–99.8% for the main texts.
  - It is only 35–40% for fragmentary texts, which then rely on running heads.
  - Years we cannot pin down are flagged `year_sure=false`.
- **Spine**: one chronicle per period, so nothing is counted twice. Rates are **not** comparable across a change of chronicle: in their overlap years *Hyakurenshō* has 358 entries against *Nihon kiryaku*'s 7,126.

### 2.3 Term detection
- An entry "has" a term if the exact string occurs.
- **No normalisation**: 皰瘡 and 疱瘡 are separate terms; glyph variants are used only to detect headings.
- The seed list grew through three routes:
  - n-gram discovery over all strings containing a sickness-radical (疒) character;
  - kana words;
  - mortality phrases.
- Result: about 7,900 term hits and 1,072 passages with an illness word in the chronicles.

### 2.4 LLM tagging (the only model step)
- Model: Claude Haiku 5.5 via OpenRouter. Prompt `JP-EPI-TAG v0.1` (versioned and stored).
- Per passage, the model returns:
  - **kind**: outbreak now / retrospective / era change for illness / personal illness / rite or prayer / forecast or divination / not disease / unclear;
  - year offset;
  - extent: provinces / capital / realm / persons;
  - deaths mentioned (y/n);
  - severity 0–3;
  - the cited source if the passage quotes another text;
  - disease words;
  - an English gloss.
- **Each field must come with a verbatim evidence string**, which a checker verifies by exact substring match.
- Two runs (temperature 0 and 0.7); we keep a field only where both agree.
  - Kind agreement: 1,008 of 1,072 (94%).
  - Grounded evidence: 1,056 of 1,072 (98.5%).
  - Cost: about 1.3 USD.
- Distribution of kinds: 402 outbreak now, 216 personal illness, 133 rite, 98 forecast, 60 retrospective, 49 not disease, 33 era change, 64 runs disagree, 17 unclear. **Only about 45% of passages with a disease word are outbreak reports.** A keyword series is therefore heavily contaminated.
- Lessons:
  - max_tokens matters: at 900, 21% of outputs were truncated; we reran with 2,500.
  - Null content must be handled.
  - A versioned prompt and model are stored on every record.
  - A Japanologist still has to check a sample. We exported `tagged_passages_v0.1.csv` for that.

### 2.5 Earlier pilot workstream (Fujikawa-led, superseded)
- We first ran an LLM extraction (Haiku) over Fujikawa's smallpox table plus Ogashima famine (positive control) and earthquakes (negative control): 1,206 entries, about 5 USD.
- Superposed epoch analysis against δ18O: **the famine positive control failed.**
- Conclusion: do not scale a compiler-based design. This led to the term-based study described here.

---

## 3. Main findings

### 3.1 Compilers vs sources
- **698–887:**
  - Chronicle years with pestilence words: 94.
  - Ogashima: 64. Fujikawa: 64. Shared: 61.
  - Event years in neither compiler: 24, for example 838 Kyushu, "half died" (死亡者半).
- **Across 698–1467:** 60 compiler-only years at first, now 46 after we added sources the compilers used. Those sources:
  - *Ruijū kokushi*, for the lost *Nihon kōki* books;
  - era chronologies;
  - kana tales such as 栄花物語 (not yet parsed);
  - diaries the full-text DB lacks.
- **Chūyūki gap.** The DB holds almost none of the daily text of 中右記 *Chūyūki* for 1119, 1127 and 1134 (2, 21 and 0 records). Compiler citations of it cannot be checked there [S].

### 3.2 Terminology
- 疫 dominates the 8th–9th c.
- *hōsō* changes radical (皰 → 疱) around the 11th–12th c. Whether this is medieval or editorial needs the manuscripts (scans of 853, 947, 998, 1206, 1441) [H].
- 咳病 clusters in the 10th c. in chronicles, but appears all through the diaries: genre, not disease.
- 三日病 appears only in the 14th–15th c.

### 3.3 Climate (all exploratory; δ18O low = humid summer [L, Nakatsuka])

**Chronicle-based tests**
- **Annual and lag tests:** null for all series; the controls are also null.
- **Extremes** (wet or dry years and the probability of an outbreak in t or t+1): null.
- **Multidecadal:**
  - In 800–1100, epidemics and δ18O look anti-phased (r = −0.24, p = 0.40).
  - The epidemic series correlates with documentation density (r = +0.61).
  - The partial correlation given density is +0.07.
  - Per-term hits (sore words vs δ18O) vanish after detrending.
- **Era changes for illness:** δ18O −0.22‰ in the same year, p = 0.07, one of many tests.

**Diary-only test (step 11)**
- Day-records with outbreak words per 1,000 day-records, in 5-year bins.
- 46 bins have at least 500 day-records.
- All outbreak words: ρ = +0.04 (p = 0.84).
- Sore words: ρ = −0.34 (p = 0.02), but ρ = −0.18 after detrending, carried by a few spike bins (1205–09, 1440–44).
- Famine control: ρ = −0.14 (p = 0.62).
- About 24 tests in all, so 1–2 nominal hits are expected by chance.

**Verdict.** If climate affected recorded epidemics at all, the effect is smaller than the noise from changing documentation. "No effect" is not shown, because the positive control also fails.

### 3.4 Disease-history readings (step 12, descriptive)
- **Recurrence of pox-sore (疱瘡) episodes.** Median gap before 1000 / 1000–1199 / after 1200:
  - all sources: 25 / 16 / 12.5 years;
  - chronicles only: 25 / 33.5 / 49.5 years;
  - Fujikawa's own table: 27 / 17.5 / 19 years.

  The apparent shortening toward endemicity comes entirely from adding diaries. **Frequency cannot test the classic hypothesis** (McNeill, Farris, Jannetta [L]) that smallpox became an endemic childhood disease in medieval Japan. That needs age-at-infection evidence.
- **Children.** Explicit mentions (小兒, 童, 幼) in illness passages are almost absent from the chronicles; most hits are unrelated (童謠 'children's songs' as omens, 幼少 of an heir). One relevant case: 1378 (後鑑), a notice records a death from 疫病 and, the same evening, the death of an official and of his six-year-old son; the child's cause is not stated [S]. Diaries and biographies are where age evidence would be.
- **Season.** Outbreak reports in chronicles peak in lunar months 3–6 (spring to early summer) and are rare in months 9–11. These are reporting months, not onset months [S].
- **Famine link.** In most centuries, epidemic years are only slightly more often famine years (t or t−1) than the base rate, for example 0.26 vs 0.17 in the 11th c. In the 8th–9th and 15th c. famine words are so common that the test saturates. 飢疫 ("famine-pestilence") occurs as one word in 27 outbreak passages [S].
- **Extent.** Reports move from provinces (8th–9th c.) to "the realm" or the capital: a genre shift [S].
- **Deaths mentioned.** 42% of outbreak passages in the 9th c., 30% in the 11th, 6% in the 12th [S]. Reporting style, not mortality.

### 3.5 Smallpox
- The idea of a clean medieval Japanese smallpox series built from Fujikawa does not hold up as a *series*.
- That does not disprove smallpox. 735–737 (豌豆瘡/裳瘡) is a well-attested epidemic [L].
- The terms *hōsō* and *akamogasa* are the sources' own and can be studied as such.

---

## 4. Practical lessons (for anyone repeating this)

1. **Read the denominators first.** Every rate needs a count of all records in the same genre and period. Our first diary denominators were wrong (34 day-records for 1000–1024). Re-collected values: 1000–04 = 1,581; 1010–14 = 3,290; 1070–74 = 0; 1390–94 = 0 [S].
2. **One genre, one chronicle per period.** Never pool genres for rates.
3. **Positive and negative controls are mandatory.** Famine (+) and earthquakes (−). Our famine control failed every time. That is the most important negative result.
4. **Keyword ≠ event.** More than half of the passages with disease words are rites, forecasts, personal illness or retrospective mentions.
5. **The LLM is good at classification with quoted evidence, and bad as a source of facts.** Make it quote; check the quotes mechanically; run twice; keep agreement.
6. **Keep glyphs verbatim.** Variant forms (皰/疱, 斑/班) are data.
7. **Access constraints shape the work.**
   - NDL Lab is open and scriptable.
   - The Shiryōhensanjo kokiroku DB is browser-only, with no redistribution of results.
   - The Shiryōhensanjo page-image search (dip-s.lab.hi.u-tokyo.ac.jp) has an open API and an Ngram viewer. Next time, check it first (reuse terms not yet read).
8. **Budget.** The entire pilot used about 11 USD of API calls (two LLM passes plus tests). The real cost is philological checking.

---

## 5. Existing work inside Japan (survey, 2026-12-08)

- **藤木久志編『日本中世気象災害史年表稿』** (Fujiki Hisashi, *Draft chronology of meteorological disasters in medieval Japan*, 2007). A record-level table from 901 into the 16th c. Each row has era date, region, text, original source and edition, and epidemic records sit beside weather and famine. **It is the closest equivalent to our database.** A PDF is on the Shiryōhensanjo site.
- **We compared it with our series** (terms/fujiki/FUJIKI_COMPARISON.md) [S]:
  - We parsed 13,578 rows (901–1650): 1,058 epidemic rows in 247 years to 1467.
  - Year overlap (Jaccard) with our chronicles + diaries is 0.48; with our era chronologies and five dating fixes it is 0.52.
  - Fujiki and our sources do **not** thin out in the 12th–14th c.; Ogashima nearly vanishes there and Fujikawa stays low. The medieval "decline" in the standard catalogues is the compilers' doing.
  - Caveats: about 13% of Fujiki rows are modern Japanese paraphrases, not source wording, and it includes individual illnesses.
  - Sources we have not used: Nichiren's letters, regional chronicles, more diaries.
  - We checked five years Fujiki has and we lacked (957, 961, 1044, 1132, 1225). All five are in texts we hold. Causes: one LLM tag error (957: famine-and-pestilence read as a princess's death) and four dating shifts of 1–2 years (Fusō ryakki, Hyakurenshō, Azuma kagami), which also create spurious neighbouring years (960, 1042, 1130–31, 1224). Of our 69 years absent from Fujiki, 29 lie within 2 years of an unmatched Fujiki year: **dating at ±1–2 years is the main remaining error in our series** [H, from five cases].
- **Hamano Kiyoshi 2004**: a database of Fujikawa and Ogashima (480 records). It inherits the compiler biases above.
- **Hattori Toshirō** (1955–71): period volumes with epidemic tables; on-site only at NDL.
- **Honjō Fusako**: 8th–9th c. epidemic sources and vocabulary (KAKEN 21K13100).
- **Ishibashi Katsuhiko et al., earthquake source database**: sources graded A–E. This is a good model for grading epidemic records.
- Nichibunken's Sekkan-period diary database (open; Japanese reading texts).
- Climate:
  - Mizukoshi's diary-based daily weather (12th–14th c.);
  - Kyoto cherry-blossom dates from 812;
  - a 2025 intra-ring δ18O drought/long-rain chronology;
  - the Rekihaku price database (possible famine proxy).

There is no public, source-term-faithful database of pre-1500 epidemics. That is the gap the project fills [H, based on the survey].
The full survey with links is in `JAPANESE_LANDSCAPE.md`, in the same repository.

---

## 6. Open questions worth discussing (good prompts for your Claude)

1. How should *philological uncertainty* be represented as data? Candidates: variant glyph, OCR doubt, edition vs manuscript, quotation chain (Edo compiler → diary → rumour). We have flags (`year_sure`, `cited_source`, evidence strings), but no formal model.
2. Can an LLM reliably separate *an outbreak happening now* from *a ritual responding to one*, in classical Chinese written by Japanese scribes? 94% agreement between two runs of one model is not the same as being correct. What gold standard and inter-annotator design should we use?
3. How do we build a severity measure that is not just reporting style? One option: deaths, extent and duration words calibrated per genre.
4. Which climate test could work with such heterogeneous records? Options:
   - event-coincidence analysis with documentation-aware nulls;
   - modelling detection probability explicitly (an occupancy-model analogy from ecology [H]).
5. Could age-at-infection evidence be found at scale? For example, biographical notices of nobles with 疱瘡 at known ages, which would test endemicity directly.
6. Cross-cultural comparison: how do Byzantine or Chinese chronicle vocabularies for pestilence behave under the same pipeline?

---

## 7. Files (private Git repository `Cameratus/japan-epidemics-climate`, branch `claude/project-thread-oj0gnb`; ask Adam for access)

- `terms/DECISIONS.md`: a dated log of every choice.
- `terms/TERMINOLOGY.md`: the term study.
- `terms/step7/epidemic_series_v0.2.csv`: per-hit table with source, PID, frame, terms and excerpt.
- `terms/step10/tagged_passages_v0.1.csv`: LLM-tagged passages with verbatim evidence and gloss.
- `terms/step11/climate11.json`: the diary-only test.
- `terms/step12/disease_history.json`: recurrence, season, famine, extent, children.
- `terms/shiryo/*.json`: diary counts and denominators (counts only).
- `terms/code/`: all scripts, each with a docstring and version.
- `terms/prompts/JP-EPI-TAG_v0.1.md`: the LLM prompt.
