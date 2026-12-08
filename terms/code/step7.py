"""Step 7 (v0.2): extended pool 698-1467. Deterministic verbatim term matching (no normalization)
on all dated NDL chronicle entries, per source; record-type tags; per-hit epidemic table with
source attribution and KWIC excerpt. Spine v0.2 = one chronicle per period, used for rates.
Outputs in terms/step7/. Model-free."""
import json,re,sys,collections,csv
P='/mnt/project-files/terms/'
SRC={'991092':'続日本紀','991093':'日本後紀/続日本後紀/文徳実録','991094':'日本三代実録','991095b':'日本紀略',
 '991104':'百錬抄','991096':'扶桑略記','991098':'本朝世紀','991111':'吾妻鏡','991112':'吾妻鏡',
 '991108':'続史愚抄','991109':'続史愚抄','991113':'後鑑','991114':'後鑑','950692':'類聚国史','991096i':'日本逸史'}
ROM={'続日本紀':'Shoku Nihongi','日本後紀/続日本後紀/文徳実録':'Nihon kōki / Shoku Nihon kōki / Montoku jitsuroku',
 '日本三代実録':'Nihon sandai jitsuroku','日本紀略':'Nihon kiryaku','百錬抄':'Hyakurenshō','扶桑略記':'Fusō ryakki',
 '本朝世紀':'Honchō seiki','吾妻鏡':'Azuma kagami','続史愚抄':'Zokushigushō','後鑑':'Nochikagami','類聚国史':'Ruijū kokushi (bk 173 疾疫)','日本逸史':'Nihon isshi (Edo reconstruction of Nihon kōki)'}
SPINE2=[('991092',698,791),('991093',792,857),('991094',858,887),('991095b',888,1036),('991104',1037,1259),
        ('991108',1260,1381),('991109',1382,1467)]
RANGE={'991092':(698,791),'991093':(792,857),'991094':(858,887),'991095b':(888,1036),'991104':(968,1259),
 '991096':(727,1094),'991098':(931,1153),'991111':(1180,1227),'991112':(1228,1266),'991108':(1259,1381),
 '991109':(1382,1467),'991113':(1333,1394),'991114':(1394,1467),'950692':(698,892),'991096i':(792,833)}
SEED=[ # seed list v0.3 (v0.2 + kana + 頓死/暴死) = v0.1 + terms found by radical-n-gram discovery in post-1036 volumes (2026-12-08)
("疫","pestilence"),("疫癘","pestilence"),("疾疫","pestilence"),("疫疾","pestilence"),("疫病","pestilence"),
("疫氣","pestilence"),("疫瘡","pestilence"),("飢疫","pestilence"),("疫饑","pestilence"),("癘","pestilence"),("疫神","pestilence"),
("疫死","pestilence"),("天下病","pestilence"),("世間病","pestilence"),("病事","pestilence"),("病流行","pestilence"),("三日病","pestilence"),
("瘡","eruptive"),("疱瘡","eruptive"),("皰瘡","eruptive"),("豌豆瘡","eruptive"),("裳瘡","eruptive"),("赤斑瘡","eruptive"),
("赤班瘡","eruptive"),("班瘡","eruptive"),("赤疱瘡","eruptive"),("稻目瘡","eruptive"),("瘡病","eruptive"),("痘","eruptive"),
("疹","eruptive"),("麻疹","eruptive"),
("咳","respiratory"),("咳病","respiratory"),("咳逆","respiratory"),("咳嗽","respiratory"),("咳逆病","respiratory"),("咳疫","respiratory"),
("痢","bowel"),("痢病","bowel"),("赤痢","bowel"),("霍亂","bowel"),("瘧","fever"),("瘧病","fever"),("時氣","fever"),("天行","fever"),
("頓病","sudden"),("死者多","mortality"),("死者衆","mortality"),("死者甚衆","mortality"),("頓死者","mortality"),("死骸滿路","mortality"),("死亡不少","mortality"),
# kana words (v0.3, 2026-12-08): vernacular names, both scripts; never normalized
("もがさ","eruptive"),("モガサ","eruptive"),("あかもがさ","eruptive"),("アカモガサ","eruptive"),("いもがさ","eruptive"),("イモガサ","eruptive"),
("はしか","eruptive"),("ハシカ","eruptive"),("しはぶき","respiratory"),("シハブキ","respiratory"),("しわぶき","respiratory"),
("えやみ","pestilence"),("エヤミ","pestilence"),("ゑやみ","pestilence"),("わらはやみ","fever"),("ワラハヤミ","fever"),
("病","generic"),("疾","generic"),("疾病","generic"),("患","generic"),("痾","generic"),("不豫","generic"),("不予","generic"),
("夭","death"),("死","death"),("夭死","death"),("死亡","death"),("多死","death"),("病死","death"),
("醫藥","response"),("給藥","response"),("賑給","response"),("大祓","response"),("讀經","response"),("奉幣","response"),
("飢","famine"),("饑","famine"),("地震","earthquake"),("地動","earthquake")]
G=dict(SEED); DIS={'pestilence','eruptive','respiratory','bowel','fever','sudden','mortality'}
CUES={'forecast':r'天行|三合|陰陽寮|當有|可有|應愼|預|口舌',
 'ritual':r'祭|讀經|轉讀|轉經|奉幣|班幣|頒幣|大祓|祈|修|鎭|謝|御讀經|仁王',
 'welfare':r'鰥寡|惸獨|煢獨|不能自存|高年',
 'personal':r'薨|卒|不豫|寢疾|御病|御瘡|御疱|御惱|病而|稱病|依病|病惱|患.{0,2}[之而]',
 'event':r'(國|諸國|京師|京|天下|世間|百姓|人民|民|府|管內|洛中|諸人).{0,12}(疫|瘡|咳|痢|疹|病|もがさ|モガサ|しはぶき)|(疫|瘡|咳逆|咳病|痢|疹|病).{0,10}(給藥|醫藥|賑給|賑恤|療之|救之|死|流行|流布|大發|時行|發|行)|死者多|死者衆|死者甚衆|頓死者|死骸滿路|死亡不少'}
def load(pid):
    a,b=RANGE[pid]
    for l in open(P+f'step2/entries_{pid}.jsonl'):
        e=json.loads(l)
        if e['year'] and a<=e['year']<=b: yield e
SP={p:(a,b) for p,a,b in SPINE2}
terms=[t for t,_ in SEED]
hits=[];tot=collections.Counter();cnt=collections.Counter()
for pid in RANGE:
    for e in load(pid):
        src=SRC[pid]; sp=pid in SP and SP[pid][0]<=e['year']<=SP[pid][1]
        tot[(src,e['year'])]+=1
        if sp: tot[('SPINE',e['year'])]+=1
        present=[t for t in terms if t in e['text']]
        for t in present:
            cnt[(src,e['year'],t)]+=1
            if sp: cnt[('SPINE',e['year'],t)]+=1
        dis=[t for t in present if G[t] in DIS]
        if not present: continue
        tags=[k for k,rx in CUES.items() if re.search(rx,e['text'])] or ['untyped']
        kw=[]
        for t in dis[:3]:
            i=e['text'].find(t); kw.append(e['text'][max(0,i-25):i+len(t)+25])
        hits.append({'eid':e['eid'],'pid':pid,'source':src,'source_rom':ROM[src],'spine':sp,'frame':e['frame'],
            'year':e['year'],'year_hi':e['year_hi'],'year_sure':e['year_sure'],'dating':e.get('dating','entries v0.1'),
            'terms':present,'disease_terms':dis,'record_tags':tags if dis else [],'kwic':kw,'text':e['text']})
with open(P+'step7/term_hits.jsonl','w') as fo:
    for h in hits: fo.write(json.dumps(h,ensure_ascii=False)+'\n')
# per-hit epidemic table (disease terms only): the source-attributed series
with open(P+'step7/epidemic_series_v0.2.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['year','year_hi','year_sure','dating','source','source_rom','ndl_pid','frame','entry_id',
        'in_spine','disease_terms','groups','record_tags','kwic_excerpt','ndl_url'])
    for h in hits:
        if not h['disease_terms']: continue
        w.writerow([h['year'],h['year_hi'],h['year_sure'],h['dating'],h['source'],h['source_rom'],h['pid'].rstrip('bi'),h['frame'],
          h['eid'],h['spine'],'|'.join(h['disease_terms']),'|'.join(sorted({G[t] for t in h['disease_terms']})),
          '|'.join(h['record_tags']),' / '.join(h['kwic']),f"https://dl.ndl.go.jp/pid/{h['pid'].rstrip('bi')}/1/{h['frame']}"])
# counts per source x 25-y bin
def b(y): return y//25*25
srcs=['SPINE']+sorted(set(SRC.values()),key=lambda s:min(RANGE[p][0] for p in SRC if SRC[p]==s))
with open(P+'step7/counts_by_source_bin.csv','w',newline='') as fo:
    w=csv.writer(fo); w.writerow(['source','term','group','bin','entries_with_term','all_entries','rate_per_1000'])
    for s in srcs:
        T=collections.Counter(); C=collections.Counter()
        for (s2,y),n in tot.items():
            if s2==s: T[b(y)]+=n
        for (s2,y,t),n in cnt.items():
            if s2==s: C[(t,b(y))]+=n
        for t,g in SEED:
            for bb in sorted(T):
                if C[(t,bb)]: w.writerow([s,t,g,bb,C[(t,bb)],T[bb],round(1000*C[(t,bb)]/T[bb],2)])
        for bb in sorted(T): w.writerow([s,'ALL_ENTRIES','',bb,T[bb],T[bb],''])
json.dump({f'{s}|{y}':n for (s,y),n in tot.items()},open(P+'step7/entries_per_source_year.json','w'),ensure_ascii=False)
json.dump({f'{s}|{y}|{t}':n for (s,y,t),n in cnt.items()},open(P+'step7/term_counts_source_year.json','w'),ensure_ascii=False)
dh=[h for h in hits if h['disease_terms']]
print('entries',sum(n for (s,y),n in tot.items() if s!='SPINE'),'hits',len(hits),'disease hits',len(dh),
      'by source',collections.Counter(h['source'] for h in dh),'tags',collections.Counter(t for h in dh for t in h['record_tags']))
