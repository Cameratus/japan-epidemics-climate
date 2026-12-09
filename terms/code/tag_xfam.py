"""Cross-family re-tagging of the same 1,072 chronicle disease passages (Kuba Sypiański's suggestion, 2026-12-09).
Same prompt JP-EPI-TAG v0.1, same passage windows and grounding check as tag_llm.py; temperature 0; reasoning off
where the provider allows. Output step14/tags_<slug>.jsonl. Resumable.
Usage: PILOT_BUDGET_USD=<cap> python3 -I tag_xfam.py <openrouter-model-id> [limit]   v0.1"""
import json,os,sys,re,concurrent.futures as cf
sys.path.insert(0,'/mnt/project-files/terms/code')
sys.path.insert(0,'/mnt/project-files/pilot/code')
from orclient import chat,spent,BUDGET_USD
P='/mnt/project-files/terms/'
MODEL=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else None
PROMPT_ID='JP-EPI-TAG v0.1'; PROMPT=open(P+'prompts/JP-EPI-TAG_v0.1.md').read()
slug=re.sub(r'[^a-z0-9]+','_',MODEL.lower()).strip('_')
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
H=[h for h in H if h['disease_terms']]
if lim: H=H[:lim]
out=P+f'step14/tags_{slug}.jsonl'
done=set()
if os.path.exists(out): done={json.loads(l)['eid'] for l in open(out) if json.loads(l)['parse_ok']}
def window(h):   # identical to tag_llm.py v0.1
    t=h['text']
    if len(t)<=1400: return t
    pos=[m.start() for w in h['disease_terms'] for m in re.finditer(re.escape(w),t)]
    a,b=max(0,min(pos)-500),min(len(t),max(pos)+500); return t[a:b]
def ground(rec,txt):
    bad=[]
    for k,v in rec.items():
        if k.endswith('evidence') and v and (not isinstance(v,str) or v not in txt): bad.append(k)
    for w in rec.get('disease_words') or []:
        if not isinstance(w,str) or w not in txt: bad.append('disease_words:'+str(w))
    return bad
def one(h):
    txt=window(h)
    msg=f"{PROMPT}\n\nSOURCE: {h['source']} ({h['source_rom']})\nYEAR ASSIGNED BY OUR DATING: {h['year']}\nHIT WORDS: {' '.join(h['disease_terms'])}\nPASSAGE:\n{txt}"
    s,raw=chat(MODEL,[{'role':'user','content':msg}],temperature=0,max_tokens=3000,tag=f"XFAM:{slug}:{h['eid']}",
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
