"""For each compiler-only year (in Ogashima/Fujikawa, not in our sources), list the compiler entries
and the source titles they cite (verbatim strings, matched against a title list). v0.1"""
import json,re,sys
sys.path.insert(0,'/mnt/project-files/terms/code')
import compare7 as c7   # reuses year logic (prints a line on import)
P=c7.P
cmp_=json.load(open(P+'step7/compare_698_1467.json'))
only=sorted(y for b in cmp_['per_century'].values() for y in b['compilers_only'])
TITLES=['續日本紀','続日本紀','日本後紀','續日本後紀','文德實錄','文徳實錄','三代實錄','日本紀略','紀略','扶桑略記','扶桑','本朝世紀','百錬抄','百鍊抄','吾妻鏡','東鑑','類聚國史','類聚国史','日本逸史','一代要記','皇年代略記','皇年代畧記','帝王編年記','榮花物語','栄花物語','榮華物語','大鏡','中右記','小右記','御堂關白記','權記','左經記','春記','水左記','後二條師通記','殿暦','長秋記','台記','玉葉','明月記','猪隈關白記','民經記','平戸記','經俊卿記','勘仲記','花園院宸記','園太暦','後愚昧記','師守記','愚管記','看聞日記','康富記','建內記','師郷記','大乘院','碧山日録','續史愚抄','後鑑','皇代記','歷代皇紀','本朝通鑑','大日本史','元亨釋書','醍醐寺雜事記','愚管抄','神皇正統記','年代記','武家年代記','鎌倉年代記','保曆間記','太平記','增鏡','増鏡','水鏡','今鏡','貞信公記','九暦','醍醐天皇御記','村上天皇御記','類聚符宣抄','政事要略','朝野群載','法曹至要抄','諸社根元記','二十二社註式','祇園社記','東寺王代記','如是院年代記','皇年代記','帝王系圖']
def cites(t): return sorted({x for x in TITLES if x in (t or '')})
out=[]
for y in only:
    for o in c7.O:
        if (c7.era_year(o['era_verbatim']) or o['ce_from_koki'])==y:
            out.append({'year':y,'compiler':'ogashima','frame':o['body_boxes'][0]['frame'] if o['body_boxes'] else None,'text':o['entry_text'],'cited':cites(o['entry_text'])})
    for r in c7.F:
        if (c7.era_any(r['era_verbatim']) or r['ce'])==y:
            out.append({'year':y,'compiler':'fujikawa','frame':r['frame'],'text':r['text'],'cited':cites(r['text'])})
json.dump(out,open(P+'step8/compiler_only_cited.json','w'),ensure_ascii=False,indent=1)
for e in out: print(e['year'],e['compiler'],e['frame'],e['cited'],'|',e['text'][:110].replace('\n',''))
