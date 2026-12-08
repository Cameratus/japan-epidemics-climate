"""Scan per-frame running heads (first ~40 chars of a frame stream) for ERA N年 to get frame->year map.
Used only to choose frame/year ranges for entries2 and to cross-check its dating."""
import json,re,sys,collections
sys.path.insert(0,'/home/user/tc')
from eras import ERAS,kan2int
pid=sys.argv[1]
ERA_RE='|'.join(e for e,_ in ERAS); N='[元一二三四五六七八九十廿卅]{1,3}'
rx=re.compile('('+ERA_RE+')('+N+')年')
fr=collections.defaultdict(str)
for l in open(f'/mnt/project-files/terms/step2/cols_{pid}.jsonl'):
    c=json.loads(l); fr[c['frame']]+=c['text']
out={}
for f in sorted(fr):
    m=rx.search(fr[f][:40])
    if m:
        y0=[y for e,y in ERAS if re.fullmatch(e,m.group(1))][0]; out[f]=y0+kan2int(m.group(2))-1
print(json.dumps(out))
