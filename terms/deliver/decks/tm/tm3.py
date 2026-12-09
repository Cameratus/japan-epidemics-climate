# Adds the four-slide "smallpox" block to the simplified Tim+Martin deck (tm2).
import json,re
P='/home/user/pkg/tm2/project/'
def S(id,body): return f'<section id="{id}" class="">\n{body}\n</section>\n'
def card(h,p,st=''): return f'<div class="card" style="{st}"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return f'<div class="cols" style="margin-top:{mt}px">'+''.join(c)+'</div>'
J=lambda s:f'<span class="jp">{s}</span>'
fig=open('/home/user/pkg/poxfig.svg').read().replace('<svg ','<svg class="chart" style="width:1664px" ',1)
q=lambda t:f'<span style="font-style:italic">“{t}”</span>'
sl={}
sl['pox_words']=S('pox_words','<p class="eyebrow">Finding 5 · The words</p><h2>“Smallpox” is our word. The annals have at least six for sores</h2>\n'+fig+
 '\n<p class="cap">About 120 of the 1,072 annal passages with an illness word use a sore word. Only about 20 years carry an outbreak report with one; most later mentions are one person’s illness.</p>')
sl['pox_texts']=S('pox_texts','<p class="eyebrow">Finding 5 · The texts</p><h2>What the annals actually say</h2>'+
 cols(card('735 · Fusō ryakki (same text in the official annals)',q('From summer to winter the whole realm suffered from '+J('豌豆瘡')+' “pea sores”, commonly called '+J('裳瘡')+'. Many died young.')),
      card('790 · Official annals',q('In autumn and winter, in the capital region, men and women aged thirty and under all broke out in pea sores. Many lay sick; the worst died. It occurred here and there in all provinces.')+' <b>The writers noticed that older people were spared.</b>'),mt=10)+
 cols(card('850 · Collected national history',q('In the capital and beyond many suffered from '+J('皰瘡')+' blister sores; very many died. This sore sickness occurred in 737 and 814; now again they could not escape it.')+' <b>The court saw one recurring disease.</b>'),
      card('998 · Court chronicle',q('This month the whole realm suffered from '+J('疱瘡')+' blister sores; people also call it “red blister sores”. Nobody escaped this illness.')+' <b>Usually read as measles: the same word covers another rash disease.</b>'),mt=28)+
 '<p class="foot">Our translations from the OCR of the 1901–05 printed editions. 737 is similar: “pestilential sores spread, many commoners died”. Beyond “sores”, the annals give almost no symptoms. The exception is a government order of 737, on the next two slides.</p>')
sl['pox_dx']=S('pox_dx','<p class="eyebrow">Finding 5 · The diagnosis</p><h2>Smallpox or measles? A recognised disease, yes; which virus, unproven</h2>'+
 cols(card('What the sources show','A named disease with sores that kills, covers the realm and returns; contemporaries counted the returns; in 790 it spared people over thirty. This fits an infection that leaves lifelong immunity: smallpox and measles alike.'),
      card('For smallpox (the usual reading)','“Pea sores” in 735 and 790; bleeding, as in severe smallpox; very high adult mortality. Fujikawa 1912, Farris 1985, Jannetta and most since. Kawasaki (2020) argues that Nara-period names did not separate diseases.'),mt=0)+
 cols(card('For measles (a minority reading)','The official name in 737 is “red-spotted sores”, later the word for measles. Sores lasting only 3–4 days, cough, and diarrhoea as the chief danger fit measles; smallpox pustules take about two weeks to crust. Heibonsha’s World Encyclopedia (“measles”) reads 737 as measles; who first argued it we have not yet traced.'),
      card('What we cannot know','No ancient DNA from Japan. Variola from 11 northern Europeans of 600–1050 CE belongs to an extinct sister lineage of modern smallpox (Mühlemann et al. 2020), so early variola need not have behaved like modern smallpox. Measles may have existed since the 6th century BCE (Düx et al. 2020).'),mt=20)+
 '<p class="cap" style="margin-top:22px">Safest wording: a recognised, recurring, deadly “sore disease”. Smallpox is the likeliest reading, but 737 may have been measles, or the two together.</p>')
old=open(P+'slides/smallpox.html').read()
old=old.replace('<p class="eyebrow">Finding 5</p>','<p class="eyebrow">Finding 5 · The frequency</p>')
old=old.replace('Smallpox itself is not in doubt (735–737 is well attested); a frequency series is.','That a recurring sore disease existed is well attested; a frequency series of it is not.')
assert 'frequency series of it' in old
sl['smallpox']=old
for k,v in sl.items(): open(P+f'slides/{k}.html','w').write(v)
d=json.load(open(P+'deck.json'))
o=[x for x in d['order'] if not x.startswith('pox_')]
i=o.index('smallpox'); o[i:i]=['pox_words','pox_texts','pox_737a','pox_737b','pox_list','pox_dx']; d['order']=o
json.dump(d,open(P+'deck.json','w'),ensure_ascii=False,indent=1)
print(o)
