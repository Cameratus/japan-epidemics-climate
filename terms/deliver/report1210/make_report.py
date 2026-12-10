"""Report for Adam, 10 Dec 2026: pox terminology without retrospective diagnosis (BRIEF mode, light-brief-pdf). v0.1"""
import json,shutil,re
T='/mnt/project-files/terms/'; D=T+'deliver/report1210/'; F=T+'deliver/decks/talk1211/'
shutil.copy(T+'step18/syobyo_montage_12lines.png',D+'montage.png')
svg=lambda n: re.sub(r'width="\d+" height="\d+"','',open(F+n+'.svg').read(),count=1)
EV=json.load(open(T+'step17/v02_eval_v0.1.json')); OC=json.load(open(T+'step18/ocr2_compare_v0.1.json'))['summary']
P=EV['pairwise']; H=EV['vs_hand']
css=open(D+'brief.css').read()
def k(x): return f'{x:.2f}'
html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Pox without diagnosis: report</title>
<style>{css}
.jp{{font-family:"Noto Serif JP","WenQuanYi Zen Hei",serif}}
.fig svg text{{font-family:Carlito,"WenQuanYi Zen Hei",sans-serif}}
</style></head><body>
<div class="kicker"><span></span>Japanese epidemics · working report</div>
<h1>Pox without diagnosis: what medieval Japanese chronicles say about eruptive disease, 700–1467</h1>
<div class="meta">Prepared for Adam Izdebski by Claude · 10 December 2026 · for the talk on 11 December</div>
<p class="lead">This report gathers the results of the last two days in the new framing: what the sources themselves say about the presence and absence of eruptive diseases, without retrospective diagnosis. The climate comparison is reported as a secondary, negative result. The slide deck follows the same order.</p>

<h2>1. Summary</h2>
<ul>
<li><b>Names shift while events stay.</b> The epidemic of 735–737 carries three names in three contemporary documents: 豌豆瘡 <i>wandōsō</i> “pea sores” with the popular 裳瘡 <i>mogasa</i>, 赤班瘡 <i>akamogasa</i> “red-spot sores”, and 疫瘡 <i>ekisō</i> “epidemic sores”. The government order of 737 describes the course of the illness in detail but does not, of course, identify a pathogen.</li>
<li><b>Two eruptive categories from about 1000.</b> 疱瘡/皰瘡 <i>hōsō</i> “blister sores” becomes the standard word in the 900s. A separate “red” illness (赤疱瘡, 赤斑瘡) appears in 998 and is routine after 1200. In 1077 one chronicle entry separates the two explicitly. Age (small children) and appearance are the markers the sources use. Equating the pair with smallpox and measles is a modern step.</li>
<li><b>Visibility changes.</b> Before 900 records come from state relief and are datable (Honjō’s Type A). After 1200 pox is seen increasingly through the bodies of emperors and shoguns. A count of pox years measures what the court noticed.</li>
<li><b>Machine reading works if checked.</b> Three model families tagged all 1,072 passages with the new scheme (v0.2, with Honjō’s categories). Gemini and DeepSeek agree with a close reading of 242 pox passages at κ {k(H['gemini']['outbreak_kappa'])} and {k(H['deepseek']['outbreak_kappa'])} on whether an outbreak is going on; Claude Haiku is weaker ({k(H['claude']['outbreak_kappa'])}).</li>
<li><b>The printed-page OCR is the weak link for pox.</b> NDL’s OCR prints 瘡病 “sore illness” {OC['NDL_瘡病_lines']} times where the page has 瘧病 “intermittent fever”. Two other OCR systems catch this only partly, and sometimes all three agree on the wrong reading. Only the scan settles it.</li>
<li><b>Climate: no robust association</b>, and the famine control failed too. The terminology and the record types are the main result.</li>
</ul>

<h2>2. The question, and why it matters outside Japan</h2>
<p>Ancient DNA has unsettled the history of pox. Variola genomes from 7th–10th-century northern Europe belong to extinct sister lineages rather than to the virus of modern smallpox, and the common ancestor of modern variola may be much younger than the textual record suggests (Mühlemann et al. 2020). Newfield, Duggan and Poinar (2022) drew the consequence for historians: texts alone cannot confirm smallpox, and labels such as “the Antonine smallpox” should be dropped. Measles, by contrast, diverged from rinderpest around the 6th century BCE (Düx et al. 2020), so it is old enough to appear in our sources.</p>
<p>Japan’s epidemic of 735–737 is a textbook smallpox case in English-language historiography (Farris 1985; Jannetta 1987; Suzuki 2011), but it rests entirely on written sources. Instead of asking which virus caused it, we ask what the sources say: which names, which descriptions, which people, which kinds of record. A continuous, dated court record in one written language from 698 to the 15th century is an unusual witness for that question.</p>

<h2>3. Sources and method</h2>
<p>The corpus is thirteen chronicles and compilations in the <i>Kokushi taikei</i> edition (1897–1901), full text from the National Diet Library (NDL), 698–1467. One chronicle per period carries the annual series; the Shiryōhensanjo diary database is a second layer. A word search for disease terms produced 1,072 passages, each kept with its original characters, source, frame and date (dating checked against the page running heads).</p>
<ol class="steps">
<li><b>Tagging scheme v0.2</b> (prompt JP-EPI-TAG v0.2): is an outbreak going on (yes / implied / no / unclear); record types (emergency relief, after-the-fact relief, rite, forecast, era change, report, personal illness, not illness); extent; deaths; who fell ill; symptoms; popular name; every field with a verbatim quote. Record types after Honjō Fusako.</li>
<li><b>Three model families</b> ran the full set at temperature 0: Claude Haiku 5.5, DeepSeek V4.1 Flash, Gemini 3.7 Flash. Cost about 4.5 USD in total (Gemini 4.0 of it, because it cannot run without reasoning).</li>
<li><b>Close reading</b> of all 242 passages with pox-related words (Claude, 9 December), used as the reference.</li>
<li><b>Second OCR</b> on 370 printed lines with pox or fever glyphs from 174 pages: page images captured through the browser on Adam’s Mac, read by PaddleOCR and the Qwen 3.7 Plus vision model, compared with NDL’s text.</li>
</ol>

<h2>4. What the sources say about pox</h2>
<h3>One epidemic, three names (735–737)</h3>
<blockquote><p><span class="jp">天下患豌豆瘡 俗曰裳瘡 夭死者多</span> “The whole realm suffered from <i>wandōsō</i>, popularly called <i>mogasa</i>; many died young.” <span class="ref">(Shoku Nihongi, 735)</span></p>
<p><span class="jp">是疫病名赤班瘡</span> “This epidemic is called <i>akamogasa</i>.” It begins like a fever; after three to six days in bed an eruption appears; the body burns and craves cold water; diarrhoea, cough, vomiting and nosebleed follow. Care: keep the belly warm, gruel, no pills. <span class="ref">(Government order of 737, in Ruijū fusenshō)</span></p></blockquote>
<p>The order is a clinical description, not a diagnosis. Modern readers derive opposite identifications from it: smallpox for most historians, measles in some Japanese reference works.</p>
<div class="fig">{svg('fA')}<div class="caption">Figure 1. Words for eruptive illness per century, in the 242 hand-read passages where the word means pox sores. Numbers are passages. Kana texts are not included.</div></div>
<h3>When do the sources tell two illnesses apart?</h3>
<p>In 998 the chronicles call the same epidemic 稻目瘡 <i>inamegasa</i> or 赤疱瘡 <i>akamogasa</i> (<i>Nihon kiryaku</i>) and 赤斑瘡 (<i>Fusō ryakki</i>). In 1077 <i>Hyakurenshō</i> separates them: “from the palace to the commoners all were ill with 赤斑瘡; two princes died of 疱瘡.” From the 13th century the “red” illness is linked to small children (1226; a four-year-old heir in 1256), and a local chronicle equates it with ハシカ <i>hashika</i>, today’s word for measles (1405, 1441). 痘瘡 <i>tōsō</i>, the later medical term for smallpox, appears from 1373. Earlier descriptions record age (“men and women under thirty”, 790 and 947) and appearance (sores “like millet or like beans”, 947).</p>
<div class="box"><p>The court record keeps a stable two-way distinction between eruptive illnesses from about 1000 to 1467, based on appearance and age. That is a finding about the sources. Calling the two smallpox and measles is an inference that the texts do not require.</p></div>
<div class="fig">{svg('fB')}<div class="caption">Figure 2. Years per century with an outbreak of pox sores (red) and years in which only named persons are reported ill (grey). From the close reading.</div></div>
<p>Pox outbreak years stay at 4–10 per century from the 900s; the 800s have only one, probably a gap in the record rather than in the disease. After 1200 the grey years grow: the illness is known because rituals for rulers were recorded.</p>

<h2>5. Reading the word, not counting it</h2>
<div class="fig">{svg('fC')}<div class="caption">Figure 3. What the 242 passages with 瘡 “sore” and a pox-like context turn out to mean, per century.</div></div>
<p>A word count without reading would inflate pox precisely in the 14th century, where 17 “sore” passages are fevers misread by the OCR, and would count single sores and wounds of named persons as epidemics.</p>
<h3>The OCR trap: 瘡病 is 瘧病</h3>
<div class="fig"><img src="montage.png" style="width:62%"><div class="caption">Figure 4. Twelve printed lines that NDL’s OCR reads as 瘡病. On the scan every one has 瘧 (fever), e.g. <span class="jp">東宮瘧病可發給之日也</span> “the day the crown prince’s fever attack was due”.</div></div>
<table><tr><th>Reader</th><th>Lines with 瘡病 in NDL</th><th>reads 瘧病 instead</th></tr>
<tr><td>NDL OCR</td><td>{OC['NDL_瘡病_lines']}</td><td>2 elsewhere</td></tr>
<tr><td>PaddleOCR</td><td>–</td><td>{OC['NDL_瘡病_witness_reads_瘧病']['Paddle']}</td></tr>
<tr><td>Qwen 3.7 Plus vision</td><td>–</td><td>{OC['NDL_瘡病_witness_reads_瘧病']['Qwen-VL']}</td></tr>
<tr><td>Both second readers</td><td>–</td><td>{OC['NDL_瘡病_both_witnesses_瘧']}</td></tr></table>
<p>At this print size 瘡 and 瘧 differ only in the inner component, and all three machines are drawn to the commoner glyph. The context (attack days, healers, “it settled”) points to fever in every case I checked; 瘡病 is not a standard term. Median character difference on these 370 lines: NDL against Qwen {OC['median_cer_NDL_vs_Qwen-VL']*100:.0f}%, against Paddle {OC['median_cer_NDL_vs_Paddle']*100:.0f}%. The second readers also recover lost 皰 in 8 lines. Machine agreement is not proof; only the scan is.</p>

<h2>6. Source criticism after Honjō Fusako</h2>
<p>Honjō’s categories distinguish emergency relief sent when an outbreak was reported (Type A, date close to the outbreak), tax relief granted afterwards (Type B, dated by the measure), rites against a predicted epidemic (from 758, routine after 796), and vague “realm-wide” statements. She also cautioned against reading the series causally and recommended qualitative case analysis.</p>
<div class="fig">{svg('fD')}<div class="caption">Figure 5. Years per century with each record type, where DeepSeek and Gemini agree.</div></div>
<p>Type A falls from 35 years in the 700s to 20 in the 800s and 2 in the 900s, then disappears; Type B peaks in the 800s; forecast rites concentrate in the 800s. The reporting system that made early epidemics datable decayed in the 9th century, which is Honjō’s point. For later centuries, “outbreak years” are of a different kind.</p>

<h2>7. How far can the machine tagging be trusted?</h2>
<div class="fig">{svg('fE')}<div class="caption">Figure 6. Cohen’s κ between each model and the close reading of 242 pox passages.</div></div>
<table><tr><th>Pair (1,072 passages)</th><th>Outbreak agree</th><th>κ</th><th>κ Type A</th><th>κ Type B</th><th>κ forecast</th></tr>
{''.join(f"<tr><td>{a}</td><td>{P[a]['outbreak_agree']*100:.0f}%</td><td>{k(P[a]['outbreak_kappa'])}</td><td>{k(P[a]['rt_A_emergency']['kappa'])}</td><td>{k(P[a]['rt_B_posthoc']['kappa'])}</td><td>{k(P[a]['rt_forecast']['kappa'])}</td></tr>" for a in P).replace('claude','Haiku').replace('deepseek','DeepSeek').replace('gemini','Gemini').replace('_vs_',' vs ')}
</table>
<p>DeepSeek and Gemini agree with each other (outbreak κ {k(P['deepseek_vs_gemini']['outbreak_kappa'])}) and with the close reading. Haiku tags “report” and Type B too readily. Type B is the hardest category for all models, as one would expect from a judgment about timing. Quotes are verbatim in 95–99.7% of records. Practical rule: keep tags on which two families agree, send disagreements to a human.</p>

<h2>8. Climate: a secondary, negative result</h2>
<p>Annual epidemic years were tested against tree-ring oxygen isotopes from central Japan (Nakatsuka et al. 2020) and an East Asian temperature reconstruction, year by year, in multidecadal bands, for wet and dry extremes, per disease word and for diaries alone. Nothing survives correction for multiple tests; two nominal hits were trend artefacts. The famine series used as a positive control also showed no association, so these tests have little power with this record. Read with Section 6, the series is better understood as a record of naming and noticing than of incidence.</p>

<h2>9. Novelty: what exists and what is new</h2>
<ul>
<li><b>Diagnosed series.</b> Fujikawa Yū (1912) and Hattori Toshirō (1945–71) assigned modern diseases to records; Farris, Jannetta and Suzuki build on such series. Hamano (2004) digitised Fujikawa and Ogashima (480 records): only 43% map to a modern disease name.</li>
<li><b>Fujiki Hisashi’s chronology</b> of medieval disasters (13,578 rows, 901–1650) is the richest list, but mixes modern paraphrase (about 13% of rows) with quotation, mixes individual and collective illness, and dates retrospective mentions by the date of writing.</li>
<li><b>Honjō Fusako</b> studies epidemic vocabulary and conceptions qualitatively (2022 talk, 2023 book).</li>
<li><b>Our contribution</b>: a term-faithful, source-attributed series with record-type criticism, every passage tagged by several model families and checked against a close reading and the printed page. As far as we have found, no term-level series of this kind is published. A Japanese historian should test this claim; Japanese-language work on 疱瘡/赤斑瘡 terminology in the history of medicine has not yet been searched systematically.</li>
</ul>

<h2>10. New sources: Meigetsuki and Nichiren</h2>
<p><i>Meigetsuki</i>, the diary of Fujiwara no Teika (NDL edition 1911–12, vols. 2–3, 1207–1235): 218 term hits, most of them Teika’s own illnesses. Collective epidemics in 1225 (missed by our chronicle pool), 1227 (an official order about 赤班瘡) and 1235 (“the young all have 疱瘡”). In 1233 a cough was “popularly called the barbarian illness” (夷病) because barbarians had entered the capital: a disease named by its supposed origin. Nichiren’s letters form a separate layer of testimony, not counted in the series.</p>
<p>Nichiren’s letters (<i>Kōso ibunroku</i>, 1935, NDL OCR; first-pass rule classification, not yet read by a specialist) speak of contemporary epidemics in two episodes. For 1257–1260 a retrospective list names an earthquake, a storm, a famine and a “great epidemic” in 1259–60. For 1277–1279 several letters mention “the great epidemic of last year and this year”. Our chronicle and diary series has 1259, 1260 and 1277 but not 1278–79, so Nichiren is the main witness for those two years and an independent one for 1259–60. Statements such as “more than half of the people died” belong to an argument that disasters punish the persecution of the Lotus Sutra: they show that an epidemic was perceived, not how many died. Dates are editorial. The letters also show a trap for kana searches: はしか <i>hashika</i> (measles) is almost always はしかず “is not equal to” or はじかみ “ginger”.</p>

<h2>11. Limits and next steps</h2>
<ul>
<li>The close reading is Claude’s, not a Japanologist’s; it is the reference for the models but needs expert review.</li>
<li>The second OCR covered only pox lines. A full pass (every page where NDL and a second reader disagree on a disease word or a date) is cheap: Qwen vision costs about 0.01 USD per 100 lines.</li>
<li>Kana texts (<i>Eiga monogatari</i>’s もがさ, あかもがさ) are outside the kanji search and should be added for the vocabulary study.</li>
<li>The correction tool proposed by Jakub Sypiański (scan beside text, record-type labels) is parked for the Japanese historian who joins.</li>
</ul>
<div class="sources"><b>References.</b> Düx, A. et al. 2020. Measles virus and rinderpest virus divergence dated to the sixth century BCE. <i>Science</i> 368: 1367–70. · Farris, W. W. 1985. <i>Population, Disease, and Land in Early Japan, 645–900</i>. Harvard. · Hamano Kiyoshi 2004. 『日本疾病史』データベース化の試み. <i>Kansai daigaku keizai ronshū</i> 54. · Honjō Fusako 2023. 『疫病の古代史』; paper excerpt, hdl.handle.net/2433/250098. · Jannetta, A. B. 1987. <i>Epidemics and Mortality in Early Modern Japan</i>. Princeton. · Mühlemann, B. et al. 2020. Diverse variola virus (smallpox) strains were widespread in northern Europe in the Viking Age. <i>Science</i> 369: eaaw8977. · Nakatsuka, T. et al. 2020. A 2600-year summer climate reconstruction in central Japan by integrating tree-ring stable oxygen and hydrogen isotopes. <i>Climate of the Past</i> 16: 2153–72. · Newfield, T. P., Duggan, A. T. and Poinar, H. 2022. Smallpox’s antiquity in doubt. <i>Journal of Roman Archaeology</i> 35: 897–913. · Suzuki, A. 2011. Smallpox and the epidemiological heritage of modern Japan: towards a total history. <i>Medical History</i> 55: 313–18. · Fujiki Hisashi (ed.). 『日本中世気象災害史年表稿』.<br>Data and code: repository japan-epidemics-climate, terms/step16–18, code/v02_eval.py, ocr2_*.py; decisions in terms/DECISIONS.md.</div>
</body></html>'''
open(D+'report.html','w').write(html); print('ok')
