"""Second OCR pass focused on pox passages (step18). v0.1 2026-12-10
For each of the 242 hand-tagged pox passages (step16) take its NDL frame (step7/term_hits) and the next frame,
and pick every OCR line holding a pox/eruption/fever glyph, so the scan can be re-read by PaddleOCR + Qwen-VL.
Writes step18/pick_v0.1.json (same shape as step15) and step18/layout_v0.1.json (1260x940 tiles)."""
import json,collections
B='/mnt/project-files/terms/'
GLY=['瘡','疱','皰','痘','斑','班','瘧','豌','裳','もがさ','モガサ','赤']
def lines(pid,fr):
    try: L=json.load(open(f'/tmp/ndl/{pid}/{pid}_{fr:07d}.json'))
    except FileNotFoundError: return []
    seen=set(); out=[]
    for b in L:
        k=(b['contenttext'],b['xmin'],b['ymin'],b['xmax'],b['ymax'])
        if k in seen: continue
        seen.add(k); out.append(b)
    return out
hits={}
for l in open(B+'step7/term_hits.jsonl'):
    h=json.loads(l); hits[h['eid']]=h
hand=[json.loads(l) for l in open(B+'step16/pox_handtags_v0.1.jsonl')]
fr=collections.defaultdict(set); miss=[]
for r in hand:
    h=hits.get(r['eid'])
    if not h: miss.append(r['eid']); continue
    for f in (h['frame'],h['frame']+1): fr[(h['pid'][:6],f)].add(r['eid'])
out=[]
for (pid,f),eids in sorted(fr.items()):
    L=lines(pid,f)
    tgt=[i for i,b in enumerate(L) if any(g in b['contenttext'] for g in GLY)]
    if tgt: out.append({'pid':pid,'frame':f,'eids':sorted(eids),'n_lines':len(L),'targets':tgt,'lines':L})
json.dump(out,open(B+'step18/pick_v0.1.json','w'),ensure_ascii=False)
print('missing eids',len(miss),miss[:10]); print('frames',len(out),'target lines',sum(len(o['targets']) for o in out))
# layout
TW,TH,PAD,GAP,MAXH=1260,940,10,16,900
items=[]
for o in out:
    for i in o['targets']:
        b=o['lines'][i]; x0,y0,x1,y1=b['xmin']-PAD,b['ymin']-PAD,b['xmax']+PAD,b['ymax']+PAD
        w,h=x1-x0,y1-y0; s=min(1,MAXH/h)
        items.append({'key':f"{o['pid']}_{o['frame']}_{b['id']}",'pid':o['pid'],'frame':o['frame'],'line_id':b['id'],
          'ndl_text':b['contenttext'],'box':[x0,y0,w,h],'scale':round(s,4),'dw':round(w*s),'dh':round(h*s)})
items.sort(key=lambda it:-it['dh'])
tiles=[];cur=[];x=GAP;y=GAP;rowh=0
for it in items:
    if x+it['dw']+GAP>TW: x=GAP; y+=rowh+GAP; rowh=0
    if y+it['dh']+GAP>TH:
        if cur: tiles.append(cur)
        cur=[]; x=GAP; y=GAP; rowh=0
    it['dst']=[x,y,it['dw'],it['dh']]; cur.append(it); x+=it['dw']+GAP; rowh=max(rowh,it['dh'])
if cur: tiles.append(cur)
json.dump(tiles,open(B+'step18/layout_v0.1.json','w'),ensure_ascii=False)
print('lines',len(items),'tiles',len(tiles),'frames needed',len({(i['pid'],i['frame']) for i in items}))
