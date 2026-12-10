"""Corpus v0.3 (step19): apply all known corrections to the 1,072 passages and build the corrected outbreak series. v0.1 2026-12-10
Corrections (each logged with evidence in step19/corrections_v0.1.csv):
  - OCR text: 瘡病 -> 瘧病 (scan-verified lines from step18 montage; others inferred from context), Fusō 1044 孩歿殊蹙 -> 疾疫殊盛
  - dating: Fujiki follow-up shifts (fujiki/check5_v0.1.json)
  - tag: 957 passages wrongly tagged in v0.1 (now judged by v0.2 majority; forced outbreak)
  - added passages lost to OCR/segmentation (Ruijū 812, 862, 864), read on the scan in step15, tagged by hand (Claude)
Outbreak per passage: hand tag (step16, 242 pox passages) > forced correction > majority of three v0.2 model runs (yes/implied = Y).
Layers: chronicles (this corpus), Meigetsuki collective years (diary layer, hand-read KWIC), Nichiren (testimony, not counted).
Writes step19/passages_v0.3.jsonl, corrections_v0.1.csv, series_v0.5.json."""
import json,csv,re,collections
T='/mnt/project-files/terms/'
H={}
for l in open(T+'step7/term_hits.jsonl'):
    h=json.loads(l)
    if h['disease_terms']: H[h['eid']]=h
L=lambda f:{json.loads(l)['eid']:json.loads(l) for l in open(f)}
R={m:L(T+f'step17/tags_v02_{s}.jsonl') for m,s in [('haiku','anthropic_claude_haiku_5_5'),('deepseek','deepseek_deepseek_v4_1_flash'),('gemini','google_gemini_3_7_flash')]}
HAND=L(T+'step16/pox_handtags_v0.1.jsonl')
corr=[]
def log(eid,kind,frm,to,status,evidence): corr.append(dict(eid=eid,kind=kind,frm=frm,to=to,status=status,evidence=evidence))
# --- 瘡病 -> 瘧病
P18=json.load(open(T+'step18/pick_v0.1.json'))
VER=['991095_568_38','991095_572_36','991096_348_10','991098_426_90','991108_126_9','991108_170_148','991108_214_55','991108_279_202','991108_297_245','991108_39_94','991108_107_145','991108_215_173']
cjk=re.compile(r'[一-鿿]'); nz=lambda s:''.join(cjk.findall(s))
vlines=[nz(o['lines'][i]['contenttext']) for o in P18 for i in o['targets'] if f"{o['pid']}_{o['frame']}_{o['lines'][i]['id']}" in VER]
for e,h in H.items():
    if '瘡病' in h['text']:
        ver=any(v and v[:12] in nz(h['text']) for v in vlines)
        h['text_v03']=h['text'].replace('瘡病','瘧病')
        h['disease_terms']=[('瘧病' if t=='瘡病' else t) for t in h['disease_terms']]
        log(e,'ocr_text','瘡病','瘧病','scan_verified' if ver else 'inferred','step18 montage; glyph 瘧 on scan; context: attack days, healers, 落居')
# --- Fusō 1044 text + other fixes
FIX={'991096-01692':('ocr_text+dating','孩歿殊蹙 / 1042','疾疫殊盛 / 1044','scan_verified','step15 Paddle=Qwen, checked on scan; text names 長久五年甲申'),
     '991104-00406':('dating','1042','1044','literature','era change 長久→寛徳 依疾疫旱魃 (merged entry); Fujiki'),
     '991096-01157':('dating','960','961','literature','応和1.4.23 = 961 (Fujiki)'),
     '991104-01143':('dating','1131','1132','literature','Fujiki; era chronology'),
     '991104-01136':('dating','1130','1132','literature','天承2 → 長承 era change 1132'),
     '991111-03834':('dating','1224','1225','literature','嘉禄1.5.22 = 1225 (Fujiki; also Meigetsuki 1225)')}
for e,(k,f,t,s,ev) in FIX.items():
    h=H[e]; h['year']=int(t[-4:])
    if e=='991096-01692': h['text_v03']=h['text'].replace('孩歿殊蹙','疾疫殊盛'); h['disease_terms']=sorted(set(h['disease_terms']+['疾疫','疫']))
    log(e,k,f,t,s,ev)
FORCE={'991095-02343':'Y','991095-02331':'Y','991096-01692':'Y'}
for e in FORCE: log(e,'tag','(model)','outbreak Y','human_read','fujiki/check5: 飢渴疫病 / 水旱疾疫之災不絕; 1044 疾疫殊盛 死骸滿路')
# --- added passages
ADD=[dict(eid='add-950692-549-48',pid='950692',source='類聚国史',frame=549,year=812,text='三年正月己丑遣使賑給京中疫病百姓甲午遣使將醫藥治京中病人',disease_terms=['疫','疫病'],types=['A_emergency'],ob='Y'),
     dict(eid='add-950692-554-30',pid='950692',source='類聚国史',frame=554,year=862,text='四年二月戊辰詔大和國修灌頂經法攘灾疫也',disease_terms=['疫'],types=['rite'],ob='N'),
     dict(eid='950692-00119',pid='950692',source='類聚国史',frame=554,year=864,text='六年七月十一日乙未加賀出雲兩國疾疫',disease_terms=['疾疫','疫'],types=['report'],ob='Y')]
for a in ADD: log(a['eid'],'added',('NDL OCR garbled' if a['eid'].startswith('add') else '疾|疫 split across lines'),a['text'],'scan_verified','step15 second OCR, checked on scan; tagged by hand')
# --- outbreak decision
OBY=lambda t:(t or {}).get('outbreak') in ('yes','implied')
out=[];src=collections.Counter()
for e,h in H.items():
    tg={m:R[m].get(e,{}).get('tags') or {} for m in R}
    votes=sum(OBY(tg[m]) for m in tg)
    if e in HAND: ob='Y' if HAND[e]['outbreak'] in 'yi' else 'N'; how='hand'
    elif e in FORCE: ob=FORCE[e]; how='forced'
    else: ob='Y' if votes>=2 else 'N'; how='majority3'
    src[how]+=1
    rts=collections.Counter(t for m in tg for t in (tg[m].get('record_types') or []))
    out.append(dict(eid=e,year=h['year'],source=h['source'],pid=h['pid'],frame=h['frame'],spine=h['spine'],disease_terms=h['disease_terms'],
        text=h.get('text_v03',h['text']),outbreak=ob,outbreak_how=how,model_votes=votes,
        record_types_2of3=sorted(t for t,c in rts.items() if c>=2),extent_2of3=collections.Counter(tg[m].get('extent') for m in tg).most_common(1)[0][0]))
for a in ADD: out.append(dict(eid=a['eid'],year=a['year'],source=a['source'],pid=a['pid'],frame=a['frame'],spine=False,disease_terms=a['disease_terms'],text=a['text'],outbreak=a['ob'],outbreak_how='hand_added',model_votes=None,record_types_2of3=a['types'],extent_2of3='named_places' if a['year']!=862 else 'unclear'))
with open(T+'step19/passages_v0.3.jsonl','w') as f:
    for r in sorted(out,key=lambda r:(r['year'],r['eid'])): f.write(json.dumps(r,ensure_ascii=False)+'\n')
with open(T+'step19/corrections_v0.1.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(corr[0])); w.writeheader(); w.writerows(corr)
# --- series
def is_epi(r): return r['outbreak']=='Y' and not (set(r['record_types_2of3'])<={'forecast','rite'} and r['outbreak_how']=='majority3' and r['model_votes']<3)
yrs=sorted({r['year'] for r in out if is_epi(r) and r['year']<=1467})
MEI={1225:'此冬春之間、世間疫病滿道路云々',1227:'赤班瘡事被下官符',1230:'今年此事多',1235:'若年皆疱瘡 / 此流布事'}
NICH={1259:'正元元年 大疫病',1260:'亘四季大疫不已',1277:'去年今年の大疫病 (letters c.1278–79)',1278:'去年今年の大疫病',1279:'去年去去年のやくびやう'}
old=set(json.load(open(T+'step10/series_v0.4.json'))['series']['llm_outbreak'])
S=dict(rule='passage outbreak Y (hand > forced > 2 of 3 models), forecast/rite-only majority passages excluded unless unanimous',
       chronicle_years=yrs,n=len(yrs),diary_meigetsuki_years=MEI,testimony_nichiren_years_not_counted=NICH,
       added_vs_v04=sorted(set(yrs)-old),dropped_vs_v04=sorted(old-set(yrs)),how_counts=dict(src),n_passages=len(out),n_corrections=len(corr),
       corrections_by_kind=dict(collections.Counter(c['kind'] for c in corr)),corrections_by_status=dict(collections.Counter(c['status'] for c in corr)),
       meigetsuki_new_years=sorted(set(MEI)-set(yrs)),nichiren_years_absent_from_chronicles=sorted(set(NICH)-set(yrs)))
json.dump(S,open(T+'step19/series_v0.5.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in S.items() if k!='chronicle_years'},ensure_ascii=False,indent=1))
