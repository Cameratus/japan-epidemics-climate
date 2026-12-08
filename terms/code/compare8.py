# compare8 = compare7 with era-chronology illness years added to the source side. v0.3
"""Step 7 comparison 698-1467: epidemic years in (a) NDL chronicles (all sources, disease term + 'event' tag),
(b) court diaries (Shiryohensanjo counts; pestilence/eruptive/respiratory terms, >=1 day-record),
vs compilers Ogashima 疫癘之部 and Fujikawa 疫病年表. Per century. v0.2"""
import json,re,sys,collections
sys.path.insert(0,'/home/user/tc'); from eras import ERAS,kan2int
P='/mnt/project-files/terms/'
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
C=set(json.load(open(P+'step8/era_chron_years.json'))['years_sure'])  # v0.3: era chronologies count as sources
C0=set()
for h in H:
    if h['disease_terms'] and 'event' in h['record_tags']: C.add(h['year'])
D=json.load(open(P+'shiryo/kokiroku_yearly_counts.json'))['counts']
DT=['疱瘡','皰瘡','赤斑瘡','赤疱瘡','咳病','疫','疫癘','疾疫','疫病','疫気','天行']
Dy={int(y) for t in DT for y in D[t]}
def era_year(s):
    m=re.match(r'^(?:.*天皇[·・]?)?(.+?)([元一二三四五六七八九十廿卅]+)[年歲]',s or '')
    if not m: return None
    for e,y in ERAS:
        if re.fullmatch(e,m.group(1)): return y+kan2int(m.group(2))-1
O=[json.loads(l) for l in open(P+'step4/ogashima_eki_entries.jsonl')]
Oy={(era_year(o['era_verbatim']) or o['ce_from_koki']) for o in O}-{None}
F=[json.loads(l) for l in open(P+'step4/fujikawa_ekibyo_rows.jsonl')]
ERA_RE='|'.join(e for e,_ in ERAS)
def era_any(s):
    ms=list(re.finditer('('+ERA_RE+')([元一二三四五六七八九十廿卅]+)年',s or ''))
    if not ms: return None
    m=ms[-1]
    for e,y in ERAS:
        if re.fullmatch(e,m.group(1)): return y+kan2int(m.group(2))-1
Fy={(era_any(r['era_verbatim']) or r['ce']) for r in F} - {None}  # era text over OCR'd CE (fixes 1217->1227, 1353->1362)
print('max years: ogashima',max(Oy),'fujikawa',max(Fy))
res={'per_century':{}}
for c0 in range(700,1500,100):
    c1=min(c0+99,1467); f=lambda s:{y for y in s if c0<=y<=c1}
    c,d,o,fj=f(C),f(Dy),f(Oy),f(Fy); src=c|d; comp=o|fj
    res['per_century'][c0]={'chronicles':len(c),'diaries':len(d) if c0>=900 else None,'sources_union':len(src),
      'ogashima':len(o),'fujikawa':len(fj),'compilers_union':len(comp),'both_source_and_compiler':len(src&comp),
      'sources_only':sorted(src-comp),'compilers_only':sorted(comp-src)}
    r=res['per_century'][c0]; print(c0,{k:v for k,v in r.items() if not isinstance(v,list)},'compilers_only',r['compilers_only'])
res['years']={'chronicles':sorted(C),'diaries':sorted(Dy),'ogashima':sorted(Oy),'fujikawa':sorted(Fy)}
res['years']['era_chron']=json.load(open(P+'step8/era_chron_years.json'))['years_sure']
json.dump(res,open(P+'step8/compare_698_1467_v0.3.json','w'),indent=1)
