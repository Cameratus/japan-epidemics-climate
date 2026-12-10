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
- Nichibunken's diary database refuses our server at the site level. It can be used from a browser only.

## 5. Nichiren 日蓮 letters, added as a testimony layer (2026-12-10)

**Edition.** 高祖遺文録 *Kōso ibunroku* ("Collected writings of the founder"), one volume, 1935, NDL PID 1131122. NDL Lab OCR, 2,570 frames.

**Code and outputs.** terms/code/nichiren.py and nichiren_classify.py write terms/nichiren/ (CSVs gitignored, summary JSON in git).

**Hits.** 175 disease-term hits and 103 famine-term hits. A first-pass rule classified the disease hits (to be corrected by a Japanologist):

| Class | Hits | What it means |
|---|---|---|
| false | 21 | OCR word, not a disease. はしか is almost always はしかず ("is not equal to") or はじかみ ("ginger"); 天行 here is a bodhisattva practice. **A trap for kana-term searches.** |
| quotation | 22 | Sutra quotations, e.g. the "seven calamities" (七難, 疾疫の難) of the Ninnō and Yakushi sutras. |
| historical | 29 | Retellings of the past: the 6th-c. Buddhism dispute, Kūkai's 818 「天下大疫」, Indian kings. |
| contemporary | 29 | Nichiren's own time (see below). |
| other | 74 | Unread. |

**Contemporary testimony.** It clusters in two episodes:
- **1257–1260 (正嘉–正元).** 安國論御勘由來 *Ankokuron gokanyurai* ("Origin of the treatise on peace of the land"), colophon 1268, lists them year by year:
  - 正嘉元年 (1257) great earthquake;
  - 二年 (1258) great wind;
  - 三年 great famine;
  - 正元元年 (1259) 大疫病 "great epidemic";
  - 同二年 (1260) 「亘四季大疫不已、萬民既超大半招死」 "the great epidemic did not cease through all four seasons; more than half of the people have already died".
- **1277–1279 ("last year and this year").** Several letters:
  - 日女御前御返事 *Nichinyo gozen gohenji* (Reply to the Lady Nichinyo): 「今日本國の去年今年の大疫病」 "the great epidemic of last year and this year in Japan", and 「去年今年の疫病と去正嘉の疫病とは人王始て九十餘代に並なき疫病也」 "the epidemics of last year and this year and of the past Shōka era have no equal in ninety-odd reigns".
  - 上野殿御返事 *Ueno-dono gohenji* (colophon 1279): 「去年去去年のやくびやう」 "the epidemic of last year and the year before".
  - 兵衛志殿御返事 *Hyōe no sakan-dono gohenji*: 「此兩三箇年は日本國の中に大疫起リて人半分減じて」 "these two or three years a great epidemic arose in Japan and the people were halved".
  - Nichiren also records his own dysentery: 「下痢去年十二月卅日事起」 "the diarrhoea began on the 30th day of the 12th month of last year".

**Comparison.**
- Fujiki already cites Nichiren for 1259, 1260, 1276, 1278 (six letters) and 1279, with editorial dates (we have not checked which edition).
- Our chronicle and diary series has 1256, 1259, 1260, 1277 and 1282, but **not 1278–79**. Fujikawa has 1277 and 1278.
- So Nichiren is the main witness for 1278–79, and an independent witness for 1259–60.

**Caution.**
- "More than half died" and "the people were halved" are apocalyptic rhetoric inside an argument: disasters are punishment for persecuting the Lotus Sutra's votary.
- These are evidence that an epidemic was perceived. They are not mortality figures.
- Writing dates are editorial (colophons where the OCR keeps them).
- **Keep this layer out of the yearly counts.**
