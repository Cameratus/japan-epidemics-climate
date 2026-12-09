"""Key-term and era-header audit of NDL OCR against two independent witnesses (Paddle v0.2, Qwen-VL). v0.1
Reference = agreement of Paddle and Qwen-VL (both independent of NDL). Lines where NDL differs from that reference,
or where the reference itself is split, are listed for visual adjudication. Tesseract scored against the same reference.
Output step15/keyterms_v0.1.json"""
import json,collections
S='/mnt/project-files/terms/step15/'
d=json.load(open(S+'ocr_compare_v0.1.json'))
TERMS=['疫','瘡','疾','咳','痢']
out={'flags':[],'per_witness':{}}
stat=collections.defaultdict(lambda:collections.Counter())
for r in d['rows']:
    for t in TERMS:
        c=r[f'term_{t}']; ref=c['Paddle'] if c['Paddle']==c['Qwen-VL'] else None
        if ref is None:
            out['flags'].append({'key':r['key'],'what':t,'counts':c,'type':'reference split'}); continue
        for w in ['NDL','Tesseract']:
            stat[w]['ref_occ_'+t]+=ref; stat[w]['hit_'+t]+=min(ref,c[w]); stat[w]['extra_'+t]+=max(0,c[w]-ref)
        if c['NDL']!=ref: out['flags'].append({'key':r['key'],'what':t,'counts':c,'type':'NDL differs from Paddle=Qwen'})
    e=r['era']; ref=e['Paddle'] if e['Paddle']==e['Qwen-VL'] else None
    if ref is None: out['flags'].append({'key':r['key'],'what':'era','counts':e,'type':'reference split'})
    else:
        for w in ['NDL','Tesseract']:
            stat[w]['ref_era']+=len(ref); stat[w]['hit_era']+=len(set(ref)&set(e[w]))
        if e['NDL']!=ref: out['flags'].append({'key':r['key'],'what':'era','counts':e,'type':'NDL differs from Paddle=Qwen'})
out['per_witness']={w:dict(v) for w,v in stat.items()}
json.dump(out,open(S+'keyterms_v0.1.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(out['per_witness'],ensure_ascii=False))
rows={r['key']:r for r in d['rows']}
for f in out['flags']:
    r=rows[f['key']]; print('\n',f['key'],f['what'],f['type'],f['counts'])
    for w in ['NDL','Paddle','Qwen-VL']: print('   ',w,r['txt_'+w])
