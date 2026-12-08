# Builds the English review report for Prof. Honjō (DOCUMENT mode of light-brief-pdf).
import re
def svg(name, w='100%'):
    s = open(f'/home/user/honjo/{name}').read()
    s = re.sub(r'<svg[^>]*?(viewBox="[^"]+")[^>]*>', lambda m: f'<svg xmlns="http://www.w3.org/2000/svg" {m.group(1)} style="width:{w};height:auto">', s, count=1)
    return s
J = lambda s: f'<span class="jp">{s}</span>'

CSS = open('/home/user/honjo/doc.css').read()
body = f'''
<div class="titleblock">
<h1>Epidemics in Japanese written sources, 698–1467: how we built a record of them, and what it shows</h1>
<div class="meta">Adam Izdebski, Institute for Advanced Studies, Nicolaus Copernicus University in Toruń · draft for review by Prof. Honjō Fusako · December 2026</div>
</div>

<h2>1. Purpose of this report</h2>
<p>We are environmental historians working on epidemics and climate across Eurasia. We are not specialists in Japanese history and we do not read classical Japanese sources unaided. In a short pilot study we tried to build, from printed editions of Japanese chronicles, a record of every passage that mentions illness between 698 and 1467, keeping the words of the sources exactly as written. We wanted to know what the sources themselves report, before asking whether climate played a part.</p>
<p>Because we worked outside our own field, the results may rest on errors that a specialist would see at once. We would be very grateful for your judgement on one question above all: <b>is what we have done a sound starting point, or does it accumulate errors?</b> Section 8 lists the points where your reading would help most. Throughout, we mark how certain each statement is: <b>[source]</b> means checked by us in the text, <b>[literature]</b> means taken from published scholarship without our own check, and <b>[hypothesis]</b> means our interpretation.</p>

<h2>2. Why we did not start from the existing catalogues</h2>
<p>Most English-language work on early Japanese epidemics (McNeill, Farris, Jannetta) relies, directly or indirectly, on two modern catalogues: Ogashima Hatasu, 『日本災異志』 (1894), and Fujikawa Yū, 『日本疾病史』 (1912). Fujikawa arranges the record by modern disease names, so that his table of smallpox is already a diagnosis. We first built a test database from these catalogues and found three problems [source]:</p>
<ul>
<li>For 698–887 the two catalogues share 61 of their 64 epidemic years, so they are not independent witnesses.</li>
<li>They omit 24 years in which the chronicles report an outbreak, for example 838 in Kyūshū, where “half died” (死亡者半).</li>
<li>Both become very sparse after 1100, while the medieval sources do not (Figure 1).</li>
</ul>
<p>We therefore went back to the chronicles themselves and recorded words rather than diseases.</p>

<h2>3. How the record was built, step by step</h2>
<h3>3.1 The texts</h3>
<p>We used printed editions that the National Diet Library (NDL) has scanned and made searchable: mainly the <i>Kokushi taikei</i> 國史大系 of 1901–05. Table 1 shows which texts cover which period. We used one main chronicle for each period, so that no event is counted twice.</p>
<table class="avoid">
<tr><th>Period</th><th>Texts</th><th>Character of the record</th></tr>
<tr><td>697–887</td><td>The six national histories (六国史): {J('続日本紀')}, {J('日本後紀')} (with {J('類聚国史')} and {J('日本逸史')} for its lost books), {J('続日本後紀')}, {J('文徳実録')}, {J('三代実録')}</td><td>Provinces report outbreaks; the court sends medicine and relief.</td></tr>
<tr><td>888–1259</td><td>{J('日本紀略')}, {J('扶桑略記')}, {J('本朝世紀')}, {J('百錬抄')}</td><td>Centred on the capital; rites and prayers dominate. The density of entries differs greatly between these texts.</td></tr>
<tr><td>1180–1266</td><td>{J('吾妻鏡')}</td><td>The Kamakura shogunate; includes the illnesses of individual lords.</td></tr>
<tr><td>1260–1467</td><td>{J('続史愚抄')}, {J('後鑑')}</td><td>Compilations of the 17th–19th centuries that quote diaries and documents, many now lost.</td></tr>
<tr><td>c. 1000–1470</td><td>Court diaries (古記録), searched in the full-text database of the Historiographical Institute, University of Tokyo</td><td>Daily records of nobles. We kept only counts from this database, as its terms of use require.</td></tr>
</table>
<p class="note">Table 1. Texts used. We also read three era chronologies ({J('一代要記')}, {J('皇代記')}, {J('皇年代畧記')}) for the reasons given for changes of era name.</p>

<h3>3.2 From printed page to text</h3>
<p>The NDL provides machine-read text (optical character recognition) for each scanned page. It reads printed classical Chinese reasonably well but makes errors. For 1044, for example, the phrase {J('疾疫殊盛')} “pestilence was especially severe” appears as {J('孩歿殊蹙')}, and the small reading marks (訓点) of the edition turn into stray kana. We did not correct or normalise any character. Each passage keeps a reference to its NDL volume and page image, so that every reading can be checked against the scan.</p>

<h3>3.3 Dividing the text into entries and dating them</h3>
<p>We divided each chronicle into entries at the circle marks (○) of the printed edition and gave each entry the year of the nearest preceding year heading (era name and year), converted to the Western calendar. For the later chronicles, where headings are irregular, we checked this against the running heads at the top of each printed page. For the main texts more than 99% of entries agree within one year [source].</p>
<p>Dating remains the largest single source of error. When we compared our results with Fujiki Hisashi’s chronology (section 4.3), we examined five years that he has and we lacked. In every case the passage was in our texts, but in four of them our procedure had placed it one or two years too early, and in the fifth the classification was wrong [source]. In the case of the smallpox years 735 and 790, entries in {J('類聚国史')} that combine several years were dated to the wrong year as well. These corrections are recorded but not yet applied throughout.</p>

<h3>3.4 Finding the illness words</h3>
<p>An entry counts as mentioning illness if it contains one of the words in our list, exactly as written. We built the list from words already known to us and from all compounds containing the sickness radical 疒 that occur in the texts, and added kana words and phrases about death. Variant forms are kept apart: {J('皰瘡')} and {J('疱瘡')} are counted separately, as are {J('赤斑瘡')} and {J('赤班瘡')}. The search found 1,072 passages in the chronicles that mention illness. Table 2 gives the most important words.</p>
<table class="avoid">
<tr><th>Word</th><th>Reading</th><th>Meaning</th><th>Where it occurs</th></tr>
<tr><td>{J('疫')}, {J('疾疫')}, {J('疫癘')}</td><td><i>eki, shitsueki, ekirei</i></td><td>pestilence, epidemic (general)</td><td>Throughout; 疫癘 clusters in the 9th–10th c.</td></tr>
<tr><td>{J('飢疫')}</td><td><i>kieki</i></td><td>famine and pestilence (one word)</td><td>27 outbreak passages</td></tr>
<tr><td>{J('咳病')}, {J('痢')}, {J('瘧')}</td><td><i>gaibyō, ri, okori</i></td><td>cough sickness, flux, intermittent fever</td><td>Rare in the chronicles, common in the diaries</td></tr>
<tr><td>{J('豌豆瘡')} / {J('裳瘡')}</td><td><i>endōsō</i> (reading uncertain) / <i>mogasa</i></td><td>“pea sores” / its popular name</td><td>735 and 790 only</td></tr>
<tr><td>{J('皰瘡')}, later {J('疱瘡')}</td><td><i>hōsō</i></td><td>blister sores; later the usual word for smallpox</td><td>From 850; 皰 not after 1036</td></tr>
<tr><td>{J('赤斑瘡')} / {J('赤班瘡')}</td><td><i>akamogasa</i></td><td>red-spotted sores; later the usual word for measles</td><td>737, 998, then 13th–15th c.</td></tr>
<tr><td>{J('天行')}, {J('時行')}</td><td><i>tengyō, jigyō</i></td><td>“seasonal” illness; often a forecast, not an event</td><td>Throughout</td></tr>
</table>
<p class="note">Table 2. Main illness words. Readings follow standard dictionaries [literature]; we would welcome corrections.</p>

<h3>3.5 Reading each passage</h3>
<p>A word is not an event. A passage containing 疫 may report an outbreak, but it may also record a prayer, a divination that pestilence is to be feared, the illness of one person, or a reference to an epidemic in an earlier year. To sort the 1,072 passages, we gave each one to a computer language model (Claude, by Anthropic) with fixed written instructions. For every passage the model had to state what kind of record it is (Table 3), whether it refers to another year, where the illness occurred, and whether deaths are mentioned. Every answer had to be supported by a quotation copied exactly from the passage, and a separate program checked that each quotation really occurs in the text. We ran the procedure twice and kept only the answers on which both runs agreed.</p>
<table class="avoid">
<tr><th>Kind of record</th><th class="num">Passages</th><th>Kind of record</th><th class="num">Passages</th></tr>
<tr><td>Outbreak reported as happening now</td><td class="num">402</td><td>Reference to an earlier outbreak</td><td class="num">60</td></tr>
<tr><td>Illness of one named person</td><td class="num">216</td><td>Era name changed because of illness</td><td class="num">33</td></tr>
<tr><td>Rite or prayer against illness</td><td class="num">133</td><td>Not about illness</td><td class="num">49</td></tr>
<tr><td>Forecast or divination</td><td class="num">98</td><td>Unclear, or the two runs disagree</td><td class="num">81</td></tr>
</table>
<p class="note">Table 3. The 1,072 chronicle passages by kind of record. The two runs agreed on 94% of passages; 98.5% of the quotations were exact.</p>
<p>The model was used only for this sorting, never as a source of facts, and its results are a draft. Agreement between two runs of the same model shows consistency, not correctness. A specialist needs to check a sample, especially the 64 passages on which the two runs disagreed.</p>

<h3>3.6 Known weaknesses</h3>
<ul>
<li>Dating errors of one or two years, mainly in {J('扶桑略記')}, {J('百錬抄')} and {J('吾妻鏡')} (section 3.3).</li>
<li>Kana texts such as {J('栄花物語')}, letters such as those of Nichiren, and local chronicles are not yet included.</li>
<li>The diary database does not contain the full text of every diary; for example, almost none of the daily text of {J('中右記')} for 1119, 1127 and 1134 is there [source].</li>
<li>We do not know whether variant forms such as 皰/疱 and 斑/班 go back to the manuscripts or to the modern editors.</li>
</ul>

<h2>4. What the record shows about the sources</h2>
<h3>4.1 Who writes decides what is recorded</h3>
<p>The type of source changes every few centuries, and with it the record. In the national histories of the 8th and 9th centuries, provinces report outbreaks and the court responds with medicine (給藥) and relief (賑給). From the 10th century the chronicles of the capital record mostly sutra readings (讀經), purifications (大祓) and offerings (奉幣). Mentions of death fall from 42% of outbreak passages in the 9th century to 30% in the 11th and 6% in the 12th. Reports move from named provinces to “the realm” or the capital. These are changes in how the record was kept, and they should not be read as changes in disease or mortality [hypothesis].</p>
<h3>4.2 Many mentions of illness are not outbreak reports</h3>
<p>Only 402 of the 1,072 passages (37%) report an outbreak happening at that time. In the 12th to 14th centuries the share falls to between a quarter and a third. A list of years in which illness words occur, which is what a simple search produces, therefore mixes outbreaks with rituals, forecasts and the illnesses of individuals.</p>
<h3>4.3 The thinning of the modern catalogues after 1100 is the compilers’ doing</h3>
<p>Fujiki Hisashi’s 『日本中世気象災害史年表稿』 (2007) lists disasters with their sources from 901 onward. It was compiled independently of our work and of Fujikawa. Figure 1 compares the number of years with epidemic records per century. Fujiki and our sources stay at the same level through the 12th–14th centuries, while Ogashima almost disappears and Fujikawa stays low. About half of all years named in either Fujiki’s list or ours are named in both; most of the remaining differences come from our dating errors and from sources we have not yet read [source].</p>
<div class="fig">{svg('fujiki.svg','92%')}<div class="caption">Figure 1. Years with epidemic records per century, 901–1467: our sources, Fujiki (2007), Fujikawa (1912) and Ogashima (1894).</div></div>
<h3>4.4 Words follow the kind of source</h3>
<p>The chronicles almost always say 疫, “pestilence”. The court diaries speak of cough sickness (咳病), flux (痢) and intermittent fever (瘧), between 6 and 30 times more often than the chronicles of the same years. A change in vocabulary is therefore first of all a change of writer. The sources also record popular names and say so: {J('俗曰裳瘡')} “commonly called <i>mogasa</i>” (735), {J('世號之稻目瘡')} “the world calls it <i>inamegasa</i>” (998). These glosses make the vocabulary a subject of study in its own right.</p>

<h2 class="pagebreak">5. Smallpox, measles, and the words for sores</h2>
<p>The early history of smallpox in Japan matters to historians of disease far beyond Japan, so we examined the words for sores closely. Figure 2 shows the words and when they occur.</p>
<div class="fig">{svg('poxfig.svg','100%')}<div class="caption">Figure 2. Words for sores in the chronicles, by century. The number is the count of passages; darker circles contain more outbreak reports.</div></div>
<h3>5.1 What the chronicles say</h3>
<p>Four passages carry most of the evidence. We quote the machine-read text as it stands; corrections of obvious reading errors are given in square brackets.</p>
<ul>
<li><b>735</b> ({J('扶桑略記')}; the same text is in {J('続日本紀')}): {J('自夏至冬。天下忠[患]豌豆瘡。俗日[曰]裳瘡。天[夭]死者多。')} “From summer to winter the whole realm suffered from pea sores, commonly called <i>mogasa</i>. Many died young.”</li>
<li><b>790</b> ({J('類聚国史')}, from {J('続日本紀')}): {J('京畿男女年卅已下者。悉發豌豆瘡。')} “In the capital region, men and women aged thirty and under all broke out in pea sores.” The writers noticed that older people were spared.</li>
<li><b>850</b> ({J('類聚国史')}): {J('京師及畿外。多忠[患]皰瘡。死者甚衆。天平九年。及弘仁五年。有此瘡患。')} “In the capital and beyond many suffered from blister sores, and very many died. This sore sickness occurred in Tenpyō 9 [737] and Kōnin 5 [814].” The court regarded it as one disease that returns.</li>
<li><b>998</b> ({J('日本紀略')}): {J('天下衆庶煩疱瘡。世號之稻目瘡。又號赤疱瘡。天下無免此病之者。')} “Everyone in the realm suffered from blister sores; the world calls it <i>inamegasa</i>, also red blister sores. Nobody escaped this illness.” This outbreak is usually identified as measles [literature].</li>
</ul>

<h3>5.2 The government order of 737</h3>
<p>The only detailed description of the disease is in an order of the Council of State (太政官符) dated 天平九年六月廾六日 (737), preserved in {J('類聚符宣抄')}, book 3, “Epidemics” (疾疫事). We read it in the edition of the Imperial Household Ministry (1930; NDL, page images 69–70). It is addressed to the governors of six regions and begins: {J('是疫病名赤班瘡')} “This epidemic is called red-spotted sores”. Its account of the illness, in our translation, is as follows.</p>
<ul>
<li><b>Course.</b> At first it resembles intermittent fever. Before the sores appear, the sick lie in bed for three to four or five to six days. The sores then take three to four days. The limbs and organs burn as if on fire and the sick crave cold water, which they must not drink. As it eases, diarrhoea follows, which can turn into bloody flux.</li>
<li><b>Further troubles.</b> Cough (glossed しはぶき), vomiting, vomiting blood, nosebleed. “Of these, diarrhoea is the most urgent.” Mouth and tongue may be ulcerated.</li>
<li><b>Care.</b> Keep the belly wrapped and warm; lie on a mat on a raised bed, not on the ground; give gruel. No fresh fish or meat, raw fruit or vegetables, cold water or ice; for twenty days after recovery no bathing, sexual intercourse, or going out in wind and rain. “Do not use pills or powders.” Where households lack food for gruel, the province is to give it from official stores.</li>
<li><b>Occasion.</b> “Since the fourth month the capital and the home provinces have all lain sick with the epidemic, and many have died.”</li>
</ul>
<p class="note">In one place, between the onset and the fever, the machine-read text mixes up the columns of the page. Our reading of that sentence agrees with the usual interpretation [literature] but needs the page image.</p>

<h3>5.3 A medieval list of the returns</h3>
<p>In the same book of {J('類聚符宣抄')}, under the heading {J('皰瘡事')} “On blister sores”, a note lists twelve years in which the disease occurred, from 天平七年 (735) to 長元九年 (1036), with the number of years between them. Nine of the twelve agree with the outbreak reports in our chronicles (Figure 3). For 814 (弘仁五年) and 879 (元慶三年) our chronicles contain no report of sores, and for 1036 only the death of the empress 威子 from 皰瘡. We do not know whether the compiler or a later reader wrote this note, and several numbers in the printed text are corrected by the editors.</p>
<div class="fig">{svg('poxlist.svg','96%')}<div class="caption">Figure 3. The years in the note 皰瘡事 (upper row) and the years with outbreak reports using a word for sores in our chronicles (lower row). Solid circles: years in both.</div></div>

<h3>5.4 Smallpox or measles?</h3>
<p>The sources establish beyond doubt a named disease with sores, which killed many, spread over the whole country, and returned at intervals that contemporaries counted. In 790 it spared people over thirty. This pattern fits an acute infection that leaves lifelong immunity, which is true of smallpox and of measles alike [hypothesis].</p>
<p>The usual identification is smallpox: the name “pea sores” in 735 and 790, the bleeding described in 737, and very high mortality among adults support it (Fujikawa 1912; Farris 1985). Kawasaki Akira (2020) argues that names in the Nara period did not distinguish between diseases, so that 豌豆瘡, 疫瘡 and 赤斑瘡 refer to one illness [literature]. A minority reading takes 737 as measles: the order itself uses the name later used for measles, and the short phase of sores, the cough and the diarrhoea fit measles well. We found this reading in the Heibonsha encyclopaedia (entry はしか), but have not been able to trace who first proposed it [literature].</p>
<p>Biology cannot yet decide the question. No ancient DNA of either virus has been recovered from Japan. Smallpox virus recovered from eleven people of about 600–1050 in northern Europe belongs to a lineage that has since died out (Mühlemann et al. 2020), so early smallpox need not have behaved like the smallpox of recent centuries. Measles may have existed since the sixth century BCE (Düx et al. 2020).</p>
<p>Our working conclusion is that a recognised, recurring and deadly “sore disease” is secure; smallpox is the more likely reading for 735 and 790; and 737 remains open, possibly measles or both diseases together [hypothesis]. A further point concerns frequency. If the court diaries are added, the gaps between sore epidemics seem to shorten after 1000, as if smallpox had become a disease of childhood. In the chronicles alone the gaps grow longer. The diaries record illness wherever they survive, so this pattern reflects the documentation. Whether smallpox became a childhood disease in medieval Japan can only be tested from evidence on the age of the sick.</p>

<h2>6. Climate, in brief</h2>
<p>Our original question was whether epidemics were more frequent after unusually wet or dry summers. We compared the record with a reconstruction of summer humidity in central Japan from tree rings (Nakatsuka et al. 2020) in many ways: year by year, the year after, extreme years only, longer periods, the chronicles and the diaries separately, outbreaks only and severe outbreaks only. None of these comparisons showed a reliable relationship. Famine, which should follow bad summers, showed none either. We conclude that the record is at present too uneven for this question, because changes in who was writing outweigh any effect of climate.</p>

<h2>7. The database</h2>
<p>We can provide the record as a table (Excel and CSV): one row for each of the 1,072 chronicle passages, with the year, the source, the NDL volume and page image, the full machine-read text, the illness words, the draft classification with its supporting quotation, a machine English summary, and a column noting the errors we have already found. It contains no material from the diary database. The classifications are a draft and have not yet been checked by a specialist.</p>

<h2>8. Where your judgement would help most</h2>
<ol>
<li>Is the selection of texts in Table 1 reasonable, and which important sources are missing for the 8th–15th centuries?</li>
<li>Is it sound to treat the Edo-period compilations ({J('続史愚抄')}, {J('後鑑')}) as the main record for 1260–1467?</li>
<li>Are the readings and meanings in Table 2 correct, and are there illness words we have overlooked?</li>
<li>Do the variants 皰/疱 and 斑/班 go back to the manuscripts or to the modern editors?</li>
<li>Do the categories in Table 3 fit the way these sources speak of illness? Would you be willing to check a small sample?</li>
<li>Who first read the disease of 737 as measles, and how do you judge that reading?</li>
<li>Who wrote the note 皰瘡事 in {J('類聚符宣抄')}, and where do the years 814 and 879 come from?</li>
<li>Which sources could tell us the age of people who fell ill with 疱瘡 in the medieval period?</li>
</ol>

<h2>References</h2>
<ol class="refs">
<li>Düx, A., et al. 2020. Measles virus and rinderpest virus divergence dated to the sixth century BCE. <i>Science</i> 368: 1367–1370. doi:10.1126/science.aba9411.</li>
<li>Farris, W. W. 1985. <i>Population, Disease, and Land in Early Japan, 645–900</i>. Cambridge, MA: Harvard University Press.</li>
<li>Fujikawa Yū 富士川游. 1912. 『日本疾病史』. Tokyo.</li>
<li>Fujiki Hisashi 藤木久志 (ed.). 2007. 『日本中世気象災害史年表稿』. Tokyo: Kōshi shoin.</li>
<li>Jannetta, A. B. 1987. <i>Epidemics and Mortality in Early Modern Japan</i>. Princeton: Princeton University Press.</li>
<li>Kawasaki Akira 川﨑晃. 2020. 万葉びとの病と医療 (24). <i>Modern Media</i> 66(2): 24–28.</li>
<li>Mühlemann, B., et al. 2020. Diverse variola virus (smallpox) strains were widespread in northern Europe in the Viking Age. <i>Science</i> 369: eaaw8977. doi:10.1126/science.aaw8977.</li>
<li>Nakatsuka, T., et al. 2020. A 2600-year summer climate reconstruction in central Japan by integrating tree-ring stable oxygen and hydrogen isotopes. <i>Climate of the Past</i> 16: 2153–2172.</li>
<li>Ogashima Hatasu 小鹿島果. 1894. 『日本災異志』. Tokyo.</li>
<li>『類聚符宣抄』. 1930. Tokyo: Kunaishō zushoryō. NDL Digital Collections, PID 1215371.</li>
</ol>
'''
html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Epidemics in Japanese written sources, 698–1467</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@400;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>{body}</body></html>'''
open('/home/user/honjo/report.html', 'w').write(html)
print('ok')
