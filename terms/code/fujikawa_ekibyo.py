"""Fujikawa 1912 vol.1 (NDL 833367), 疫病 > 年表 (frames 19-35 = to c.1467+): split the OCR text
into year rows at headings of the form  <reign/era>N年(紀元)NNNN年 ; CE = koki - 660.
Verbatim text kept; koki digits read from OCR (〇一二...九), no repair. v0.1"""
import re,json,sys
unz,out=sys.argv[1],sys.argv[2]
D={c:i for i,c in enumerate('〇一二三四五六七八九')}
S='';pos=[]
for f in range(19,37):
    t=open(f'{unz}/833367_{f:07d}.txt').read()
    S+=t; pos+=[f]*len(t)
H=re.compile(r'([^\s。、()（）]{1,10}?[元一二三四五六七八九十]+年)[(（]?[紀和記][元无][)）]?([〇一二三四五六七八九]{4})年')
ms=list(H.finditer(S))
rows=[]
for i,m in enumerate(ms):
    end=ms[i+1].start() if i+1<len(ms) else len(S)
    koki=int(''.join(str(D[c]) for c in m.group(2)))
    rows.append({'row':i,'frame':pos[m.start()],'era_verbatim':m.group(1),'koki_verbatim':m.group(2),'ce':koki-660,'text':S[m.start():end]})
# monotonic check
for a,b in zip(rows,rows[1:]):
    if b['ce']<a['ce']: b.setdefault('flags',[]).append(f"non-monotonic after {a['ce']}")
with open(out,'w') as fo:
    for r in rows: fo.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),'rows; range',rows[0]['ce'],rows[-1]['ce'],'non-monotonic',sum('flags' in r for r in rows))
