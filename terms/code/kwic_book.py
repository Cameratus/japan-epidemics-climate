"""KWIC for disease/mortality terms in one NDL Lab book (frame text = boxes in OCR reading order).
Usage: python3 -I kwic_book.py PID fr_from fr_to out.jsonl   v0.1"""
import json,re,sys
sys.path.insert(0,'/mnt/project-files/terms/code')
from eras import ERAS
pid,a,b,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
L=[json.loads(l) for l in open(f'/tmp/dl/{pid}/{pid}.jsonl')]
TERMS=['疫','疾疫','疫癘','疱瘡','皰瘡','炮瘡','砲瘡','赤斑瘡','赤班瘡','赤疱瘡','咳病','咳逆','三日病','天下病','世間病','流病','病患','疾病','痘','麻疹','頓死','暴死','死者','死骸','病死','もがさ','いもがさ','あかもがさ','しはぶき']
ERA_RE='('+'|'.join(e for e,_ in ERAS)+')([元一二三四五六七八九十廿卅]+)年'
rows=[]
for fr in range(a,b+1):
    t=''.join(x['contenttext'] for x in L[fr])
    for m in re.finditer('|'.join(sorted(TERMS,key=len,reverse=True)),t):
        i=m.start(); pre=t[max(0,i-300):i]
        eras=list(re.finditer(ERA_RE,pre))
        rows.append({'pid':pid,'frame':fr,'term':m.group(),'era_before':eras[-1].group() if eras else None,
                     'excerpt':t[max(0,i-60):i+60]})
with open(out,'w') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),'hits')
