"""Annual RATES (entries with term / all dated entries that year) vs high-passed d18O, layer 1.
Spearman rho at lags -2..+1 (climate year = event year + lag); p from 10,000 permutations of the
rate series within quarter-centuries (keeps recording-density structure). Model-free. v0.1"""
import numpy as np,json,re,collections,importlib.util
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
import sys
Y0,Y1=int(sys.argv[1]),int(sys.argv[2])
sys.path.insert(0,P+'terms/code'); import spine
E=[e for e in spine.load() if e['year_sure'] and Y0<=e['year']<=Y1]
n=collections.Counter(e['year'] for e in E)
ok=sorted(y for y in range(Y0,Y1+1) if n[y]>=20)
T={h['eid']:h for h in (json.loads(l) for l in open(P+'terms/step6/disease_hits_tagged.jsonl'))}
SEEDG=dict(l.split('\t') for l in open(P+'terms/step3/seed_groups.tsv').read().strip().split('\n'))
def rate(pred):
    k=collections.Counter(e['year'] for e in E if pred(e))
    return np.array([k[y]/n[y] for y in ok])
S={'disease_event':rate(lambda e:e['eid'] in T and 'event' in T[e['eid']]['record_tags']),
   'disease_any':rate(lambda e:e['eid'] in T),
   'pestilence_group':rate(lambda e:e['eid'] in T and any(SEEDG[t]=='pestilence' for t in T[e['eid']]['disease_terms'])),
   'eruptive_group':rate(lambda e:e['eid'] in T and any(SEEDG[t]=='eruptive' for t in T[e['eid']]['disease_terms'])),
   'famine+':rate(lambda e:re.search('飢|饑',e['text'])),
   'earthquake-':rate(lambda e:re.search('地震|地動',e['text']))}
def rk(a): return np.argsort(np.argsort(a)).astype(float)
LAGS=(-1,) if len(sys.argv)>3 else (-2,-1,0,1)
rng=np.random.default_rng(20261207); grp=np.array([y//25 for y in ok]); print('years used',len(ok))
res={}
for k,r in S.items():
    for lag in LAGS:
        yy=[i for i,y in enumerate(ok) if y+lag in hp]
        x=np.array([hp[ok[i]+lag] for i in yy]); v=r[yy]; g=grp[yy]
        rho=np.corrcoef(rk(v),rk(x))[0,1]
        null=[]
        for _ in range(10000):
            vp=v.copy()
            for b in np.unique(g):
                ii=np.where(g==b)[0]; vp[ii]=v[rng.permutation(ii)]
            null.append(np.corrcoef(rk(vp),rk(x))[0,1])
        p=float((np.sum(np.abs(null)>=abs(rho))+1)/10001)
        res[f'{k}|lag{lag:+d}']={'rho':round(float(rho),3),'p':round(p,4),'n':len(yy)}
        print(f'{k:14} lag {lag:+d} rho={rho:+.3f} p={p:.3f} n={len(yy)}')
json.dump(res,open(P+f'terms/step6/rates_{Y0}_{Y1}.json','w'),indent=1)
