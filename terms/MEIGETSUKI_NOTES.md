# Meigetsuki and Fujiki: notes for the deck and report (2026-12-10)

Short version, for folding into the main update. Details:
- terms/fujiki/FUJIKI_COMPARISON.md
- terms/JAPANESE_LANDSCAPE.md
- terms/meigetsu/ (hits CSV, summary JSON)
- code: terms/code/meigetsu.py, fujiki_parse.py, fujiki_compare.py

## 1. Meigetsuki 明月記 *Meigetsuki* ("Record of the bright moon", diary of Fujiwara no Teika) added as a new source
- Edition: Kokusho kankōkai, NDL Lab full text.
  - Vol. 2 (PID 991254): 1207–1226.
  - Vol. 3 (PID 991255): 1227–1235.
  - **Vol. 1 (1180–1206) is not served by NDL Lab** ("PID not allowed"), so 1199–1200 are missing. Fujiki has entries for those years, e.g. 1199 「天下瘧病不可勝計」 "fevers (瘧病) beyond counting throughout the realm", and 1200 small eruptions among children.
- 555 frames. 485 are dated by the page running head (fuzzy-matched because the OCR garbles era names); the rest carry the previous year forward.
- **218 term hits.** By term: 咳 74 · 瘡 63 · 痢 37 · 疱 27 · 霍亂 7 · はしか 2 · 疫 2 · 時氣 2 · 皰 2 · 癘 1 · 疹 1.
- **Most hits are Teika's own illnesses or those of his household.** His chronic cough (咳病) accounts for most of the 咳 hits. A diary is a record of a person, not of the city.
- **Collective passages** (verified in the KWIC):
  - **1225**: 「此冬春之間、世間疫病滿道路云々」 "this winter and spring, epidemic disease filled the roads". Our chronicle pool had missed 1225. Fujiki has it from Meigetsuki and Azuma kagami.
  - **1227**: 「赤班瘡事被下官符」 "an official order was issued about 赤班瘡 (red-spot eruption)". Fujiki also has 「下人等、今月以後、死亡不知数」 "among the lower people, since this month, deaths beyond counting".
  - **1235**: 「若年皆疱瘡」 "the young all have 疱瘡"; 「此流布事」 "this spreading". The court made offerings at 22 shrines.
  - **1233** (via Fujiki's reading of Meigetsuki): 「近日咳病、世俗称夷病、去比夷狄入京」 "recently a cough sickness; people call it the 'barbarian sickness', since barbarians recently entered the capital". **A disease named by its perceived origin.** This is a good slide example for "source terms, not diagnoses".
- Overlap 1207–1235:

  | Set | Years |
  |---|---|
  | Fujiki | 1207, 1208, 1217–19, 1221, 1223–28, 1230–33, 1235 |
  | Our chronicles | 1219, 1224, 1226–28, 1231, 1234, 1235 |
  | Our diary database | 1207, 1208, 1227, 1228, 1231–33, 1235 |
  | Fujikawa | 1207, 1220, 1224, 1225, 1227, 1231, 1233 |
  | Ogashima | 1224, 1226, 1231 |
  | Meigetsuki (ours) | collective: 1225, 1227, 1235 (+ 1230 「今年此事多」 "this thing is frequent this year") |

## 2. Fujiki chronology: the key facts for the novelty claim
- 藤木久志編『日本中世気象災害史年表稿』 *Nihon chūsei kishō saigaishi nenpyō kō* ("Draft chronology of meteorological disasters in medieval Japan"), ed. Fujiki Hisashi. **13,578 rows, 901–1650.** In 901–1467 it has 1,058 rows with disease terms, falling in 247 years.
- It is the closest existing thing to our dataset. Year overlap with our chronicles ∪ diaries is Jaccard 0.48; with Fujikawa 0.44; with Ogashima 0.32.
- **It is not term-faithful:**
  - About 13% of rows are modern Japanese paraphrases (e.g. 「天皇、疱瘡を病み」 "the emperor fell ill with smallpox").
  - It mixes individual and collective illness.
  - It dates retrospective mentions by the date of writing, e.g. 「依去年疱瘡」 "because of last year's 疱瘡" is entered under the later year.
- **The 12th–13th c. "gap" in Fujikawa and especially Ogashima comes from the compilers.** Fujiki has 43 and 50 epidemic years in the 1100s and 1200s, against Ogashima's 11 and 6.

## 3. Literature that bears on "presence or absence of named diseases, without retrospective diagnosis"
- **Hamano Kiyoshi 2004** (浜野潔「『日本疾病史』データベース化の試み」 "An attempt to build a database of *Nihon shippeishi*", *Kansai daigaku keizai ronshū* 54). Digitised Fujikawa and Ogashima into 480 records. Only 43% map to a modern disease name; the rest are 疫, 疫病, 疫疾. He noted that 赤痢 vanishes in the 14th–17th c. and asked whether that is a naming change. This is the closest precedent for treating a disease name as a variable.
- **Honjō Fusako**: talk 「疫病の語彙と疫病観」 *Ekibyō no goi to ekibyōkan* ("The vocabulary of epidemics and ideas about epidemics"), 2022; book 『疫病の古代史』 *Ekibyō no kodaishi* ("An ancient history of epidemics"), 2023. Japanese work on epidemic vocabulary exists, but it is qualitative. No term-level series is published, as far as we found.
- Fujikawa's disease labels are largely his own diagnoses (established earlier in the project). Hattori Toshirō's tables (1955–71) also diagnose retrospectively. They are on-site-only at NDL.

## 4. Not done
- Meigetsuki hits are not yet classified one by one as collective or individual (only by a cue heuristic plus reading).
- Nichiren's letters: NDL has 高祖遺文録 *Kōso ibunroku* ("Collected writings of the founder"), one volume, 1935 (PID 1131122; full-text status not checked). Recommended as a **separate testimony layer, not counted in the series**. The letters are dated editorially, and their famine and epidemic passages are apocalyptic rhetoric (e.g. 立正安国論 *Risshō ankoku ron*, "Treatise on establishing the correct teaching for the peace of the land", 1260).
- Nichibunken's diary database refuses our server at the site level. It can be used from a browser only.
