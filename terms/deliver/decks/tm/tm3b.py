J=lambda s:f'<span class="jp">{s}</span>'
def S(id,body): return f'<section id="{id}" class="">\n{body}\n</section>\n'
def card(h,p,st=''): return f'<div class="card" style="{st}"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return f'<div class="cols" style="margin-top:{mt}px">'+''.join(c)+'</div>'
sl={}
sl['pox_737a']=S('pox_737a','<p class="eyebrow">Finding 5 · The 737 order (1)</p><h2>In 737 the government described the disease, and called it “red-spotted sores”</h2>'+
 '<p class="lead" style="width:1600px">'+J('是疫病名赤班瘡')+' “This epidemic is called '+J('赤班瘡')+', red-spotted sores.” Order of the Council of State to six regions, 26th day, 6th month, 737.</p>'+
 cols(card('The course of the illness','At first it resembles intermittent fever. Before the sores come out the sick lie in bed 3–4 or 5–6 days. The sores then take another 3–4 days; limbs and organs burn as if on fire, and the sick crave cold water. As it eases, diarrhoea follows; if untreated it turns into bloody flux.'),
      card('Four further troubles','Cough, vomiting, vomiting blood, nosebleed. “Of these, diarrhoea is the most urgent.” The mouth and tongue may be ulcerated. Relapse after recovery is called a separate illness and is feared.'),
      card('Why it was sent','“Since the fourth month the capital and the home provinces have all lain sick with the epidemic, and many have died. Clearly the people of the provinces suffer the same.” Each province copies and forwards it.'),mt=20)+
 '<p class="foot">Our translation from the OCR of the 1930 Imperial Household Ministry edition of the Ruijū fusenshō (an 11th-century collection of state documents), book 3 “Epidemics”, National Diet Library PID 1215371, frames 69–70. Note the spelling '+J('班')+' “row” for '+J('斑')+' “spot”: a variant we also see elsewhere.</p>')
sl['pox_737b']=S('pox_737b','<p class="eyebrow">Finding 5 · The 737 order (2)</p><h2>The order is about care and relief, not medicine</h2>'+
 cols(card('Care','Wrap the belly in cloth or floss and keep it warm. Do not lie on the ground: lie on a mat on a raised bed. Give rice gruel and grain broth, warm or cool as the sick like. For diarrhoea, boiled leeks and onions, gruel of glutinous rice. If the sick refuse food, salt and roasted seaweed in the mouth.'),
      card('Forbidden','During the illness: fresh fish and meat, raw fruit and vegetables, cold water, ice. For 20 days after recovery also bathing, sex, going out in wind and rain. “Do not use pills or powders”; only ginseng broth against fever in the chest.'),
      card('Relief','Governors are to tour their districts and tell the people. Where households lack the grain for gruel, the province gives it from official stores and reports back.'))+
 '<p class="cap" style="margin-top:30px">The same order is the source of the “red-spotted sores” name, which later became the standard word for measles. That is why the 737 epidemic is debated (slide after next).</p>'+
 '<p class="foot">Source as on the previous slide. A separate expert opinion of the same year by the court physicians is known from the literature; we have not read it.</p>')
sl['pox_list']=S('pox_list','<p class="eyebrow">Finding 5 · A medieval count</p><h2>Around 1040 a court official already listed the years of the “blister sores”</h2>\n'+
 open('/home/user/pkg/poxlist.svg').read().replace('<svg ','<svg class="chart" style="width:1664px" ',1)+
 '\n<p class="cap">Under the heading '+J('皰瘡事')+' “On blister sores”, the same collection lists twelve years from 735 to 1036, with the number of years between them. Nine agree with our annals. For 814 and 879 we have no sore report, and for 1036 only the death of an empress. Our 850, 997 and 998 are not on the list.</p>'+
 '<p class="foot">Ruijū fusenshō book 3, PID 1215371 frame 69. The note stands in the printed text; whether the compiler (traditionally Minamoto no Tsuneyori, d. 1039) or a later reader wrote it is open. The intervals in the OCR are partly garbled and the editors correct several digits, so we show the years only.</p>')
for k,v in sl.items(): open(f'/home/user/pkg/tm2/project/slides/{k}.html','w').write(v)
