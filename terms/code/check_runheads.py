"""Agreement of entries2 years with per-frame running-head years (independent check)."""
import json,sys
for pid in sys.argv[1:]:
    rh={int(k):v for k,v in json.load(open(f'/tmp/rh_{pid}.json')).items()}
    n=ok=near=0
    for l in open(f'/mnt/project-files/terms/step2/entries_{pid}.jsonl'):
        e=json.loads(l); r=rh.get(e['frame'])
        if r is None or e['year'] is None: continue
        n+=1; ok+= e['year']==r; near+= abs(e['year']-r)<=1
    print(pid,'entries with runhead',n,'exact',round(ok/n,3),'within1',round(near/n,3))
