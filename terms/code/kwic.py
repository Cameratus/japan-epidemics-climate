"""KWIC tables (model-free). (1) disease-term hits in layer-1 chronicles with compiler coverage;
(2) candidate discovery: every sickness-radical (疒, U+7592-U+7675) bigram/trigram not in the seed list. v0.1"""
import json,re,collections,csv,sys
P='/mnt/project-files/terms/'
SEED=dict(l.split('\t') for l in open(P+'step3/seed_groups.tsv').read().strip().split('\n'))
cmp_=json.load(open(P+'step4/compare_layer1.json'))
Oy=set(cmp_['ogashima_years']);Fy=set(cmp_['fujikawa_years'])
H=[json.loads(l) for l in open(P+'step3/term_hits.jsonl')]
DIS={'pestilence','eruptive','respiratory','bowel','fever'}
with open(P+'step3/kwic_disease_terms.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['eid','year','year_hi','terms','in_ogashima_year','in_fujikawa_year','excerpt_verbatim'])
    for h in H:
        ts=[t for t in h['terms'] if SEED[t] in DIS]
        if not ts or not (698<=h['year']<=887): continue
        rng=set(range(h['year'],(h['year_hi'] or h['year'])+1))
        t0=max(ts,key=len); i=h['text'].find(t0)
        w.writerow([h['eid'],h['year'],h['year_hi'],' '.join(ts),bool(rng&Oy),bool(rng&Fy),h['text'][max(0,i-40):i+40]])
E=[json.loads(l) for p in ('991092','991093','991094') for l in open(P+f'step2/entries_{p}.jsonl')]
rad=lambda c:0x7592<=ord(c)<=0x7675
ng=collections.Counter();ex={}
for e in E:
    t=e['text']
    for i,c in enumerate(t):
        if not rad(c): continue
        for a,b in ((i-1,i+1),(i,i+2),(i-2,i+1),(i,i+3)):
            if a<0 or b>len(t): continue
            g=t[a:b]
            if re.search(r'[゠-ヿ぀-ゟ。、○〇」』\s\d]',g): continue
            ng[g]+=1; ex.setdefault(g,(e['eid'],e['year'],t[max(0,a-15):b+15]))
with open(P+'step3/candidate_ngrams_radical104.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['ngram','count','in_seed','example_eid','example_year','example_context'])
    for g,n in ng.most_common():
        if n<2: continue
        w.writerow([g,n,g in SEED,*ex[g]])
print('kwic rows',sum(1 for _ in open(P+'step3/kwic_disease_terms.csv'))-1,'ngrams>=2',sum(1 for g,n in ng.items() if n>=2))
