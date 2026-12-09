"""Figures for step 11-12: diary coverage + rate vs d18O; eruptive recurrence by source type; season. v0.1"""
import json,sys,importlib.util,numpy as np,statistics as st
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/'
s=importlib.util.spec_from_file_location('c',P+'pilot/code/climate_sea.py');c=importlib.util.module_from_spec(s);s.loader.exec_module(c)
raw,hp=c.load_d18o()
DEN={int(k.split('-')[0]):v for k,v in json.load(open(P+'terms/shiryo/denominators_kokiroku_5y.json'))['counts'].items()}
C11=json.load(open(P+'terms/step11/climate11.json')); DH=json.load(open(P+'terms/step12/disease_history.json'))
out={}
# f_diary
W,H=1960,820; L,R=150,1560; X=lambda y:L+(y-900)/(1470-900)*(R-L)
b=[]
for y in range(900,1471,50): b.append(line(X(y),40,X(y),720)); b.append(t(X(y),750,str(y),20,SOFT,'middle'))
mx=max(DEN.values()); top,hb=60,200
for y0,n in DEN.items():
    if 900<=y0<1470: b.append(rect(X(y0)+1,top+hb-hb*n/mx,X(y0+5)-X(y0)-2,hb*n/mx,TEAL if n>=500 else GREY))
b.append(t(L,40,'day-records in the diary database per 5 years (teal = enough for a rate, ≥ 500)',22,INK))
rt=C11['epidemic']['rate_per_1000_by_bin']; er=C11['eruptive']['rate_per_1000_by_bin']; top2,hb2=330,300; m2=max(rt.values())
b.append(t(L,top2-20,'outbreak words per 1,000 day-records (vermilion = all, gold = sore words: pox, red-spot)',22,INK))
for k,v in rt.items():
    y0=int(k); b.append(rect(X(y0)+1,top2+hb2-hb2*v/m2,X(y0+5)-X(y0)-2,hb2*v/m2,VERM))
    w=er[k]; b.append(rect(X(y0)+1,top2+hb2-hb2*w/m2,X(y0+5)-X(y0)-2,hb2*w/m2,GOLD))
pts=[]
for y in range(900,1470,5):
    v=[raw[k] for k in range(y,y+5) if k in raw]
    if v: pts.append((X(y+2.5),top2+hb2/2-np.mean(v)*120))
b.append(poly(pts,PLUM,3)); b.append(t(R+20,top2+40,'δ18O, 5-y mean',22,PLUM)); b.append(t(R+20,top2+70,'(down = wetter)',20,PLUM))
e=C11['epidemic']; f=C11['famine_ctrl+']; ee=C11['eruptive']
gl=[('All outbreak words',f"ρ = {e['D1_rho_rate_vs_d18O']:+.2f}, p = {e['D1_p']:.2f}"),('Sore words',f"ρ = {ee['D1_rho_rate_vs_d18O']:+.2f}, p = {ee['D1_p']:.2f}"),
    ('   after detrending','ρ = −0.18'),('Famine control 飢',f"ρ = {f['D1_rho_rate_vs_d18O']:+.2f}, p = {f['D1_p']:.2f}")]
for i,(a,bb) in enumerate(gl): b.append(t(R+20,top2+130+i*52,a,21,INK,weight=600)); b.append(t(R+20,top2+154+i*52,bb,20,SOFT))
out['f_diary']=svg(W,H,'Diary coverage and outbreak-word rate versus d18O',b)
# f_recur
A=DH['A_eruptive']; W,H=1960,640; L,R=200,1500; X=lambda y:L+(y-700)/(1470-700)*(R-L)
b=[]
for y in range(700,1471,100): b.append(line(X(y),30,X(y),520)); b.append(t(X(y),550,str(y),20,SOFT,'middle'))
rows=[('chronicles',lambda s:any(x.startswith('chron') or x.startswith('Fuj') for x in s),VERM),('diaries only',lambda s:all(x.startswith('diary') for x in s),GOLD)]
for i,(lab,pred,col) in enumerate(rows):
    y=90+i*110; b.append(t(20,y+8,lab,24,INK)); b.append(t(20,y+34,'pox sores 疱瘡',18,SOFT))
    for yy,sv in A['HOSO']['years'].items():
        if pred(sv): b.append(f'<circle cx="{X(int(yy)):.1f}" cy="{y}" r="9" fill="{col}"/>')
y=310; b.append(t(20,y+8,'Fujikawa 1912',24,INK)); b.append(t(20,y+34,'his smallpox table',18,SOFT))
for yy in A['fujikawa_smallpox_table_years']: b.append(f'<circle cx="{X(yy):.1f}" cy="{y}" r="9" fill="none" stroke="{PLUM}" stroke-width="3"/>')
y=420; b.append(t(20,y+8,'red-spot sores',24,INK)); b.append(t(20,y+34,'赤斑瘡, 赤疱瘡, 麻疹',18,SOFT))
for E in A['AKA']['episodes']:
    for yy in E: b.append(f'<circle cx="{X(yy):.1f}" cy="{y}" r="9" fill="{TEAL}"/>')
b.append(t(L,600,'疱瘡/皰瘡 years (incl. 735–737 豌DOU瘡/裳瘡); 赤斑瘡/赤疱瘡/麻疹 row in teal. Chronicles = LLM-tagged outbreak passages.',19,SOFT).replace('DOU','豆'))
G=[('Median gap, pox-sore (疱瘡) episodes',''),('all sources','25 → 16 → 12.5 y'),('chronicles only','25 → 33.5 → 49.5 y'),('Fujikawa table','27 → 17.5 → 19 y'),('','(before 1000 / 1000–1199 / after 1200)')]
for i,(a,bb) in enumerate(G): b.append(t(R+30,70+i*70,a,22,INK,weight=600 if i==0 else 400)); b.append(t(R+30,96+i*70,bb,22,VERM if 'all' in a else SOFT))
out['f_recur']=svg(W,H,'Sore-disease episodes by source type',b)
# f_season
M=DH['B_season']['by_month_all']; W,H=1960,560; L=150; bw=90
glos=['','1st','2nd','3rd','4th','5th','6th','7th','8th','9th','10th','11th','12th']
b=[]; mx=max(M.values())
for m in range(1,13):
    n=M.get(str(m),0); x=L+(m-1)*(bw+14); hh=340*n/mx
    col={1:TEAL,2:TEAL,3:TEAL,4:VERM,5:VERM,6:VERM,7:GOLD,8:GOLD,9:GOLD}.get(m,GREY)
    b.append(rect(x,420-hh,bw,hh,col)); b.append(t(x+bw/2,410-hh,str(n),22,INK,'middle',600)); b.append(t(x+bw/2,455,glos[m],20,SOFT,'middle'))
b.append(t(L,500,'lunar month of the entry that reports an outbreak (chronicles; '+str(sum(M.values()))+' passages with a month; reporting month, not onset)',20,SOFT))
for i,(a,col) in enumerate([('spring (1–3)',TEAL),('summer (4–6)',VERM),('autumn (7–9)',GOLD),('winter (10–12)',GREY)]):
    b.append(rect(1500,80+i*56,28,28,col)); b.append(t(1540,102+i*56,a,22,INK))
out['f_season']=svg(W,H,'Season of outbreak reports',b)
json.dump(out,open('/home/user/figs/figs6.json','w'),ensure_ascii=False)
import xml.dom.minidom
for k,v in out.items(): xml.dom.minidom.parseString(v); print(k,'ok',len(v))
