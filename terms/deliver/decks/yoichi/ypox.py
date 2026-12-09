# Insider (Yoichi / Honjō) smallpox block: verbatim OCR + translations, 737 order, 皰瘡事 list, diagnosis.
import json
P='/home/user/pkg/yoichi/project/'
J=lambda s:f'<span class="jp">{s}</span>'
def S(id,body): return f'<section id="{id}" class="">\n{body}\n</section>\n'
def card(h,p): return f'<div class="card"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return f'<div class="cols" style="margin-top:{mt}px">'+''.join(c)+'</div>'
Q=lambda jp,en,src:f'<div class="card"><h3>{src}</h3><p>{J(jp)}</p><p style="margin-top:10px;font-size:23px">{en}</p></div>'
sl={}
# 1 smallpox: retitle
s=open(P+'slides/smallpox.html').read()
s=s.replace('A medieval Japanese smallpox <i>series</i> does not hold; smallpox itself is not in doubt','A medieval smallpox <i>series</i> does not hold; a recognised, recurring “sore disease” does')
s=s.replace('<span class="jp">赤斑瘡</span> “red-spotted sores” from 998','<span class="jp">赤班瘡</span> “red-spotted sores” already in the 737 order, then from 998')
assert 'recurring “sore disease”' in s
sl['smallpox']=s
# sores table: 赤班瘡 earliest is 737
t=open(P+'slides/sores.html').read()
t2=t.replace('<td class="jp">1206 百錬抄 改元。依赤班瘡也</td><td>The only form after 1206;','<td class="jp">737 類聚符宣抄: 是疫病名赤班瘡; 1206 百錬抄 改元。依赤班瘡也</td><td>Already the form of the 737 order (1930 ed.); the only form after 1206;')
sl['sores']=t2 if t2!=t else t
sl['y_pox_texts']=S('y_pox_texts','<p class="eyebrow">Smallpox · the annal texts</p><h2>What the annals say: four key passages (OCR as printed)</h2>'+
 cols(Q('此歲。自夏至冬。天下忠豌豆瘡。俗日裳瘡。天死者多。','735: from summer to winter the realm suffered from “pea sores”, popularly called <i>mogasa</i>; many died young.','735 · 扶桑略記 (991096 fr 287)'),
      Q('京畿男女年卅已下者。悉發豌豆瘡。','790: in the capital region, men and women aged thirty and under all broke out in pea sores. The writers saw that older people were spared.','790 · 類聚国史 (950692 fr 549; = 続日本紀 延暦9)'))+
 cols(Q('京師及畿外。多忠皰瘡。死者甚衆。天平九年。及弘仁五年。有此瘡患。','850: many in the capital and beyond suffered from blister sores, very many died; this sore sickness occurred in 737 and 814. The court saw one recurring disease.','850 · 類聚国史 (950692 fr 553)'),
      Q('今月。天下衆庶煩疱瘡。世號ニ之稻目瘡。又號赤疱瘡。天下無免此病之者。','998: this month everyone suffered from blister sores, also called “rice-plant-eye sores” and “red blister sores”; nobody escaped. Usually read as measles.','998 · 日本紀略 (991095 fr 528)'),mt=20)+
 '<p class="foot">OCR of the Kokushi taikei editions, unnormalised: 忠 = 患, 日 = 曰, 天 = 夭, ニ = kunten noise. Our dating put the 790 Ruijū kokushi passage under 785 and the 735 one under 740 (now flagged). 737 in 続日本紀: 疫瘡時行。百姓多死 “pestilential sores spread, many commoners died”.</p>')
sl['y_737a']=S('y_737a','<p class="eyebrow">Smallpox · the 737 order (1)</p><h2>The Council of State order of 天平九年六月廾六日</h2>'+
 cols(Q('是疫病名赤班瘡、初發之時、旣似瘧疾、未出前、臥床之苦、或三四日、或五六日','“This epidemic is called red-spotted sores. At first it resembles intermittent fever; before [the sores] come out, the sick lie in bed three to four or five to six days.”','Name and onset'),
      Q('支體府藏、太熱如燒、當是之時、欲飮冷水、莫飮','“Limbs and organs burn as if on fire; at that time they crave cold water: do not let them drink.” The eruption lasts three to four days.','Fever'))+
 cols(Q('其共發之病、亦有四種、或咳嗽、志波夫岐、或嘔逆、多麻比或吐血、或鼻血、此等之中、痢是最急','“Four further troubles: cough (glossed しはぶき), vomiting (glossed in man’yōgana), vomiting blood, nosebleed. Of these, diarrhoea is the most urgent.”','Complications'),
      Q('以前四月已來、京及畿內、悉臥疫病、多有死亡、明知諸國佰姓、亦遭此患','“Since the fourth month the capital and the Kinai have all lain sick, many have died; clearly the people of the provinces suffer the same.” Sent to 東海 東山 北陸 山陰 山陽 南海; signed 右大辨紀朝臣.','Occasion'),mt=20)+
 '<p class="foot">宮内省図書寮 ed. 1930, NDL PID 1215371 fr 69–70, OCR as printed. Between onset and fever the OCR column order is disturbed (瘡固忍瘡入欲愈、熱氣出之間、亦經三四日); our “eruption 3–4 days” agrees with the usual reading but needs the scan. Note 班 for 斑 already here.</p>')
sl['y_737b']=S('y_737b','<p class="eyebrow">Smallpox · the 737 order (2)</p><h2>Seven articles on care, diet and relief; “do not use pills or powders”</h2>'+
 cols(card('Care','Wrap belly and loins in cloth or floss and keep them warm; lie on a mat on a raised bed, not on the ground; gruel and grain broth; for diarrhoea boiled leeks and onions and glutinous-rice gruel; if food is refused, salt and roasted 海松 in the mouth, even when mouth and tongue are ulcerated (口舌雖爛).'),
      card('Prohibitions','During illness: fresh fish and meat, raw fruit and vegetables, water, ice. For 20 days after recovery also bathing, sex, wind and rain; relapse is named 勞發. After 20 days cooked fish and dried abalone, bonito allowed; not mackerel or aji. '+J('不可用丸散等藥')+': only ginseng broth.'),
      card('Administration','Each province copies and forwards it; a district official carries it on. Governors tour and tell the people; households lacking gruel ingredients get relief from official stores, reported to the centre.'))+
 '<p class="cap" style="margin-top:26px">Kawasaki (2020) notes that the order does not rest on Chinese medical texts and is cited later in 医心方; a separate 典薬寮 勘文 of the same year exists [lit, not read by us].</p>'+
 '<p class="foot">Kawasaki Akira, 万葉びとの病と医療 (24), Modern Media 66(2), 2020.</p>')
sl['y_poxlist']=S('y_poxlist','<p class="eyebrow">Smallpox · a medieval count</p><h2>皰瘡事: a list of “blister sore” years to 1036 in the same collection</h2>\n'+
 open('/home/user/pkg/poxlist.svg').read().replace('<svg ','<svg class="chart" style="width:1664px" ',1)+
 '\n<p class="cap">'+J('自天平八年至此年延曆九年五十三年　自延曆十年至此年弘仁五年廾五年 …')+' Twelve years: 天平7, 天平9, 延暦9, 弘仁5, 仁寿3, 元慶3, 延喜15, 天暦元, 天延2, 正暦4, 寛仁4, 長元9. Nine agree with our annals; 814 and 879 have no sore report in our texts; for 1036 we have only 威子’s death from 皰瘡.</p>'+
 '<p class="foot">PID 1215371 fr 68 (heading 皰瘡事, after a 長元三年 document signed 右大辨源經賴) and fr 69. The intervals do not all compute and the editors add digit corrections (一一四三當作五 …). Who wrote the list, the compiler or a later annotator, is open.</p>')
sl['y_dx']=S('y_dx','<p class="eyebrow">Smallpox · the hypothesis</p><h2>Smallpox, measles, or both? What the evidence supports</h2>'+
 cols(card('Secure in the sources','A named, lethal, realm-wide sore disease that returns; contemporaries list the returns (850, 皰瘡事); in 790 it spares those over thirty. An immunising acute infection: fits smallpox and measles alike.'),
      card('For smallpox','豌豆瘡 “pea sores” (735, 790); haemorrhage; heavy adult mortality (Farris 1985: 25–35%). Kawasaki (2020): Nara names do not separate diseases; 赤斑瘡, 疫瘡, 豌豆瘡 are one illness.'),mt=0)+
 cols(card('For measles','737 official name 赤班瘡, later the word for measles; eruption 3–4 days, cough, diarrhoea as chief danger. Heibonsha 世界大百科事典 (old ed., はしか): 737 “その症状からはしかとされる”. Originator of the reading not yet traced.'),
      card('Biology','No aDNA from Japan. Viking-age variola (11 of 13 individuals c. 600–1050 CE) is an extinct sister clade of modern variola; VARV ancestor c. 1,700 years ago (Mühlemann et al. 2020, Science 369: eaaw8977). Measles–rinderpest split as early as 6th c. BCE (Düx et al. 2020, Science 368: 1367).'),mt=22)+
 '<p class="cap" style="margin-top:20px">Working hypothesis: smallpox the likelier reading for 735 and 790; 737 open, possibly measles or both. Questions for you on the last slide.</p>')
for k,v in sl.items(): open(P+f'slides/{k}.html','w').write(v)
d=json.load(open(P+'deck.json')); o=[x for x in d['order'] if not x.startswith('y_')]
i=o.index('smallpox')+1; o[i:i]=['y_pox_texts','y_737a','y_737b','y_poxlist','y_dx']; d['order']=o
json.dump(d,open(P+'deck.json','w'),ensure_ascii=False,indent=1); print(len(o))
# next_y: add questions on the smallpox block
n=open(P+'slides/next_y.html').read()
add=('<tr><td>The 737 order: who first read 赤班瘡 as measles? And the 皰瘡事 list: compiler’s note or later annotation? Sources for 814 and 879?</td><td>類聚符宣抄 3, PID 1215371 fr 68–70</td></tr>')
if '皰瘡事 list' not in n:
    n=n.replace('<tr><td>Readings and meanings of 三日病',add+'<tr><td>Readings and meanings of 三日病')
    assert '皰瘡事 list' in n
open(P+'slides/next_y.html','w').write(n)
