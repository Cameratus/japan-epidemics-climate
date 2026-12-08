"""Hand-adjudicated illness records from three era chronologies (v0.1, 2026-12-08).
Inputs: step8/erachange_*.jsonl + step8/kwic_*.jsonl (OCR verbatim). Each row was checked by reading the
OCR excerpt; year resolved from 元年+干支 / old-era year+date in the text. year_sure=False where the
table layout of 皇年代畧記 leaves the column assignment open. reason_verbatim = OCR string as is (noise kept).
Sources: 一代要記 (改定史籍集覧1, PID 3431168), 皇代記 + 皇年代畧記 (群書類従2, 1898, PID 1879433)."""
import csv,json
P='/mnt/project-files/terms/'
I,K,N='一代要記|3431168','皇代記|1879433','皇年代畧記|1879433'
# (year, new era, kind, source, frame, reason/text verbatim, year_sure, note)
R=[
(901,'延喜','era_change',I,229,'旱潦疾疫',True,'OCR 喜喜元年辛酉 = 延喜元年'),
(923,'延長','era_change',I,230,'旱潦(淹〓)疾疫',True,''),
(923,'延長','era_change',K,97,'旱潦疾疫一',True,'延喜廿三年閏正月十一日'),
(923,'延長','era_change',N,126,'旱魃疾疫',True,'長長八 = 延長'),
(995,'長德','era_change',I,248,'疾疫炎旱',True,''),
(995,'長德','era_change',K,100,'疫癘旱魃一',True,'正曆六年二月廿二日'),
(999,'長保','era_change',I,248,'疾疫',True,''),
(999,'長保','era_change',K,100,'去年疫〓一',True,'reason = previous year (998) epidemic'),
(1028,'長元','era_change',K,100,'疫亡災旱',True,'萬壽五年七月廿五日'),
(1028,'長元','era_change',N,129,'疾疫炎旱天變',True,'戊辰 七月廿五日'),
(1044,'寬德','era_change',I,260,'疾疫災旱',True,''),
(1044,'寬德','era_change',K,101,'疫旱魃',True,'長久五年十一月廿四日'),
(1044,'寬德','era_change',N,129,'炎旱疾疫一',True,'元年甲申 十一月廿四日'),
(1077,'承曆','era_change',I,268,'疱瘡旱魃',True,''),
(1077,'承曆','era_change',K,102,'疱瘡早魅',True,'承保四年十一月十七日; 早魅 = 旱魃 OCR'),
(1077,'承曆','era_change',N,131,'瘡瘡旱魃一',True,'元年丁巳 十一月十七日'),
(1077,None,'narrative',N,131,'四年疱瘡。逝去者多',True,'承保四年'),
(1084,None,'narrative',N,131,'此秋皰瘡。洛人不免',True,'應德元年; = Ogashima 1084 citation'),
(1094,'嘉保','era_change',I,272,'疱瘡',True,''),
(1094,'嘉保','era_change',K,102,'疱瘡',True,'寛治八年十二月十五日'),
(1094,'嘉保','era_change',N,131,'疱瘡',True,'元年甲戌'),
(1099,'康和','era_change',I,272,'地震疾疫',True,''),
(1099,'康和','era_change',K,102,'地震疾疫',True,'承德三年八月廿八日'),
(1113,'永久','era_change',I,276,'兵革疾疫',True,''),
(1113,'永久','era_change',K,103,'天變兵革疫疾',True,'天永四年七月十三日'),
(1113,None,'narrative',N,132,'永久元二比大疱瘡',False,'1113 or 1114'),
(1118,'元永','era_change',I,277,'天變疾疫',True,''),
(1126,'大治','era_change',I,280,'疱瘡',True,''),
(1126,'大治','era_change',K,103,'疱瘡一',True,'天治三年正月廿二日'),
(1126,'大治','era_change',N,132,'疱瘡',True,''),
(1132,'長承','era_change',I,280,'疾疫火事',True,''),
(1132,'長承','era_change',K,103,'疾疫火事',True,'天承二年八月十一日'),
(1132,'長承','era_change',N,132,'恠異疫疾',True,'壬子'),
(1135,'保延','era_change',K,103,'疾疫飢饉',True,'長承四年四月廿七日'),
(1135,'保延','era_change',N,132,'〓饉疫疾洪水',True,'元年乙卯'),
(1161,'應保','era_change',I,291,'飢饉疱瘡',True,'Kōdaiki gives 主上御不豫 instead'),
(1161,'應保','era_change',N,133,'疱瘡一',True,'九月四日'),
(1163,'長寬','era_change',K,104,'赤班瘡',True,'應保三年三月晦日'),
(1165,'永萬','era_change',I,292,'天變怪異病',True,''),
(1165,'永萬','era_change',N,133,'疱瘡一',True,'元年乙酉 六月五日; also 天變並御愼公家御藥事'),
(1175,'安元','era_change',I,300,'疱瘡',True,''),
(1175,'安元','era_change',K,105,'疱瘡一',True,'承安五年七月廿八日'),
(1175,'安元','era_change',N,134,'疱瘡一',True,'元年乙未 七月廿八日'),
(1181,None,'narrative',N,134,'養和元二年天下飢饉兵亂旱魃餓死疫癘',False,'1181-82'),
(1182,'壽永','era_change',K,105,'大疫',True,'養和二年五月廿七日'),
(1182,'壽永','era_change',N,134,'三合兵革飢饉疾疫',True,'元年壬辰 五月廿七日'),
(1197,None,'narrative',I,309,'五六月、天下病惱、號一心房病',True,'建久八年; = Fujikawa 1197'),
(1207,'承元','era_change',K,106,'疱瘡故〓',True,'建永二年十月廿五日'),
(1207,'承元','era_change',N,135,'疱瘡疾疫雨水一',True,'元年丁卯 十月廿五日'),
(1225,'嘉祿','era_change',I,329,'疱瘡',True,''),
(1225,'嘉祿','era_change',K,107,'大疫一',True,'元仁二年四月廿日'),
(1227,'安貞','era_change',K,107,'大下赤疱瘡一',True,'嘉祿三年十二月十日; 大下 = 天下 OCR'),
(None,'寛喜 or 貞永','era_change',N,137,'赤皰瘡',False,'table columns: 1229 or 1232'),
(1256,'康元','era_change',K,108,'赤班瘡',True,'建長八年十月五日'),
(1256,'康元','era_change',N,138,'御愼〓赤疱瘡一',True,''),
(1259,'正元','era_change',I,341,'天下飢僅疾疫',True,''),
(1259,'正元','era_change',K,108,'〓饉疫〓',True,'正嘉三年三月廿六日'),
(1278,'弘安','era_change',K,109,'疾疫',True,'建治四年二月廿九日'),
(1278,'弘安','era_change',N,139,'疾疫',True,'元年戊寅'),
(1311,'應長','era_change',K,110,'疾疫流行',True,'延慶四年四月廿七日'),
(1311,'應長','era_change',N,140,'疾疫',True,''),
(1326,'嘉曆','era_change',K,110,'疾疫流行井去年大地震一',True,'正中三年四月廿六日'),
(1326,'嘉曆','era_change',N,141,'變地震疾疫',False,'column assignment'),
(1329,'元德','era_change',K,110,'病事咳病',True,'嘉曆四年八月廿九日'),
(1329,'元德','era_change',N,141,'疾病',False,'column assignment'),
(1331,'元弘','era_change',N,141,'疫疾',False,'column assignment'),
(1342,'康永','era_change',N,143,'天地 疾疾、役',False,'OCR garbled; column assignment'),
(1345,'貞和','era_change',N,143,'風水疾疫一',True,'元年乙酉 十月廿一日'),
(1361,'康安','era_change',N,144,'疾疫疱瘡天變兵革等',True,'元年辛丑'),
(1362,'貞治','era_change',N,144,'兵革流病天(變地震)',True,'元年壬寅 九月廿三日'),
(1374,None,'narrative',K,111,'正月廿九日寅刻崩御御疱瘡云々',True,'Go-Kōgon died of 疱瘡, 應安七年'),
(1379,'康曆','era_change',N,145,'天變疾疫兵革',True,'元年己未'),
(1452,'享德','era_change',N,146,'(地)震疾疫飢饉',False,'column assignment'),
(1457,'長祿','era_change',N,146,'疱瘡ニ異言合',False,'column assignment'),
(1460,'寛正','era_change',N,146,'病患旱損',False,'元年庚辰; column assignment'),
]
rows=[]
for y,era,kind,src,fr,txt,sure,note in R:
    s,pid=src.split('|')
    rows.append(dict(year=y,new_era=era,kind=kind,source=s,pid=pid,frame=fr,text_verbatim=txt,year_sure=sure,note=note,
        ndl_url=f'https://dl.ndl.go.jp/pid/{pid}/1/{fr+1}  (frame+1 assumed, unverified)',version='era_chron v0.1'))
with open(P+'step8/era_chron_illness_v0.1.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
yrs=sorted({r['year'] for r in rows if r['year'] and r['year_sure']})
print('rows',len(rows),'by source',{s:sum(r['source']==s for r in rows) for s in ('一代要記','皇代記','皇年代畧記')})
print('sure years',len(yrs),yrs)
json.dump({'years_sure':yrs,'years_unsure':sorted({r['year'] for r in rows if r['year'] and not r['year_sure']})},open(P+'step8/era_chron_years.json','w'))
