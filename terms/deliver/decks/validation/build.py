"""Validation-round deck (Kuba's feedback, 2026-12-09): cross-family tagging + second OCR witness. v0.1
Builds project/{deck.json,deck.css,slides/*.html,assets/*} in this folder."""
import json,os,shutil,re,sys,xml.dom.minidom
sys.path.insert(0,'/mnt/project-files/terms/code'); from svg import *
T='/mnt/project-files/terms/'; OUT=T+'deliver/decks/validation/project/'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'slides'); os.makedirs(OUT+'assets')
shutil.copy(T+'deliver/decks/tm/project/deck.css',OUT+'deck.css')
shutil.copy(T+'step15/lines/991096_404_17.png',OUT+'assets/fuso1044.png')  # uploaded as /_blob/243626c05bb96752367585ad2fd8064f
E=json.load(open(T+'step14/xfam_eval_v0.1.json')); K=json.load(open(T+'step15/keyterms_v0.1.json'))['per_witness']
C=json.load(open(T+'step15/ocr_compare_v0.1.json'))['summary']
def S(id,body,cls=''): return f'<section id="{id}" class="{cls}">\n{body}\n</section>\n'
def card(h,p): return f'<div class="card"><h3>{h}</h3><p>{p}</p></div>'
def cols(*c,mt=0): return '<div class="cols"'+(f' style="margin-top:{mt}px"' if mt else '')+'>'+''.join(c)+'</div>'
J=lambda s:f'<span class="jp">{s}</span>'
fig=lambda s,w=1600:s.replace('<svg ',f'<svg class="chart" style="width:{w}px" ',1)
# Figure 1: kind agreement with Haiku run A
P=E['pairs']
bars=[('Same model, second run (Haiku, temp. 0.7)',P['Haiku-A|Haiku-B']['kind'],P['Haiku-A|Haiku-B']['n'],GREY),
      ('DeepSeek V4.1 Flash',P['Haiku-A|DeepSeek']['kind'],P['Haiku-A|DeepSeek']['n'],TEAL),
      ('Gemini 3.7 Flash',P['Haiku-A|Gemini']['kind'],P['Haiku-A|Gemini']['n'],TEAL),
      ('Qwen 3.7 Plus',P['Haiku-A|Qwen']['kind'],P['Haiku-A|Qwen']['n'],TEAL),
      ('Kimi K2.5',P['Haiku-A|Kimi']['kind'],P['Haiku-A|Kimi']['n'],VERM)]
b=[];x0=620;W=860;y=20
for i,(lab,v,n,col) in enumerate(bars):
    yy=y+i*84
    b+= [t(20,yy+38,lab,24,INK), rect(x0,yy+8,W*v,48,col), t(x0+W*v-12,yy+41,f'{v*100:.0f}%',24,'#FFFFFF','end',600), t(x0+W+16,yy+41,f'n = {n}',20,SOFT)]
b+=[line(x0+W*0.5,10,x0+W*0.5,440,GRID,1,'stroke-dasharray="4 4"'),t(x0+W*0.5,465,'50%',18,SOFT,'middle'),t(x0+W,465,'100%',18,SOFT,'middle')]
f1=svg(1600,480,'Agreement on record type with Claude Haiku run A',b)
# Figure 2: OCR witnesses: share of key-term occurrences and era names found, against the Paddle=Qwen reference
def pct(w,k): return K[w]['hit_'+k]/K[w]['ref_occ_'+k] if k!='era' else K[w]['hit_era']/K[w]['ref_era']
rows=[('疫 eki “pestilence”','疫'),('瘡 sō “sores”','瘡'),('疾 shitsu “illness”','疾'),('era names (年号 nengō)','era')]
b=[];x0=420;W=480;gap=560
b+=[t(x0,30,'NDL OCR (what we use)',24,INK,'start',600),t(x0+gap,30,'Tesseract',24,INK,'start',600)]
for i,(lab,k) in enumerate(rows):
    yy=60+i*90
    b+=[t(20,yy+38,lab,24,INK)]
    for j,w in enumerate(['NDL','Tesseract']):
        v=pct(w,k); col=TEAL if w=='NDL' else VERM
        b+=[rect(x0+j*gap,yy+8,W,48,GRID),rect(x0+j*gap,yy+8,W*v,48,col),t(x0+j*gap+W*v+(-12 if v>0.25 else 12),yy+41,f'{v*100:.0f}%',24,'#FFFFFF' if v>0.25 else INK,'end' if v>0.25 else 'start',600)]
f2=svg(1600,430,'Key words found by NDL OCR and Tesseract',b)
SL={}
SL['cover']=S('cover','<p class="eyebrow">Validation round · 9 December 2026</p>\n<h1>Checking the machine steps with independent witnesses</h1>\n<p class="lead" style="margin-top:36px;width:1450px">Following Kuba Sypiański’s review: (1) other model families re-read the 1,072 passages; (2) other OCR engines re-read 209 lines of the printed page. Adam Izdebski (HumEco, UMK Toruń), with Claude.</p>','dark')
SL['tldr']=S('tldr','<p class="eyebrow">In short</p><h2>The record-type tags hold up; the OCR loses some words that matter</h2>'+cols(
 card('Tagging: mostly robust','Three of four other model families agree with our Claude tags on 90–97% of passages, close to Claude’s 94% agreement with itself. Kimi agrees on 79%. All quote their evidence verbatim (97–99.8%).'),
 card('But one category boundary is soft','When a rite is held “because of pestilence”, models split between <i>outbreak</i> and <i>rite</i>. That is a definition problem in our prompt, not a reading problem. It needs a two-part tag.'),
 card('OCR: a second witness pays off','On 209 test lines, two independent readers caught four lost 疫 <i>eki</i> (“pestilence”) and seven misread era names in the NDL text. Tesseract is useless here; PaddleOCR and a Qwen vision model are good flaggers.')))
SL['tag_fig']=S('tag_fig','<p class="eyebrow">1 · Other model families</p><h2>Agreement on “what kind of record is this?”</h2>\n'+fig(f1)+
 '\n<p class="foot">Same 1,072 passages, same instructions (prompt JP-EPI-TAG v0.1), temperature 0. Bars: share of passages where the model gives the same record type (outbreak now, retrospective, rite, forecast, personal illness, era change, not disease…) as Claude Haiku run A. Grey: Claude against itself at higher randomness, the 94% we reported before. The runs for DeepSeek, Qwen and Kimi stopped at the budget limit, so they cover only the earliest passages (698–about 960), which are the easiest; Gemini covers 1,048. On the 135 passages read by all six runs, the four other families are unanimous on 115, and Claude matches their majority on 129.</p>')
SL['tag_where']=S('tag_where','<p class="eyebrow">1 · Where the models disagree</p><h2>Disagreements cluster on two boundaries</h2>'+cols(
 card('Rite or outbreak?',J('依疾疫也 被行千僧御讀經')+' <i>“because of the pestilence, a reading of sutras by a thousand monks was held”</i> (Honchō seiki, 1099). Claude: outbreak; Gemini: rite. Both are right: the passage reports a rite <b>and</b> implies an outbreak. 16 of Gemini’s 61 disagreements are this case.'),
 card('Now or before?',J('去年疫癘旁發 … 今玆飢疫')+' <i>“last year pestilence spread … this year famine and pestilence”</i> (Shoku Nihon kōki, 833). Kimi often calls such passages retrospective. In 3 of the 4 cases Claude checked, that is wrong, because the passage also reports the current year. Kimi’s 35 “retrospective” calls are its main deviation.'),
 card('Least stable field','Severity (0–3) agrees only 60–86% across families; whether deaths are mentioned agrees 97–99%. Severity should not be used without human review.'))+
 '<p class="cap" style="margin-top:28px">Proposal for prompt v0.2: tag separately (a) is an outbreak going on, (b) what the record is (report, rite, forecast, era change). The four examples checked by Claude are a spot check, not a measurement.</p>')
SL['ocr_fig']=S('ocr_fig','<p class="eyebrow">2 · A second OCR witness</p><h2>How many key words does each OCR find?</h2>\n'+fig(f2)+
 '\n<p class="foot">209 lines from 20 pages (8 pages with errors we already knew, 12 rich in disease words and era headers). The page images were read again by PaddleOCR (PP-OCRv6) and by the Qwen 3.7 Plus vision model; where these two agree, that is the reference here. Bars: share of reference occurrences that NDL OCR and Tesseract also read. Most of NDL’s era “misses” are glyph variants (暦/曆, 寛/寬), which matter for exact string search but not for meaning. Median character difference from NDL: Qwen 4%, Paddle 8%, Tesseract 53%.</p>')
SL['ocr_example']=S('ocr_example','<p class="eyebrow">2 · What a lost word looks like</p><h2>Fusō ryakki, 1044: the pestilence that the OCR erased</h2>'+
 '<div class="cols"><div class="col" style="flex:0 0 140px"><img src="/_blob/243626c05bb96752367585ad2fd8064f" width="65" height="720" style="width:65px;height:720px;object-fit:contain" alt="Printed column of the Fusō ryakki entry for 1044, Kokushi taikei edition"></div><div class="col">'+
 '<table class="t" style="font-size:24px"><tr><th>Reader</th><th>Text</th></tr>'
 '<tr><td>NDL OCR</td><td>'+J('長久五年甲申。自三月始至六六月。。孩歿殊蹙。死骸滿路。')+'</td></tr>'
 '<tr><td>PaddleOCR</td><td>'+J('長久五年甲申自正月始至六月季疾疫殊盛死骸滿路')+'</td></tr>'
 '<tr><td>Qwen vision</td><td>'+J('長久五年甲申。自正月始至六月季。疾疫殊盛。死骸滿路。')+'</td></tr>'
 '<tr><td>Tesseract</td><td>'+J('長久近年甲巾。自=正月稀-至=六月季)疾疫珍盛。死骸計中')+'</td></tr></table>'
 '<p class="lead" style="margin-top:26px;font-size:26px"><i>Chōkyū 5 (1044), kinoe-saru. From the first month to the end of the sixth month, pestilence (疾疫 shitsueki) was exceedingly severe; corpses filled the roads.</i></p>'
 '<p class="cap" style="margin-top:18px">NDL read 疾疫殊盛 as 孩歿殊蹙 and the first month as the third. Our word search found nothing, so this outbreak was missing from our series. Even Tesseract, otherwise poor, gets 疾疫 here.</p></div></div>')
SL['ocr_more']=S('ocr_more','<p class="eyebrow">2 · What else the witnesses caught</p><h2>Lost disease words and misread era names</h2>'+cols(
 card('Disease words lost by NDL (checked on the image)',
  J('遣使賑給京中疫病百姓')+' <i>“envoys sent to relieve the people of the capital sick with pestilence”</i> (812), garbled by NDL.<br>'+J('攘灾疫也')+' <i>“to avert disaster and pestilence”</i> (862), read 攘尖疲.<br>'+J('疫癘')+' <i>ekirei</i> “pestilence” read 疫攘.'),
 card('Era names misread by NDL','大同 Daidō → 夫向; 仁壽 Ninju → lost; 長保 Chōhō → 保保; 嘉祿 Karoku → 嘉路; 康安 Kōan → 東安; 寶德 Hōtoku → 實德 (3×). Dating depends on these headers, so each misread can move or drop records.'),
 card('The witnesses also err','Paddle and Qwen agreed on a wrong reading three times (康安 → 張安; 寶德 → 安德; 長承 → 長水/長永). Qwen silently modernises glyphs (万 → 萬). So: a flagger for human review, never the text of record.'))+
 '<p class="cap" style="margin-top:26px">Also found: one record (864, '+J('加賀出雲兩國疾疫')+' “pestilence in Kaga and Izumo”) is split across two NDL lines, so 疾 and 疫 never met and the passage was not among the 1,072. That is a segmentation fix, not OCR.</p>')
SL['next']=S('next','<p class="eyebrow">What follows</p><h2>Proposed next steps</h2>'+cols(
 card('Run the OCR check on all pages','Qwen vision costs about 0.01 USD per 100 lines; PaddleOCR is free. Flag every line where NDL disagrees on a disease word or era header. Needs the NDL image server (dl.ndl.go.jp) allowed in the cloud environment, or a run on Adam’s Mac.'),
 card('Tagging scheme v0.2','Written: outbreak yes/implied/no + record type with Honjō’s categories; severity dropped. Applied so far by rules (all passages) and by hand (pox words). Next: a model pass with two families, keeping only agreed tags, then a Japanese historian’s check.'),
 card('Correction app, later','Kuba’s suggestion of a page-by-page correction tool (scan next to text, differences highlighted, record type label) is parked for when a Japanese historian joins: it produces the gold corpus.'))+
 '<p class="cap" style="margin-top:26px">Budget: the shared OpenRouter key has about 1 USD left (expires 14 December). The partial runs for Kimi, Qwen and DeepSeek need about 3 USD more to finish.</p>')

# --- Honjō categories (v0.2) and pox close reading ---
HS=json.load(open(T+'step16/honjo_series_v0.1.json')); PS=json.load(open(T+'step16/pox_hand_summary_v0.1.json'))
cents=['700','800','900','1000','1100','1200','1300','1400']
def cv(c,k):
    d=HS['by_century'].get(c,{}); v=d.get(k,0)
    if c=='700': v+=HS['by_century'].get('600',{}).get(k,0)
    return v
cats=[('A','Relief on detection (Honjō Type A): date ≈ outbreak',VERM),('report','Plain statement of illness',TEAL),('rite_implied','Only a rite “because of” illness',GOLD),('B_only','Only later tax relief (Type B)',PLUM)]
b=[];x0=200;bw=120;gap=50;H0=470;sc=9
for i,c in enumerate(cents):
    x=x0+i*(bw+gap); y=H0
    for k,lab,col in cats:
        v=cv(c,k)
        if v: b+=[rect(x,y-v*sc,bw,v*sc,col)]+([t(x+bw/2,y-v*sc/2+8,str(v),20,'#FFFFFF','middle',600)] if v*sc>=24 else []); y-=v*sc
    f=cv(c,'forecast_only')
    b+=[t(x+bw/2,H0+34,c+'s',22,INK,'middle'),t(x+bw/2,H0+66,f'forecast only: {f}',18,SOFT,'middle')]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1),t(20,30,'Years with an outbreak, per century, by best evidence',22,INK,'start',600)]
lx=1580-430
for j,(k,lab,col) in enumerate(cats): b+=[rect(lx,60+j*40,26,26,col),t(lx+36,81+j*40,lab,18,INK)]
fh=svg(1600,560,'Outbreak years per century by type of evidence',b)
# pox figure: outbreak years vs person-only years per century
b=[];H0=360;sc=22
for i,c in enumerate(cents):
    d=PS and json.load(open(T+'step16/honjo_series_v0.1.json'))['pox_by_century'].get(c,{})
    o=d.get('pox_outbreak_years',0); p=d.get('pox_person_only_years',0); x=x0+i*(bw+gap)
    b+=[rect(x,H0-o*sc,bw,o*sc,VERM),rect(x,H0-o*sc-p*sc,bw,p*sc,GREY)]
    if o: b+=[t(x+bw/2,H0-o*sc/2+8,str(o),20,'#FFFFFF','middle',600)]
    if p: b+=[t(x+bw/2,H0-o*sc-p*sc/2+8,str(p),20,'#FFFFFF','middle',600)]
    b+=[t(x+bw/2,H0+34,c+'s',22,INK,'middle')]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1),rect(1150,40,26,26,VERM),t(1186,61,'years with an outbreak of pox sores',18,INK),rect(1150,80,26,26,GREY),t(1186,101,'years with only named individuals ill',18,INK)]
fp=svg(1600,400,'Pox-sore years per century',b)
SL['honjo']=S('honjo','<p class="eyebrow">3 · Prof. Honjō’s source criticism</p><h2>Not every epidemic record dates an epidemic</h2>'+cols(
 card('Type A: emergency relief','Food (賑給 <i>shinkyū</i>), physicians, medicine sent on detection: '+J('越後國言疫。給醫藥救之')+' <i>“Echigo reports pestilence; medicine was given”</i> (698). The record date approximates the outbreak.'),
 card('Type B: relief after the fact','Tax exemption for exhausted regions. The date is the date of the measure, not of the outbreak, and illness may be only one cause. Honjō: Type B grows over time.'),
 card('Forecasts and “the realm”','Rites against a <b>predicted</b> epidemic: first in 758, routine after 796. They say nothing about real outbreaks. Entries saying only 天下 <i>tenka</i> “the realm” give no real extent.'))+
 '<p class="cap" style="margin-top:26px">Categories from Honjō Fusako’s paper (excerpt she sent on 9 December; http://hdl.handle.net/2433/250098). We added them to the tagging scheme (v0.2) and applied them in code to all 1,072 passages, without a new model run. Rules are approximate; a model or human pass should refine them.</p>')
SL['honjo_fig']=S('honjo_fig','<p class="eyebrow">3 · What the categories do to the series</p><h2>Datable epidemics are a 700s–800s phenomenon</h2>\n'+fig(fh)+
 '\n<p class="foot">Each bar counts years with at least one outbreak passage, coloured by the best evidence that year. Type A relief (red) is the backbone of the record before 900 and almost vanishes after it: later years rest on plain statements or on rites. Years whose only illness passages are forecast rites are listed under each bar and excluded. Our first forecast-only year is 758, exactly Honjō’s first predicted epidemic, and they cluster in the 9th century after 796, as she describes. Type B rarely stands alone in our passages, because tax relief usually comes with a report of illness.</p>')
SL['pox_close']=S('pox_close','<p class="eyebrow">4 · Pox words read one by one</p><h2>Of 242 “sore” passages, 175 are about pox</h2>\n'+fig(fp)+
 '\n<p class="foot">Claude read every passage with 瘡 <i>sō</i> (sore), 疱瘡/皰瘡 <i>hōsō</i>, 赤斑瘡 <i>akamogasa</i> and related words (not a model run; tags in step16). Excluded: single sores, abscesses and wounds (18), Chinese mourning idioms (3), OCR noise (6), and 40 passages of 瘡病 <i>sōbyō</i> or 瘡疾 with a fever pattern or no clear sense. After 1200, more and more pox years are known only from named people (grey): the emperor, the shogun, their families. Pox outbreak years per century stay between 4 and 10 from the 900s on.</p>')
SL['pox_words']=S('pox_words','<p class="eyebrow">4 · What the close reading adds</p><h2>瘡病 is not pox, and the sources describe what they see</h2>'+
 '<div class="cols"><div class="col" style="flex:0 0 180px"><img src="/_blob/cbd269d5af832a3465b6881049e0316e" width="160" height="196" style="width:160px;height:196px;object-fit:contain" alt="Two printed columns reading 新院御瘧病發 and 主上御瘧病, Zoku shigushō"></div><div class="col">'+cols(
 card('瘡病 = 瘧病 (OCR)','On the scan the printed glyph is 瘧 <i>gyaku</i>, intermittent fever (<i>warawayami</i>), not 瘡: '+J('新院御瘧病發日')+' <i>“the day the retired emperor’s fever attack came”</i>. 26 of 40 瘡病 passages have this pattern (attack days, healers, “settled”). They belong to fevers, not pox.'),
 card('Age and look','“Men and women under thirty all fell ill” (790, 947); sores “like millet or like beans” (947); “small children” (1226, 1243, 1452); a 4-year-old heir (1256).'),
 card('Popular names','裳瘡 <i>mogasa</i> (735, 790), 稻目瘡 <i>inamegasa</i> and 赤疱瘡 (998), イモヤミ <i>imoyami</i> (1452), ハシカ <i>hashika</i> equated with 赤斑瘡 in a local chronicle (1405, 1441), 痘瘡 <i>tōsō</i> from 1373.'))+'</div></div>'+
 '<p class="cap" style="margin-top:20px">These are the sources’ own categories: who falls ill, at what age, what the skin looks like, what people called it. That is the material for a study of pox terminology without retrospective diagnosis.</p>')
order=['cover','tldr','tag_fig','tag_where','ocr_fig','ocr_example','ocr_more','honjo','honjo_fig','pox_close','pox_words','next']

d=json.load(open(T+'deliver/decks/tm/project/deck.json')); d['order']=order; d['title']='Validation round: other models and a second OCR witness'
d['createdOnFiles']={'v':1,'at':'2026-12-09T14:09:39Z'}; d['sections']={'a':{'description':'Summary','start':'cover'},'b':{'description':'Other model families','start':'tag_fig'},'c':{'description':'Second OCR witness','start':'ocr_fig'},'d':{'description':'Honjō’s source categories and the pox words','start':'honjo'}}
json.dump(d,open(OUT+'deck.json','w'),ensure_ascii=False,indent=1)
for k in order:
    open(OUT+f'slides/{k}.html','w').write(SL[k])
    for m in re.findall(r'<svg.*?</svg>',SL[k],re.S): xml.dom.minidom.parseString(m)
print('ok',len(order))
