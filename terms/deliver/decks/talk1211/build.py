"""Talk deck for 11 December 2026 (15 min, non-Japanologists): pox terminology without retrospective diagnosis. v0.1
Builds project/{deck.json,deck.css,slides/*.html} in this folder. Figures are inline SVG (code/svg.py helpers).
Data: step16 (hand tags), step17 (v0.2 model runs + v02_eval), step18 (second OCR on pox lines)."""
import json,os,shutil,re,sys,collections,xml.dom.minidom
sys.path.insert(0,'/mnt/project-files/terms/code'); from svg import *
T='/mnt/project-files/terms/'; OUT=T+'deliver/decks/talk1211/project/'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'slides')
shutil.copy(T+'deliver/decks/tm/project/deck.css',OUT+'deck.css')
MONTAGE=sys.argv[1] if len(sys.argv)>1 else '/_blob/MONTAGE'
HAND=[json.loads(l) for l in open(T+'step16/pox_handtags_v0.1.jsonl')]
PS=json.load(open(T+'step16/pox_hand_summary_v0.1.json')); HS=json.load(open(T+'step16/honjo_series_v0.1.json'))
EV=json.load(open(T+'step17/v02_eval_v0.1.json')); CONS=json.load(open(T+'step17/consensus_by_century_v0.1.json'))
OC=json.load(open(T+'step18/ocr2_compare_v0.1.json'))['summary']
FAMS=json.load(open(T+'step19/families_v0.1.json')); SER=json.load(open(T+'step19/series_v0.5.json'))
def S(id,body,cls=''): return f'<section id="{id}" class="{cls}">\n{body}\n</section>\n'
def card(h,p): return f'<div class="card"><h3>{h}</h3><p>{p}</p></div>'
def glos(*rows): return '<div class="card" style="background:transparent;border:2px solid #D8CFBC;padding:12px 22px">'+''.join(f'<p style="font-size:22px;margin:0 0 4px 0;line-height:1.35"><span style="font-size:26px">{k}</span>'+(f' <span style="color:#5a5a5a"><i>{r}</i></span>' if r else '')+(f'<br>{e}' if e else '')+'</p>' for k,r,e in rows)+'</div>'
def cols(*c,mt=0): return '<div class="cols"'+(f' style="margin-top:{mt}px"' if mt else '')+'>'+''.join(c)+'</div>'
J=lambda s:f'<span class="jp">{s}</span>'
fig=lambda s,w=1600:s.replace('<svg ',f'<svg class="chart" style="width:{w}px" ',1)
cents=['700','800','900','1000','1100','1200','1300','1400']
# ---------- Figure A: pox vocabulary per century (bubbles), glosses inside on the right ----------
groups=[('豌豆瘡','wandōsō','“pea sores”',['豌豆瘡']),('裳瘡','mogasa','popular name, “skirt sores”',['裳瘡']),
        ('疫瘡','ekisō','“epidemic sores”',['疫瘡']),('皰瘡 / 疱瘡','hōsō','“blister sores”',['皰瘡','疱瘡']),
        ('稻目瘡','inamegasa','popular name, “rice-ear sores”',['稻目瘡']),('赤疱瘡','akamogasa','“red blister sores”',['赤疱瘡']),
        ('赤斑瘡 / 赤班瘡 / 班瘡','akamogasa','“red-spot sores”',['赤斑瘡','赤班瘡','班瘡'])]
cnt=collections.defaultdict(collections.Counter)
for r in HAND:
    if r['sense']!='pox': continue
    c=str(max(700,(r['year']//100)*100))
    for gi,g in enumerate(groups):
        if any(t in r['terms'] for t in g[3]): cnt[gi][c]+=1
b=[];x0=330;dx=112;y0=70;dy=74
for i,c in enumerate(cents): b+=[t(x0+i*dx,40,c+'s',20,SOFT,'middle')]
for gi,(jp,rom,gl,_) in enumerate(groups):
    y=y0+gi*dy
    b+=[line(x0-50,y,x0+7*dx+50,y,GRID,1),t(20,y+9,jp,24,INK,'start',600)]
    for i,c in enumerate(cents):
        v=cnt[gi][c]
        if v:
            r=15+3.2*v**0.5; col=VERM if 'red' in gl else (PLUM if 'popular' in gl else TEAL)
            b+=[f'<circle cx="{x0+i*dx}" cy="{y}" r="{r:.1f}" fill="{col}"/>',t(x0+i*dx,y+7,str(v),19,'#FFFFFF','middle',600)]
    b+=[t(x0+7*dx+80,y+8,f'<tspan font-style="italic">{rom}</tspan>  {gl}',20,SOFT)]
fA=svg(1600,y0+len(groups)*dy,'Pox words in the chronicles per century',b)
# ---------- Figure B: pox years per century, collective vs named persons only ----------
b=[];x0=200;bw=120;gap=50;H0=330;sc=22
for i,c in enumerate(cents):
    d=HS['pox_by_century'].get(c,{}); o=d.get('pox_outbreak_years',0); p=d.get('pox_person_only_years',0); x=x0+i*(bw+gap)
    b+=[rect(x,H0-o*sc,bw,o*sc,VERM),rect(x,H0-o*sc-p*sc,bw,p*sc,GREY)]
    if o: b+=[t(x+bw/2,H0-o*sc/2+8,str(o),20,'#FFFFFF','middle',600)]
    if p: b+=[t(x+bw/2,H0-o*sc-p*sc/2+8,str(p),20,'#FFFFFF','middle',600)]
    b+=[t(x+bw/2,H0+34,c+'s',22,INK,'middle')]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1),rect(1180,30,26,26,VERM),t(1216,51,'many people ill',20,INK),rect(1180,70,26,26,GREY),t(1216,91,'only named persons ill',20,INK)]
fB=svg(1600,370,'Years with pox sores per century',b)
# ---------- Figure C: senses of 瘡 per century (what the 242 passages turn out to mean) ----------
SB=PS['sense_by_century']
cat=[('pox','pox sores',VERM),('ocr_瘧','fever (瘧, misread by OCR)',GOLD),('sore','single sores, abscesses, wounds',TEAL),('other','unclear, idiom, OCR noise',GREY)]
def sv(c,k):
    d=SB.get(c,{})
    if k=='sore': return d.get('sore',0)+d.get('sore_epi',0)+d.get('wound',0)
    if k=='other': return d.get('amb',0)+d.get('metaphor',0)+d.get('ocr',0)
    return d.get(k,0)
b=[];H0=430;sc=6.5
for i,c in enumerate(cents):
    x=x0+i*(bw+gap); y=H0
    for k,lab,col in cat:
        v=sv(c,k)
        if v: b+=[rect(x,y-v*sc,bw,v*sc,col)]+([t(x+bw/2,y-v*sc/2+8,str(v),18,'#FFFFFF','middle',600)] if v*sc>=22 else []); y-=v*sc
    b+=[t(x+bw/2,H0+34,c+'s',22,INK,'middle')]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1)]
for j,(k,lab,col) in enumerate(cat): b+=[rect(200,22+j*36,24,24,col),t(234,42+j*36,lab,19,INK)]
fC=svg(1600,470,'What passages with the sore character mean, per century',b)
# ---------- Figure D: Honjō categories, years per century where two model families agree ----------
ser=[('A_emergency','emergency relief (Type A)',VERM),('B_posthoc','tax relief after the fact (Type B)',PLUM),('forecast','rite against a predicted epidemic',GOLD)]
b=[];H0=400;sc=8;bw3=40
for i,c in enumerate(cents):
    x=x0+i*(bw+gap); d=CONS.get(c,{})
    for j,(k,lab,col) in enumerate(ser):
        v=d.get(k,0); b+=[rect(x+j*bw3,H0-v*sc,bw3-4,v*sc,col)]
        if v: b+=[t(x+j*bw3+18,H0-v*sc-8,str(v),16,INK,'middle',600)]
    b+=[t(x+bw/2,H0+34,c+'s',22,INK,'middle')]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1)]
for j,(k,lab,col) in enumerate(ser): b+=[rect(1080,20+j*36,24,24,col),t(1114,40+j*36,lab,19,INK)]
fD=svg(1600,440,'Years per century with each record type',b)
# ---------- Figure E: agreement with the close reading (242 pox passages) ----------
H=EV['vs_hand']; mods=[('gemini','Gemini 3.7 Flash'),('deepseek','DeepSeek V4.1 Flash'),('claude','Claude Haiku 5.5')]
rowsE=[('Is an outbreak going on?',lambda h:h['outbreak_kappa']),('Personal illness of a named person',lambda h:h['rt_personal']['kappa']),
       ('Emergency relief (Type A)',lambda h:h['rt_A_emergency']['kappa']),('Tax relief after the fact (Type B)',lambda h:h['rt_B_posthoc']['kappa']),
       ('Rite',lambda h:h['rt_rite']['kappa'])]
b=[];x0e=560;W=760;bh=22
for i,(lab,f) in enumerate(rowsE):
    yy=30+i*100; b+=[t(20,yy+40,lab,22,INK)]
    for j,(m,ml) in enumerate(mods):
        v=max(0,f(H[m])); col=[TEAL,GOLD,GREY][j]
        b+=[rect(x0e,yy+j*(bh+4),W*v,bh,col),t(x0e+W*v+8,yy+j*(bh+4)+18,f'{v:.2f}',16,INK)]
for j,(m,ml) in enumerate(mods): b+=[rect(1380,30+j*34,22,22,[TEAL,GOLD,GREY][j]),t(1410,48+j*34,ml,17,INK)]
b+=[line(x0e+W*0.8,20,x0e+W*0.8,520,GRID,1,'stroke-dasharray="4 4"'),t(x0e+W*0.8,540,'0.8 = strong agreement',16,SOFT,'middle'),line(x0e,20,x0e,520,INK,1)]
fE=svg(1600,550,'Agreement of three model families with the close reading',b)


# ---------- Figure F: other named diseases per century (outbreak years), bubbles ----------
famrows=[('pestilence','疫 · 疾疫 · 疫癘 …','unnamed “pestilence”',SOFT),('pox','疱瘡 · 皰瘡 · 豌豆瘡 …','blister / pox sores  ★',TEAL),('red','赤斑瘡 · 班瘡 · ハシカ','red-spot sores  ★',VERM),
         ('cough','咳 · 咳病 · 咳逆','cough illness',GOLD),('threeday','三日病','“three-day illness”',PLUM),('dysentery','痢 · 痢病 · 赤痢','flux, diarrhoea',GREY)]
FD={f['key']:f for f in FAMS['families']}
b=[];x0=380;dx=112;y0=95;dy=70
for i,c in enumerate(cents): b+=[t(x0+i*dx,40,c+'s',20,SOFT,'middle')]
for gi,(k,jp,gl,col) in enumerate(famrows):
    y=y0+gi*dy; b+=[line(x0-50,y,x0+7*dx+50,y,GRID,1),t(20,y+9,jp,22,INK,'start',600)]
    for i,c in enumerate(cents):
        v=FD[k]['years_by_century'][c]
        if v: r=13+3.4*v**0.5; b+=[f'<circle cx="{x0+i*dx}" cy="{y}" r="{r:.1f}" fill="{col}"/>',t(x0+i*dx,y+7,str(v),18,'#FFFFFF','middle',600)]
    b+=[t(x0+7*dx+80,y+8,gl,20,SOFT)]
y=y0+len(famrows)*dy+10; b+=[line(x0-50,y-30,x0+7*dx+50,y-30,INK,1),t(20,y+8,'all outbreak years',20,INK,'start',600)]
for i,c in enumerate(cents): b+=[t(x0+i*dx,y+8,str(FAMS['outbreak_years_by_century'][c]),20,INK,'middle',600)]
b+=[t(20,y+48,'★ The words of these two rows are the ones shown one by one on the vocabulary slide; there counted as passages, here as outbreak years.',18,SOFT)]
fF=svg(1600,y+62,'Outbreak years per century by the name the sources give',b)
# ---------- Figure G: rhythm, outbreak years per century, with a European benchmark ----------
b=[];x0=200;bw=120;gap=50;H0=380;sc=6
for i,c in enumerate(cents):
    v=FAMS['outbreak_years_by_century'][c]; x=x0+i*(bw+gap); g=FAMS['mean_gap_years_by_century'][c]
    b+=[rect(x,H0-v*sc,bw,v*sc,TEAL),t(x+bw/2,H0-v*sc+28,str(v),20,'#FFFFFF','middle',600),t(x+bw/2,H0+34,c+'s',22,INK,'middle'),t(x+bw/2,H0+64,f'every {g} y',18,SOFT,'middle')]
yb=H0-16*sc; b+=[line(x0-10,yb,x0+8*(bw+gap),yb,VERM,2,'stroke-dasharray="8 6"'),t(20,yb-8,'Carolingian Europe',18,VERM,'start',600),t(20,yb+16,'c.750–950: 16 per century',18,VERM)]
b+=[line(x0-10,H0,x0+8*(bw+gap),H0,INK,1)]
fG=svg(1600,460,'Epidemic years per century in the Japanese court record',b)
# ---------- Figure P: pipeline ----------
steps=[('1  Printed page','Kokushi taikei (1897–1901), NDL scans + OCR','OCR loses or changes words (瘡/瘧, 疫)'),
       ('2  Clean the text','dedupe boxes, date by running heads; 2nd OCR + scan check; corrections log','checked only where we looked'),
       ('3  Search by code','term list (kanji, some kana) → 1,072 passages','what the list misses is never read'),
       ('4  Read by models','3 families, prompt v0.2; every tag quotes the text, quotes checked by code','models can misjudge; Type B weakest'),
       ('5  Check by people','close reading (242 pox passages); later: a Japanologist','the close reading is Claude’s, not an expert’s'),
       ('6  Series + layers','outbreak years; diaries; testimony (Nichiren) not counted','records of noticing, not incidence')]
b=[];bw2=250;gx=20;x=5
for i,(h,d,w) in enumerate(steps):
    xx=x+i*(bw2+gx); b+=[rect(xx,10,bw2,290,'#E9E3D4','rx="10"'),t(xx+14,50,h,25,INK,'start',600)]
    for j,ln in enumerate(re.findall(r'.{1,20}(?:\s|$)',d)): b+=[t(xx+14,90+j*29,ln.strip(),21,SOFT)]
    b+=[rect(xx,315,bw2,150,'#F6E3DD','rx="10"'),t(xx+14,347,'weak point',18,VERM,'start',600)]
    for j,ln in enumerate(re.findall(r'.{1,21}(?:\s|$)',w)): b+=[t(xx+14,377+j*27,ln.strip(),20,INK)]
    if i<len(steps)-1: b+=[f'<path d="M{xx+bw2+2},150 l14,0 m-6,-7 l7,7 l-7,7" stroke="{INK}" stroke-width="2.5" fill="none"/>']
fP=svg(1600,475,'Pipeline from printed page to series',b)

SL={}
SL['cover']=S('cover','<p class="eyebrow">11 December 2026 · work in progress</p>\n<h1>Pox without diagnosis</h1>\n<p class="lead" style="margin-top:30px;width:1450px">What medieval Japanese chronicles say about eruptive disease, 700–1467, read word by word, with machines and against the printed page.</p>\n<p class="cap" style="margin-top:60px">Adam Izdebski (HumEco, UMK Toruń), with Claude. Record-type categories after Honjō Fusako.</p>','dark')
SL['tldr']=S('tldr','<p class="eyebrow">In one slide</p><h2>The sources name and describe; they do not diagnose</h2>'+cols(
 card('Names shift, events stay','The same epidemic of 735–737 carries three names in three documents. From about 1000, chroniclers separate two eruptive illnesses, “blister sores” and “red-spot sores”. Equating them with smallpox and measles is our step, not theirs.'),
 card('Visibility shifts too','Before 900, records come from state relief and are dated close to the outbreak. After 1200, pox is seen more and more through the bodies of emperors and shoguns. The series measures what the court noticed.'),
 card('A checked pipeline','Code finds 1,072 passages; three model families classify them (best κ 0.89–0.96 against a close reading); 52 logged corrections, such as 40 fevers that the OCR turned into “sores”. Result: 233 outbreak years, 698–1467, each traceable to its words.'))+
 cols(glos(('疱瘡','hōsō','blister sores'),('赤斑瘡','akamogasa','red-spot sores')),'<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',glos(('瘧','gyaku','intermittent fever'),('瘡','sō','sore')),mt=18))
SL['why']=S('why','<p class="eyebrow">Why this matters outside Japan</p><h2>Retrospective diagnosis of pox is under pressure</h2>'+cols(
 card('Ancient DNA','Variola genomes from 7th–10th-century northern Europe belong to extinct sister lineages, not to the virus of modern smallpox (Mühlemann et al., <i>Science</i> 2020). Smallpox as we know it may be much younger than the texts suggest.'),
 card('The historians’ challenge','Newfield, Duggan and Poinar (<i>J. Roman Archaeology</i> 2022): texts alone cannot confirm smallpox, so read them for what they say rather than for a diagnosis. Measles split from rinderpest around the 6th c. BCE (Düx et al., <i>Science</i> 2020), old enough to appear in our sources.'),
 card('Japan takes up the challenge','Japan’s 735–737 epidemic is a textbook “smallpox” case (Farris 1985; Jannetta 1987; Suzuki 2011), on written sources only. We follow the 2022 programme: what do the sources say, and how do their words change over seven centuries?'))+
 '<p class="cap" style="margin-top:24px">An island archipelago with a continuous court record from 698 to the 15th century is unusual: a long, dated, single-language witness to what people called eruptive disease.</p>')
SL['data']=S('data','<p class="eyebrow">Sources and method</p><h2>1,072 passages, kept as printed</h2>'+cols(
 card('Sources','Thirteen court chronicles and compilations in the standard printed edition (<i>Kokushi taikei</i>, 1897–1901), full text from the National Diet Library, 698–1467. One chronicle per period carries the annual series; diaries are a second layer.'),
 card('Method','We search for disease words and keep each passage with its original characters, source and date. Nothing is translated into a modern disease. Each passage is then tagged: is an outbreak going on, what kind of record is it, who is ill, where.'),
 card('Checks','Three model families tag every passage independently. 242 passages with “sore” words were also read by hand. 370 printed lines with pox words were re-read from the page images by two other OCR systems.')))
SL['p737']=S('p737','<p class="eyebrow">One epidemic, three names</p><h2>735–737 in the sources’ own words</h2>'+cols(
 card('Court chronicle, 735','<i>“The whole realm suffered from pea sores, popularly called mogasa; many died young.”</i> (<i>Shoku Nihongi</i>)'),
 card('Government order, 737','<i>“This epidemic is called red-spot sores.”</i> It starts like a fever, then an eruption after 3–6 days, burning body, thirst; then diarrhoea, cough, vomiting, nosebleed. Care: warm belly, gruel, no pills. (<i>Ruijū fusenshō</i>)'),
 card('Reports from Kyushu, 735–737','<i>“Epidemic sores broke out widely; the people all lay sick.”</i> Followed by tax relief and offerings at shrines. (<i>Shoku Nihongi</i>)'))+
 cols(glos(('天下患豌豆瘡 俗曰裳瘡 夭死者多','',''),('豌豆瘡','wandōsō','pea sores'),('裳瘡','mogasa','popular name')),glos(('是疫病名赤班瘡','',''),('赤班瘡','akamogasa','red-spot sores')),glos(('疫瘡大發 百姓悉臥','',''),('疫瘡','ekisō','epidemic sores')),mt=18)+
 '<p class="cap" style="margin-top:18px">The order describes a course of illness; it does not tell us which virus. Modern readings split: smallpox for most historians, measles for some Japanese reference works, citing the same symptoms.</p>')
SL['vocab']=S('vocab','<p class="eyebrow">The vocabulary over time</p><h2>From many names to two: blister sores and red-spot sores</h2>\n'+fig(fA)+
 '\n<p class="foot">Number of passages per century that use each word for an eruptive illness (242 passages read by hand; only those where the word means pox sores). Teal: descriptive names; plum: popular names the chronicles report as such; red: names built on “red”. 8th-century names vanish. 疱瘡/皰瘡 <i>hōsō</i> becomes the standard word from the 900s; a separate “red” illness appears in 998 and is routine after 1200. Kana texts (e.g. もがさ, はしか) are not in this count.</p>')
SL['two']=S('two','<p class="eyebrow">When do the sources tell two illnesses apart?</p><h2>The same word can name different events, and the reverse</h2>'+cols(
 card('998: two names, one year','<i>Nihon kiryaku</i> calls it “rice-eye sores” or “red blister sores”; <i>Fusō ryakki</i> calls it “red-spot sores”: “all ranks and ages, only one man spared”.'),
 card('1077: two illnesses, one entry','“From the palace to the commoners all were ill with red-spot sores; two princes died of blister sores.” (<i>Hyakurenshō</i>) Here the chronicler separates them.'),
 card('Age as a marker','Red-spot sores “among small children” (1226); a 4-year-old heir (1256). Earlier: “men and women under thirty all fell ill” (790, 947), sores “like millet or beans” (947).'),
 card('Late equations','A local chronicle equates red-spot sores with <i>hashika</i>, today’s word for measles (1405, 1441). “Pox sores”, the later medical term for smallpox, appears from 1373.'))+
 cols(glos(('稻目瘡','inamegasa','rice-eye sores'),('赤疱瘡','akamogasa','red blister sores'),('赤斑瘡','akamogasa','red-spot sores')),
      glos(('赤斑瘡','akamogasa','red-spot sores'),('疱瘡','hōsō','blister sores')),
      glos(('赤斑瘡','akamogasa','red-spot sores')),
      glos(('ハシカ','hashika','measles (modern word)'),('痘瘡','tōsō','pox sores')),mt=18)+
 '<p class="cap" style="margin-top:18px">So: a stable two-way distinction in the court record from about 1000 to 1467, based on look and age. Calling these smallpox and measles adds a modern layer the texts do not need.</p>')
SL['who']=S('who','<p class="eyebrow">Who is visible</p><h2>After 1200, pox years come more and more from elite bodies</h2>\n'+fig(fB)+
 '\n<p class="foot">Years per century with an outbreak of pox sores (red) and years in which only named people are reported ill (grey), from the close reading. Pox outbreak years stay at 4–10 per century from the 900s; the 800s have one, a gap that probably reflects the record, not the disease. Grey years are emperors, shoguns and their households: the illness is known because a ritual for a ruler was recorded.</p>')
SL['senses']=S('senses','<p class="eyebrow">Not every “sore” is pox</p><h2>Reading the word in context changes the count</h2>\n'+fig(fC)+
 '\n<p class="foot">All 242 passages containing 瘡 <i>sō</i> (“sore”) together with a pox-like context word, by what they turned out to mean. In the 1300s, 17 of the “sore” passages are fevers misread by the OCR (next slide). Single sores and wounds of named persons are not epidemics. A word count without reading would inflate pox in exactly the century where the record is thinnest.</p>')
SL['ocr']=S('ocr','<p class="eyebrow">The OCR trap</p><h2>瘡病 “sore illness” is really 瘧病 “fever”</h2>'+
 f'<div class="cols"><div class="col" style="flex:0 0 640px"><img src="{MONTAGE}" width="610" height="483" style="width:610px;height:483px;object-fit:contain;border:1px solid #E2DCCF" alt="Twelve printed columns from the Zoku shigushō and other chronicles, each containing the word read as 瘧病"></div><div class="col">'+
 card('What the page says',f'The glyph is 瘧 <i>gyaku</i>, an intermittent fever, not 瘡 <i>sō</i>: '+J('東宮瘧病可發給之日也')+' <i>“the day the crown prince’s fever attack was due”</i>. Attack days, healers and “it settled” fit fever, not pox.')+
 card('What the machines say',f'NDL’s OCR prints 瘡病 in {OC["NDL_瘡病_lines"]} lines. PaddleOCR reads 瘧病 in {OC["NDL_瘡病_witness_reads_瘧病"]["Paddle"]}, a Qwen vision model in {OC["NDL_瘡病_witness_reads_瘧病"]["Qwen-VL"]}, both only in {OC["NDL_瘡病_both_witnesses_瘧"]}. In all 12 lines shown, the scan has 瘧, including lines where all three machines agree on 瘡.')+
 '</div></div><p class="cap" style="margin-top:18px">Lesson: machine agreement is not proof; the printed page is. Mostly in <i>Zoku shigushō</i>, an 18th-century compilation of 13th–14th-century records.</p>')
SL['honjo']=S('honjo','<p class="eyebrow">Source criticism after Honjō Fusako</p><h2>Not every epidemic record dates an epidemic</h2>\n'+fig(fD)+
 '\n<p class="foot">Years per century in which two model families (DeepSeek and Gemini) agree that a passage is: emergency relief sent when an outbreak was reported (Type A; the date approximates the outbreak); tax relief granted afterwards (Type B; the date is the measure’s); or a rite against a <b>predicted</b> epidemic (first in 758, routine after 796). Categories from Honjō Fusako’s work; she warned against reading the series causally. Type A vanishes after 900: the reporting system that made early epidemics datable decayed.</p>')
SL['machines']=S('machines','<p class="eyebrow">Can machines do this reading?</p><h2>Two of three model families match a close reading</h2>\n'+fig(fE)+
 '\n<p class="foot">Cohen’s κ between each model and the hand reading of 242 pox passages (prompt JP-EPI-TAG v0.2, temperature 0, same text for all). Gemini and DeepSeek agree strongly on whether an outbreak is going on (0.96, 0.89) and on personal illness; Claude Haiku over-tags “report” and Type B. Type B is the hardest category for every model, as one would expect from a judgment about timing. Whole run, all 1,072 passages: about 4.5 USD for three models.</p>')
SL['climate']=S('climate','<p class="eyebrow">Climate and famine</p><h2>No link with climate; a strong link with famine, but in the same breath</h2>'+cols(
 card('Climate: still null','Re-run on the corrected series (233 years): tree-ring oxygen isotopes from central Japan (Nakatsuka et al. 2020) and East Asian temperature, year by year, extremes, multidecadal. Nothing survives correction except two artefacts of words that appear only in one period (red-spot sores from 998; flux, 4 years).'),
 card('Famine: same year','In famine years of Ogashima’s 1894 famine chronology, an epidemic is recorded in 49% of years, against 26% in other years (p&lt;0.01). Many chronicle entries name both together: “famine and pestilence”.'),
 card('But not one after the other','A famine does not raise the chance of a new epidemic the next year (19% vs 16%, n.s.). Without the passages that name both, the same-year link weakens.'),
 card('What it means','Famine and epidemic were reported as one crisis, often in one relief request (Honjō Fusako’s Type B). Whether hunger caused disease, or officials bundled them, the record alone cannot tell.'))+
 cols('<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',glos(('飢疫','kieki','famine and pestilence'),('飢 / 饑','ki','famine')),'<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>','<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',mt=18))
SL['new']=S('new','<p class="eyebrow">What is new</p><h2>Previous work diagnosed; we keep the sources’ words</h2>'+cols(
 card('Existing series','Fujikawa Yū (1912) and Hattori Toshirō (1945–71) assigned modern diseases to each record; Farris (1985), Jannetta (1987) and Suzuki (2011) build on such series. Hamano (2004) digitised Fujikawa: only 43% of entries map to a modern disease name.'),
 card('Closest neighbours','Fujiki Hisashi’s chronology of medieval disasters (13,578 rows, 901–1650) is the richest list, but mixes paraphrase and quotation and dates retrospective mentions by the date of writing. Honjō Fusako studies epidemic vocabulary qualitatively (2022 talk; 2023 book).'),
 card('Our contribution','A term-faithful, source-attributed series with record-type criticism, every passage tagged by several machine readers, checked against a close reading and the printed page. As far as we found, no term-level series of this kind has been published.'))+
 '<p class="cap" style="margin-top:24px">Literature check is ongoing; a Japanese historian should review the claim before publication.</p>')
SL['next']=S('next','<p class="eyebrow">Next</p><h2>From pilot to a study</h2>'+cols(
 card('Sources being added','Fujiwara no Teika’s diary <i>Meigetsuki</i> (1207–1235) adds a missed epidemic year (1225) and a cough “called the barbarian illness” (1233). Nichiren’s letters (1935 ed.) are a separate layer of testimony, not counted: 1257–60 and 1277–79, the main witness for 1278–79, which our chronicles lack. “Half the people died” is rhetoric, not a figure. Kana trap: <i>hashika</i> “measles” in his text is mostly <i>hashikazu</i> “is not equal to”.'),
 card('Reading at scale','Re-read every page image where the OCR and a second reader disagree on a disease word or a date. Keep only tags on which two model families agree; send the rest to a human.'),
 card('People','A historian of Japan to own the readings and the categories; a correction tool (scan beside text) that turns their work into a gold standard for the machines.'))+
 cols(glos(('夷病','','barbarian illness (reading uncertain)'),('はしか / はしかず','hashika / hashikazu','measles / is not equal to')),'<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>','<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',mt=18))

SL['pipeline']=S('pipeline','<p class="eyebrow">How we work</p><h2>Code finds, models read, people check</h2>\n'+fig(fP)+
 '\n<p class="foot">Order matters: the search is deterministic code with a published term list, so it is reproducible and its blind spots are known; the models only classify what the code found, and every tag carries a verbatim quote that code checks against the passage (95–99.7% pass). Corrections are logged with their evidence (52 so far: 40 fever-for-sore OCR errors, 6 dating shifts, 3 tags, 3 passages lost to OCR). Spend for the whole model reading: about 4.5 USD.</p>')
SL['others']=S('others','<p class="eyebrow">Beyond pox</p><h2>Most epidemics have no name; named ones come and go</h2>\n'+fig(fF)+
 '\n<p class="foot">Years per century with an outbreak passage using each family of words (corrected corpus v0.3; families group the sources’ words, they are not diagnoses). Unnamed “pestilence” (疫) dominates, above all in the 8th–9th-century state reports. Cough epidemics appear from 863; a popular “three-day illness” (三日病) from 1243, “high and low all ill, not one spared”. Fever (瘧) occurs 48 times, always as the illness of a named person, never as an epidemic; “sudden turmoil” (霍亂) only in shoguns’ bodies. People also named illnesses by origin: a 1233 cough was “the barbarian illness”.</p>')
SL['rhythm']=S('rhythm','<p class="eyebrow">A society without plague?</p><h2>Epidemics as part of the rhythm of life, and how far that is the sources</h2>\n'+fig(fG,1400)+
 cols(card('What Japan shows','No plague in our record, yet an outbreak somewhere every 2–5 years for seven centuries: pox, red-spot sores, coughs, nameless pestilence. Courts answered with relief, rites, era changes.'),
      card('But Europe recorded too','Carolingian annals and capitularies yield about 32 epidemics in c.750–950 (Newfield 2010); Irish annals name a dozen diseases (Grace 2018). The quiet of early medieval Europe is partly a gap in historiography.'),
      card('The real difference','Japan’s 8th–9th-c. state collected provincial reports, as Honjō Fusako shows; when that ended after 900, frequency fell to European levels. Source production, not only disease, sets the rhythm.'),mt=10))
SL['japanologist']=S('japanologist','<p class="eyebrow">What needs a historian of Japan</p><h2>Four things we cannot do alone</h2>'+cols(
 card('Own the readings','Our reference reading of 242 pox passages is Claude’s. A specialist must check it, and the record-type categories, before any number is published.'),
 card('Vernacular and kana texts','<i>Eiga monogatari</i> (kana names for pox and red pox), Nichiren’s letters, mixed-script diaries: our kanji search misses them, and kana searches fail (<i>hashika</i> “measles” is mostly <i>hashikazu</i> “is not equal to”).'),
 card('Editions and compilers','We read 1897–1901 printed editions and later compilations (<i>Zoku shigushō</i> is 18th-century). Which entries are contemporary, which are compilers’ choices, needs textual criticism.'),
 card('Japanese scholarship','Hattori Toshirō’s tables (NDL on-site only), Japanese history-of-medicine work on blister sores and red-spot sores, and the ritual context of forecasts (“triple conjunction” years) need someone who reads it.'))+
 cols('<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',glos(('もがさ','mogasa','pox (kana)'),('あかもがさ','akamogasa','red pox (kana)'),('はしか / はしかず','hashika / hashikazu','measles / is not equal to')),'<div class="card" style="background:transparent;padding:12px 22px;border:2px solid transparent"></div>',glos(('疱瘡','hōsō','blister sores'),('赤斑瘡','akamogasa','red-spot sores'),('三合','sangō','triple conjunction')),mt=18))

order=['cover','tldr','why','pipeline','p737','vocab','two','who','others','rhythm','ocr','senses','honjo','machines','climate','new','japanologist','next']
d=json.load(open(T+'deliver/decks/tm/project/deck.json')); d['order']=order; d['title']='Pox without diagnosis: medieval Japanese sources, 700–1467'
d['createdOnFiles']={'v':1,'at':'2026-12-10T01:30:00Z'}
d['sections']={'a':{'description':'Question','start':'cover'},'b':{'description':'What the sources say','start':'p737'},'c':{'description':'How far we can trust the reading','start':'ocr'},'d':{'description':'Results and next steps','start':'climate'},'e':{'description':'Beyond pox','start':'others'}}
json.dump(d,open(OUT+'deck.json','w'),ensure_ascii=False,indent=1)
for k in order:
    open(OUT+f'slides/{k}.html','w').write(SL[k])
    for m in re.findall(r'<svg.*?</svg>',SL[k],re.S): xml.dom.minidom.parseString(m)
for n,f in [('fA',fA),('fB',fB),('fC',fC),('fD',fD),('fE',fE),('fF',fF),('fG',fG),('fP',fP)]: open(T+f'deliver/decks/talk1211/{n}.svg','w').write(f)
print('ok',len(order))
