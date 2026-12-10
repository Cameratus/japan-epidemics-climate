"""Robustness of the famine->epidemic coincidence (step20). v0.1 2026-12-10
Variants: (a) famine = Ogashima famine scroll only; (b) epidemic series without passages that themselves mention 飢/饑;
(c) lag only: famine t -> epidemic t+1, excluding years where epidemic also in t; (d) per period (700-899, 900-1467).
Null = permutation within quarter-centuries. Writes step20/famine19b.json."""
import json,re,numpy as np
P='/mnt/project-files/'; T=P+'terms/'
Y=np.arange(700,1468); qc=Y//25; rng=np.random.default_rng(7)
PS=[json.loads(l) for l in open(T+'step19/passages_v0.3.jsonl')]
OB=[r for r in PS if r['outbreak']=='Y' and r['year']<=1467]
H=[json.loads(l) for l in open(T+'step7/term_hits.jsonl')]
OG={json.loads(l)['year_structural'] for l in open(P+'pilot/step9b/famine_tags.jsonl') if json.loads(l).get('year_structural')}
CH={h['year'] for h in H if re.search('飢|饑',h['text'])}
E_all={r['year'] for r in OB}
E_nofam={r['year'] for r in OB if not re.search('飢|饑',r['text'])}
def perm(l,mask):
    o=l.copy()
    for b in np.unique(qc[mask]):
        ii=np.where((qc==b)&mask)[0]; o[ii]=l[rng.permutation(ii)]
    return o
def test(F,E,mode='t_or_t1',period=(700,1467),n=3000):
    mask=(Y>=period[0])&(Y<=period[1]); f=np.array([y in F for y in Y])
    if mode=='t_or_t1': e=np.array([(y in E) or (y+1 in E) for y in Y])
    elif mode=='t1_only': e=np.array([(y+1 in E) and (y not in E) for y in Y])
    else: e=np.array([y in E for y in Y])
    obs=e[mask&f].mean()-e[mask&~f].mean()
    null=np.array([(lambda e2:e2[mask&f].mean()-e2[mask&~f].mean())(perm(e,mask)) for _ in range(n)])
    return {'after_famine':round(float(e[mask&f].mean()),3),'other':round(float(e[mask&~f].mean()),3),'n_famine':int((mask&f).sum()),
            'p':round(float((np.sum(abs(null)>=abs(obs))+1)/(n+1)),4)}
R={}
for fn,F in (('ogashima_only',OG),('chron_plus_ogashima',OG|CH)):
    for en,E in (('all_outbreaks',E_all),('outbreaks_without_famine_words',E_nofam)):
        for mode in ('same_year','t_or_t1','t1_only'):
            for per in ((700,899),(900,1467),(700,1467)):
                k=f'{fn}|{en}|{mode}|{per[0]}-{per[1]}'; R[k]=test(F,E,mode,per); print(k,R[k])
json.dump({'doc':__doc__,'results':R},open(T+'step20/famine19b.json','w'),ensure_ascii=False,indent=1)
