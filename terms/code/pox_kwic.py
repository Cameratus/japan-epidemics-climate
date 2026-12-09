"""KWIC windows for the pox-word passages (any disease term containing 瘡/皰/疱, or kana mogasa/hashika) for hand tagging. v0.1
Output step16/pox_kwic_v0.1.jsonl (eid, year, source, terms, kwic = merged +-45-char windows)."""
import json,re
T='/mnt/project-files/terms/'
H=[json.loads(l) for l in open(T+'step7/term_hits.jsonl')]; H=[h for h in H if h['disease_terms']]
P=[h for h in H if any(re.search('瘡|皰|疱|もがさ|モガサ|はしか|ハシカ',w) for w in h['disease_terms'])]
out=[]
for h in P:
    t=h['text']; spans=[]
    for m in re.finditer('瘡|皰|疱|もがさ|モガサ|はしか|ハシカ',t): spans.append([max(0,m.start()-45),min(len(t),m.end()+45)])
    spans.sort(); mg=[]
    for a,b in spans:
        if mg and a<=mg[-1][1]: mg[-1][1]=max(mg[-1][1],b)
        else: mg.append([a,b])
    out.append({'eid':h['eid'],'year':h['year'],'source':h['source'],'terms':[w for w in h['disease_terms'] if re.search('瘡|皰|疱',w)],'kwic':' … '.join(t[a:b] for a,b in mg)})
with open(T+'step16/pox_kwic_v0.1.jsonl','w') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),sum(len(r['kwic']) for r in out))
