"""Dig into the multidecadal picture (Adam 2026-12-08, slide 'multidec'). v0.1
(1) rolling 151-y correlation of 31-y epidemic share (sources_union_v0.3) with δ18O lp31 and Wang temp,
    local significance from phase-randomised surrogates of the epidemic share; (4) v0.2 adds rate per 100 entries;
(2) 800-1100 window: r, lag scan, and the same for documentation density (entries/yr, 31-y mean) as artifact check;
(3) partial r (epidemic share | density)."""
import json,numpy as np
P='/mnt/project-files/terms/'
d=json.load(open(P+'step8/climate8_series.json')); Y=np.array(d['years']); lp=np.array(d['lp31'],float)
wang=np.array([np.nan if v is None else v for v in d['wang']],float)
src=set(d['events']['sources_union_v0.3'])
E=json.load(open(P+'step7/entries_per_source_year.json'))
dens={y:0 for y in Y}
for k,v in E.items():
    s,y=k.split('|')
    if s!='SPINE' and int(y) in dens: dens[int(y)]+=v
def run(a): return np.array([np.nanmean([a[j] for j in range(max(0,i-15),min(len(a),i+16))]) for i in range(len(a))])
ev=np.array([1.0 if y in src else 0.0 for y in Y]); sh=run(ev)
dn=run(np.log1p(np.array([dens[y] for y in Y],float)))
rng=np.random.default_rng(7)
def surr(x):
    f=np.fft.rfft(x-x.mean()); ph=rng.uniform(0,2*np.pi,len(f)); ph[0]=0
    return np.fft.irfft(np.abs(f)*np.exp(1j*ph),len(x))+x.mean()
def r(a,b):
    m=~(np.isnan(a)|np.isnan(b)); return np.corrcoef(a[m],b[m])[0,1] if m.sum()>20 else np.nan
out={'rolling':[]}
S=[surr(sh) for _ in range(500)]
for c in range(775,1400,10):
    m=(Y>=c-75)&(Y<=c+75)
    row={'centre':c}
    for nm,cl in (('d18O',lp),('temp',wang),('density',dn)):
        rr=r(sh[m],cl[m]); null=np.array([r(s[m],cl[m]) for s in S])
        row[nm]=round(float(rr),3); row[nm+'_p']=round(float(np.mean(np.abs(null)>=abs(rr))),3)
    row['density_vs_d18O']=round(float(r(dn[m],lp[m])),3)
    out['rolling'].append(row)
m=(Y>=800)&(Y<=1100)
out['w800_1100']={'r_share_d18O':r(sh[m],lp[m]),'r_density_d18O':r(dn[m],lp[m]),'r_share_density':r(sh[m],dn[m]),
  'p_share_d18O_surrogate':float(np.mean([abs(r(s[m],lp[m]))>=abs(r(sh[m],lp[m])) for s in S])),
  'lagscan':{L:r(sh[m],np.roll(lp,L)[m]) for L in range(-30,31,5)}}
# partial r controlling for density
def resid(a,b):
    mm=~(np.isnan(a)|np.isnan(b)); c=np.polyfit(b[mm],a[mm],1); return a-np.polyval(c,b)
out['w800_1100']['partial_share_d18O_given_density']=r(resid(sh,dn)[m],resid(lp,dn)[m])
m2=(Y>=1350)&(Y<=1467)
out['w1350_1467']={'r_share_temp':r(sh[m2],wang[m2]),'r_density_temp':r(dn[m2],wang[m2])}
json.dump({'share':sh.tolist(),'density':dn.tolist(),'years':Y.tolist(),**out},open(P+'step9/multidec_dig.json','w'),default=float)
for row in out['rolling'][::3]: print(row)
print({k:(round(v,3) if isinstance(v,float) else v) for k,v in out['w800_1100'].items()})
print(out['w1350_1467'])

# (4) v0.2: rate = epidemic years per 100 chronicle entries, 31-y window (Adam 2026-12-08)
ent=np.array([dens[y] for y in Y],float)
rate=np.array([100*ev[max(0,i-15):i+16].sum()/max(ent[max(0,i-15):i+16].sum(),1) for i in range(len(Y))])
lr=np.log(rate+0.01)
S2=[surr(lr) for _ in range(500)]
res4={}
for a,b in ((800,1100),(700,1467)):
    mm=(Y>=a)&(Y<=b); rr=r(lr[mm],lp[mm]); rt=r(lr[mm],wang[mm])
    res4[f'{a}_{b}']={'r_rate_d18O':rr,'p_d18O':float(np.mean([abs(r(s[mm],lp[mm]))>=abs(rr) for s in S2])),
                      'r_rate_temp':rt,'p_temp':float(np.mean([abs(r(s[mm],wang[mm]))>=abs(rt) for s in S2])) if rt==rt else None}
J=json.load(open(P+'step9/multidec_dig.json')); J['rate_per100']=rate.tolist(); J['rate_tests']=res4
json.dump(J,open(P+'step9/multidec_dig.json','w'),default=float)
print('rate tests',res4)
