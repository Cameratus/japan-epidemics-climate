"""Climate and famine tests on the corrected series v0.5 (step19). v0.1 2026-12-10
Same tests as climate10 (T1 annual hp31 d18O lag 0/-1; T2 wet/dry extremes -> event in t/t+1; T3 multidecadal vs lp31 d18O and
Wang 2018 East Asia temp, circular-shift null). New T4: famine -> epidemic coincidence: P(epidemic in t or t+1 | famine in t)
vs other years, null = permutation within quarter-centuries. Famine = Ogashima 1894 famine scroll (structural years, pilot step9b)
union chronicle passages with 飢/饑. Writes step20/climate19.json."""
import json,re,importlib.util,numpy as np
P='/mnt/project-files/'; T=P+'terms/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
Y=np.arange(700,1468)
lp={y:np.mean([raw[k] for k in range(y-15,y+16) if k in raw]) for y in Y}
W={}
for l in open(P+'pilot/raw/noaa/eastasia2018temp.txt'):
    if l[0].isdigit(): a=l.split('\t'); W[int(a[0])]=float(a[2])
SV=json.load(open(T+'step19/series_v0.5.json'))
PS=[json.loads(l) for l in open(T+'step19/passages_v0.3.jsonl')]
HAND={json.loads(l)['eid']:json.loads(l) for l in open(T+'step16/pox_handtags_v0.1.jsonl')}
OB=[r for r in PS if r['outbreak']=='Y' and r['year']<=1467]
fam=lambda ts,pox=False:{r['year'] for r in OB if any(t in r['disease_terms'] for t in ts) and not (pox and r['eid'] in HAND and HAND[r['eid']]['sense']!='pox')}
H=[json.loads(l) for l in open(T+'step7/term_hits.jsonl')]
D=json.load(open(T+'shiryo/kokiroku_yearly_counts.json'))['counts']
dy=lambda ts:{int(y) for t in ts for y in D[t]}
FAM_OG={json.loads(l)['year_structural'] for l in open(P+'pilot/step9b/famine_tags.jsonl') if json.loads(l).get('year_structural')}
famine={h['year'] for h in H if re.search('飢|饑',h['text'])}|FAM_OG
S={'v05_chronicle':set(SV['chronicle_years']),
   'v05_plus_meigetsuki':set(SV['chronicle_years'])|set(SV['diary_meigetsuki_years']),
   'v05_typeA_emergency':{r['year'] for r in OB if 'A_emergency' in (r.get('record_types_2of3') or [])},
   'fam_pestilence':fam(['疫','疾疫','癘','疫癘','疫病','疫疾','疫氣','疫死','飢疫','疫饑','天行','時氣','病流行','天下病','世間病']),
   'fam_pox':fam(['疱瘡','皰瘡','疫瘡','豌豆瘡','裳瘡','稻目瘡','痘','モガサ'],True),
   'fam_red':fam(['赤斑瘡','赤班瘡','班瘡','赤疱瘡','ハシカ','麻疹'],True),
   'fam_cough':fam(['咳','咳病','咳逆','咳嗽','咳疫','咳逆病']),
   'fam_flux':fam(['痢','痢病','赤痢']),
   'famine_ctrl+':famine,
   'earthquake_ctrl-':{h['year'] for h in H if re.search('地震|地動',h['text'])}|dy(['地震'])}
rng=np.random.default_rng(20261210); qc=Y//25
def perm_within(lbl):
    out=lbl.copy()
    for b in np.unique(qc):
        ii=np.where(qc==b)[0]; out[ii]=lbl[rng.permutation(ii)]
    return out
NP=3000
hpv={lag:np.array([hp.get(y+lag,np.nan) for y in Y]) for lag in (0,-1)}
q10,q90=np.nanpercentile(hpv[0],10),np.nanpercentile(hpv[0],90)
famlbl=np.array([y in famine for y in Y])
res={}; ptab=[]
for k,s in S.items():
    lbl=np.array([y in s for y in Y]); r={'n_event_years':int(lbl.sum())}
    for lag in (0,-1):
        x=hpv[lag]; ok=~np.isnan(x); obs=x[ok&lbl].mean()-x[ok&~lbl].mean()
        null=np.array([ (lambda l2:x[ok&l2].mean()-x[ok&~l2].mean())(perm_within(lbl)) for _ in range(NP)])
        p=(np.sum(abs(null)>=abs(obs))+1)/(NP+1); r[f'T1_lag{lag}']={'diff_permil':round(float(obs),3),'p':round(float(p),4)}; ptab.append((k,f'T1_lag{lag}',p))
    nxt=np.array([(y in s) or (y+1 in s) for y in Y])
    for nm,ext in (('wet',hpv[0]<=q10),('dry',hpv[0]>=q90)):
        d=nxt[ext].mean()-nxt[~ext].mean()
        null=np.array([(lambda n2:n2[ext].mean()-n2[~ext].mean())(perm_within(nxt)) for _ in range(NP)])
        p=(np.sum(abs(null)>=abs(d))+1)/(NP+1)
        r[f'T2_{nm}']={'p_event_after':round(float(nxt[ext].mean()),3),'p_event_other':round(float(nxt[~ext].mean()),3),'p':round(float(p),4)}; ptab.append((k,f'T2_{nm}',p))
    share=np.array([np.mean([(z in s) for z in range(y-15,y+16)]) for y in Y])
    for nm,clim in (('d18O_lp31',np.array([lp[y] for y in Y])),('WangTemp',np.array([W.get(y,np.nan) for y in Y]))):
        ok=~np.isnan(clim); a,b=share[ok],clim[ok]; rr=np.corrcoef(a,b)[0,1]
        null=[np.corrcoef(a,np.roll(b,sh))[0,1] for sh in range(60,len(b)-60)]
        p=(np.sum(np.abs(null)>=abs(rr))+1)/(len(null)+1); r[f'T3_{nm}']={'r':round(float(rr),3),'p_circular':round(float(p),4)}; ptab.append((k,f'T3_{nm}',p))
    if not k.startswith(('famine','earthquake')):
        # T4 famine at t -> epidemic at t or t+1
        d=nxt[famlbl].mean()-nxt[~famlbl].mean()
        null=np.array([(lambda n2:n2[famlbl].mean()-n2[~famlbl].mean())(perm_within(nxt)) for _ in range(NP)])
        p=(np.sum(abs(null)>=abs(d))+1)/(NP+1)
        same=lbl[famlbl].mean()
        r['T4_famine']={'p_epi_t_or_t1_after_famine':round(float(nxt[famlbl].mean()),3),'p_epi_other':round(float(nxt[~famlbl].mean()),3),
                        'p_epi_same_year_famine':round(float(same),3),'n_famine_years':int(famlbl.sum()),'p':round(float(p),4)}
        ptab.append((k,'T4_famine',p))
    res[k]=r; print(k,json.dumps(r,ensure_ascii=False))
# Benjamini-Hochberg over all tests
ps=np.array([p for _,_,p in ptab]); o=np.argsort(ps); m=len(ps); q=np.empty(m)
q[o]=np.minimum.accumulate((ps[o]*m/np.arange(1,m+1))[::-1])[::-1]
res['_fdr']=[{'series':a,'test':b,'p':round(float(p),4),'q_BH':round(float(qq),4)} for (a,b,p),qq in zip(ptab,q) if p<0.05]
res['_meta']={'n_tests':m,'q10_hp31':round(float(q10),3),'q90_hp31':round(float(q90),3),'doc':__doc__}
json.dump(res,open(T+'step20/climate19.json','w'),ensure_ascii=False,indent=1)
print('n_tests',m); print(json.dumps(res['_fdr'],ensure_ascii=False,indent=0))
