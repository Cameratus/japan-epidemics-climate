"""Check of five Fujiki-only years flagged by the Fujiki comparison (957, 961, 1044, 1132, 1225) against our entries. v0.1
Writes fujiki/check5_v0.1.json: diagnosis per year, plus overlap after adding era-chronology years and these corrections,
and how many 'ours-only' years sit within +-2 y of a Fujiki year (dating shifts)."""
import json
P='/mnt/project-files/terms/'
D={
 957:{'cause':'LLM tag','detail':'991095-02343 (Nihon kiryaku) 飢渴疫病 tagged personal_illness (princess died); 991095-02331 水旱疾疫之災不絕 tagged forecast (三合年). Both should count as outbreak.','fix_year':957},
 961:{'cause':'dating','detail':'991096-01157 (Fusō ryakki) 天下患疫疾者巨多 dated 960 (year_sure False); Fujiki: 応和1.4.23 = 961.','fix_year':961},
 1044:{'cause':'dating + OCR + era chronology not in comparison','detail':'991096-01692 (Fusō) text names 長久五年甲申 but entry dated 1042; 疾疫殊盛 OCR as 孩歿殊蹙. 991104-00406 (Hyakurenshō) era change 依疾疫旱魃 dated 1042 (merged entry). 1044 is in our era-chronology set, which the Fujiki comparison did not include.','fix_year':1044},
 1132:{'cause':'dating + era chronology not in comparison','detail':'991104-01143 (Hyakurenshō) 今年疾疫發起 dated 1131; 991104-01136 era change 天承二→長承 依疾疫 dated 1130. In our era-chronology set.','fix_year':1132},
 1225:{'cause':'dating + era chronology not in comparison','detail':'991111-03834 (Azuma kagami) 天下疫氣流布 dated 1224 (嘉禄1.5.22 = 1225). In our era-chronology set.','fix_year':1225},
}
spurious={1042:'1044 shifted',1130:'1132 shifted',1131:'1132 shifted',1224:'1225 shifted',960:'961 shifted'}
c=json.load(open(P+'fujiki/compare_fujiki_v0.1.json'))
F=set(c['fujiki_strict_years']); ov=c['overlap']['ours_union_chron_diary']
U=(set(ov['only_this'])|(F-set(ov['only_fujiki'])))
era=set(json.load(open(P+'step8/era_chron_years.json'))['years_sure'])
U2=(U|{y for y in era if 901<=y<=1467}|{d['fix_year'] for d in D.values()})
J=lambda A:round(len(F&A)/len(F|A),3)
only=sorted(U2-F); near=[y for y in only if any(abs(y-f)<=2 and f not in U2 for f in F)]
res={'diagnosis':D,'likely_spurious_shifted_years':spurious,
 'jaccard_before':J(U),'jaccard_with_era_chron_and_fixes':J(U2),'n_ours':len(U2),'both':len(F&U2),'only_fujiki':len(F-U2),'only_ours':len(only),
 'only_ours_within_2y_of_an_unmatched_fujiki_year':near}
json.dump(res,open(P+'fujiki/check5_v0.1.json','w'),ensure_ascii=False,indent=1)
print({k:v for k,v in res.items() if k!='diagnosis'})
