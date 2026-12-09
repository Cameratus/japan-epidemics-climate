"""Compare NDL OCR with three second witnesses on 209 target lines (step15). v0.1
Normalisation: keep CJK ideographs only (drops kana, kunten, punctuation, ASCII); no glyph normalisation.
Metrics: character error rate (CER, Levenshtein/len) between witnesses; key-term presence per witness;
era-header string (era + number + 年) per witness. Output step15/ocr_compare_v0.1.json + .csv"""
import json,re,csv,collections,itertools
S='/mnt/project-files/terms/step15/'
P=json.load(open(S+'pick_v0.1.json'))
NDL={f"{o['pid']}_{o['frame']}_{b['id']}":b['contenttext'] for o in P for b in o['lines']}
W={'NDL':NDL,'Paddle':json.load(open(S+'ocr_paddle_v0.2.json')),'Tesseract':json.load(open(S+'ocr_tess_v0.2.json')),
   'Qwen-VL':json.load(open(S+'ocr_vis_qwen_qwen3_7_plus_v0.1.json'))}
keys=sorted(W['Paddle'])
cjk=re.compile(r'[㐀-䶿一-鿿豈-﫿〓]')
def norm(s): return ''.join(cjk.findall(s or ''))
def lev(a,b):
    p=list(range(len(b)+1))
    for i,ca in enumerate(a,1):
        c=[i]
        for j,cb in enumerate(b,1): c.append(min(p[j]+1,c[j-1]+1,p[j-1]+(ca!=cb)))
        p=c
    return p[-1]
TERMS=['疫','疾疫','疫癘','疫病','疫瘡','疱瘡','皰瘡','赤斑瘡','赤班瘡','豌豆瘡','裳瘡','瘡','咳','痢','疾']
ERAS=json.load(open('/mnt/project-files/terms/step15/eras.json')) if False else None
ERA_RE=re.compile(r'([一-鿿]{2})(元|[一二三四五六七八九十廿卅]{1,3})年')
rows=[]
for k in keys:
    n={w:norm(W[w].get(k)) for w in W}
    r={'key':k,**{f'txt_{w}':n[w] for w in W}}
    for a,b in itertools.combinations(W,2):
        r[f'cer_{a}_{b}']=lev(n[a],n[b])/max(1,len(n[a]),len(n[b]))
    for t in TERMS:
        r[f'term_{t}']={w:n[w].count(t) for w in W}
    r['era']={w:sorted(set(''.join(m) for m in ERA_RE.findall(n[w]))) for w in W}
    rows.append(r)
# summary
summ={'n_lines':len(rows)}
for a,b in itertools.combinations(W,2):
    v=sorted(r[f'cer_{a}_{b}'] for r in rows); summ[f'median_cer_{a}_vs_{b}']=round(v[len(v)//2],3); summ[f'mean_cer_{a}_vs_{b}']=round(sum(v)/len(v),3)
# key-term disagreement: lines where witnesses differ in count of a term
dis=collections.Counter(); dis_lines=collections.defaultdict(list)
for r in rows:
    for t in TERMS:
        c=r[f'term_{t}']
        if len(set(c.values()))>1:
            dis[t]+=1; dis_lines[t].append(r['key'])
summ['term_disagreement_lines']=dict(dis)
# per witness: how often it is the odd one out against the other two 'good' witnesses (excluding Tesseract)
odd=collections.Counter()
for r in rows:
    for t in ['疫','瘡','疾']:
        c=r[f'term_{t}']; trio={w:c[w] for w in ['NDL','Paddle','Qwen-VL']}
        vals=list(trio.values())
        for w,v in trio.items():
            others=[x for ww,x in trio.items() if ww!=w]
            if others[0]==others[1] and v!=others[0]: odd[(w,t)]+=1
summ['odd_one_out_(witness,term)']={f'{w}|{t}':v for (w,t),v in odd.items()}
json.dump({'summary':summ,'rows':rows,'term_disagreement_keys':dis_lines},open(S+'ocr_compare_v0.1.json','w'),ensure_ascii=False,indent=1)
with open(S+'ocr_compare_v0.1.csv','w',newline='') as f:
    wr=csv.writer(f); wr.writerow(['key']+[f'txt_{w}' for w in W]+[c for c in rows[0] if c.startswith('cer_')])
    for r in rows: wr.writerow([r['key']]+[r[f'txt_{w}'] for w in W]+[round(r[c],3) for c in r if c.startswith('cer_')])
print(json.dumps(summ,ensure_ascii=False,indent=1))
