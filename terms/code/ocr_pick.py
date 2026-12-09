"""Pick ~20 NDL frames for the second-OCR-witness test and the target lines on each. v0.1
Known-error frames (Honjo table known_issue_checked) + frames rich in key disease terms / era headers, one per chronicle.
Reads NDL Lab fulltext JSON (line boxes) from /tmp/ndl/<pid>/<pid>_<frame:07d>.json. Output step15/pick_v0.1.json"""
import json,re,collections,sys
KEY=['疫','疱瘡','皰瘡','赤斑瘡','赤班瘡','豌豆瘡','裳瘡','疾疫','疫癘','咳','痢']
ERA=re.compile(r'(天平|延暦|天暦|天徳|応和|應和|長久|天承|長承|嘉禄|寛喜|貞観|承和|延喜|永観|正暦|長徳|治承|元年|二年|三年|四年|五年|六年|七年|八年|九年|十年)')
KNOWN=[('950692',547),('950692',549),('991095',444),('991096',373),('991096',404),('991104',22),('991104',47),('991111',432)]
def lines(pid,fr):
    try: L=json.load(open(f'/tmp/ndl/{pid}/{pid}_{fr:07d}.json'))
    except FileNotFoundError: return []
    seen=set(); out=[]
    for b in L:   # NDL JSON contains exact duplicate boxes
        k=(b['contenttext'],b['xmin'],b['ymin'],b['xmax'],b['ymax'])
        if k in seen: continue
        seen.add(k); out.append(b)
    return out
def score(L):
    t=''.join(b['contenttext'] for b in L)
    return sum(t.count(k) for k in KEY)
# frames used by the 1,072 tagged passages
H=[json.loads(l) for l in open('/mnt/project-files/terms/step7/term_hits.jsonl')]
fr_by_pid=collections.defaultdict(set)
for h in H:
    if h['disease_terms']: fr_by_pid[h['pid'][:6]].add(h['frame'])
pick=list(KNOWN)
for pid in sorted(fr_by_pid):
    if pid in {'950692','991095','991096','991104','991111'} and pid!='991096': continue
    best=max(fr_by_pid[pid],key=lambda f:score(lines(pid,f)))
    if (pid,best) not in pick: pick.append((pid,best))
# two extra frames with pox words
for pid in sorted(fr_by_pid):
    for f in sorted(fr_by_pid[pid]):
        t=''.join(b['contenttext'] for b in lines(pid,f))
        if any(k in t for k in ['疱瘡','皰瘡','赤斑瘡','赤班瘡']) and (pid,f) not in pick and len(pick)<20: pick.append((pid,f))
out=[]
for pid,f in pick:
    L=lines(pid,f)
    tgt=[i for i,b in enumerate(L) if any(k in b['contenttext'] for k in KEY) or ERA.search(b['contenttext'])]
    out.append({'pid':pid,'frame':f,'n_lines':len(L),'targets':tgt,'lines':L})
json.dump(out,open('/mnt/project-files/terms/step15/pick_v0.1.json','w'),ensure_ascii=False)
for o in out: print(o['pid'],o['frame'],o['n_lines'],'targets',len(o['targets']))
print('frames',len(out),'target lines',sum(len(o['targets']) for o in out))
