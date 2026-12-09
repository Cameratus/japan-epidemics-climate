"""Merge LLM tag runs A/B: keep a field only where both runs agree and evidence is grounded. v0.1
Outputs step10/tags_merged_v0.1.jsonl and step10/tag_eval.json."""
import json,collections
P='/mnt/project-files/terms/'
A={json.loads(l)['eid']:json.loads(l) for l in open(P+'step10/tags_runA.jsonl')}
B={json.loads(l)['eid']:json.loads(l) for l in open(P+'step10/tags_runB.jsonl')}
ev=collections.Counter(); M=[]
F=['kind','refers_to_year_offset','extent','deaths','severity']
agree=collections.Counter()
for eid,a in A.items():
    b=B.get(eid); ta=a.get('tags') or {}; tb=(b or {}).get('tags') or {}
    ev['parse_A']+=a['parse_ok']; ev['parse_B']+=bool(b and b['parse_ok'])
    ev['grounded_A']+=not a['grounding_issues']; ev['grounded_B']+=bool(b and not b['grounding_issues'])
    m={'eid':eid,'year':a['year'],'source':a['source'],'prompt':'JP-EPI-TAG v0.1','model':a.get('model')}
    for f in F:
        same=ta.get(f)==tb.get(f) and f in ta
        agree[f]+=same
        m[f]=ta.get(f) if same else None
    m['kind_evidence']=ta.get('kind_evidence') if m['kind'] and not [x for x in a['grounding_issues'] if x.startswith('kind')] else None
    m['offset_evidence']=ta.get('offset_evidence'); m['cited_source']=ta.get('cited_source') if ta.get('cited_source')==tb.get('cited_source') else None
    m['disease_words']=ta.get('disease_words'); m['gloss_A']=ta.get('gloss'); m['grounding_issues_A']=a['grounding_issues']
    if m['kind'] and m['kind_evidence'] is None: m['kind_flag']='kind agreed but evidence not verbatim'
    M.append(m)
n=len(A)
with open(P+'step10/tags_merged_v0.1.jsonl','w') as f:
    for m in M: f.write(json.dumps(m,ensure_ascii=False)+'\n')
E={'n':n,**ev,'agree':{k:v for k,v in agree.items()},'kind_counts':collections.Counter(m['kind'] for m in M),
   'kind_A_vs_B_confusion':collections.Counter(f"{(A[e].get('tags') or {}).get('kind')}|{(B[e].get('tags') or {}).get('kind')}" for e in A if ((A[e].get('tags') or {}).get('kind'))!=((B[e].get('tags') or {}).get('kind'))).most_common(10)}
json.dump(E,open(P+'step10/tag_eval.json','w'),ensure_ascii=False,indent=1,default=dict)
print(json.dumps(E,ensure_ascii=False,indent=1,default=dict))
