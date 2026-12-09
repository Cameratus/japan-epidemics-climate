"""Figures: digging into the multidecadal picture (Adam 2026-12-08). v0.1"""
import json,sys,numpy as np
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/terms/'
M=json.load(open(P+'step9/multidec_dig.json')); Y=np.array(M['years'])
d=json.load(open(P+'step8/climate8_series.json')); lp=np.array(d['lp31'],float)
wang=np.array([np.nan if v is None else v for v in d['wang']],float)
sh=np.array(M['share']); dn=np.array(M['density']); rt=np.log(np.array(M['rate_per100'])+0.01)
def zz(a): return (a-np.nanmean(a))/np.nanstd(a)
# ---- f_dig: top = share, density, d18O ; bottom = rolling r
W,H=1960,700; L,R=230,1520; X=lambda y:L+(y-700)/768*(R-L)
b=[]
T1,B1=20,330; Yv=lambda v:(T1+B1)/2-v/3.0*(B1-T1)/2
for yy in range(700,1500,100): b+=[line(X(yy),T1,X(yy),640,'#E4DFD3'),t(X(yy),672,yy,22,SOFT,'middle')]
b.append(rect(X(800),T1,X(1100)-X(800),B1-T1,'#EDE6D6'))
b.append(line(L,Yv(0),R,Yv(0),'#C9C2B2'))
for arr,col,wd in ((zz(lp),GREY,3),(zz(dn),INK,2),(zz(rt),GOLD,4),(zz(sh),VERM,5)):
    b.append(poly([(X(y),Yv(v)) for y,v in zip(Y,arr) if not np.isnan(v)],col,wd,'stroke-dasharray="8 6"' if col==INK else ''))
lab=[(VERM,'epidemic years, share per 31 y'),(INK,'documentation: entries per year'),(GOLD,'epidemic years per 100 entries, log'),(GREY,'δ¹⁸O, 31-y mean (wetter ↓)')]
# labels right of plot inside figure
for i,(c,l) in enumerate(lab):
    words=l; b.append(t(1540,250+i*0,'',1))
b=[x for x in b if 'font-size="1"' not in x]
ly=[60,115,160,215]
for (c,l),yy in zip(lab,ly):
    b.append(line(1540,yy-8,1570,yy-8,c,5)); b.append(t(1580,yy,l.split(',')[0],21,INK)); 
    if ',' in l: b.append(t(1580,yy+24,l.split(',',1)[1].strip(),19,SOFT))
b.append(t(X(950),T1+28,'800–1100',22,SOFT,'middle'))
b.append(t(20,Yv(0)+8,'standardised',22,SOFT))
# bottom: rolling r
T2,B2=380,640; Yr=lambda v:(T2+B2)/2-v*(B2-T2)/2
b+=[line(L,Yr(0),R,Yr(0),'#C9C2B2'),t(20,Yr(0)+8,'r, 151-y window',22,SOFT),t(L-12,Yr(1)+8,'+1',20,SOFT,'end'),t(L-12,Yr(-1)+8,'−1',20,SOFT,'end')]
rows=M['rolling']; cx=[r['centre'] for r in rows]
for key,col in (('density',INK),('d18O',GREY),('temp',TEAL)):
    pts=[(X(c),Yr(r[key])) for c,r in zip(cx,rows) if r[key]==r[key]]
    b.append(poly(pts,col,4,'stroke-dasharray="8 6"' if col==INK else ''))
    for c,r in zip(cx,rows):
        if r[key]==r[key] and r[key+'_p']<0.1: b.append(f'<circle cx="{X(c):.0f}" cy="{Yr(r[key]):.0f}" r="7" fill="{col}"/>')
for (c,l),yy in zip(((INK,'epidemics vs documentation'),(GREY,'epidemics vs δ¹⁸O'),(TEAL,'epidemics vs temperature')),(430,490,550)):
    b.append(line(1540,yy-8,1570,yy-8,c,5)); b.append(t(1580,yy,l,21,INK))
b.append(t(1580,610,'dot = p &lt; 0.1 (surrogates)',19,SOFT))
f_dig=svg(W,H,'Epidemic share, documentation density and climate; rolling correlations',b)
# ---- f_kinds: stacked bars per 50 y + Wang temp line
K=json.load(open(P+'step9/epi_kinds_50y.json'))
W2,H2=1960,560; L2,R2,T,B=120,1420,30,460; bw=(R2-L2)/16
b=[]; sc=(B-T)/32
for i,(k,v) in enumerate(sorted(K.items(),key=lambda kv:int(kv[0]))):
    x=L2+i*bw; y=B
    for key,col in (('generic',GREY),('named_only',VERM),('famine_linked',GOLD)):
        n=v.get(key,0); 
        if n: b.append(rect(x+6,y-n*sc,bw-12,n*sc,col)); y-=n*sc
    b.append(t(x+bw/2,B+30,k,20,SOFT,'middle'))
# temperature 50-y means, scaled on right axis
tm=[np.nanmean(wang[(Y>=int(k))&(Y<int(k)+50)]) if np.any(~np.isnan(wang[(Y>=int(k))&(Y<int(k)+50)])) else np.nan for k in sorted(K,key=int)]
tv=np.array(tm); lo,hi=np.nanmin(tv),np.nanmax(tv)
pts=[(L2+i*bw+bw/2,T+20+(hi-v)/(hi-lo)*200) for i,v in enumerate(tv) if not np.isnan(v)]
b.append(poly(pts,TEAL,4)); [b.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6" fill="{TEAL}"/>') for x,y in pts]
for (c,l),yy in zip(((GOLD,'famine + epidemic in one entry'),(VERM,'named disease (sores, 3-day, cough…)'),(GREY,'pestilence words only'),(TEAL,'summer temperature, 50-y mean')),(250,300,350,400)):
    b.append(rect(1440,yy-20,26,26,c)); b.append(t(1476,yy,l,20,INK))
b.append(t(L2,B+60,'recorded epidemic years per 50 years (chronicles + era chronologies); last bar = 1450–1467 only',20,SOFT))
f_kinds=svg(W2,H2,'Kinds of recorded epidemics per 50 years, with temperature',b)
json.dump({'f_dig':f_dig,'f_kinds':f_kinds},open('/home/user/figs/figs4.json','w'),ensure_ascii=False)
print(len(f_dig),len(f_kinds))
