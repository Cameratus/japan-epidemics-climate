"""Rebuild reading order of Kokushi taikei OCR (NDL Lab boxes), drop running heads and
editorial headnotes (boxes entirely above the main text block), keep verbatim characters.
Output: one line per frame-column, JSONL: pid, frame, page(R/L), col, text."""
import json,sys,glob,os,collections,statistics as st
pid=sys.argv[1]; out=sys.argv[2]
files=sorted(glob.glob(f'/tmp/dl/{pid}/{pid}_*.json'))
def main_top(bs):
    ys=collections.Counter(int(b['ymin']//10)*10 for b in bs if b['ymin']>450)
    # main text top = lowest y bin that holds many column starts
    if not ys: return 0
    m=max(ys.values())
    cands=[y for y,c in ys.items() if c>=max(4,0.4*m)] or [y for y,c in ys.items() if c==m]
    return min(cands)
log=collections.Counter()
with open(out,'w') as fo:
    for f in files:
        fr=int(f.rsplit('_',1)[1][:7])
        bs=json.load(open(f))
        seen=set(); B=[]
        for b in bs:
            k=(b['contenttext'],b['xmin'],b['ymin'],b['xmax'],b['ymax'])
            if k in seen: log['dup']+=1; continue
            seen.add(k); B.append(b)
        if not B: continue
        T=main_top(B)
        main=[b for b in B if b['ymax']>T+5]; head=[b for b in B if b['ymax']<=T+5]
        log['head']+=len(head); log['main']+=len(main)
        if not main: continue
        # gutter: biggest gap in x between 35% and 65% of width
        W=max(b['xmax'] for b in B)
        xs=sorted((b['xmin'],b['xmax']) for b in main)
        gut=None;best=0;reach=xs[0][1]
        for a,c in xs[1:]:
            if a>reach and 0.3*W<a<0.7*W and a-reach>best: best=a-reach; gut=(reach+a)/2
            reach=max(reach,c)
        pages=[('R',[b for b in main if gut is None or b['xmin']>=gut]),('L',[b for b in main if gut is not None and b['xmin']<gut])]
        for pg,pb in pages:
            pb=sorted(pb,key=lambda b:-(b['xmin']+b['xmax'])/2)
            cols=[]
            for b in pb:
                for c in cols:
                    ov=min(c['x1'],b['xmax'])-max(c['x0'],b['xmin'])
                    if ov>0.5*min(c['x1']-c['x0'],b['xmax']-b['xmin']):
                        c['b'].append(b); break
                else: cols.append({'x0':b['xmin'],'x1':b['xmax'],'b':[b]})
            cols.sort(key=lambda c:-(c['x0']+c['x1'])/2)
            for i,c in enumerate(cols):
                bb=sorted(c['b'],key=lambda b:(round(b['ymin']/20),-b['xmin']))
                fo.write(json.dumps({'pid':pid,'frame':fr,'page':pg,'col':i,'top':T,'text':''.join(b['contenttext'] for b in bb)},ensure_ascii=False)+'\n')
print(pid,dict(log),file=sys.stderr)
