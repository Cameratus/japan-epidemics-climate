# climate10 = climate8 + LLM-tagged series v0.4 (step10). v0.1
"""Step 7 climate experiments (exploratory, model-free), 700-1467.
Event-year series (binary) from sources (chronicles all NDL volumes; court diaries) and from compilers.
Climate: Nakatsuka et al. 2020 central-Japan tree-ring cellulose d18O (NOAA 28832): hp31 = annual minus 31-y mean;
lp31 = 31-y running mean (multidecadal). Wang et al. 2018 GRL East Asia Apr-Sep temperature (multidecadal, >30 y).
T1 annual: mean hp31 at lag 0/-1 in event vs other years, null = labels permuted within quarter-centuries.
T2 extremes: P(event in t or t+1) after wet (hp31 <= 10th pct, low d18O = humid) / dry (>= 90th pct) years vs
   same-quarter-century baseline; null as T1.
T3 multidecadal: Pearson r between 31-y running share of event years and lp31 d18O / Wang temp;
   null = circular shifts of the climate series by >= 60 y (keeps autocorrelation).
All p-values uncorrected; ~60 tests -> expect ~3 at p<0.05 by chance."""
import json,re,collections,importlib.util,numpy as np
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
Y=np.arange(700,1468)
lp={y:np.mean([raw[k] for k in range(y-15,y+16) if k in raw]) for y in Y}
W={}
for l in open(P+'pilot/raw/noaa/eastasia2018temp.txt'):
    if l[0].isdigit():
        a=l.split('\t'); W[int(a[0])]=float(a[2])
H=[json.loads(l) for l in open(P+'terms/step7/term_hits.jsonl')]
G={'eruptive':'瘡|疹|痘','respiratory':'咳','bowel':'痢'}
def chron(pred): return {h['year'] for h in H if pred(h)}
ev=lambda h:h['disease_terms'] and 'event' in h['record_tags']
D=json.load(open(P+'terms/shiryo/kokiroku_yearly_counts.json'))['counts']
dy=lambda ts:{int(y) for t in ts for y in D[t]}
cmp=json.load(open(P+'terms/step7/compare_698_1467.json'))['years']
S={'chron_event':chron(ev),
   'diary_epi':dy(['疱瘡','皰瘡','赤斑瘡','赤疱瘡','咳病','疫','疫癘','疾疫','疫病','疫気','天行']),
   'chron_eruptive':chron(lambda h:ev(h) and re.search(G['eruptive'],''.join(h['disease_terms']))),
   'chron_respiratory':chron(lambda h:ev(h) and re.search(G['respiratory'],''.join(h['disease_terms']))),
   'compilers':set(cmp['ogashima'])|set(cmp['fujikawa']),
   'famine_ctrl+':chron(lambda h:re.search('飢|饑',h['text']))|dy(['飢']),
   'earthquake_ctrl-':chron(lambda h:re.search('地震|地動',h['text']))|dy(['地震'])}
S['sources_union']=S['chron_event']|S['diary_epi']
ERA=set(json.load(open(P+'terms/step8/era_chron_years.json'))['years_sure'])
S['era_change_illness']=ERA
S['sources_union_v0.3']=S['sources_union']|ERA
V4=json.load(open(P+'terms/step10/series_v0.4.json'))['series']
for k in ('llm_outbreak','llm_severe','union_v0.4'): S[k]=set(V4[k])
rng=np.random.default_rng(20261208)
qc=(Y//25)
def perm_within(lbl):
    out=lbl.copy()
    for b in np.unique(qc):
        ii=np.where(qc==b)[0]; out[ii]=lbl[rng.permutation(ii)]
    return out
res={}
hpv={lag:np.array([hp.get(y+lag,np.nan) for y in Y]) for lag in (0,-1)}
q10,q90=np.nanpercentile(hpv[0],10),np.nanpercentile(hpv[0],90)
for k,s in S.items():
    lbl=np.array([y in s for y in Y]); r={'n_event_years':int(lbl.sum())}
    for lag in (0,-1):
        x=hpv[lag]; ok=~np.isnan(x)
        obs=x[ok&lbl].mean()-x[ok&~lbl].mean()
        null=[]
        for _ in range(5000):
            l2=perm_within(lbl); null.append(x[ok&l2].mean()-x[ok&~l2].mean())
        null=np.array(null); r[f'T1_lag{lag}']={'diff_permil':round(float(obs),3),'p':round(float((np.sum(abs(null)>=abs(obs))+1)/5001),4)}
    # T2: event in t or t+1 after an extreme at t
    nxt=np.array([(y in s) or (y+1 in s) for y in Y])
    for nm,ext in (('wet',hpv[0]<=q10),('dry',hpv[0]>=q90)):
        obs=nxt[ext].mean(); base=nxt[~ext].mean(); null=[]
        for _ in range(5000):
            n2=perm_within(nxt); null.append(n2[ext].mean()-n2[~ext].mean())
        null=np.array(null); d=obs-base
        r[f'T2_{nm}']={'p_event_after_extreme':round(float(obs),3),'p_event_other':round(float(base),3),'n_extreme':int(ext.sum()),
                      'p':round(float((np.sum(abs(null)>=abs(d))+1)/5001),4)}
    # T3: multidecadal
    share=np.array([np.mean([(z in s) for z in range(y-15,y+16)]) for y in Y])
    for nm,clim in (('d18O_lp31',np.array([lp[y] for y in Y])),('WangTemp',np.array([W.get(y,np.nan) for y in Y]))):
        ok=~np.isnan(clim); a,b=share[ok],clim[ok]; rr=np.corrcoef(a,b)[0,1]
        null=[np.corrcoef(a,np.roll(b,sh))[0,1] for sh in range(60,len(b)-60)]
        r[f'T3_{nm}']={'r':round(float(rr),3),'p_circular':round(float((np.sum(np.abs(null)>=abs(rr))+1)/(len(null)+1)),4),'years':int(ok.sum())}
    res[k]=r
    print(k,json.dumps(r,ensure_ascii=False))
res['_meta']={'q10_hp31':round(float(q10),3),'q90_hp31':round(float(q90),3),'doc':__doc__}
json.dump(res,open(P+'terms/step10/climate10.json','w'),ensure_ascii=False,indent=1)
# series for plotting
json.dump({'years':Y.tolist(),'hp31':[hp.get(int(y)) for y in Y],'lp31':[float(lp[y]) for y in Y],'wang':[W.get(int(y)) for y in Y],
           'events':{k:sorted(int(y) for y in v if 700<=y<=1467) for k,v in S.items()}},open(P+'terms/step10/climate10_series.json','w'))
