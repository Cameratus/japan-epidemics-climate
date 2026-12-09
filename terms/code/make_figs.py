import json,collections,math,sys,numpy as np
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/terms/'
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
EP=json.load(open(P+'step7/entries_per_source_year.json'))
D=json.load(open(P+'shiryo/kokiroku_yearly_counts.json'))['counts']
DEN={int(k):v for k,v in json.load(open(P+'shiryo/denominators_kokiroku.json'))['counts'].items()}
out={}
# ---------- F1 coverage: entries per 25 y by genre (log scale)
G={'Official histories':['続日本紀','日本後紀/続日本後紀/文徳実録','日本三代実録','類聚国史'],
   'Court annals':['日本紀略','百錬抄','扶桑略記','本朝世紀'],'Azuma kagami':['吾妻鏡'],'Edo compilations':['続史愚抄','後鑑']}
COL={'Official histories':INK,'Court annals':TEAL,'Azuma kagami':GOLD,'Edo compilations':PLUM,'Court diaries':VERM}
cnt=collections.defaultdict(collections.Counter)
for k,n in EP.items():
    s,y=k.split('|'); y=int(y)
    for g,ss in G.items():
        if s in ss: cnt[g][y//25*25]+=n
for b,n in DEN.items(): cnt['Court diaries'][b]+=n
W,Hh=1600,600; L,R,T,B=110,1560,20,520; y0,y1=700,1475
X=lambda y:L+(y-y0)/(y1-y0)*(R-L); Yl=lambda v:B-(math.log10(max(v,1)))/4.0*(B-T)
body=[]
for v in (1,10,100,1000,10000):
    body+= [line(L,Yl(v),R,Yl(v)), t(L-14,Yl(v)+8,f'{v:,}',anchor='end')]
for yy in range(700,1500,100): body+=[t(X(yy),B+36,yy,anchor='middle')]
for g,c in cnt.items():
    pts=[]
    for b in range(700,1475,25):
        if c[b]>0: pts.append((X(b+12.5),Yl(c[b])))
        elif pts: body.append(poly(pts,COL[g],5)); pts=[]
    if pts: body.append(poly(pts,COL[g],5))
    for b in range(700,1475,25):
        if c[b]>0: body.append(f'<circle cx="{X(b+12.5):.0f}" cy="{Yl(c[b]):.0f}" r="6" fill="{COL[g]}"/>')
out['f_coverage']=svg(W,Hh,'Entries per 25 years by kind of source, log scale',body)
# ---------- F2 term heatmap: chronicle entries & diary day-records per 50 y
TR=[('疫','疫','疫'),('疫癘','疫癘','疫癘'),('疾疫','疾疫','疾疫'),('疫病','疫病','疫病'),('天下病 / 世間病',['天下病','世間病'],None),
    ('皰瘡','皰瘡','皰瘡'),('疱瘡','疱瘡','疱瘡'),('赤斑瘡','赤斑瘡','赤斑瘡'),('赤班瘡','赤班瘡',None),('三日病','三日病',None),
    ('咳病','咳病','咳病'),('痢','痢','痢'),('瘧','瘧','瘧'),('天行','天行','天行')]
bins=list(range(700,1475,50))
def chron(terms):
    terms=[terms] if isinstance(terms,str) else terms
    c=collections.Counter()
    for h in H:
        if any(x in h['terms'] for x in terms): c[h['year']//50*50]+=1
    return c
def diary(term):
    c=collections.Counter()
    for y,n in D.get(term,{}).items(): c[int(y)//50*50]+=n
    return c
W,Hh=1660,40+len(TR)*52+70; L=330; cw=(W-L-20)/len(bins); body=[]
for i,b in enumerate(bins):
    if b%100==0: body.append(t(L+i*cw+4,30,b,size=22))
for r,(lab,ct,dt) in enumerate(TR):
    y=48+r*52; c=chron(ct); d=diary(dt) if dt else None
    body.append(t(20,y+32,lab,size=28,fill=INK))
    for i,b in enumerate(bins):
        v=c[b]
        if v: body.append(rect(L+i*cw+2,y+2,cw-4,22,TEAL,f'fill-opacity="{min(1,0.18+v/12):.2f}"'))
        if d is not None and b>=900:
            dv=d[b]
            if dv: body.append(rect(L+i*cw+2,y+26,cw-4,20,VERM,f'fill-opacity="{min(1,0.18+dv/25):.2f}"'))
            else: body.append(rect(L+i*cw+2,y+26,cw-4,20,'#EFEADF'))
        if not v: body.append(rect(L+i*cw+2,y+2,cw-4,22,'#EFEADF'))
out['f_heatmap']=svg(W,Hh,'Where each term occurs: chronicle entries (upper band) and diary records (lower band) per 50 years',body)
# ---------- F3 record types per century (share)
TY=[('event',VERM),('ritual',TEAL),('personal',GOLD),('forecast',PLUM),('untyped',GREY)]
ct=collections.defaultdict(collections.Counter)
for h in H:
    if h['disease_terms']:
        tags=h['record_tags']; k=next((x for x,_ in TY if x in tags),'untyped')
        ct[h['year']//100*100][k]+=1
W,Hh=1600,560; L,B,T=90,470,30; bw=120; body=[]
cents=sorted(c for c in ct if c>=700)
for v in (0,25,50,75,100): body+=[line(L,B-v/100*(B-T),W-20,B-v/100*(B-T)),t(L-12,B-v/100*(B-T)+8,f'{v}%',anchor='end')]
for i,cc in enumerate(cents):
    x=L+40+i*((W-L-80)/len(cents)); tot=sum(ct[cc].values()); y=B
    for k,col in TY:
        h=ct[cc][k]/tot*(B-T); body.append(rect(x,y-h,bw,h,col)); 
        if h>34: body.append(t(x+bw/2,y-h/2+8,f'{round(100*ct[cc][k]/tot)}',size=22,fill='#FBF6EE',anchor='middle'))
        y-=h
    body+= [t(x+bw/2,B+34,f'{cc}s',anchor='middle',fill=INK), t(x+bw/2,B+64,f'n={tot}',size=22,anchor='middle')]
out['f_types']=svg(W,Hh+20,'Kinds of record with disease words, share per century',body)
# ---------- F4 compilers vs sources per century
cmpj=json.load(open(P+'step7/compare_698_1467.json'))
c=cmpj['per_century']; src=set(cmpj['years']['chronicles'])|set(cmpj['years']['diaries']); comp=set(cmpj['years']['ogashima'])|set(cmpj['years']['fujikawa'])
W,Hh=1600,520; L,B=80,440; mx=55; body=[]
for v in range(0,56,10): body+=[line(L,B-v/mx*400,W-20,B-v/mx*400),t(L-12,B-v/mx*400+8,v,anchor='end')]
cats=sorted(c,key=int); gw=(W-L-40)/len(cats)
for i,k in enumerate(cats):
    a,b=int(k),min(int(k)+99,1467); s={y for y in src if a<=y<=b}; cp={y for y in comp if a<=y<=b}
    near={y for y in cp if any(z in src for z in (y-1,y,y+1))}
    vals=[(len(s),TEAL),(len(cp),VERM),(len(near),INK)]
    x0=L+20+i*gw
    for j,(v,col) in enumerate(vals):
        h=v/mx*400; x=x0+j*44; body+=[rect(x,B-h,40,h,col),t(x+20,B-h-8,v,size=22,fill=INK,anchor='middle')]
    body.append(t(x0+64,B+36,f'{k}s',anchor='middle',fill=INK))
out['f_compare']=svg(W,Hh,'Epidemic years per century: sources, compilers, compiler years found in sources within one year',body)
# ---------- F5 genre: per-1000 rates chronicles vs diaries, 900-1467
ce=sum(n for k,n in EP.items() if 900<=int(k.split('|')[1])<=1467 and not k.startswith('SPINE'))
de=sum(v for k,v in DEN.items() if k>=900)
TT=[('疫','疫','疫'),('疱瘡','疱瘡','疱瘡'),('赤斑瘡','赤斑瘡','赤斑瘡'),('咳病','咳病','咳病'),('痢','痢','痢'),('瘧','瘧','瘧'),('疾疫','疾疫','疾疫'),('疫癘','疫癘','疫癘')]
W,Hh=1600,560; L=200; body=[]; mx=5.0; rowh=60
for v in (0,1,2,3,4,5): x=L+v/mx*(W-L-60); body+=[line(x,20,x,30+len(TT)*rowh),t(x,30+len(TT)*rowh+34,v,anchor='middle')]
for r,(lab,cterm,dterm) in enumerate(TT):
    y=30+r*rowh; cn=sum(1 for h in H if cterm in h['terms'] and 900<=h['year']<=1467); dn=sum(D[dterm].values())
    rc,rd=1000*cn/ce,1000*dn/de
    body+=[t(20,y+36,lab,size=30,fill=INK),rect(L,y+6,rc/mx*(W-L-60),20,TEAL),rect(L,y+30,rd/mx*(W-L-60),20,VERM),
           t(L+rc/mx*(W-L-60)+8,y+24,f'{rc:.1f}',size=20,fill=TEAL),t(L+rd/mx*(W-L-60)+8,y+48,f'{rd:.1f}',size=20,fill=VERM)]
out['f_genre']=svg(W,Hh+30,'Mentions per 1,000 records 900-1467: chronicle entries vs diary day-records',body)
print({k:len(v) for k,v in out.items()}, 'chron entries 900+',ce,'diary records',de)
json.dump(out,open('/home/user/figs/figs1.json','w'),ensure_ascii=False)
