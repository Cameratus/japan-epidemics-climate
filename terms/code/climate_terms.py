"""Per-term climate tests (exploratory), 700-1467. For each source term (or glyph family) an event-year series =
years where the term occurs in an 'event'- or 'personal'-tagged chronicle entry (forecast/ritual-only excluded)
OR in >=1 court-diary day-record (Shiryohensanjo counts, modern glyphs). Same tests as climate7:
T1 mean hp31 d18O diff (lag 0/-1), T2 event after wet/dry extreme, T3 multidecadal r (lp31 d18O, Wang 2018 temp).
Benjamini-Hochberg FDR across ALL tests reported (q). v0.1"""
import json,re,importlib.util,numpy as np
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
Y=np.arange(700,1468); qc=Y//25
lp=np.array([np.mean([raw[k] for k in range(y-15,y+16) if k in raw]) for y in Y])
W={}
for l in open(P+'pilot/raw/noaa/eastasia2018temp.txt'):
    if l[0].isdigit(): a=l.split('\t'); W[int(a[0])]=float(a[2])
wang=np.array([W.get(int(y),np.nan) for y in Y])
H=[json.loads(l) for l in open(P+'terms/step7/term_hits.jsonl')]
D=json.load(open(P+'terms/shiryo/kokiroku_yearly_counts.json'))['counts']
TERMS={ # label: (chronicle strings, diary strings)
 '疫 eki':(['疫'],['疫']), '疫癘 ekirei':(['疫癘'],['疫癘']), '疾疫 shitsueki':(['疾疫','疫疾'],['疾疫']),
 '疫病 ekibyō':(['疫病'],['疫病']), '天下病/世間病':(['天下病','世間病'],[]),
 '瘡 (any sore)':(['瘡'],['瘡']), '疱瘡/皰瘡 hōsō':(['疱瘡','皰瘡'],['疱瘡','皰瘡']),
 '赤斑瘡/赤班瘡 akamogasa':(['赤斑瘡','赤班瘡','赤疱瘡'],['赤斑瘡','赤疱瘡']),
 '咳病/咳 cough':(['咳病','咳逆','咳嗽'],['咳病']), '痢 flux':(['痢'],['痢']), '瘧 fever':(['瘧'],['瘧']),
 '三日病 three-day':(['三日病'],[]), 'mass mortality phrases':(['死者多','死者衆','死者甚衆','頓死者','死骸滿路','死亡不少'],[])}
def series(ch,di):
    s={h['year'] for h in H if any(t in h['terms'] for t in ch) and ({'event','personal'}&set(h['record_tags']))}
    s|={int(y) for t in di for y in D.get(t,{})}
    return {y for y in s if 700<=y<=1467}
rng=np.random.default_rng(20261208)
def perm(lbl):
    o=lbl.copy()
    for b in np.unique(qc):
        ii=np.where(qc==b)[0]; o[ii]=lbl[rng.permutation(ii)]
    return o
hpv={lag:np.array([hp.get(int(y)+lag,np.nan) for y in Y]) for lag in (0,-1)}
q10,q90=np.nanpercentile(hpv[0],10),np.nanpercentile(hpv[0],90)
NP=3000; rows=[]
for lab,(ch,di) in TERMS.items():
    ev=series(ch,di); lbl=np.array([y in ev for y in Y]); n=int(lbl.sum())
    if n<10: print('skip',lab,n); continue
    for lag in (0,-1):
        x=hpv[lag]; ok=~np.isnan(x); obs=x[ok&lbl].mean()-x[ok&~lbl].mean()
        nl=np.array([(lambda l2:x[ok&l2].mean()-x[ok&~l2].mean())(perm(lbl)) for _ in range(NP)])
        rows.append((lab,n,f'd18O lag{lag}',round(float(obs),3),float((np.sum(abs(nl)>=abs(obs))+1)/(NP+1))))
    nxt=np.array([(y in ev) or (y+1 in ev) for y in Y])
    for nm,ext in (('wet extreme',hpv[0]<=q10),('dry extreme',hpv[0]>=q90)):
        d=nxt[ext].mean()-nxt[~ext].mean()
        nl=np.array([(lambda n2:n2[ext].mean()-n2[~ext].mean())(perm(nxt)) for _ in range(NP)])
        rows.append((lab,n,nm,round(float(d),3),float((np.sum(abs(nl)>=abs(d))+1)/(NP+1))))
    share=np.array([np.mean([(z in ev) for z in range(y-15,y+16)]) for y in Y])
    for nm,cl in (('multidecadal d18O',lp),('multidecadal temp',wang)):
        ok=~np.isnan(cl); a,b=share[ok],cl[ok]; r=np.corrcoef(a,b)[0,1]
        nl=np.array([np.corrcoef(a,np.roll(b,sh))[0,1] for sh in range(60,len(b)-60)])
        rows.append((lab,n,nm,round(float(r),3),float((np.sum(np.abs(nl)>=abs(r))+1)/(len(nl)+1))))
# BH FDR
ps=np.array([r[4] for r in rows]); o=np.argsort(ps); m=len(ps); q=np.empty(m)
q[o]=np.minimum.accumulate((ps[o]*m/np.arange(1,m+1))[::-1])[::-1]
out=[dict(term=r[0],n_years=r[1],test=r[2],effect=r[3],p=round(r[4],4),q_fdr=round(float(min(1,qq)),4)) for r,qq in zip(rows,q)]
json.dump({'tests':out,'n_tests':m,'doc':__doc__},open(P+'terms/step7/climate_terms.json','w'),ensure_ascii=False,indent=1)
for r in sorted(out,key=lambda r:r['p'])[:12]: print(r)
print('n tests',m,'p<0.05:',sum(r['p']<0.05 for r in out),'q<0.1:',sum(r['q_fdr']<0.1 for r in out))
