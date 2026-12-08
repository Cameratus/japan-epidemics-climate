# What exists inside Japanese scholarship: databases, catalogues and prior work on pre-1500 epidemics, famine and climate

Survey for the HumEco Japan pilot, 2026-12-08. Searched in Japanese and English (CiNii, KAKEN, NDL Search, institutional repositories, publisher pages).

**Confidence tags.** **[V]** = I opened the page or record today and the fact is stated there. **[L]** = from literature or general knowledge, not checked today. **[H]** = my hypothesis or inference.
Our container cannot reach most Japanese sites directly (proxy 403), so "opened" means read through a web-fetch tool. Several PDFs could only be read in part (noted below).

## TL;DR

1. **The closest existing thing to our dataset is Fujiki Hisashi's medieval disaster chronology** (藤木久志編『日本中世気象災害史年表稿』, 901–16th c.). It is a record-level table: era date, Gregorian date, region, record text, original source and the edition it was taken from. It includes epidemics (疫, 疾疫, 疱瘡, 赤痢, 咳病) next to weather, crop failure and famine. A PDF is on the Shiryōhensanjo website. Japanese climate historians already use it for yearly counts (Tamura, RIHN). **We must cite it and compare our 888–1467 series with it year by year.** [V]
2. **Fujikawa and Ogashima were digitised before**: Hamano Kiyoshi 2004 merged them into a 480-record epidemic database (8th–19th c.). It found "one epidemic year in three" from the 8th to 15th c. Our finding that the two compilers are not independent and leave out about 24 event years in 698–887 is a direct critique of that kind of database. [V]
3. **There is no public, source-term-faithful database of pre-1500 epidemics** in Japan. Fujiki mixes epidemics into a weather table. Hamano uses compilers, not sources. Hattori Toshirō's period volumes (1955–71) have epidemic tables but are on-site-only at NDL. Honjō Fusako has collected 8th–9th c. epidemic sources and given a talk on epidemic vocabulary, but no database is listed in her KAKEN report. [V for each fact; "no database" = H, based on what I found]
4. **There are two new tools we did not know about**:
   - The Shiryōhensanjo's **page-image search** (史料集版面検索, dip-s.lab.hi.u-tokyo.ac.jp). It runs over NDL OCR of their published source collections and has an open API and an Ngram viewer. It could replace the manual browser searches of the diary database. [V]
   - Nichibunken's **Sekkan-period diary database**, with Japanese reading texts (訓読文) of the main Heian diaries. It is open access. [V]
5. **Climate**: besides Nakatsuka 2020, there are:
   - Mizukoshi's diary-based daily weather volumes for the 12th–14th c. [V]
   - The Kyoto cherry-blossom series from 812 (NOAA). [V]
   - A 2025 intra-ring δ18O drought/long-rain chronology (Iizuka, Nakatsuka et al.), validated against documentary records. [V]
   - Rekihaku's price database for the 8th–16th c. This is a possible famine proxy that is independent of chronicle reporting. [V that the database exists; its use as a proxy is H]

## 1. Event catalogues (closest to our dataset)

| Item | What it is | Conf. | Overlap with us / use |
|---|---|---|---|
| 藤木久志編『日本中世気象災害史年表稿』 *Nihon chūsei kishō saigaishi nenpyō kō* ("Draft chronology of meteorological disasters in medieval Japan"), ed. Fujiki Hisashi. Book: Kōshi shoin 2007 [L]. PDF: https://www.hi.u-tokyo.ac.jp/assets/pdf/cmdjm-body.pdf | Header: "10–16th c. information on wind, flood, drought, insect damage, bad harvest, famine, epidemic". Columns: era, month, intercalary flag, day, Gregorian date code, region, record text, original source (原出典), edition cited (掲載書誌). Epidemic terms seen: 疫, 疾疫, 疱瘡, 赤痢, 咳病. Examples: 914 天下大疫; 919 三十五ケ国大不作; 940 人庶大飢. | [V] (fetch tool read only 29k characters, 901–949; full extent not verified) | **High overlap** (888–1467). Same "record + source" logic as ours. But it often cites compilations (Dai Nihon shiryō etc.), not originals. **Action:** download the full PDF on Adam's Mac (blocked here), parse it, and compare years and terms with epidemic_series_v0.2. |
| 浜野潔「『日本疾病史』データベース化の試み」 Hamano Kiyoshi, "*Nihon shippeishi* dētabēsu-ka no kokoromi" ("An attempt to build a database of *Nihon shippeishi*"), *Kansai daigaku keizai ronshū* 54(3–4), 2004, 433–444. https://core.ac.uk/download/228713311.pdf | Fujikawa 1912 + Ogashima 1894 (疫病之部), 480 records, 8th–19th c. Only 43% (208) map to a modern disease name; the rest are 疫/疫病/疫疾. 8th–15th c.: about 1 epidemic year in 3, steady. 赤痢 disappears in the 14th–17th c. and reappears in Edo (a naming change?). Also cites 西村・吉川『日本凶荒史考』 for famine and 中島陽一郎『病気日本史』. | [V] | **Direct predecessor of our pilot** (same two compilers). Cite it. Our compiler-bias result (61/64 shared years, 24 event years missed, doublets) qualifies its frequency claims. |
| 小鹿島果『日本災異志』 Ogashima Hatasu, *Nihon saiishi* ("Record of disasters and anomalies in Japan"), 1894 | Provenance study: 服部健太郎 Hattori Kentarō, "Challenges on *Nihon saii shi*", *Rekishi jishin* 39 (2024) 131–134, https://histeq.jp/kaishi/HE39/HE39_131_134_Hattori.pdf. Ogashima probably worked from Shūshikan (修史館) copies. His citations are often title-only, so entries are hard to verify. A manuscript draft (日本災異志稿) is in the Statistics Library. | [V] | Supports our caution about Ogashima as a source. Worth citing in the source-criticism section. |
| 古代・中世地震・噴火史料データベース *Kodai chūsei jishin funka shiryō dētabēsu* ("Database of ancient and medieval earthquake and eruption sources"), Ishibashi Katsuhiko et al. | About 3,000 events to 1607. Each event has a summary and its grouped sources. **Sources graded A–E** (A contemporary, B premodern compilation, C post-Meiji, D unusable, E pending); the standard view shows only A and B. URL in 2011: sakuya.ed.shizuoka.ac.jp/erice/ (not checked live). Described in *Rekishi jishin* 26: https://www.histeq.jp/kaishi/HE26/HE26_86.pdf | [V] (2011 description) | **Model for our design.** Adopt a similar source grade for epidemic records. Also a ready negative-control series (earthquakes) that is better than Ogashima's. |
| 地震史料集テキストデータベース *Jishin shiryōshū tekisuto dētabēsu* ("Text database of earthquake source collections") | Full-text search across the earthquake source collections. Mentioned by Hattori 2024. | [V that it is mentioned; URL not checked] | Negative control. |
| 西村真琴・吉川一郎編『日本凶荒史考』 Nishimura Makoto & Yoshikawa Ichirō, *Nihon kyōkōshi kō* ("Studies in the history of Japanese famines"), 1936 (repr. 1983) | Famine catalogue. NDL PID 1074134, on-site only. | [V] | Famine control series that is independent of Ogashima. Not accessible from abroad. |
| 中央気象台・海洋気象台編『日本気象史料』 *Nihon kishō shiryō* ("Japanese meteorological source materials"), 1939 | Weather and disaster records from historical sources. Used by Tagami (below). | [V that it exists; online access status unclear] | Weather side. |
| 片桐昭彦 Katagiri Akihiko, KAKEN 19K00950 (2019–23), "Study of chronicles (年代記) for use as disaster records" | A database of regional chronicles (年代記 *nendaiki*). Reliable disaster records from 12 chronicles, 15th–17th c. | [V] | **15th-century provincial coverage**, which our Kyoto-centred series lacks. Ask whether the database is shared. |
| 倉恒康一「前近代出雲・石見・隠岐災害記事目録解題」 Kurazune Kōichi, catalogue of premodern disaster records for Izumo, Iwami and Oki | 1,029 entries, 684–1867. **Excludes epidemics and famine.** | [V] | Example of the many regional catalogues. Not useful for epidemics. |

## 2. Full-text corpora and search tools

| Item | Content | Conf. | Use for us |
|---|---|---|---|
| **東京大学史料編纂所・史料集版面検索** *Shiryōhensanjo shiryōshū hanmen kensaku* ("page-image search of published source collections"), https://dip-s.lab.hi.u-tokyo.ac.jp/ | Page images of 大日本史料, 大日本古文書 etc. Text comes from NDL OCR. Has full-text search, category and map browsing, an **Ngram viewer** (/ngram) and an **open API** (OpenAPI spec at /api/openapi.json). IIIF images. | [V] (terms of reuse not read) | **Priority.** It may give reproducible, scriptable term counts across Dai Nihon shiryō and the diaries, unlike the browser-only kokiroku database. It needs the host allowlisted in the cloud environment. Check its reuse policy first. |
| 大日本史料総合データベース *Dai Nihon shiryō sōgō dētabēsu* | 887–1867. Searches the headnotes (綱文) and texts of 大日本史料, 史料綜覧 and 史料稿本. | [V] (via a library guide) | The headnotes are a curated event list with citations (another "compiler" layer to test, like Fujikawa). |
| 古記録フルテキストデータベース *Kokiroku furutekisuto* ("Full-text database of old diaries"), https://wwwap.hi.u-tokyo.ac.jp/ships/w16/search | Full text of 大日本古記録 (Heian–Muromachi diaries). | [V] | Already used (browser only; no redistribution of hits). |
| 古文書フルテキストデータベース *Komonjo furutekisuto* ("Full-text database of old documents") | 大日本古文書 家わけ, 東寺百合文書 and others. Mostly medieval. | [V] | Estate documents: local famine and tax remission records (see Kuroda below). |
| **摂関期古記録データベース** *Sekkanki kokiroku dētabēsu* ("Database of Sekkan-period diaries"), Nichibunken, https://rakusai.nichibun.ac.jp/kokiroku/ | Japanese reading texts (訓読文) of 御堂関白記, 権記, 小右記, 左経記, 春記 and fragments of other diaries, including the Uda, Daigo and Murakami imperial diaries (KAKEN 21K00864, Kuramoto Kazuhiro). Open access. | [V] | The 10th–11th c. smallpox and measles waves (994–5, 998, 1020, 1025). The 訓読文 is the form a Japanologist can check quickly. |
| 日本語歴史コーパス (CHJ) *Nihongo rekishi kōpasu* ("Corpus of Historical Japanese"), NINJAL | Kana literature; Heian "kanbun-type" sub-corpus with only 3 texts (2026-03 release). | [V] | Kana disease words (もがさ, あかもがさ, しはぶき…), to fix the "kanji-only" gap noted in round 2. |
| 古代・中世都市生活史（物価）データベース *Kodai chūsei toshi seikatsushi (bukka)* ("Ancient–medieval urban life: prices"), Rekihaku | Price records, roughly 8th–16th c. | [V that it exists] | **Idea [H]:** rice and grain price spikes as a famine proxy that does not depend on chronicle reporting. Relevant to Adam's rice and tax bias concern. |
| 木簡庫 *Mokkanko* ("wooden tablet database"), Nara National Research Institute | Excavated tablets. | [V that it exists] | Marginal for epidemics (some medical and relief tablets) [H]. |
| JapanKnowledge: 平安遺文, 鎌倉遺文 (paid) | Documents. | [V that it exists] | Subscription. |
| NDL Digital: Hattori Toshirō's volumes | All on-site only (see §3). | [V] | Need a Japan-based collaborator or a library copy. |

## 3. Literature visible mainly inside Japan

**Medical-history surveys (the "Fujikawa line")**
- 服部敏良 Hattori Toshirō:
  - 『平安時代医学の研究』 *Heian jidai igaku no kenkyū* ("Medicine in the Heian period"), Kuwana Bunseidō 1955.
  - 『鎌倉時代医学史の研究』 *Kamakura jidai igakushi no kenkyū* ("History of medicine in the Kamakura period"), Yoshikawa Kōbunkan 1964.
  - 『室町安土桃山時代医学史の研究』 *Muromachi Azuchi-Momoyama jidai igakushi no kenkyū* ("History of medicine in the Muromachi and Azuchi-Momoyama periods"), 1971.

  All are on NDL Digital, on-site only (PIDs 1380551 and 12644344 for 1964 and 1971) [V]. 『奈良時代医学の研究』 (Nara period, 1945) [L]. These contain period-by-period epidemic tables with retrospective diagnoses [L]. **Not yet compared with our series.**
- 富士川游『日本疾病史』 Fujikawa Yū, *Nihon shippeishi* ("History of diseases in Japan"), 1912; Tōyō bunko reprint 1969 [L].
- 新村拓 Shinmura Taku: 『古代医療官人制の研究』 *Kodai iryō kanjinsei no kenkyū* ("The ancient system of medical officials"), 1983; 『日本医療社会史の研究』 *Nihon iryō shakaishi no kenkyū* ("Social history of medicine in Japan"), 1985 [L]. Cited by Kuramoto 2022 [V].

**Ancient epidemics (8th–11th c.)**
- **本庄総子 Honjō Fusako**, 『疫病の古代史：天災、人災、そして』 *Ekibyō no kodaishi: tensai, jinsai, soshite* ("An ancient history of epidemics: natural disasters, human disasters, and…"), Yoshikawa Kōbunkan, Rekishi bunka library 573, 2023 [V].
  - KAKEN 21K13100 (2021–23) [V] found that the seasonality of outbreaks correlates with the economic structure. It proposes famine–epidemic cycles tied to the capital and to paddy dependence, and an early-9th-c. breakdown leading to frequent epidemics. Contagion was known but denied through Buddhist and Confucian frameworks.
  - Talk: 「疫病の語彙と疫病観」 *Ekibyō no goi to ekibyōkan* ("The vocabulary of epidemics and ideas about epidemics"), 2022 [V]. **This is exactly our terminology question**; ask her about it on Friday.
  - Her sources: official histories, legal codes, diaries, setsuwa, old dictionaries, excavated texts. Classified by cause and response [V]. No database is mentioned.
- 『天変地異と病：災害とどう向き合ったのか』 *Tenpen chii to yamai* ("Natural calamities and disease: how people faced disasters"), シリーズ古代史をひらく 2, ed. 川尻秋生 Kawajiri Akio, Iwanami 2024. Contributors include 今津勝紀 Imazu Katsunori («古代の災害と社会»); Honjō is a co-author per her KAKEN report [V].
- 北村優季 Kitamura Masaki, 『平安京の災害史：都市の危機と再生』 *Heiankyō no saigaishi* ("A disaster history of Heian-kyō"), 2012. Has an epidemics chapter (goryōe, Sekkan-period epidemics) [V].
- 倉本一宏 Kuramoto Kazuhiro, 『平安京の下級官人』 *Heiankyō no kakyū kanjin* ("Lower officials of Heian-kyō"), Kōdansha 2022. Covers the 994–5 疱瘡, the 997–8 赤斑瘡 and the 999–1052 recurrences, from Nihon kiryaku, Honchō seiki and the diaries [V].
- 董伊莎 Dong Yisha, dissertation (Kansai Univ. 2020) on epidemic ritual thought, goryō and Chinese 厲 [V]. Useful for the "response terms" (読経, 大祓).

**Medieval famine, disaster and climate (the RIHN / Nakatsuka line)**
- 中塚武監修『気候変動から読みなおす日本史』 *Kikō hendō kara yominaosu Nihonshi* ("Re-reading Japanese history through climate change"), 6 vols, Rinsen 2020–21 [V for vols 1, 3, 5, 6]. Vol. 4 is the medieval volume [L; its editors are not verified].
- 中塚武『気候適応の日本史』 Nakatsuka Takeshi, *Kikō tekiō no Nihonshi* ("A history of climate adaptation in Japan"), 2022. Its key claim is that multidecadal variability drives famine and conflict cycles [V].
- 田村憲美 Tamura Norimi, memo on Isogai Fujio's work and early medieval climate. RIHN working paper series 2 [V]:
  - Uses **Fujiki's yearly entry counts** together with Cook et al. 2013 temperatures.
  - Periods: warm 900–1100, alternating 1100–1350, cool 1350–1700.
- 磯貝富士男 Isogai Fujio, medieval agriculture and climate [L]. His sea-level and Yakusugi basis is now questioned [V, per Tamura].
- 水野章二 Mizuno Shōji, 『災害と生きる中世：旱魃・洪水・大風・害虫』 *Saigai to ikiru chūsei* ("Living with disaster in the Middle Ages: drought, flood, gale, pests"), 2021; KAKEN 26370770. Late 8th–early 11th c. drought; 12th-c. rise in floods and wind [V].
- 高橋昌明 Takahashi Masaaki, KAKEN 16K03012. The Genpei-war famine of 1180–85 had political as well as weather causes (withheld taxes, levies, labour drain) [V]. This is a case where the "famine = climate" assumption fails.
- 黒田智 Kuroda Satoshi, 「砂成」 *Sunari*, Kaga Ōno estate before the Kanshō famine [V]. Moves the key damage to 1460, using an intercalary month in estate accounts. Uses Nakatsuka 2020 (wet 1454–55). Good example of document-level redating.
- 田上善夫 Tagami Yoshio, KAKEN 26350400. Climate database of the 14th–15th c. from Japanese and Chinese records [V]. Finding: famines and uprisings were more frequent in cold phases. No public URL found.
- Edo-period only, not our range: 菊池勇夫 Kikuchi Isao on 飢疫 *kieki* ("famine-epidemic") in Sendai [V]. This is a useful **term** for the famine–epidemic coupling.

**English-language works (known outside, listed for completeness) [L unless marked]**
- Farris, *Population, Disease, and Land in Early Japan, 645–900* (1985); *Japan's Medieval Population* (2006); "Famine, climate and farming in Japan, 670–1100" (2009).
- Jannetta 1987 and 2007; Goble 2011; Hurst, "Michinaga's maladies" (1979).
- "Why Were There No Severe Famines in Fourteenth-Century Japan? Social Change, Resilience, and Climatic Cooling", *Monumenta Nipponica* (Project MUSE 718457) [V for the title and journal; author and year not verified, page blocked].
- Kristina Buhrman mentions two unpublished chronologies of her own on a PMJS list thread [V that she mentions them; their content is unknown].

## 4. Climate datasets relevant before 1500

| Dataset | Conf. | Note |
|---|---|---|
| Nakatsuka et al. 2020, *Clim. Past* 16:2153. 2,600-yr central Japan summer δ18O/δD (NOAA) | [V] | Already used. |
| Iizuka, Sho, Li, Sano, Kato, Nakatsuka 2025, *Clim. Past* 21:133. Intra-ring δ18O drought/long-rain years with documentary validation (NOAA study 40578) | [V] | Method template for wet vs dry extremes. Only about 4 centuries (early modern), so not our period. |
| 水越允治編『古記録による12/13/14世紀の天候記録』 Mizukoshi Mitsuharu, *Kokiroku ni yoru … seiki no tenkō kiroku* ("Weather records of the 12th/13th/14th centuries from old diaries"), Tōkyōdō 2012, 2010, 2008 | [V] | Daily diary weather, Kinki. Print only. **An independent documentary climate series for the same diaries we search for disease.** 11th, 15th and 16th c. volumes not found. |
| Kyoto cherry full-flowering dates and March temperature, 812– (Aono; NOAA) | [V] | Spring temperature from documents. Also comes from the courtly diary world, so it is not independent of reporting density [H]. |
| Cook et al. 2013, temperate East Asia summer temperature since 800 | [V, via Tamura] | Used by Japanese medievalists. |
| 歴史天候データベース *Rekishi tenkō dētabēsu* ("Historical weather database"), Yoshimura, hwdb.yamanashi.ac.jp | [V] | 1664 onward only. Out of range. |
| Lake Suwa ice records, 1443– | [L] | Marginal overlap (15th c.). |

## 5. What this means for the package

1. **Novelty claim, honestly framed.** What is new is not "the first Japanese epidemic database". Hamano 2004 and Fujiki 2007 exist. What is new is (a) **term-faithful, source-attributed** records from the primary chronicles and diaries, (b) **quantified compiler bias** (Fujikawa and Ogashima), and (c) explicit **reporting-density control** across chronicle changes. [H]
2. **Must-do before showing:** compare with Fujiki year by year for 888–1467. It is the series Japanese colleagues will hold ours against. Needs the full PDF (Adam's Mac, or allowlist www.hi.u-tokyo.ac.jp).
3. **Ask Honjō Fusako** (Friday): her source collection and the vocabulary talk; whether Hattori's tables have ever been digitised; Vol. 4 of the Nakatsuka series.
4. **Tooling:** request an allowlist for dip-s.lab.hi.u-tokyo.ac.jp (API, Ngram) and rakusai.nichibun.ac.jp. Read their reuse terms first.
5. **Design borrowings:** Ishibashi-style source grades (A contemporary diary or chronicle, B later compilation, C modern compiler).
6. **Famine side:** Rekihaku prices plus estate tax-remission documents as non-chronicle famine proxies. The Genpei (Takahashi) and Kanshō (Kuroda) cases show why famine ≠ climate.

## Not done / gaps
- Full Fujiki PDF not downloaded (proxy block). Its length and end year are unverified.
- Project MUSE article: author not verified (bot check).
- No live check of Ishibashi's database URL, of the dip-s reuse terms, or of the content of Hattori's tables.
- CiNii/J-STAGE article-level sweep for individual terms (咳病, 赤斑瘡, 疱瘡) was only partial: several repository PDFs redirect to signed URLs the fetch tool rejects.
