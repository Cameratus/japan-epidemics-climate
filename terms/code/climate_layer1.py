"""First-pass climate comparison, layer 1 (698-887), chronicle pool. Model-free.
Series: NOAA 28832 d18O (Nakatsuka 2020), high-passed (minus centred 31-yr mean), via pilot loader.
Event years: >=1 chronicle entry tagged 'event' with a disease term (record_types.py); controls from the
same chronicles: famine (飢|饑) positive, earthquake (地震|地動) negative. Years with <20 dated entries excluded
(lost books / gaps). SEA lags -5..+5, null = random years drawn within the same quarter-century (density control)."""
import json,random,statistics as st,collections,importlib.util,re
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
random.seed(20261207)
raw,hp=c.load_d18o()
E=[json.loads(l) for p in ('991092','991093','991094') for l in open(P+f'terms/step2/entries_{p}.jsonl')]
E=[e for e in E if e['year'] and e['year_sure'] and 698<=e['year']<=887]
n=collections.Counter(e['year'] for e in E)
ok={y for y in range(698,888) if n[y]>=20}
T=[json.loads(l) for l in open(P+'terms/step5/disease_hits_tagged.jsonl')]
sets={'disease_event':{h['year'] for h in T if 'event' in h['record_tags'] and h['year']==h['year_hi']},
 'pestilence_any_mention':{h['year'] for h in T if h['year']==h['year_hi'] and any(t.startswith('疫') or t in('疾疫','飢疫','癘') for t in h['disease_terms'])},
 'famine_control+':{e['year'] for e in E if re.search('飢|饑',e['text'])},
 'earthquake_control-':{e['year'] for e in E if re.search('地震|地動',e['text'])}}
for k in sets: sets[k]&=ok
W=c.WIN
def sea(years,N=5000):
    years=sorted(y for y in years if all(y+l in hp for l in W))
    comp={l:st.mean(hp[y+l] for y in years) for l in W}
    need=collections.Counter(y//25 for y in years)
    pools={b:[z for z in ok if z//25==b and all(z+l in hp for l in W)] for b in need}
    rnd=collections.defaultdict(list)
    for _ in range(N):
        smp=[z for b,k in need.items() for z in random.sample(pools[b],min(k,len(pools[b])))]
        for l in W: rnd[l].append(st.mean(hp[z+l] for z in smp))
    p={l:(sum(abs(x-st.mean(rnd[l]))>=abs(comp[l]-st.mean(rnd[l])) for x in rnd[l])+1)/(N+1) for l in W}
    return len(years),comp,p
out={'n_ok_years':len(ok)}
for k,ys in sets.items():
    m,comp,p=sea(ys)
    out[k]={'n':m,'of_ok_years':len(ok),'years':sorted(ys),'composite':comp,'p':p}
    print(f"{k:24} n={m:3}/{len(ok)} "+' '.join(f"{l:+d}:{comp[l]:+.2f}{'*' if p[l]<0.05 else ' '}" for l in W))
json.dump(out,open(P+'terms/step5/sea_layer1.json','w'),indent=1)
