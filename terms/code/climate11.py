"""Step 11: diary-only climate test (one genre, one denominator). v0.1
Numerator: day-records in the Shiryohensanjo kokiroku DB containing an outbreak string (shiryo/kokiroku_yearly_counts.json).
  EPI = 疫 (subsumes 疫癘/疾疫/疫病/疫気) + 疱瘡 + 皰瘡 + 赤斑瘡 + 赤疱瘡 + 咳病 + 天行. A day-record with two strings counts twice (small).
Denominator: all day-records per 5 western years (shiryo/denominators_kokiroku_5y.json, recollected 2026-12-08).
Covered bins: denominator >= MIN. Controls: famine 飢 (+), earthquake 地震 (-).
Tests
 D1 multidecadal: Spearman rho between bin rate (per 1000 day-records) and bin mean d18O (raw, Nakatsuka 2020);
    null = circular shift of the d18O series by >= 60 y (5000 draws).
 D2 annual: in covered years only, mean hp31 d18O in years with >=1 hit vs years without; null = labels permuted
    within 25-y blocks. Lags 0 and -1 (climate the year before).
 D3 extremes: P(hit in t or t+1 | wet year hp31<=p10 / dry >=p90) minus covered-year baseline; null as D2.
Low d18O = humid summers. Writes step11/climate11.json"""
import json,importlib.util,numpy as np
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
D=json.load(open(P+'terms/shiryo/kokiroku_yearly_counts.json'))['counts']
DEN={int(k.split('-')[0]):v for k,v in json.load(open(P+'terms/shiryo/denominators_kokiroku_5y.json'))['counts'].items()}
GR={'epidemic':['疫','疱瘡','皰瘡','赤斑瘡','赤疱瘡','咳病','天行'],'eruptive':['疱瘡','皰瘡','赤斑瘡','赤疱瘡'],
    'famine_ctrl+':['飢'],'earthquake_ctrl-':['地震']}
MIN=500; rng=np.random.default_rng(20261208)
bins=sorted(b for b in DEN if DEN[b]>=MIN and 900<=b<=1465)
cov_years=np.array([y for b in bins for y in range(b,b+5)])
def num(terms,y0,y1): return sum(D[t].get(str(y),0) for t in terms for y in range(y0,y1+1))
rawarr=np.array([raw.get(y,np.nan) for y in range(600,2000)])
def binmean(series_get,b): v=[series_get(y) for y in range(b,b+5) if series_get(y) is not None]; return np.mean(v) if v else np.nan
def spearman(a,b):
    ok=~(np.isnan(a)|np.isnan(b)); a,b=a[ok],b[ok]
    ra=np.argsort(np.argsort(a)); rb=np.argsort(np.argsort(b)); return np.corrcoef(ra,rb)[0,1]
yrs=np.arange(600,2000); rawd={int(y):v for y,v in zip(yrs,rawarr)}
def d18_bins(shift):
    return np.array([np.nanmean([rawd.get(((y-600+shift)%1400)+600,np.nan) for y in range(b,b+5)]) for b in bins])
qc=cov_years//25
def perm(lbl):
    out=lbl.copy()
    for q in np.unique(qc):
        ii=np.where(qc==q)[0]; out[ii]=lbl[rng.permutation(ii)]
    return out
hpv={lag:np.array([hp.get(y+lag,np.nan) for y in cov_years]) for lag in (0,-1)}
allhp=np.array([hp[y] for y in hp if 700<=y<=1467]); q10,q90=np.percentile(allhp,10),np.percentile(allhp,90)
res={'meta':{'min_denominator':MIN,'n_bins':len(bins),'n_years':int(len(cov_years)),'bins':bins,
             'wet_q10':round(float(q10),3),'dry_q90':round(float(q90),3)}}
obs_d18=d18_bins(0)
for g,terms in GR.items():
    rate=np.array([1000*num(terms,b,b+4)/DEN[b] for b in bins])
    rho=spearman(rate,obs_d18)
    null=np.array([spearman(rate,d18_bins(int(rng.integers(60,1340)))) for _ in range(3000)])
    r={'rate_per_1000_by_bin':{str(b):round(float(x),2) for b,x in zip(bins,rate)},
       'D1_rho_rate_vs_d18O':round(float(rho),3),'D1_p':round(float((np.sum(abs(null)>=abs(rho))+1)/3001),4)}
    lbl=np.array([any(D[t].get(str(y),0) for t in terms) for y in cov_years]); r['n_hit_years']=int(lbl.sum())
    for lag in (0,-1):
        x=hpv[lag]; ok=~np.isnan(x)
        f=lambda l:x[ok&l].mean()-x[ok&~l].mean()
        o=f(lbl); nl=np.array([f(perm(lbl)) for _ in range(5000)])
        r[f'D2_lag{lag}']={'diff_permil':round(float(o),3),'p':round(float((np.sum(abs(nl)>=abs(o))+1)/5001),4)}
    nxt=np.array([lbl[i] or (i+1<len(lbl) and cov_years[i+1]==cov_years[i]+1 and lbl[i+1]) for i in range(len(lbl))])
    for nm,cond in (('wet',hpv[0]<=q10),('dry',hpv[0]>=q90)):
        o=nxt[cond].mean()-nxt.mean()
        nl=[]
        for _ in range(3000):
            l2=perm(lbl); n2=np.array([l2[i] or (i+1<len(l2) and cov_years[i+1]==cov_years[i]+1 and l2[i+1]) for i in range(len(l2))])
            nl.append(n2[cond].mean()-n2.mean())
        nl=np.array(nl)
        r[f'D3_{nm}']={'n':int(cond.sum()),'excess_prob':round(float(o),3),'p':round(float((np.sum(abs(nl)>=abs(o))+1)/3001),4)}
    res[g]=r
    print(g,'bins',len(bins),'hit-years',r['n_hit_years'],'D1',r['D1_rho_rate_vs_d18O'],r['D1_p'],'D2',r['D2_lag0'],r['D2_lag-1'],'D3',r['D3_wet'],r['D3_dry'])
json.dump(res,open(P+'terms/step11/climate11.json','w'),ensure_ascii=False,indent=1)
