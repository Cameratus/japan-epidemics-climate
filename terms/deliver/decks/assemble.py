import json,os,shutil,re
SRC='/home/user/deck2/project/'
NEW=json.load(open('/home/user/pkg/new_slides.json'))
def S(id,body,cls=''): return f'<section id="{id}" class="{cls}">\n{body}\n</section>\n'
J=lambda s:f'<span class="jp">{s}</span>'
def src(n):
    s=open(SRC+'slides/'+n+'.html').read()
    s=s.replace('Your question · Fujikawa','Fujikawa 1912')
    s=s.replace('Chūyūki 1119, 1127 not caught by the diary search; to recheck by hand.','Chūyūki 1119, 1127, 1134: the database holds almost none of its daily text for these years (2, 21, 0 records), so compiler citations cannot be checked there.')
    s=s.replace('diaries such as Chūyūki that our search did not catch.','diaries such as Chūyūki whose daily text the diary database lacks for those years.')
    return s
def card(h,p): return f'<div class="card"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return f'<div class="cols"{" style=\"margin-top:%dpx\""%mt if mt else ""}>'+''.join(c)+'</div>'
def cover(eb,title,lead): return S('cover',f'<p class="eyebrow">{eb}</p>\n<h1>{title}</h1>\n<p class="lead" style="margin-top:36px;width:1400px">{lead}</p>','dark')
def sec(id,eb,title): return S(id,f'<p class="eyebrow">{eb}</p><h1>{title}</h1>','accent')
TLDR=S('tldr','<p class="eyebrow">TL;DR</p><h2>Five results of the pilot</h2>'+cols(
 card('1 · A source-faithful series','Every passage with an illness word in 14 chronicle volumes and court diaries, 698–1467, with verbatim terms, source, frame and record type. No modern disease labels.'),
 card('2 · Compilers are not neutral','Fujikawa (1912) and Ogashima (1894) share 61 of 64 early years, miss 24 years with outbreak reports, label diseases by diagnosis, and thin out after 1100. Fujiki’s 2007 chronology confirms the thinning is theirs.'))+cols(
 card('3 · Words follow genre','Chronicles say “pestilence”, diaries say cough, flux and fever. Fewer than half of the passages with an illness word report an outbreak.'),
 card('4 · No climate signal','Chronicles, diaries alone, outbreaks only, severe years, single terms: null against Nakatsuka δ18O. The famine control fails too.'),
 card('5 · Documentation drives patterns','The “boom” around 1100 and shorter gaps between pox epidemics come from the diaries’ coverage, not from disease.'),mt=24))
METHOD=S('method','<p class="eyebrow">Method in one slide</p><h2>From scanned editions to tagged passages</h2>'+cols(
 card('1 · Text','NDL Digital Collections OCR of printed editions (Kokushi taikei 1901–05 and others): 14 volumes, ≈84,000 dated entries. Diaries: Shiryōhensanjo full-text database (counts only).'),
 card('2 · Date','Era headings → Western year by an era table checked on 112 pairs; a best-path algorithm over headings, checked against page running heads (99% agreement in the main texts).'),
 card('3 · Match','Exact strings, never normalised (皰 and 疱 stay distinct). New terms found by every string carrying the sickness radical 疒.'))+cols(
 card('4 · Read','An LLM classifies each of 1,072 passages (outbreak now, retrospective, rite, forecast, one person ill…) and must quote its evidence verbatim; two runs, only agreement kept. 94% agree; cost 1.3 USD.'),
 card('5 · Test','Nakatsuka 2020 tree-ring δ18O (summer humidity) and Wang 2018 temperature: annual, wet/dry extremes, multidecadal. Famine as positive control, earthquakes as negative control.'),mt=24))
GENRES=S('genres','<p class="eyebrow">Japan in one slide</p><h2>Who wrote about epidemics, 700–1470</h2><table class="t"><tr><th>Period</th><th>Genre</th><th>Voice</th><th>What it records</th></tr>'
 '<tr><td>697–887</td><td>Six National Histories (official annals, classical Chinese)</td><td>the state</td><td>provinces report outbreaks; court sends medicine, relief</td></tr>'
 '<tr><td>888–1260</td><td>court annals, abridged and fragmentary</td><td>the capital</td><td>rites, era changes, pestilence “in the realm”</td></tr>'
 '<tr><td>c. 980–1470</td><td>court diaries of nobles (day by day)</td><td>individuals</td><td>their own and their household’s illness, rumours, rites</td></tr>'
 '<tr><td>1180–1266</td><td>Azuma kagami (warrior government)</td><td>the shogunate</td><td>illness of lords, rites in the east</td></tr>'
 '<tr><td>1260–1467</td><td>Edo-period compilations quoting diaries</td><td>17th–19th c. editors</td><td>selected quotations</td></tr>'
 '<tr><td>1894, 1912</td><td>Ogashima, Fujikawa: modern catalogues</td><td>Meiji scholars</td><td>disasters by type; diseases by modern diagnosis</td></tr></table>'
 '<p class="cap">Every change of genre changes the vocabulary, the density of records and what counts as worth writing down. That is the central problem for any series.</p>')
CALENDAR=S('calendar','<p class="eyebrow">Dates and script</p><h2>What a record looks like</h2>'+cols(
 card('The record',J('是年春。疫瘡大發。')+' … '+J('夏涉秋。公卿以下天下百姓。相繼沒死不可勝計。')+'<br>“This year [737], in spring, pestilent sores broke out widely … [through] summer into autumn, from the high nobles down to the common people of the realm, they died one after another, more than could be counted.” Shoku Nihongi, NDL OCR (PID 991092, frame 113); … = text left out here.'),
 card('What a machine must handle','Era name + year + lunar month + sexagenary day; no punctuation in the original; OCR losing characters (越後國疫 read as 越後國首くん); reading marks (kunten) as noise; variant glyphs that are data, not errors.'))+cols(
 card('Words for epidemics',J('疫')+' pestilence · '+J('疱瘡')+' pox sores · '+J('赤斑瘡')+' red-spotted sores · '+J('咳病')+' cough sickness · '+J('痢')+' flux · '+J('瘧')+' intermittent fever · '+J('三日病')+' three-day illness'),
 card('Words that are not epidemics',J('天行')+' “heaven’s course”: often a forecast · '+J('讀經')+' sutra reading: a rite · '+J('御惱')+' the emperor is ill: one person'),mt=24))
AI=S('ai','<p class="eyebrow">For AI and philology</p><h2>What the LLM did well, and where it needs a philologist</h2>'+cols(
 card('Worked','Classification with quoted evidence. A checker verifies every quote as an exact substring. Two runs at different temperatures; only agreement kept. 94% of kinds agree, 98.5% of quotes verbatim. Cheap: 1.3 USD for 1,072 passages.'),
 card('Did not need it','Segmentation, dating, term matching: rules beat the model and are reproducible. The model enters only where meaning is needed.'),
 card('Open','Agreement of two runs of one model is not correctness. No gold standard yet: a Japanologist must label a sample. 64 passages where the runs disagree are the interesting ones.'))+cols(
 card('Philological uncertainty as data','Variant glyph, OCR doubt, edition vs manuscript, quotation chain (Edo compiler → diary → rumour). We have flags (year not sure, cited source, verbatim evidence) but no formal model of uncertainty.'),
 card('Detection, not just counts','Who was writing, how much, about what. Ecology’s occupancy models (detection probability × presence) may fit better than counts [hypothesis].'),mt=24))
QUEST_K=S('questions_k','<p class="eyebrow">Questions for you</p><h2>Where your expertise would change the project</h2><ul class="b">'
 '<li>How should we design a gold standard and inter-annotator test for record type (outbreak vs rite vs forecast) in kanbun?</li>'
 '<li>How to represent quotation chains and editorial layers so that an Edo compiler quoting a lost diary is not counted as a medieval record?</li>'
 '<li>Can a model read variant glyphs (皰/疱, 斑/班) from page images reliably enough to tell scribe from editor?</li>'
 '<li>Which detection-aware statistics would let heterogeneous documentation be compared with climate?</li>'
 '<li>Would the same pipeline work on Byzantine or Chinese chronicles, for comparison?</li></ul>'
 '<p class="cap" style="margin-top:30px">A companion file, PROJECT_KNOWLEDGE.md, holds everything the pilot learned: sources, identifiers, pipeline, numbers, pitfalls. It is written to be given to your own Claude.</p>')
NEXT_Y=S('next_y','<p class="eyebrow">Questions for a historian of Japan</p><h2>Where we need your reading</h2><table class="t"><tr><th>Question</th><th>Material</th></tr>'
 '<tr><td>Are the record-type tags right? A sample of 100 passages, especially the 64 where two model runs disagree</td><td>tagged_passages_v0.1.csv</td></tr>'
 '<tr><td>皰 → 疱 and 斑 → 班: medieval scribes or modern editors? Scans of 853, 947, 998, 1206, 1441</td><td>NDL frames listed in the series</td></tr>'
 '<tr><td>How to weigh Edo compilations (続史愚抄, 後鑑) for 1260–1467 against the diaries they quote</td><td>step7 series</td></tr>'
 '<tr><td>Comparison with Fujiki’s chronology of disasters (901–16th c.) and Hattori’s period tables</td><td>JAPANESE_LANDSCAPE.md</td></tr>'
 '<tr><td>Which sources would give age at infection for 疱瘡 (biographies, diaries of illness in noble households)?</td><td>—</td></tr>'
 '<tr><td>Readings and meanings of 三日病, 稲目瘡, 天行 in context</td><td>TERMINOLOGY.md</td></tr></table>'
 '<p class="foot">All data and code: private Git repository, branch claude/project-thread-oj0gnb (access on request). Raw diary hits are not shared, per the Shiryōhensanjo terms.</p>')
NEXT_T=S('next_t','<p class="eyebrow">Next</p><h2>What a full project would do differently</h2>'+cols(
 card('Grade sources','Contemporary vs compiled vs modern (as the Japanese earthquake database does), and keep quotation chains.'),
 card('Severity and detection','Deaths, extent and duration, calibrated per genre; model who was writing.'),
 card('Better comparisons','Fujiki’s disaster chronology, price series, regional chronicles (15th c.), Iizuka 2025 drought and long-rain reconstruction.'))+cols(
 card('Age, not frequency','For the smallpox endemicity question, collect ages of the sick from diaries and biographies.'),
 card('Comparative frame','Same pipeline for Chinese and Byzantine chronicles: does vocabulary follow genre everywhere?'),
 card('People','A historian of Japan to check readings and tags; this pilot was run by non-Japanologists.'),mt=24))
CLOSE_K=S('close','<p class="eyebrow">Files</p><h2>What you get</h2><ul class="b"><li><b>PROJECT_KNOWLEDGE.md</b>: the whole pilot in one file, for you and your Claude.</li><li><b>tagged_passages_v0.1.csv</b>: 1,072 passages with model tags, verbatim evidence and English glosses.</li><li>Code, prompts and the decision log: private Git repository (access on request).</li></ul>','dark')
def write(name,title,order,slides,sections):
    root=f'/home/user/pkg/{name}/project/'; shutil.rmtree(f'/home/user/pkg/{name}',ignore_errors=True); os.makedirs(root+'slides')
    shutil.copy(SRC+'deck.css',root+'deck.css')
    d=json.load(open(SRC+'deck.json')); d['title']=title; d['order']=order; d['cover']='cover'; d['sections']=sections
    json.dump(d,open(root+'deck.json','w'),ensure_ascii=False)
    for k in order: open(root+f'slides/{k}.html','w').write(slides[k])
    import xml.dom.minidom
    for k in order:
        for m in re.findall(r'<svg.*?</svg>',slides[k],re.S): xml.dom.minidom.parseString(m)
    print(name,len(order))
ALL={**NEW,'fujiki':open('/home/user/pkg/fujiki.html').read(),'tldr':TLDR,'method':METHOD,'genres':GENRES,'calendar':CALENDAR,'ai':AI,'questions_k':QUEST_K,'next_y':NEXT_Y,'next_t':NEXT_T,'close':CLOSE_K}
def get(k): return ALL[k] if k in ALL else src(k)
# Yoichi
yo=['cover','tldr','s-a','pool','dating','terms','types','series','fujikawa','compare','fujiki','gaps','erachron','misses','s-b','radical','timeline','sores','other','genre','traps','s-c','nakatsuka','barcode','results','trend','multidec','dig','kinds','llm','diary','meaning2','s-d','smallpox','recur','season','dhother','landscape','next_y']
ys={k:get(k) for k in yo if k!='s-d'}
ys['cover']=cover('Japanese epidemics and climate · pilot · December 2026','What medieval Japanese sources say about epidemics, 698–1467','Source terms with attribution, how the vocabulary changes, what independent climate records show, and what the data can and cannot say about disease history. Adam Izdebski (HumEco, UMK Toruń), with Claude.')
ys['s-d']=sec('s-d','Part D','Disease history: what the data can say')
write('yoichi','Medieval Japanese epidemic records and climate, 698–1467 (pilot)',yo,ys,{'a':{'description':'Overview','start':'cover'},'b':{'description':'Building the series; sources vs compilers','start':'s-a'},'c':{'description':'The words for epidemics','start':'s-b'},'d':{'description':'Epidemics and climate','start':'s-c'},'e':{'description':'Disease history and next steps','start':'s-d'}})
# Tim & Martin
tm=['cover','tldr','genres','method','compare','fujiki','fujikawa','genre','results','dig','diary','meaning2','smallpox','recur','dhother','landscape','next_t']
ts={k:get(k) for k in tm}
ts['cover']=cover('Japanese epidemics and climate · pilot · December 2026','Epidemics in medieval Japanese sources, 698–1467: results and method','What a source-faithful, disease-neutral reading of Japanese chronicles and diaries shows, how it compares with the standard catalogues, and why climate tests come out null. Adam Izdebski (HumEco, UMK Toruń), with Claude.')
write('tm','Epidemics in medieval Japanese sources: results and method',tm,ts,{'a':{'description':'Results and method','start':'cover'}})
# Kuba
ku=['cover','tldr','genres','calendar','radical','sores','method','dating','llm','ai','compare','fujiki','genre','dig','diary','recur','questions_k','close']
ks={k:get(k) for k in ku}
ks['cover']=cover('Japanese epidemics and climate · pilot · December 2026','Reading medieval Japanese epidemic records with rules and an LLM','For a reader who knows AI and philology but not Japan: the sources, the pipeline, what the model did, and what went wrong. Adam Izdebski (HumEco, UMK Toruń), with Claude.')
write('kuba','Reading medieval Japanese epidemic records with rules and an LLM',ku,ks,{'a':{'description':'Sources, pipeline, results','start':'cover'}})
