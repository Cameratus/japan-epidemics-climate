"""Cross-family agreement on the LLM tagging (step14) vs the same-model reference (Haiku 5.5 run A T=0, run B T=0.7). v0.1
Only passages a model actually tagged (parse_ok) are compared; runs were cut by the key limit, so subsets differ:
Gemini ~all, Kimi/DeepSeek/Qwen = the earliest passages in file order (698-~850). Output step14/xfam_eval_v0.1.json"""
import json,glob,collections,itertools
P='/mnt/project-files/terms/'
def load(f):
    d={}
    for l in open(f):
        r=json.loads(l)
        if r['parse_ok'] and r.get('tags'): d[r['eid']]=r
    return d
R={'Haiku-A':load(P+'step10/tags_runA.jsonl'),'Haiku-B':load(P+'step10/tags_runB.jsonl')}
NAMES={'google_gemini_3_7_flash':'Gemini','moonshotai_kimi_k2_5':'Kimi','deepseek_deepseek_v4_1_flash':'DeepSeek','qwen_qwen3_7_plus':'Qwen'}
for f in glob.glob(P+'step14/tags_*.jsonl'):
    s=f.split('tags_')[1][:-6]
    if s in NAMES: R[NAMES[s]]=load(f)
F=['kind','extent','deaths','severity','refers_to_year_offset']
def kappa(a,b):
    n=len(a); po=sum(x==y for x,y in zip(a,b))/n
    ca,cb=collections.Counter(a),collections.Counter(b); pe=sum(ca[k]*cb.get(k,0) for k in ca)/n/n
    return (po-pe)/(1-pe) if pe<1 else 1
def val(r,f):
    v=r['tags'].get(f); return json.dumps(v) if not isinstance(v,str) else v
out={'n_tagged':{k:len(v) for k,v in R.items()},'pairs':{},'grounded':{},'confusion_vs_HaikuA':{},'common_all':{}}
for m,d in R.items():
    out['grounded'][m]=round(sum(not r['grounding_issues'] for r in d.values())/len(d),4)
for a,b in itertools.combinations(R,2):
    ids=sorted(set(R[a])&set(R[b]))
    if not ids: continue
    e={'n':len(ids)}
    for f in F:
        x=[val(R[a][i],f) for i in ids]; y=[val(R[b][i],f) for i in ids]
        e[f]=round(sum(p==q for p,q in zip(x,y))/len(ids),4)
        if f=='kind': e['kappa_kind']=round(kappa(x,y),3)
    out['pairs'][f'{a}|{b}']=e
for m in R:
    if m=='Haiku-A': continue
    ids=set(R['Haiku-A'])&set(R[m])
    out['confusion_vs_HaikuA'][m]=collections.Counter(f"{val(R['Haiku-A'][i],'kind')} -> {val(R[m][i],'kind')}" for i in ids if val(R['Haiku-A'][i],'kind')!=val(R[m][i],'kind')).most_common(8)
# common subset of all models: same-model vs cross-family on identical passages
ids=sorted(set.intersection(*[set(v) for v in R.values()]))
c={'n':len(ids),'years':[min(R['Haiku-A'][i]['year'] for i in ids),max(R['Haiku-A'][i]['year'] for i in ids)] if ids else None}
for a,b in itertools.combinations(R,2):
    x=[val(R[a][i],'kind') for i in ids]; y=[val(R[b][i],'kind') for i in ids]
    c[f'{a}|{b}']=round(sum(p==q for p,q in zip(x,y))/max(1,len(ids)),4)
# majority of 4 other families vs Haiku-A
maj=collections.Counter()
for i in ids:
    v=collections.Counter(val(R[m][i],'kind') for m in ['Gemini','Kimi','DeepSeek','Qwen'])
    top,cnt=v.most_common(1)[0]
    maj['unanimous_4' if cnt==4 else 'majority_3' if cnt==3 else 'split']+=1
    maj['HaikuA_equals_top' ]+= (val(R['Haiku-A'][i],'kind')==top and cnt>=3)
c['other_families_kind']=dict(maj)
out['common_all']=c
# Gemini (near-complete) vs Haiku consensus kind: where Haiku A=B but Gemini disagrees
ids=[i for i in R['Gemini'] if i in R['Haiku-A'] and i in R['Haiku-B'] and val(R['Haiku-A'][i],'kind')==val(R['Haiku-B'][i],'kind')]
dis=[i for i in ids if val(R['Gemini'][i],'kind')!=val(R['Haiku-A'][i],'kind')]
out['haiku_consensus_vs_gemini']={'n_haiku_agree':len(ids),'gemini_disagrees':len(dis),'share':round(len(dis)/len(ids),4),
   'top':collections.Counter(f"{val(R['Haiku-A'][i],'kind')} -> {val(R['Gemini'][i],'kind')}" for i in dis).most_common(10)}
json.dump(out,open(P+'step14/xfam_eval_v0.1.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
