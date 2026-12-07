"""Deterministic verbatim term matching on chronicle entries (no character normalization:
glyph variants are separate terms). Counts ENTRIES containing a term (not occurrences),
per year and per 25-year bin, normalized by all entries in the bin. v0.1"""
import json,sys,collections,csv,itertools
SEED=[ # (term, group) -- seed list v0.1 (coordinator + Claude); groups are for reading only, not a nosology
("疫","pestilence"),("疫癘","pestilence"),("疾疫","pestilence"),("疫疾","pestilence"),("疫病","pestilence"),
("疫氣","pestilence"),("疫瘡","pestilence"),("飢疫","pestilence"),("癘","pestilence"),("疫神","pestilence"),
("瘡","eruptive"),("疱瘡","eruptive"),("皰瘡","eruptive"),("豌豆瘡","eruptive"),("裳瘡","eruptive"),("赤斑瘡","eruptive"),
("赤疱瘡","eruptive"),("稻目瘡","eruptive"),("瘡病","eruptive"),("痘","eruptive"),("疹","eruptive"),("麻疹","eruptive"),
("咳","respiratory"),("咳病","respiratory"),("咳逆","respiratory"),("咳嗽","respiratory"),("咳逆病","respiratory"),("咳疫","respiratory"),
("痢","bowel"),("赤痢","bowel"),("霍亂","bowel"),("瘧","fever"),("瘧病","fever"),("時氣","fever"),("天行","fever"),
("病","generic"),("疾","generic"),("疾病","generic"),("患","generic"),("痾","generic"),("不豫","generic"),("不予","generic"),
("夭","death"),("死","death"),("夭死","death"),("死亡","death"),("多死","death"),
("醫藥","response"),("給藥","response"),("賑給","response"),("大祓","response"),("讀經","response"),("奉幣","response"),
]
outdir=sys.argv[-1]
if sys.argv[1]=='spine':
    sys.path.insert(0,'/mnt/project-files/terms/code'); import spine; E=spine.load()
else:
    E=[json.loads(l) for f in sys.argv[1:-1] for l in open(f)]
E=[e for e in E if e['year'] is not None]
terms=[t for t,_ in SEED]
BIN=int(__import__('os').environ.get('BIN','25'))
def binof(y): return (y//BIN)*BIN
tot=collections.Counter(binof(e['year']) for e in E)
cnt=collections.defaultdict(collections.Counter); hits=[]
for e in E:
    present=[t for t in terms if t in e['text']]
    for t in present: cnt[t][binof(e['year'])]+=1
    if present: hits.append({'eid':e['eid'],'year':e['year'],'year_hi':e['year_hi'],'terms':present,'text':e['text']})
bins=sorted(tot)
with open(f'{outdir}/counts_by_bin.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['term','group','total_entries']+[f'{b}-{b+BIN-1}' for b in bins])
    w.writerow(['ALL_ENTRIES','','']+[tot[b] for b in bins])
    for t,g in SEED: w.writerow([t,g,sum(cnt[t].values())]+[cnt[t][b] for b in bins])
with open(f'{outdir}/rate_per_1000_by_bin.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['term','group']+[f'{b}-{b+BIN-1}' for b in bins])
    for t,g in SEED: w.writerow([t,g]+[round(1000*cnt[t][b]/tot[b],2) for b in bins])
with open(f'{outdir}/term_hits.jsonl','w') as fo:
    for h in hits: fo.write(json.dumps(h,ensure_ascii=False)+'\n')
# co-occurrence by century among non-generic terms
co={}
for c in sorted(set(e['year']//100 for e in E)):
    m=collections.Counter()
    for h in hits:
        if h['year']//100!=c: continue
        ts=[t for t in h['terms'] if dict(SEED)[t] not in('generic','death','response')]
        for a,b in itertools.combinations(sorted(set(ts)),2): m[a+'+'+b]+=1
    co[c]=m.most_common(25)
json.dump(co,open(f'{outdir}/cooccurrence_by_century.json','w'),ensure_ascii=False,indent=1)
print('entries',len(E),'with any term',len(hits),'bins',dict(tot))
for t,g in SEED:
    if sum(cnt[t].values()): print(t,g,sum(cnt[t].values()),[cnt[t][b] for b in bins])
