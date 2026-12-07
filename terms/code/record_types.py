"""Deterministic record-type tags for chronicle entries with disease terms (no model).
Cue lists v0.1 (Claude); an entry can carry several tags; 'event' is what goes to climate tests.
  forecast : 天行|三合|陰陽寮|當有|可有|應愼|預      (divination / forecast of pestilence)
  ritual   : 祭|讀經|轉讀|轉經|奉幣|班幣|頒幣|大祓|祈|修|鎭|謝    (ritual response)
  welfare  : 鰥寡|惸獨|煢獨|不能自存|高年                   (standing welfare formula)
  personal : 薨|卒|不豫|寢疾|御病|病而|稱病|患.{0,2}(之|而)  (illness of an individual)
  event    : place/collective + pestilence term, or relief/death formula
             (國疫|諸國|京師|天下|百姓|人民|民).{0,12}(疫|瘡|咳|痢|疹)|(疫|瘡|咳逆|痢).{0,10}(給藥|醫藥|賑給|賑恤|療之|救之|死|流行|大發|時行|發)"""
import json,re,sys,collections,csv
P='/mnt/project-files/terms/'
SEED=dict(l.split('\t') for l in open(P+'step3/seed_groups.tsv').read().strip().split('\n'))
DIS={'pestilence','eruptive','respiratory','bowel','fever'}
CUES={'forecast':r'天行|三合|陰陽寮|當有|可有|應愼|預',
 'ritual':r'祭|讀經|轉讀|轉經|奉幣|班幣|頒幣|大祓|祈|修|鎭|謝',
 'welfare':r'鰥寡|惸獨|煢獨|不能自存|高年',
 'personal':r'薨|卒|不豫|寢疾|御病|病而|稱病|患.{0,2}[之而]',
 'event':r'(國|諸國|京師|京|天下|百姓|人民|民|府|管內).{0,12}(疫|瘡|咳|痢|疹)|(疫|瘡|咳逆|痢|疹疾).{0,10}(給藥|醫藥|賑給|賑恤|療之|救之|死|流行|大發|時行|發|行)'}
H=[json.loads(l) for l in open(P+'step3/term_hits.jsonl')]
out=[];c=collections.Counter()
for h in H:
    ts=[t for t in h['terms'] if SEED[t] in DIS]
    if not ts: continue
    tags=[k for k,rx in CUES.items() if re.search(rx,h['text'])] or ['untyped']
    h2=dict(h,disease_terms=ts,record_tags=tags); out.append(h2)
    for t in tags: c[t]+=1
with open(P+'step5/disease_hits_tagged.jsonl','w') as fo:
    for h in out: fo.write(json.dumps(h,ensure_ascii=False)+'\n')
print(len(out),dict(c))
