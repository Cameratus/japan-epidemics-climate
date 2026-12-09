"""Merge Claude's close reading of the 242 pox-word passages (step16/pox_hand_batch1-4.txt, read 2026-12-09 in the
working session from the KWIC windows of step16/pox_kwic_v0.1.jsonl) into step16/pox_handtags_v0.1.jsonl, and summarise. v0.1
Fields: outbreak y/i/n/u; record types A(Honjō A) B(Honjō B) R(rite/cancellation/era change) F(forecast) Rep(report) P(persons) N(not illness);
extent pl/cap/realm/pers/unc; sense pox | sore | sore_epi | ocr_瘧 | amb | wound | metaphor | ocr.
Year fixes for Ruijū kokushi copies whose layer-1 year is wrong (topical book): set from the parallel Shoku Nihongi/Montoku jitsuroku entry."""
import json,collections
T='/mnt/project-files/terms/step16/'
K=[json.loads(l) for l in open(T+'pox_kwic_v0.1.jsonl')]
rows=[]
for b in range(1,5):
    for l in open(T+f'pox_hand_batch{b}.txt'):
        i,ob,ty,ext,sense,note=l.rstrip('\n').split('|',5); rows.append((int(i),ob,ty.split(','),ext,sense,note))
assert [r[0] for r in rows]==list(range(len(K)))
FIX={231:735,232:735,233:736,234:737,235:737,236:790,237:853,238:853,239:853}
out=[]
for (i,ob,ty,ext,sense,note),k in zip(rows,K):
    y=FIX.get(i,k['year'])
    out.append({'eid':k['eid'],'year':y,'year_layer1':k['year'],'source':k['source'],'terms':k['terms'],'outbreak':ob,'record_type':ty,
                'extent':ext,'sense':sense,'note_en':note,'reader':'Claude Opus 5.5 (session, 2026-12-09)','scheme':'JP-EPI-TAG v0.2'})
with open(T+'pox_handtags_v0.1.jsonl','w') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
S={'n':len(out),'sense':collections.Counter(r['sense'] for r in out),'outbreak':collections.Counter(r['outbreak'] for r in out)}
# 瘡病 readings
sb=[r for r in out if '瘡病' in r['terms']]
S['瘡病_sense']=collections.Counter(r['sense'] for r in sb)
pox=[r for r in out if r['sense'] in('pox','sore_epi')]
S['pox_outbreak_years']=sorted({r['year'] for r in pox if r['outbreak'] in('y','i')})
S['pox_person_only_years']=sorted({r['year'] for r in pox if r['outbreak']=='n'}-set(S['pox_outbreak_years']))
cen=collections.defaultdict(lambda:collections.Counter())
for r in out: cen[r['year']//100*100][r['sense']]+=1
S['sense_by_century']={c:dict(v) for c,v in sorted(cen.items())}
json.dump(S,open(T+'pox_hand_summary_v0.1.json','w'),ensure_ascii=False,indent=1,default=dict)
print(json.dumps(S,ensure_ascii=False,default=dict))
