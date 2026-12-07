"""Spine = one chronicle per period, so periods are not double-counted (v0.1, Claude):
698-887 Rikkokushi (991092/991093/991094, dating entries.py v0.1); 888-1036 Nihon kiryaku 後篇 (991095 fr395-602,
entries2.py v0.2); 1037-1259 Hyakurenshō (991104 fr7-180, entries2.py v0.2)."""
import json
P='/mnt/project-files/terms/step2/'
SPINE=[('991092',698,791),('991093',792,857),('991094',858,887),('991095b',888,1036),('991104',1037,1259)]
def load():
    out=[]
    for f,a,b in SPINE:
        for l in open(P+f'entries_{f}.jsonl'):
            e=json.loads(l)
            if e['year'] and a<=e['year']<=b: e['spine']=f; out.append(e)
    return out
