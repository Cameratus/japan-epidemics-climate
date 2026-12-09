"""LLM tagging of chronicle disease hits (step7/term_hits.jsonl, disease_terms non-empty). Prompt JP-EPI-TAG v0.1.
Two runs (A: temperature 0, B: temperature 0.7); grounding check of every *_evidence string. Resumable.
Usage: PILOT_BUDGET_USD=<cap> python3 -I tag_llm.py A|B [limit]   v0.1"""
import json,os,sys,re,concurrent.futures as cf
sys.path.insert(0,'/mnt/project-files/pilot/code')
from orclient import chat,spent,BUDGET_USD
P='/mnt/project-files/terms/'
MODEL='anthropic/claude-haiku-5.5'; PROMPT_ID='JP-EPI-TAG v0.1'
PROMPT=open(P+'prompts/JP-EPI-TAG_v0.1.md').read()
run=sys.argv[1]; lim=int(sys.argv[2]) if len(sys.argv)>2 else None
TEMP={'A':0,'B':0.7}[run]
H=[json.loads(l) for l in open(P+'step7/term_hits.jsonl')]
H=[h for h in H if h['disease_terms']]
if lim: H=H[:lim]
out=P+f'step10/tags_run{run}.jsonl'
done=set()
if os.path.exists(out): done={json.loads(l)['eid'] for l in open(out) if json.loads(l)['parse_ok']}
def window(h):
    t=h['text']
    if len(t)<=1400: return t
    pos=[m.start() for w in h['disease_terms'] for m in re.finditer(re.escape(w),t)]
    a,b=max(0,min(pos)-500),min(len(t),max(pos)+500); return t[a:b]
def ground(rec,txt):
    bad=[]
    for k,v in rec.items():
        if k.endswith('evidence') and v and v not in txt: bad.append(k)
    for w in rec.get('disease_words') or []:
        if w not in txt: bad.append('disease_words:'+w)
    return bad
def one(h):
    txt=window(h)
    msg=f"{PROMPT}\n\nSOURCE: {h['source']} ({h['source_rom']})\nYEAR ASSIGNED BY OUR DATING: {h['year']}\nHIT WORDS: {' '.join(h['disease_terms'])}\nPASSAGE:\n{txt}"
    s,raw=chat(MODEL,[{'role':'user','content':msg}],temperature=TEMP,max_tokens=2500,tag=f"TAG{run}:{h['eid']}")
    s=s or ''
    m=re.search(r'\{.*\}',s,re.S)
    try: rec=json.loads(m.group()) if m else None
    except Exception: rec=None
    r={'eid':h['eid'],'year':h['year'],'source':h['source'],'run':run,'model':MODEL,'prompt':PROMPT_ID,'temperature':TEMP,
       'passage_len':len(txt),'tags':rec,'parse_ok':rec is not None}
    r['grounding_issues']=ground(rec,txt) if rec else ['parse']
    return r
todo=[h for h in H if h['eid'] not in done]
print('todo',len(todo),'budget',BUDGET_USD,'spent',round(spent(),3),flush=True)
with open(out,'a') as f, cf.ThreadPoolExecutor(10) as ex:
    def safe(h):
        try: return one(h)
        except Exception as e: return {'eid':h['eid'],'year':h['year'],'source':h['source'],'run':run,'error':str(e)[:200],'parse_ok':False,'tags':None,'grounding_issues':['error']}
    for r in ex.map(safe,todo):
        f.write(json.dumps(r,ensure_ascii=False)+'\n'); f.flush()
print('done; spent',round(spent(),3))
