"""Per-century effect of the v0.2 tags on the epidemic series (years). v0.1
Input step16/honjo_tags_v0.1.jsonl (rules, all 1,072) and step16/pox_handtags_v0.1.jsonl (hand, pox words).
For each year, best evidence among its passages: A (emergency relief, date ~ outbreak) > report/statement (outbreak yes, no A/B)
> rite-implied (outbreak only implied by a rite 'because of' illness) > B-only (post-hoc relief/tax).
Years whose only epidemic-related passages are forecasts are counted separately. Output step16/honjo_series_v0.1.json"""
import json,collections
T='/mnt/project-files/terms/step16/'
R=[json.loads(l) for l in open(T+'honjo_tags_v0.1.jsonl')]
by=collections.defaultdict(list)
for r in R: by[r['year']].append(r)
rank={'A':4,'report':3,'rite_implied':2,'B_only':1}
best={};fc_only=set();vague=set()
for y,rs in by.items():
    ev=set()
    for r in rs:
        t=set(r['record_type'])
        if r['outbreak']=='yes':
            if 'A_emergency' in t: ev.add('A')
            elif 'B_posthoc' in t and not t&{'report'}: ev.add('B_only')
            else: ev.add('report')
        elif r['outbreak']=='implied': ev.add('rite_implied')
    if ev: best[y]=max(ev,key=lambda e:rank[e])
    elif any('forecast' in r['record_type'] for r in rs): fc_only.add(y)
    if ev and all(r['extent']=='realm_vague' for r in rs if r['outbreak'] in('yes','implied')): vague.add(y)
C=collections.defaultdict(lambda:collections.Counter())
for y,e in best.items(): C[y//100*100][e]+=1
for y in fc_only: C[y//100*100]['forecast_only']+=1
for y in vague: C[y//100*100]['realm_vague_only']+=1
P=[json.loads(l) for l in open(T+'pox_handtags_v0.1.jsonl')]
pc=collections.defaultdict(lambda:collections.Counter())
ob={r['year'] for r in P if r['sense'] in('pox','sore_epi') and r['outbreak'] in('y','i')}
po={r['year'] for r in P if r['sense']=='pox' and r['outbreak']=='n'}-ob
for y in ob: pc[y//100*100]['pox_outbreak_years']+=1
for y in po: pc[y//100*100]['pox_person_only_years']+=1
for r in P: pc[r['year']//100*100]['passages_'+('pox' if r['sense'] in('pox','sore_epi') else 'other_sense')]+=1
out={'by_century':{c:dict(v) for c,v in sorted(C.items())},'n_years_with_outbreak':len(best),'forecast_only_years':sorted(fc_only),
     'pox_by_century':{c:dict(v) for c,v in sorted(pc.items())}}
json.dump(out,open(T+'honjo_series_v0.1.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=0)[:2500])
