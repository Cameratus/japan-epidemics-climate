"""Export tagged passages for reading (Japanologist / Yoichi): one row per passage. v0.1"""
import json,csv
P='/mnt/project-files/terms/'
H={json.loads(l)['eid']:json.loads(l) for l in open(P+'step7/term_hits.jsonl')}
M=[json.loads(l) for l in open(P+'step10/tags_merged_v0.1.jsonl')]
with open(P+'step10/tagged_passages_v0.1.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['year','source','pid','frame','kind_agreed','year_offset','severity','extent','deaths','kind_evidence_verbatim','disease_words','cited_source','gloss_modelA','passage_verbatim'])
    for m in sorted(M,key=lambda m:(m['year'],m['eid'])):
        h=H[m['eid']]
        w.writerow([m['year'],m['source'],h['pid'],h['frame'],m['kind'] or 'runs disagree',m['refers_to_year_offset'],m['severity'],m['extent'],m['deaths'],m['kind_evidence'],' '.join(m['disease_words'] or []),m['cited_source'],m['gloss_A'],h['text'][:600]])
print(len(M))
