"""v0.2 tagging (prompt JP-EPI-TAG v0.2 with Honjō categories), adapted from tag_xfam.py v0.1. Checks the real key balance every 25 calls and stops below MIN_REMAINING (default 2 USD).
Cross-family re-tagging of the same 1,072 chronicle disease passages (Kuba Sypiański's suggestion, 2026-12-09).
Same prompt JP-EPI-TAG v0.2, same passage windows and grounding check as tag_llm.py; temperature 0; reasoning off
where the provider allows. Output step17/tags_v02_<slug>.jsonl. Resumable.
Usage: PILOT_BUDGET_USD=<cap> python3 -I tag_xfam.py <openrouter-model-id> [limit]   v0.1"""
import json,os,sys,re,concurrent.futures as cf
sys.path.insert(0,'/mnt/project-files/terms/code')
sys.path.insert(0,'/mnt/project-files/pilot/code')
from orclient import chat,spent,BUDGET_USD
P='/mnt/project-files/terms/'
MODEL=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else None
PROMPT_ID='JP-EPI-TAG v0.2'; PROMPT=open(P+'prompts/JP-EPI-TAG_v0.2.txt').read()
slug=re.sub(r'[^a-z0-9]+','_',MODEL.lower()).strip('_')
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
H=[h for h in H if h['disease_terms']]
if lim: H=H[:lim]
out=P+f'step17/tags_v02_{slug}.jsonl'
done=set()
if os.path.exists(out): done={json.loads(l)['eid'] for l in open(out) if json.loads(l)['parse_ok']}
def window(h):   # identical to tag_llm.py v0.1
    t=h['text']
    if len(t)<=1400: return t
    pos=[m.start() for w in h['disease_terms'] for m in re.finditer(re.escape(w),t)]
    a,b=max(0,min(pos)-500),min(len(t),max(pos)+500); return t[a:b]
import urllib.request,threading
_lock=threading.Lock(); _n=[0]; STOP=[False]
def remaining():
    k=[l.split('=',1)[1].strip() for l in open(os.path.expanduser('~/.env')) if l.startswith('OPENROUTER_API_KEY=')][0]
    r=urllib.request.Request('https://openrouter.ai/api/v1/key',headers={'Authorization':'Bearer '+k})
    return json.load(urllib.request.urlopen(r,timeout=30))['data']['limit_remaining']
MIN=float(os.environ.get('MIN_REMAINING','2'))
def ground(rec,txt):
    bad=[]
    for k,v in rec.items():
        if (k.endswith('evidence') or k in('who_fell_ill','symptoms','popular_name')) and v and (not isinstance(v,str) or v not in txt): bad.append(k)
    for w in rec.get('disease_words') or []:
        if not isinstance(w,str) or w not in txt: bad.append('disease_words:'+str(w))
    return bad
def one(h):
    with _lock:
        _n[0]+=1
        if _n[0]%25==0:
            rem=remaining(); print('remaining',round(rem,3),flush=True)
            if rem<MIN: STOP[0]=True
    if STOP[0]: raise RuntimeError('stopped: key balance below MIN_REMAINING')
    txt=window(h)
    msg=f"{PROMPT}\n\nSOURCE: {h['source']} ({h['source_rom']})\nYEAR ASSIGNED BY OUR DATING: {h['year']}\nHIT WORDS: {' '.join(h['disease_terms'])}\nPASSAGE:\n{txt}"
    s,raw=chat(MODEL,[{'role':'user','content':msg}],temperature=0,max_tokens=2500,tag=f"XFAM:{slug}:{h['eid']}",
               reasoning_effort=os.environ.get('REASONING') or None)
    s=s or ''
    m=re.search(r'\{.*\}',s,re.S)
    try: rec=json.loads(m.group()) if m else None
    except Exception: rec=None
    if rec is not None and not isinstance(rec,dict): rec=None
    r={'eid':h['eid'],'year':h['year'],'source':h['source'],'run':slug,'model':MODEL,'prompt':PROMPT_ID,'temperature':0,
       'passage_len':len(txt),'tags':rec,'parse_ok':rec is not None,'usage':raw.get('usage',{})}
    r['grounding_issues']=ground(rec,txt) if rec else ['parse']
    return r
todo=[h for h in H if h['eid'] not in done]
print(MODEL,'todo',len(todo),'budget',BUDGET_USD,'spent',round(spent(),3),flush=True)
with open(out,'a') as f, cf.ThreadPoolExecutor(int(os.environ.get('THREADS','10'))) as ex:
    def safe(h):
        try: return one(h)
        except Exception as e: return {'eid':h['eid'],'year':h['year'],'source':h['source'],'run':slug,'model':MODEL,'error':str(e)[:200],'parse_ok':False,'tags':None,'grounding_issues':['error']}
    for r in ex.map(safe,todo):
        f.write(json.dumps(r,ensure_ascii=False)+'\n'); f.flush()
print('done; spent',round(spent(),3))
