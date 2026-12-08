"""Series v0.4 from LLM tags (JP-EPI-TAG v0.1, fields agreed by runs A and B). v0.1
llm_outbreak: outbreak_now/era_change_reason -> entry year; outbreak_retrospective with agreed offset -1 -> year-1.
llm_severe: same, with agreed severity>=2 or agreed deaths=True. Writes step10/series_v0.4.json"""
import json,collections
P='/mnt/project-files/terms/'
M=[json.loads(l) for l in open(P+'step10/tags_merged_v0.1.jsonl')]
out=collections.defaultdict(set); sev=collections.defaultdict(int); why={}
for m in M:
    k=m['kind']; y=m['year']
    if k in ('outbreak_now','era_change_reason'): yy=y
    elif k=='outbreak_retrospective' and m['refers_to_year_offset']==-1: yy=y-1
    else: continue
    out['llm_outbreak'].add(yy); s=m['severity'] or 1
    if (m['severity'] or 0)>=2 or m['deaths']: out['llm_severe'].add(yy)
    sev[yy]=max(sev[yy],s)
era=set(json.load(open(P+'step8/era_chron_years.json'))['years_sure'])
D=json.load(open(P+'shiryo/kokiroku_yearly_counts.json'))['counts']
dia={int(y) for t in ['疱瘡','皰瘡','赤斑瘡','赤疱瘡','咳病','疫','疫癘','疾疫','疫病','疫気','天行'] for y in D[t]}
S={k:sorted(v) for k,v in out.items()}
S['era_chron']=sorted(era); S['union_v0.4']=sorted(out['llm_outbreak']|era|dia)
json.dump({'series':S,'severity_by_year':{str(k):v for k,v in sorted(sev.items())}},open(P+'step10/series_v0.4.json','w'))
c=json.load(open(P+'step8/compare_698_1467_v0.3.json'))
comp=set(c['years']['ogashima'])|set(c['years']['fujikawa'])
old=set(c['years']['chronicles'])
st={int(r.split(',')[0]):r.split(',')[1] for r in open(P+'step8/compiler_only_status_v0.1.csv').read().split('\n')[1:] if r}
for k in ('llm_outbreak','llm_severe','union_v0.4'):
    s={y for y in S[k] if 698<=y<=1467}; print(k,len(s),'compilers covered',len(s&comp),'of',len({y for y in comp if 698<=y<=1467}))
co=[y for y in st if y not in S['union_v0.4']]
rec=[y for y in st if y in S['union_v0.4']]
print('compiler-only (v0.2) now recovered',len(rec),collections.Counter(st[y] for y in rec)); print('still missing',len(co),collections.Counter(st[y] for y in co))
print('chron rule-based v0.3 years',len({y for y in old if y<=1467}),'llm years',len(out['llm_outbreak']),'dropped by llm',len(old-out['llm_outbreak']-era),'added by llm',len(out['llm_outbreak']-old))
