"""Kinds of recorded epidemic years per 50 years (chronicle event hits, series v0.2 + era chronologies). v0.2 (exclusive kinds: famine-linked > named > generic)
named = a specific disease name (sores/measles/three-day/cough/flux/fever); famine = entry also mentions famine (飢|饑|饉);
generic = pestilence words only. Kinds are exclusive per 50-y bin."""
import json,re,collections,csv
P='/mnt/project-files/terms/'
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
NAMED=re.compile('瘡|疹|三日病|咳|痢|瘧|ハシカ|もがさ|赤斑|赤班|福來病|一心房病')
K=collections.defaultdict(lambda:collections.defaultdict(set))
for h in H:
    if not(h['disease_terms'] and 'event' in h['record_tags']): continue
    y=h['year']; b=y//50*50; ts=''.join(h['disease_terms'])
    if NAMED.search(ts): K[b]['named'].add(y)
    if re.search('飢|饑|饉',h['text']): K[b]['famine'].add(y)
    K[b]['any'].add(y)
for r in csv.DictReader(open(P+'step8/era_chron_illness_v0.1.csv')):
    if r['year'] and r['year_sure']=='True':
        y=int(r['year']); b=y//50*50; K[b]['any'].add(y)
        if NAMED.search(r['text_verbatim']): K[b]['named'].add(y)
        if re.search('飢|饑|饉',r['text_verbatim']): K[b]['famine'].add(y)
out={b:{'famine_linked':len(K[b]['famine']),'named_only':len(K[b]['named']-K[b]['famine']),'generic':len(K[b]['any']-K[b]['named']-K[b]['famine']),'any':len(K[b]['any'])} for b in sorted(K) if 700<=b<=1450}
json.dump({str(b):v for b,v in out.items()},open(P+'step9/epi_kinds_50y.json','w'))
for b,v in out.items(): print(b,v)
