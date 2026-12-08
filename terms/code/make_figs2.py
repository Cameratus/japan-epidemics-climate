import json,sys,importlib.util,numpy as np,math
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
d=json.load(open(P+'terms/step7/climate7_series.json')); Y=np.array(d['years']); ev=d['events']
out={}
# ---------- barcode
W,Hh=1640,560; L,R=230,1620; y0,y1=700,1468; X=lambda y:L+(y-y0)/(y1-y0)*(R-L)
body=[]
for yy in range(700,1500,100): body+=[line(X(yy),10,X(yy),520),t(X(yy),550,yy,anchor='middle')]
# d18O hp: bars above/below zero
mid=110; sc=55
body+=[t(20,mid-20,'δ¹⁸O anomaly',size=24,fill=INK),t(20,mid+12,'(31-y high-pass)',size=20),line(L,mid,R,mid,'#C9C2B2')]
pos=[(X(y),mid-max(hp.get(int(y),0),0)*sc) for y in Y]; neg=[(X(y),mid-min(hp.get(int(y),0),0)*sc) for y in Y]
body.append(f'<path d="M{L},{mid} '+' '.join(f'L{x:.0f},{y:.0f}' for x,y in pos)+f' L{R},{mid} Z" fill="{GOLD}"/>')
body.append(f'<path d="M{L},{mid} '+' '.join(f'L{x:.0f},{y:.0f}' for x,y in neg)+f' L{R},{mid} Z" fill="{TEAL}"/>')
rows=[('Chronicles','chron_event',VERM),('Diaries','diary_epi',VERM),('Compilers','compilers',INK),('Famine (control)','famine_ctrl+',GOLD),('Earthquake (control)','earthquake_ctrl-',GREY)]
for i,(lab,k,col) in enumerate(rows):
    yy=230+i*60; body+= [t(20,yy+30,lab,size=24,fill=INK),rect(L,yy+4,R-L,40,'#EFEADF')]
    body.append(f'<path d="'+''.join(f'M{X(y):.0f},{yy+4}v40' for y in ev[k])+f'" stroke="{col}" stroke-width="2.4"/>')
out['f_barcode']=svg(W,Hh+10,'Year-by-year: climate anomaly and years with epidemic, famine and earthquake records',body)
# ---------- per-term p matrix
ct=json.load(open(P+'terms/step7/climate_terms.json'))['tests']
terms=[]; [terms.append(r['term']) for r in ct if r['term'] not in terms]
tests=['d18O lag0','d18O lag-1','wet extreme','dry extreme','multidecadal d18O','multidecadal temp']
hdr=['δ¹⁸O same year','δ¹⁸O year before','after wet extreme','after dry extreme','31-y δ¹⁸O','31-y temperature']
W,Hh=1660,90+len(terms)*50; L=460; cw=(W-L)/len(tests); body=[]
for j,h in enumerate(hdr): body.append(t(L+j*cw+cw/2,40,h,size=22,fill=INK,anchor='middle'))
idx={(r['term'],r['test']):r for r in ct}
for i,tm in enumerate(terms):
    y=60+i*50; n=idx[(tm,tests[0])]['n_years']
    body.append(t(20,y+32,f'{tm} <tspan fill="{GREY}" font-size="20">n={n}</tspan>',size=26,fill=INK))
    for j,ts in enumerate(tests):
        r=idx[(tm,ts)]; p=r['p']; a=min(1,max(0.06,(-math.log10(p))/3))
        col=VERM if r['q_fdr']<0.1 else TEAL
        body.append(rect(L+j*cw+4,y+4,cw-8,42,col,f'fill-opacity="{a:.2f}"'))
        body.append(t(L+j*cw+cw/2,y+33,f'p={p:.2f}' if p>=0.01 else f'p={p:.3f}',size=21,fill=INK if a<0.6 else '#FBF6EE',anchor='middle'))
out['f_pmatrix']=svg(W,Hh,'Per-term climate tests: darker = smaller p; red = survives false-discovery correction (q<0.1)',body)
# ---------- trend artifact
H=[json.loads(l) for l in open(P+'terms/step7/term_hits.jsonl')]
D=json.load(open(P+'terms/shiryo/kokiroku_yearly_counts.json'))['counts']
sore={h['year'] for h in H if '瘡' in h['terms'] and ({'event','personal'}&set(h['record_tags']))}|{int(y) for y in D['瘡']}
share=np.array([np.mean([(z in sore) for z in range(y-15,y+16)]) for y in Y]); lp=np.array(d['lp31'])
def z(a): return (a-a.mean())/a.std()
def det(a): return a-np.polyval(np.polyfit(Y,a,1),Y)
W,Hh=1640,560; body=[]
for k,(title,a,b,rv) in enumerate((('As measured: r = −0.47',share,lp,None),('Long-term trend removed: r = −0.01',det(share),det(lp),None))):
    top=20+k*270; L,R=60,1620; Xk=lambda y:L+(y-700)/768*(R-L); Yk=lambda v:top+120-v*40
    body+=[t(L,top+20,title,size=26,fill=INK,weight=600),line(L,Yk(0),R,Yk(0),'#C9C2B2')]
    body.append(poly([(Xk(y),Yk(v)) for y,v in zip(Y,z(a))],VERM,4)); body.append(poly([(Xk(y),Yk(v)) for y,v in zip(Y,-z(b))],TEAL,3))
for yy in range(700,1500,100): body.append(t(60+(yy-700)/768*1560,555,yy,anchor='middle'))
out['f_trend']=svg(W,Hh+10,'Sore mentions vs inverted d18O, raw and detrended',body)
# ---------- multidecadal (update)
W2={}
for l in open(P+'pilot/raw/noaa/eastasia2018temp.txt'):
    if l[0].isdigit(): a=l.split('\t'); W2[int(a[0])]=float(a[2])
src=set(ev['sources_union']); sh=np.array([np.mean([(q in src) for q in range(y-15,y+16)]) for y in Y])
wang=np.array([W2.get(int(y),np.nan) for y in Y])
def zz(a): return (a-np.nanmean(a))/np.nanstd(a)
W,Hh=1640,520; L,R,T,B=60,1620,20,470; X=lambda y:L+(y-700)/768*(R-L); Yv=lambda v:(T+B)/2-v/3.2*(B-T)/2
body=[line(L,Yv(0),R,Yv(0),'#C9C2B2')]
for yy in range(700,1500,100): body+=[line(X(yy),T,X(yy),B,'#E4DFD3'),t(X(yy),B+36,yy,anchor='middle')]
for arr,col,wd in ((zz(lp),GREY,3),(zz(wang),TEAL,4),(zz(sh),VERM,5)):
    body.append(poly([(X(y),Yv(v)) for y,v in zip(Y,arr) if not np.isnan(v)],col,wd))
out['f_multidec']=svg(W,Hh+20,'31-year share of epidemic years vs climate, standardised',body)
json.dump(out,open('/home/user/figs/figs2.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in out.items()})
