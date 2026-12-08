"""Figures for era chronologies + compiler-only diagnosis (deck round 2, update). v0.1"""
import json,csv,sys
sys.path.insert(0,'/home/user/figs')
from svg import *
P='/mnt/project-files/terms/'
# --- f_misses: why each compiler-only year was missing, per century
by=json.load(open(P+'step8/compiler_only_status_by_century.json'))
G=[('A',TEAL,'recovered now from era chronologies'),('BCDE',GOLD,'in our texts, missed by our rules (LLM-tagging target)'),
   ('G',PLUM,'court diary the database search missed'),('F',GREY,'compiler cites a source not in our pool'),('H','#C9C3B6','compiler parse fragment')]
W,H0=1660,560; x0,y0,bw=150,70,46; sc=66
b=[]
for i,(k,col,lab) in enumerate(G):
    b.append(rect(x0+i*0,0,0,0,col))
cents=['700','800','900','1000','1100','1200','1300','1400']
for j,c in enumerate(cents):
    y=y0+j*58; b.append(t(20,y+32,f'{c}s',26,INK)); x=x0
    d=by.get(c,{})
    for k,col,lab in G:
        n=sum(d.get(ch,0) for ch in k)
        if n: b.append(rect(x,y+4,n*sc,bw,col)); b.append(t(x+n*sc/2,y+36,str(n),24,'#FFFFFF' if col!='#C9C3B6' else INK,'middle',600)); x+=n*sc
for i,(k,col,lab) in enumerate(G):
    yy=y0+i*76+10; b.append(rect(1010,yy,30,30,col)); b.append(t(1054,yy+25,lab if len(lab)<40 else lab[:lab.rfind(' ',0,40)],25,INK))
    if len(lab)>=40: b.append(t(1054,yy+55,lab[lab.rfind(' ',0,40)+1:],25,INK))
b.append(t(x0,38,'years that Ogashima or Fujikawa list and our series v0.2 did not (60), by reason',24,SOFT))
f1=svg(W,H0,'Why 60 compiler-only years were missing, per century',b)
# --- f_erachron: illness-reason era changes by source, 900-1470
R=list(csv.DictReader(open(P+'step8/era_chron_illness_v0.1.csv')))
X=lambda y:250+(y-900)*1350/570
W2,H2=1660,470; b=[]
for y in range(900,1500,50):
    b.append(line(X(y),40,X(y),360)); b.append(t(X(y),395,str(y),22,SOFT,'middle'))
rows=[('一代要記','Ichidai yōki'),('皇代記','Kōdaiki'),('皇年代畧記','Kōnendai ryakki')]
def col(txt): return VERM if '瘡' in txt else (TEAL if ('疫' in txt or '疾' in txt) else GREY)
for i,(s,rom) in enumerate(rows):
    yy=80+i*100; b.append(t(20,yy+8,s,30,INK)); b.append(t(20,yy+40,rom,20,SOFT)); b.append(line(X(900),yy,X(1470),yy,'#CFC8B8',2))
    for r in R:
        if r['source']!=s or not r['year']: continue
        yv=int(r['year']); sure=r['year_sure']=='True'
        shape=f'<circle cx="{X(yv):.1f}" cy="{yy}" r="13" fill="{col(r["text_verbatim"]) if sure else "none"}" stroke="{col(r["text_verbatim"])}" stroke-width="3" {"" if r["kind"]=="era_change" else "fill-opacity=\"0.35\""}/>'
        b.append(shape)
L=[(VERM,'sores: 疱瘡, 赤班瘡, 赤疱瘡'),(TEAL,'pestilence: 疾疫, 疫, 疫癘'),(GREY,'other: 病患, 咳病, 流病')]
for i,(c,l) in enumerate(L):
    b.append(f'<circle cx="{270+i*460}" cy="440" r="12" fill="{c}"/>'); b.append(t(292+i*460,448,l,24,INK))
f2=svg(W2,H2,'Era changes justified by illness, per chronology, 900-1470',b)
json.dump({'f_misses':f1,'f_erachron':f2},open('/home/user/figs/figs3.json','w'),ensure_ascii=False)
print(len(f1),len(f2))
