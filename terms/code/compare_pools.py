"""Range given as argv (default 698-887): years with disease terms in the chronicles (disease-neutral pool) vs years
listed by Ogashima (疫癘之部) and Fujikawa (疫病年表). v0.1"""
import json,re,sys,collections
sys.path.insert(0,'/home/user/tc'); from eras import ERAS,kan2int
P='/mnt/project-files/terms/'
SEED=dict(l.split('\t') for l in open(P+'step3/seed_groups.tsv').read().strip().split('\n'))
Y0,Y1=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (698,887)
sys.path.insert(0,P+'code'); import spine
E=[e for e in spine.load() if Y0<=e['year']<=Y1]
cover=collections.Counter(e['year'] for e in E)
H=[json.loads(l) for l in open(P+'step6/term_hits.jsonl')]
H=[h for h in H if Y0<=h['year']<=Y1]
def yrs(groups):
    # an entry whose year is uncertain (block between missed headings) covers year..year_hi
    out=set()
    for h in H:
        if any(SEED[t] in groups for t in h['terms']): out|=set(range(h['year'],(h['year_hi'] or h['year'])+1))
    return out
C_pest=yrs({'pestilence'}); C_dis=yrs({'pestilence','eruptive','respiratory','bowel','fever'})
def era_year(s):
    m=re.match(r'^(?:.*天皇[·・]?)?(.+?)([元一二三四五六七八九十廿卅]+)[年歲]',s or '')
    if not m: return None
    for e,y in ERAS:
        if re.fullmatch(e,m.group(1)): return y+kan2int(m.group(2))-1
    return None
O=[json.loads(l) for l in open(P+'step4/ogashima_eki_entries.jsonl')]
Oy=set();oconf=[]
for o in O:
    y1=o['ce_from_koki']; y2=era_year(o['era_verbatim'])
    if y1 and y2 and y1!=y2: oconf.append((o['era_verbatim'],y1,y2))
    y=y2 or y1   # era text preferred over OCR'd koki numerals; conflicts listed
    if y and Y0<=y<=Y1: Oy.add(y)
F=[json.loads(l) for l in open(P+'step4/fujikawa_ekibyo_rows.jsonl')]
Fy={r['ce'] for r in F if Y0<=r['ce']<=Y1}
blocks=collections.Counter()
for e in E:
    for y in range(e['year'],(e['year_hi'] or e['year'])+1): blocks[y]+=1
lost=[y for y in range(Y0,Y1+1) if blocks[y]<5]
res={'chronicle_years_pestilence':sorted(C_pest),'chronicle_years_any_disease_term':sorted(C_dis),
 'ogashima_years':sorted(Oy),'fujikawa_years':sorted(Fy),'years_with_<5_chronicle_entries':lost,'ogashima_koki_vs_era_conflicts':oconf}
def show(a,b,na,nb):
    return f"{na} {len(a)}, {nb} {len(b)}, both {len(a&b)}, only {na} {sorted(a-b)}, only {nb} {sorted(b-a)}"
lines=[show(C_pest,Oy,'chron_pest','ogashima'),show(C_pest,Fy,'chron_pest','fujikawa'),show(Oy,Fy,'ogashima','fujikawa'),
 show(C_dis,Oy|Fy,'chron_anydisease','either_compiler')]
res['summary']=lines
json.dump(res,open(P+f'step6/compare_{Y0}_{Y1}.json','w'),ensure_ascii=False,indent=1)
print('\n'.join(lines)); print('weak coverage years',len(lost)); print('ogashima conflicts',oconf[:10])
