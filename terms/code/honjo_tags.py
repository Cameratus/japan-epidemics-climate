"""Structural (rule-based) v0.2 tags for the 1,072 passages: Honjō Type A / Type B / forecast / rite / vague realm,
v0.2: forecast rule requires a disease/disaster word next to the modal or divination word. Plus two-part outbreak flag combining the agreed LLM kind (step10 merged v0.1) with causal rite phrases. v0.1
Unit: the item (text split at ○/〇) that contains a disease word. Output step16/honjo_tags_v0.1.jsonl + summary."""
import json,re,collections,os
T='/mnt/project-files/terms/'; os.makedirs(T+'step16',exist_ok=True)
H=[json.loads(l) for l in open(T+'step7/term_hits.jsonl')]; H=[h for h in H if h['disease_terms']]
M={json.loads(l)['eid']:json.loads(l) for l in open(T+'step10/tags_merged_v0.1.jsonl')}
A=re.compile(r'(給醫藥|給藥|賑給|賑恤|遣醫|醫藥|給穀|賑之|療之|救之|湯藥|施藥|給米|賑贍|賑濟|給粮|給糧)')
B=re.compile(r'(免.{0,3}(調|庸|租|出擧|出舉|稅|徭|役)|免除|免之|免其|勿收|不收.{0,2}(調|租|庸)|復.{0,2}年)')
D='(疫|疾|瘡|咳|痢|病|癘|灾|災)'
F=re.compile(r'((可有|恐有|當有|應有|(?<!伊)豫).{0,6}'+D+'|未然|三合|厄年|(占|卜|陰陽寮|物恠|物怪).{0,12}'+D+'|'+D+'.{0,4}(之兆|可慎|可愼))')
R=re.compile(r'(讀經|轉經|奉幣|祈|祭|大般若|仁王|修法|讀.{0,3}經|御讀經|攘|祓|誦|改元|大赦|赦)')
OCC=re.compile(r'(疫|疾|瘡|咳|痢|病|癘).{0,8}(流布|流行|盛|死者|病死|多死|夭)')
CAUSE=re.compile(r'(依|爲|為|以|由).{0,6}(疫|疾|瘡|咳|痢|病|癘)')
PLACE=re.compile(r'[一-鿿]{1,3}國|諸國|京|洛|畿內|畿内|五畿|七道|道諸')
REPORT=re.compile(r'(國言|國疫|疫。|疫之|疫死)')
def items(t): return [x for x in re.split(r'[○〇]',t) if x.strip()]
out=[];S=collections.Counter()
for h in H:
    its=[x for x in items(h['text']) if any(w in x for w in h['disease_terms'])] or [h['text']]
    seg='。'.join(its)
    m=M.get(h['eid'],{}); kind=m.get('kind')
    tags=set()
    if A.search(seg): tags.add('A_emergency')
    if B.search(seg): tags.add('B_posthoc')
    if F.search(seg) or kind=='forecast_or_divination': tags.add('forecast')
    if R.search(seg) or kind in('rite_or_prayer','era_change_reason'): tags.add('rite')
    if kind=='personal_illness': tags.add('personal')
    if kind=='not_disease': tags.add('not_disease')
    if not tags&{'A_emergency','B_posthoc','forecast','rite','personal','not_disease'}: tags.add('report')
    if kind in('outbreak_now','outbreak_retrospective'): ob='yes'
    elif kind in('rite_or_prayer','era_change_reason') and CAUSE.search(seg) and 'forecast' not in tags: ob='implied'
    elif kind in('forecast_or_divination','not_disease','personal_illness'): ob='no'
    else: ob='unclear'
    if 'forecast' in tags and ob=='yes' and kind!='outbreak_now' and not OCC.search(seg): ob='unclear'
    if ob in('unclear','implied') and kind in('rite_or_prayer','era_change_reason',None,'unclear') and OCC.search(seg): ob='yes'
    ext='realm_vague' if ('天下' in seg and not PLACE.search(seg)) else ('named_places' if PLACE.search(seg) else 'unclear')
    r={'eid':h['eid'],'year':h['year'],'source':h['source'],'disease_terms':h['disease_terms'],'kind_v01_agreed':kind,
       'outbreak':ob,'record_type':sorted(tags),'extent':ext,'rules':'honjo_tags.py v0.1'}
    out.append(r); S['outbreak_'+ob]+=1; S['ext_'+ext]+=1
    for t in tags: S['type_'+t]+=1
with open(T+'step16/honjo_tags_v0.1.jsonl','w') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),dict(sorted(S.items())))
