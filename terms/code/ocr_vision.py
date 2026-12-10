"""Second OCR witness 2: a vision LLM (via OpenRouter) reads each line strip. Prompt JP-OCR-VIS v0.1, temperature 0. v0.1
Usage: PILOT_BUDGET_USD=<cap> python3 -I ocr_vision.py <model> ; output step15/ocr_vis_<slug>_v0.1.json"""
import json,glob,os,sys,re,base64,concurrent.futures as cf
sys.path.insert(0,'/mnt/project-files/pilot/code')
from orclient import chat
S=os.environ.get('OCR_DIR','/mnt/project-files/terms/step15/'); MODEL=sys.argv[1]; slug=re.sub(r'[^a-z0-9]+','_',MODEL.lower()).strip('_')
PROMPT=open('/mnt/project-files/terms/prompts/JP-OCR-VIS_v0.1.md').read()
out_f=S+f'ocr_vis_{slug}_v0.1.json'; out=json.load(open(out_f)) if os.path.exists(out_f) else {}
def one(f):
    k=os.path.basename(f)[:-4]
    b64=base64.b64encode(open(f,'rb').read()).decode()
    s,raw=chat(MODEL,[{'role':'user','content':[{'type':'text','text':PROMPT},{'type':'image_url','image_url':{'url':'data:image/png;base64,'+b64}}]}],
               temperature=0,max_tokens=2000,tag=f'OCRVIS:{slug}:{k}',reasoning_effort=os.environ.get('REASONING') or None)
    return k,(s or '').strip()
todo=[f for f in sorted(glob.glob(S+'lines/*.png')) if os.path.basename(f)[:-4] not in out]
with cf.ThreadPoolExecutor(12) as ex:
    for k,s in ex.map(lambda f: (lambda: one(f))() ,todo): out[k]=s
json.dump(out,open(out_f,'w'),ensure_ascii=False,indent=0); print(MODEL,len(out))
