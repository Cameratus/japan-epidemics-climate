"""Disease names in the corrected corpus (step19): outbreak years per century by family of source term. v0.1 2026-12-10
Families group the sources' own words; they are not diagnoses. Pox/red-spot families from 瘡-words only where the hand reading says pox.
Writes step19/families_v0.1.json"""
import json,collections
T='/mnt/project-files/terms/'
P=[json.loads(l) for l in open(T+'step19/passages_v0.3.jsonl')]
HAND={json.loads(l)['eid']:json.loads(l) for l in open(T+'step16/pox_handtags_v0.1.jsonl')}
FAM=[('pestilence','unnamed pestilence',['疫','疾疫','癘','疫癘','疫病','疫疾','疫氣','疫死','飢疫','疫饑','天行','時氣','病流行','天下病','世間病']),
     ('cough','cough illness',['咳','咳病','咳逆','咳嗽','咳疫','咳逆病']),
     ('dysentery','dysentery',['痢','痢病','赤痢']),
     ('fever','intermittent fever',['瘧','瘧病']),
     ('pox','blister / pox sores',['疱瘡','皰瘡','疫瘡','豌豆瘡','裳瘡','稻目瘡','痘','モガサ']),
     ('red','red-spot sores',['赤斑瘡','赤班瘡','班瘡','赤疱瘡','ハシカ','麻疹']),
     ('threeday','“three-day illness”',['三日病']),
     ('sudden','sudden illness',['頓病']),
     ('cholera','“sudden turmoil” (霍亂)',['霍亂'])]
cent=lambda y:max(700,(y//100)*100)
yrs=collections.defaultdict(lambda:collections.defaultdict(set)); first={}; allyrs=collections.defaultdict(set); named=collections.defaultdict(set)
for r in P:
    if r['outbreak']!='Y' or r['year']>1467: continue
    c=cent(r['year']); allyrs[c].add(r['year'])
    for k,lab,ts in FAM:
        if any(t in r['disease_terms'] for t in ts):
            if k in ('pox','red') and r['eid'] in HAND and HAND[r['eid']]['sense']!='pox': continue
            yrs[k][c].add(r['year']); first.setdefault(k,[]).append(r['year'])
            if k!='pestilence': named[c].add(r['year'])
out={'families':[{'key':k,'label':lab,'terms':ts,'years_by_century':{str(c):len(yrs[k][c]) for c in range(700,1500,100)},
                  'first':min(first.get(k,[0])),'last':max(first.get(k,[0])),'n_years':len({y for c in yrs[k] for y in yrs[k][c]})} for k,lab,ts in FAM],
     'outbreak_years_by_century':{str(c):len(allyrs[c]) for c in range(700,1500,100)},
     'years_with_a_named_disease_by_century':{str(c):len(named[c]) for c in range(700,1500,100)},
     'mean_gap_years_by_century':{}}
for c in range(700,1500,100):
    ys=sorted(allyrs[c]); g=[b-a for a,b in zip(ys,ys[1:])]
    out['mean_gap_years_by_century'][str(c)]=round(sum(g)/len(g),1) if g else None
json.dump(out,open(T+'step19/families_v0.1.json','w'),ensure_ascii=False,indent=1)
for f in out['families']: print(f['key'],f['first'],f['last'],f['n_years'],f['years_by_century'])
print(out['outbreak_years_by_century']); print(out['years_with_a_named_disease_by_century']); print(out['mean_gap_years_by_century'])
