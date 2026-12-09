"""Pack the target-line crops of step15/pick_v0.1.json into 1260x940 tiles (browser zoom cap ~1269x952) (native NDL pixels, scaled only if a line
is taller than 900 px) for capture via the built-in browser on Adam's Mac (dl.ndl.go.jp blocked in the cloud). v0.1
Output step15/layout_v0.1.json: tiles -> list of {key,pid,frame,box(native, padded),dst[x,y,w,h]}"""
import json
P=json.load(open('/mnt/project-files/terms/step15/pick_v0.1.json'))
TW,TH,PAD,GAP,MAXH=1260,940,10,16,900
items=[]
for o in P:
    for i in o['targets']:
        b=o['lines'][i]
        x0,y0,x1,y1=b['xmin']-PAD,b['ymin']-PAD,b['xmax']+PAD,b['ymax']+PAD
        w,h=x1-x0,y1-y0; s=min(1,MAXH/h)
        items.append({'key':f"{o['pid']}_{o['frame']}_{b['id']}",'pid':o['pid'],'frame':o['frame'],'line_id':b['id'],
                      'ndl_text':b['contenttext'],'box':[x0,y0,w,h],'scale':round(s,4),'dw':round(w*s),'dh':round(h*s)})
items.sort(key=lambda it:-it["dh"])
tiles=[];cur=[];x=GAP;y=GAP;rowh=0
for it in items:
    if x+it['dw']+GAP>TW: x=GAP; y+=rowh+GAP; rowh=0
    if y+it['dh']+GAP>TH:
        if cur: tiles.append(cur)
        cur=[]; x=GAP; y=GAP; rowh=0
    it['dst']=[x,y,it['dw'],it['dh']]; cur.append(it); x+=it['dw']+GAP; rowh=max(rowh,it['dh'])
tiles.append(cur)
json.dump(tiles,open('/mnt/project-files/terms/step15/layout_v0.1.json','w'),ensure_ascii=False)
print('lines',len(items),'tiles',len(tiles),[len(t) for t in tiles])
