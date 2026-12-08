"""Figure: what the LLM reading pass says the passages are, per century. v0.1"""
import json,sys,collections
sys.path.insert(0,'/home/user/figs'); from svg import *
P='/mnt/project-files/terms/'
M=[json.loads(l) for l in open(P+'step10/tags_merged_v0.1.jsonl')]
K=[('outbreak_now',VERM,'outbreak now'),('outbreak_retrospective','#D98A6E','outbreak, earlier year (去年, 自去冬)'),('era_change_reason',PLUM,'era changed for illness'),
   ('personal_illness',GOLD,'one person ill or dead'),('rite_or_prayer',TEAL,'rite, prayer, relief only'),('forecast_or_divination','#7FA7B0','forecast, divination'),
   ('other',GREY,'not disease, unclear, runs disagree')]
C=collections.defaultdict(collections.Counter)
for m in M:
    k=m['kind'] if m['kind'] in dict((a,1) for a,_,_ in K) else 'other'
    C[max(700,min(m['year'],1467))//100*100][k]+=1
W,H=1960,600; L,R=150,1300; sc=(R-L)/max(sum(v.values()) for v in C.values())
b=[]
for i,c in enumerate(sorted(C)):
    y=30+i*64; b.append(t(20,y+34,f'{c}s',26,INK)); x=L
    for k,col,_ in K:
        n=C[c][k]
        if n: b.append(rect(x,y+6,n*sc,46,col)); 
        if n>=8: b.append(t(x+n*sc/2,y+38,str(n),20,'#FFFFFF','middle',600))
        x+=n*sc
    b.append(t(x+10,y+38,str(sum(C[c].values())),20,SOFT))
for i,(k,col,l) in enumerate(K):
    yy=60+i*62; b.append(rect(1420,yy-22,28,28,col)); b.append(t(1460,yy,l,22,INK))
b.append(t(L,H-20,'passages with an illness word in the chronicles (1,072), as read by the model; kind kept only where both runs agree',20,SOFT))
json.dump({'f_llmkinds':svg(W,H,'LLM reading: kinds of illness passages per century',b)},open('/home/user/figs/figs5.json','w'),ensure_ascii=False)
print({c:dict(v) for c,v in sorted(C.items())})
