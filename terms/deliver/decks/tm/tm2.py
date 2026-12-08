import json,os,shutil,re,sys
sys.path.insert(0,'/home/user/figs'); from svg import *
SRC='/home/user/deck2/project/'
F5=json.load(open('/home/user/figs/figs5.json')); F6=json.load(open('/home/user/figs/figs6.json'))
FJ=open('/home/user/pkg/fujiki.html').read()
def S(id,body,cls=''): return f'<section id="{id}" class="{cls}">\n{body}\n</section>\n'
def card(h,p): return f'<div class="card"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return '<div class="cols"'+(f' style="margin-top:{mt}px"' if mt else '')+'>'+''.join(c)+'</div>'
J=lambda s:f'<span class="jp">{s}</span>'
fig=lambda s,w=1600:s.replace('<svg ',f'<svg class="chart" style="width:{w}px" ',1)
SL={}
SL['cover']=S('cover','<p class="eyebrow">Pilot study · December 2026</p>\n<h1>What medieval Japanese sources say about epidemics, 700–1470</h1>\n<p class="lead" style="margin-top:36px;width:1400px">Main results and method, for historians of disease. Adam Izdebski (HumEco, UMK Toruń), with Claude.</p>','dark')
SL['question']=S('question','<p class="eyebrow">The question</p><h2>Did climate shape epidemics in medieval Japan?</h2>'
 '<p class="lead" style="width:1450px">To answer that, we first need a record of epidemics that we can trust. Japan has an unusually long run of written sources: court annals from 700, court diaries from about 1000.</p>'
 '<p class="lead" style="width:1450px;margin-top:30px">So we asked a prior question: <b>what do the sources themselves record, in their own words, and how does that change over time?</b></p>'
 '<p class="lead" style="width:1450px;margin-top:30px">We then compared the result with a tree-ring record of summer humidity from central Japan (Nakatsuka et al. 2020).</p>')
SL['sources']=S('sources','<p class="eyebrow">The sources</p><h2>Who wrote about epidemics changes every few centuries</h2>'
 '<table class="t" style="font-size:26px"><tr><th>When</th><th>Who writes</th><th>What they record</th></tr>'
 '<tr><td>700–890</td><td>The state: official annals</td><td>Provinces report outbreaks; the court sends medicine and relief</td></tr>'
 '<tr><td>890–1260</td><td>The capital: shorter court chronicles</td><td>Rituals, prayers, “pestilence in the realm”</td></tr>'
 '<tr><td>1000–1470</td><td>Individual nobles: daily diaries</td><td>Their own illnesses and those around them; rumours</td></tr>'
 '<tr><td>1260–1470</td><td>Editors of the 1600s–1800s</td><td>Selected quotations from diaries and documents, many now lost</td></tr>'
 '<tr><td>1894, 1912</td><td>Modern catalogues (Ogashima, Fujikawa)</td><td>Lists by disease, often the compiler’s own diagnosis</td></tr></table>'
 '<p class="cap" style="margin-top:24px">Every change of writer changes how much is recorded and in what words. This is the main problem for any time series.</p>')
SL['method']=S('method','<p class="eyebrow">Method</p><h2>Three steps</h2>'+cols(
 card('1 · Read everything','All surviving chronicles in printed editions (digitised by the National Diet Library), plus a database of court diaries. Not the modern catalogues.'),
 card('2 · Keep the source’s words','We search for illness words exactly as written and never translate them into modern diseases. Each record keeps its source and page.'),
 card('3 · Sort the records','A language model reads each passage and says what it is: an outbreak, a ritual, a forecast, one person’s illness. It must quote its evidence, and we check every quote.')))
SL['fujiki']=FJ.replace('<p class="eyebrow">An independent check</p>','<p class="eyebrow">Finding 1</p>').replace(
 "Fujiki’s disaster chronology: the medieval thinning is the compilers’","The standard catalogues thin out after 1100. The sources do not.")
SL['fujiki']=re.sub(r'<p class="foot">.*?</p>','<p class="foot">Years with an epidemic record per century. Ogashima (1894) and Fujikawa (1912) are the catalogues behind most English-language work. Fujiki (2007) is an independent Japanese chronology that cites sources; it agrees with ours. Any trend built on the old catalogues after 1100 shows the catalogues, not epidemics.</p>',SL['fujiki'],flags=re.S)
SL['kinds']=S('kinds','<p class="eyebrow">Finding 2</p><h2>Many mentions of illness are not outbreak reports</h2>\n'+fig(json.load(open('/home/user/pkg/tm2figs.json'))['kinds'])+
 '\n<p class="foot">Each bar: all passages with an illness word in the annals of that century, sorted by the language model and checked against its quotations. In the 1100s–1300s only a quarter to a third are outbreaks; the rest are rituals, forecasts or one person’s illness. Counting words, as the catalogues do, mixes all of these, and the mix changes with the sources.</p>')
SL['words']=S('words','<p class="eyebrow">Finding 3</p><h2>The words follow the kind of source, not the disease</h2>'+cols(
 card('Annals say “pestilence”',J('疫')+' <i>eki</i>, a generic word for many people falling ill. Rarely a named disease.'),
 card('Diaries say cough, flux, fever',J('咳病')+' cough sickness, '+J('痢')+' flux, '+J('瘧')+' intermittent fever: 6 to 30 times more frequent than in the annals of the same years.'),
 card('Names come from speech','“Pea sores”, “red-spotted sores”, “three-day illness”: the sources say these are popular names. They are words to study, not diagnoses.'))+
 '<p class="cap" style="margin-top:30px">A change in the vocabulary is therefore first a change of writer. It is evidence of disease only after that is accounted for.</p>')
SL['climate']=S('climate','<p class="eyebrow">Finding 4</p><h2>No climate signal, and the test cannot see one</h2>'+cols(
 card('What we tested','Epidemic years against summer humidity from tree rings: year by year, the year after, wet and dry extremes, and decades. For annals, for diaries alone, for outbreaks only, for severe outbreaks.'),
 card('What we found','Nothing that survives a check. A few weak hits disappear once long-term trends are removed, or rest on two or three years.'),
 card('Why that is not “no effect”','Famine, which should follow bad summers, shows no signal either. The records are too uneven for this test: what changes most is who was writing.')))
SL['smallpox']=S('smallpox','<p class="eyebrow">Finding 5</p><h2>Did smallpox become a childhood disease? These data cannot tell</h2>\n'+fig(json.load(open('/home/user/pkg/tm2figs.json'))['recur'])+
 '\n<p class="foot">Dots: years with “pox sores” (the sources’ own word, usually read as smallpox). Adding the diaries makes the gaps between epidemics shrink from about 25 to 12 years, which would suggest smallpox settling in. In the annals alone the gaps grow. The diaries record illness of individual nobles, so they find more cases wherever they exist. Smallpox itself is not in doubt (735–737 is well attested); a frequency series is. The test would be the age of the sick, which the annals almost never give.</p>')
SL['next']=S('next','<p class="eyebrow">Next</p><h2>What a full project would do</h2>'+cols(
 card('Grade the sources','Contemporary report, later compilation, modern catalogue: as the Japanese earthquake database already does.'),
 card('Model who was writing','Treat each record as a detection, not a count: how much was written, by whom, about what.'),
 card('Ask different questions','Age of the sick, seasons, famine and pestilence together, regional chronicles after 1400. A Japanese historian on the team.'))+
 '<p class="cap" style="margin-top:30px">Data, code and a detailed deck are available. We would value your view on how this compares with European and Mediterranean records.</p>')
order=['cover','question','sources','method','fujiki','kinds','words','climate','smallpox','next']
root='/home/user/pkg/tm2/project/'; shutil.rmtree('/home/user/pkg/tm2',ignore_errors=True); os.makedirs(root+'slides')
shutil.copy(SRC+'deck.css',root+'deck.css')
d=json.load(open('/home/user/pkg/tm/project/deck.json')); d['order']=order; d['sections']={'a':{'description':'Question, sources and method','start':'cover'},'b':{'description':'Findings and next steps','start':'fujiki'}}
json.dump(d,open(root+'deck.json','w'),ensure_ascii=False)
import xml.dom.minidom
for k in order:
    open(root+f'slides/{k}.html','w').write(SL[k])
    for m in re.findall(r'<svg.*?</svg>',SL[k],re.S): xml.dom.minidom.parseString(m)
print('ok',len(order))
