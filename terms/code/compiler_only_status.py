"""Why each compiler-only year (Ogashima/Fujikawa, not in our series v0.2) is missing. Hand classification v0.1
from probes of our own entry texts (step2) and the compilers' citations (step8/compiler_only_cited.json).
A = recovered from era chronologies (step8/era_chron_illness_v0.1.csv); B = in our text, dated one year off;
C = in our text, but rule tags say ritual/forecast/personal, not 'event'; D = in our text, retrospective (去年/自去冬)
so it sits in the next year; E = in our text, wording outside the term list; F = compiler cites a source not in our pool;
G = court diary the database search missed; H = compiler parse artifact. verified=True where we found the passage."""
import csv,collections,json
P='/mnt/project-files/terms/'
S={705:('B','Ruijū kokushi entry dated 704 by us; 慶雲二年 諸國廿飢疫',True),723:('C','飢疫 inside a petition, tagged personal',True),
770:('B','Shoku Nihongi 飢疫/祭疫神 dated 769 by us',True),849:('C','勅 頃來染疫之人往々夭亡: tagged forecast/ritual',True),
860:('D','Sandai jitsuroku 861: 長門國去年疫病 (not found in our hits; OCR?)',False),862:('D','863 entry: 自去冬末…多患咳逆、死者甚衆',True),
867:('E','病苦死喪者衆: no listed term',True),901:('A','',True),903:('F','北山鈔 / 丸山本',False),908:('D','909 entry: 從去年夏至此夏疾疫',True),
922:('C','Kiryaku ritual 爲消京中之病死',False),928:('C','疾疫最甚 五位已上多亡: tagged ritual',True),943:('F','東寺長者補任',False),
949:('C','ritual only',True),957:('C','forecast/ritual (三合年)',True),959:('E','頸腫 福來病',True),961:('B','our 960 entries (應和 began 961/2)',True),
990:('G','小右記',False),996:('H','Ogashima row is a parse fragment',True),1036:('F','栄花物語 (kana もがさ)',False),1044:('A','',True),
1051:('D','1052 entry: 自去冬疾疫彌以熾盛',True),1075:('E','祈民庶頓滅',True),1077:('A','',True),1084:('A','',True),1097:('F','年代記抄節',False),
1118:('A','',True),1119:('G','中右記',False),1126:('A','',True),1127:('G','中右記',False),1132:('A','',True),1134:('G','中右記',False),
1136:('F','伊勢公卿勅使例',False),1161:('A','',True),1163:('A','',True),1182:('A','',True),1192:('C','百練抄 疱瘡御祈 (ritual)',False),
1197:('A','',True),1220:('C','百練抄 奉幣 爲禳疾疫 (ritual)',False),1225:('A','',True),1241:('C','吾妻鏡 shogun 痢病 (personal)',False),
1255:('F','年代記抄節',False),1257:('F','年代記抄節',False),1258:('F','年代記抄節',False),1278:('A','',True),1306:('F','年代記抄節',False),
1310:('G','園太暦',False),1340:('F','太平記 / 勝山記',False),1351:('G','園太暦',False),1362:('A','',True),1366:('F','大乘院年代記',False),
1368:('F','皇年代記 依病患; our 皇年代畧記 reads 兵革天變',False),1381:('F','空華日工集',False),1391:('F','常樂記',False),1408:('F','年代記殘篇',False),
1429:('F','南方紀傳',False),1435:('F','長牒',False),1438:('F','年代記抄節',False),1448:('F','南方紀傳',False),1453:('F','立川寺年代記',False)}
c=json.load(open(P+'step7/compare_698_1467.json'))
only=sorted(y for b in c['per_century'].values() for y in b['compilers_only'])
assert set(only)==set(S),(set(only)^set(S))
with open(P+'step8/compiler_only_status_v0.1.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['year','category','note','verified'])
    for y in only: w.writerow([y,*S[y]])
cnt=collections.Counter(S[y][0] for y in only); print(len(only),dict(sorted(cnt.items())))
byc={}
for y in only: byc.setdefault(y//100*100,collections.Counter())[S[y][0]]+=1
json.dump({str(k):dict(v) for k,v in sorted(byc.items())},open(P+'step8/compiler_only_status_by_century.json','w'))
print({k:dict(v) for k,v in sorted(byc.items())})
