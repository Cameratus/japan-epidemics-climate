"""Second OCR pass on pox lines (step18): NDL vs PaddleOCR vs Qwen-VL. v0.1 2026-12-10
Same normalisation as step15 (CJK ideographs only, no glyph normalisation). Focus: pox/fever glyphs.
'Consensus' = Paddle and Qwen agree on a term count; NDL is flagged where it differs from that consensus.
Output step18/ocr2_compare_v0.1.json"""
import json,re,collections,itertools,sys
S='/mnt/project-files/terms/step18/'
P=json.load(open(S+'pick_v0.1.json'))
NDL={f"{o['pid']}_{o['frame']}_{o['lines'][i]['id']}":o['lines'][i]['contenttext'] for o in P for i in o['targets']}
EID={f"{o['pid']}_{o['frame']}_{o['lines'][i]['id']}":o['eids'] for o in P for i in o['targets']}
W={'NDL':NDL,'Paddle':json.load(open(S+'ocr_paddle_v0.2.json')),'Qwen-VL':json.load(open(S+'ocr_vis_qwen_qwen3_7_plus_v0.1.json'))}
cjk=re.compile(r'[㐀-䶿一-鿿豈-﫿〓]')
norm=lambda s:''.join(cjk.findall(s or ''))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
TERMS=['疱瘡','皰瘡','赤斑瘡','赤班瘡','豌豆瘡','裳瘡','疫瘡','瘡病','瘧病','瘧','瘡','疱','皰','斑','班','痘','疫']
rows=[];tot={w:collections.Counter() for w in W};ndl_err=collections.Counter();ndl_err_keys=collections.defaultdict(list)
for k in sorted(NDL):
    n={w:norm(W[w].get(k)) for w in W}
    r={'key':k,'eids':EID[k],**{f'txt_{w}':n[w] for w in W}}
    for a,b in itertools.combinations(W,2): r[f'cer_{a}_{b}']=round(lev(n[a],n[b])/max(1,len(n[a]),len(n[b])),3)
    r['terms']={t:{w:n[w].count(t) for w in W} for t in TERMS}
    for t in TERMS:
        for w in W: tot[w][t]+=r['terms'][t][w]
        c=r['terms'][t]
        if c['Paddle']==c['Qwen-VL'] and c['NDL']!=c['Paddle']:
            ndl_err[t]+=1; ndl_err_keys[t].append(k)
    rows.append(r)
summ={'n_lines':len(rows),'term_totals':{w:dict(tot[w]) for w in W},'ndl_differs_from_consensus_lines':dict(ndl_err)}
for a,b in itertools.combinations(W,2):
    v=sorted(r[f'cer_{a}_{b}'] for r in rows); summ[f'median_cer_{a}_vs_{b}']=v[len(v)//2]
# 瘡病 in NDL: what do witnesses read?
sb=[r for r in rows if '瘡病' in r['txt_NDL']]
summ['NDL_瘡病_lines']=len(sb)
summ['NDL_瘡病_witness_reads_瘧病']={w:sum('瘧病' in r[f'txt_{w}'] for r in sb) for w in ['Paddle','Qwen-VL']}
summ['NDL_瘡病_both_witnesses_瘧']=sum(('瘧' in r['txt_Paddle']) and ('瘧' in r['txt_Qwen-VL']) for r in sb)
json.dump({'summary':summ,'rows':rows,'ndl_err_keys':ndl_err_keys},open(S+'ocr2_compare_v0.1.json','w'),ensure_ascii=False,indent=1)
print(json.dumps(summ,ensure_ascii=False,indent=1))
