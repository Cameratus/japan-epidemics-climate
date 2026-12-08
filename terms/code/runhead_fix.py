"""Dating v0.3 for post-1036 volumes: entries2 (DP) year checked against the page running head.
If |DP - runhead| <= 1 keep DP; else take runhead year (dating='runhead', year_sure=False).
Frames without a running head: take the nearest headed frames; if both sides agree, use that year
when DP disagrees by >1. Original DP year kept in year_e2."""
import json,sys,bisect
pid=sys.argv[1]
rh={int(k):v for k,v in json.load(open(f'/tmp/rh_{pid}.json')).items()}
ks=sorted(rh)
def ref(f):
    if f in rh: return rh[f]
    i=bisect.bisect_left(ks,f)
    if 0<i<len(ks) and rh[ks[i-1]]<=rh[ks[i]]<=rh[ks[i-1]]+1: return rh[ks[i-1]]
    return None
p=f'/mnt/project-files/terms/step2/entries_{pid}.jsonl'
E=[json.loads(l) for l in open(p)]; ch=0
for e in E:
    e['year_e2']=e['year']; r=ref(e['frame'])
    if r is not None and (e['year'] is None or abs(e['year']-r)>1):
        e['year']=r; e['year_hi']=r+1; e['year_sure']=False; e['dating']='runhead v0.3'; ch+=1
with open(p,'w') as fo:
    for e in E: fo.write(json.dumps(e,ensure_ascii=False)+'\n')
print(pid,'entries',len(E),'changed to runhead',ch)
