import json,sys,collections
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/terms/'
M=[json.loads(l) for l in open(P+'step10/tags_merged_v0.1.jsonl')]
G={'outbreak_now':'o','outbreak_retrospective':'o','era_change_reason':'o','personal_illness':'p','rite_or_prayer':'r','forecast_or_divination':'r'}
K=[('o',VERM,'an outbreak'),('p',GOLD,'one person ill or dead'),('r',TEAL,'a ritual, prayer or forecast'),('x',GREY,'other or unclear')]
C=collections.defaultdict(collections.Counter)
for m in M: C[max(700,min(m['year'],1467))//100*100][G.get(m['kind'],'x')]+=1
W,H=1600,560; L=150; sc=1000/max(sum(v.values()) for v in C.values()); b=[]
for i,c in enumerate(sorted(C)):
    y=10+i*64; b.append(t(20,y+34,f'{c}s',26,INK)); x=L; tot=sum(C[c].values())
    for k,col,_ in K:
        n=C[c][k]
        if n: b.append(rect(x,y+6,n*sc,46,col))
        if n*sc>50: b.append(t(x+n*sc/2,y+38,f'{round(100*n/tot)}%',20,'#FFFFFF','middle',600))
        x+=n*sc
for i,(k,col,l) in enumerate(K): b.append(rect(1220,60+i*60,28,28,col)); b.append(t(1262,82+i*60,l,24,INK))
f1=svg(W,H,'What illness passages are, per century',b)
A=json.load(open(P+'step12/disease_history.json'))['A_eruptive']
W,H=1600,420; L,R=230,1180; X=lambda y:L+(y-700)/(1470-700)*(R-L); b=[]
for y in range(700,1471,100): b.append(line(X(y),20,X(y),330)); b.append(t(X(y),360,str(y),20,SOFT,'middle'))
rows=[('annals',lambda s:any(x.startswith('chron') or x.startswith('Fuj') for x in s),VERM),('diaries only',lambda s:all(x.startswith('diary') for x in s),GOLD)]
for i,(lab,pred,col) in enumerate(rows):
    y=70+i*110; b.append(t(20,y+8,lab,26,INK))
    for yy,sv in A['HOSO']['years'].items():
        if pred(sv): b.append(f'<circle cx="{X(int(yy)):.1f}" cy="{y}" r="10" fill="{col}"/>')
y=290; b.append(t(20,y+8,'Fujikawa 1912',26,INK))
for yy in A['fujikawa_smallpox_table_years']: b.append(f'<circle cx="{X(yy):.1f}" cy="{y}" r="10" fill="none" stroke="{PLUM}" stroke-width="3"/>')
G2=[('Typical gap between epidemics',INK,600),('',INK,400),('annals + diaries',INK,400),('25 → 16 → 12 years',VERM,600),('annals alone',INK,400),('25 → 34 → 50 years',SOFT,600),('',INK,400),('periods: to 1000, 1000–1200, after',SOFT,400)]
for i,(s,col,w) in enumerate(G2): b.append(t(1230,50+i*36,s,22,col,weight=w))
f2=svg(W,H,'Years with pox sores by source type',b)
import xml.dom.minidom
for f in (f1,f2): xml.dom.minidom.parseString(f)
json.dump({'kinds':f1,'recur':f2},open('/home/user/pkg/tm2figs.json','w'),ensure_ascii=False)
