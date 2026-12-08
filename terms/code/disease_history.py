"""Step 12: disease-history readings of the pilot data (exploratory, descriptive). v0.1
Inputs: step10/tagged_passages_v0.1.csv (LLM tags, chronicles), shiryo/kokiroku_yearly_counts.json (diary hit counts),
        step7/term_hits.jsonl (famine strings in chronicles), pilot/step3/fujikawa_rows_v0.1.jsonl (Fujikawa 1912 smallpox table).
A  Eruptive episodes: years with 疱/皰瘡 (label HOSO) or 赤斑/赤班/赤疱瘡, 麻疹, 稲目瘡 (label AKA) in outbreak passages or diaries;
   years within 2 y merged into one episode; intervals between episode starts. Fujikawa smallpox table shown separately.
   疫瘡/豌豆瘡/裳瘡 counted as HOSO-like only in the 735-737 cluster (Fujikawa reading); flagged.
B  Season: lunar month named in the passage before the outbreak phrase (chronicles only; reporting month, not onset).
C  Famine coupling: P(famine string in t-1..t | outbreak year) vs P(famine string in t-1..t | any year), per century.
D  Extent and deaths (LLM fields, agreed runs) per century.
E  Children: passages mentioning 小兒/小児/童/幼.
Writes step12/disease_history.json"""
import csv,json,re,collections
P='/mnt/project-files/'
R=list(csv.DictReader(open(P+'terms/step10/tagged_passages_v0.1.csv')))
O=[r for r in R if r['kind_agreed'] in('outbreak_now','outbreak_retrospective','era_change_reason')]
def oy(r): return int(r['year'])+(int(r['year_offset']) if r['kind_agreed']=='outbreak_retrospective' and r['year_offset'] not in('','None') else 0)
D=json.load(open(P+'terms/shiryo/kokiroku_yearly_counts.json'))['counts']
H=[json.loads(l) for l in open(P+'terms/step7/term_hits.jsonl')]
F=[json.loads(l) for l in open(P+'pilot/step3/fujikawa_rows_v0.1.jsonl')]
fuj=sorted({x['ce_int'] for x in F if x.get('ce_int') and x['ce_int']<=1467})
HOSO=re.compile('疱瘡|皰瘡|もがさ|裳瘡|豌豆瘡'); AKA=re.compile('赤斑|赤班|赤疱|麻疹|稲目|赤も')
out={}
# A
ep=collections.defaultdict(lambda:collections.defaultdict(set))
for r in O:
    t=r['disease_words']+' '+r['kind_evidence_verbatim']
    if HOSO.search(t) and not AKA.search(t): ep['HOSO'][oy(r)].add('chron:'+r['source'])
    if AKA.search(t): ep['AKA'][oy(r)].add('chron:'+r['source'])
for term,lab in (('疱瘡','HOSO'),('皰瘡','HOSO'),('赤斑瘡','AKA'),('赤疱瘡','AKA'),('稲目瘡','AKA'),('麻疹','AKA')):
    for y,n in D.get(term,{}).items(): ep[lab][int(y)].add(f'diary:{term}x{n}')
for y in (735,737): ep['HOSO'][y].add('Fujikawa reading of 豌豆瘡/疫瘡')
def episodes(years):
    ys=sorted(years); E=[]
    for y in ys:
        if E and y-E[-1][-1]<=2: E[-1].append(y)
        else: E.append([y])
    return E
A={}
for lab in ('HOSO','AKA'):
    E=episodes(ep[lab]); starts=[e[0] for e in E]; iv=[b-a for a,b in zip(starts,starts[1:])]
    A[lab]={'years':{str(y):sorted(ep[lab][y]) for y in sorted(ep[lab])},'episodes':E,'intervals':iv,
            'intervals_by_start_century':{c:[b-a for a,b in zip(starts,starts[1:]) if a//100*100==c] for c in range(700,1500,100)}}
    print(lab,'episodes',len(E),E); print('  intervals',iv)
A['fujikawa_smallpox_table_years']=fuj
fe=episodes(fuj); A['fujikawa_intervals']=[b[0]-a[0] for a,b in zip(fe,fe[1:])]
print('Fujikawa',fuj); print('  intervals',A['fujikawa_intervals'])
out['A_eruptive']=A
# B
MO={'正':1,'二':2,'三':3,'四':4,'五':5,'六':6,'七':7,'八':8,'九':9,'十':10,'十一':11,'十二':12}
SE={'春':'spring','夏':'summer','秋':'autumn','冬':'winter'}
def season(m): return 'spring' if m<=3 else 'summer' if m<=6 else 'autumn' if m<=9 else 'winter'
B=collections.defaultdict(collections.Counter); Bm=collections.Counter()
for r in O:
    if r['kind_agreed']!='outbreak_now': continue
    t=r['passage_verbatim']; k=r['kind_evidence_verbatim']; i=t.find(k[:4]) if k else -1
    pre=t[:i] if i>0 else ''
    mm=re.findall(r'(?:閏)?(十二|十一|正|二|三|四|五|六|七|八|九|十)月',pre)
    if mm: m=MO[mm[-1]]; Bm[m]+=1; s=season(m)
    else:
        ss=re.findall('[春夏秋冬]',pre); s=SE[ss[-1]] if ss else None
    if s: B[(oy(r)//100*100)][s]+=1
out['B_season']={'by_month_all':dict(sorted(Bm.items())),'by_century':{str(c):dict(v) for c,v in sorted(B.items())},
  'caveat':'month of the report entry (court receives provincial report), not onset; month found in passage text before the outbreak phrase only; lunar months, spring = months 1-3'}
print('months',dict(sorted(Bm.items())))
# C
fam={h['year'] for h in H if re.search('飢|饑',h['text'])}|{int(y) for y in D['飢']}
epi={oy(r) for r in O}|{int(y) for t in ['疫','疱瘡','皰瘡','赤斑瘡','赤疱瘡','咳病','天行'] for y in D[t]}
C={}
for c in range(700,1500,100):
    yrs=range(max(c,698),min(c+100,1468)); E=[y for y in yrs if y in epi]
    pe=sum((y in fam or y-1 in fam) for y in E)/len(E) if E else None
    pa=sum((y in fam or y-1 in fam) for y in yrs)/len(yrs)
    C[str(c)]={'n_epi_years':len(E),'p_famine_t_or_t-1_given_epi':round(pe,2) if pe is not None else None,'p_famine_any_year':round(pa,2)}
C['compound_飢疫_passages']=sum('飢疫' in r['disease_words'] for r in O)
out['C_famine']=C; print('famine',C)
# D
Dx=collections.defaultdict(collections.Counter); Dd=collections.defaultdict(lambda:[0,0])
for r in O:
    c=str(oy(r)//100*100); Dx[c][r['extent'] or 'unclear']+=1
    if r['deaths'] in('True','False'): Dd[c][0]+=r['deaths']=='True'; Dd[c][1]+=1
out['D_extent_by_century']={c:dict(v) for c,v in sorted(Dx.items())}
out['D_deaths_by_century']={c:{'deaths_mentioned':v[0],'of':v[1]} for c,v in sorted(Dd.items())}
print('extent',out['D_extent_by_century']); print('deaths',out['D_deaths_by_century'])
# E
E=[{'year':oy(r),'source':r['source'],'kind':r['kind_agreed'],'evidence':r['kind_evidence_verbatim'],'match':re.findall('小兒|小児|童|幼',r['passage_verbatim'])} for r in R if re.search('小兒|小児|童|幼',r['passage_verbatim']) and r['kind_agreed'] in('outbreak_now','outbreak_retrospective','era_change_reason','personal_illness')]
out['E_children']=E; print('children',E)
json.dump(out,open(P+'terms/step12/disease_history.json','w'),ensure_ascii=False,indent=1)
