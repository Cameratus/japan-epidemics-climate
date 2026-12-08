"""Era-change records whose stated reason is illness (改元 ... 依X也), from era chronologies
(一代要記, 皇代記, 皇年代畧記). Year = era-change year, resolved by (a) '元年+干支' matched against the
sexagenary year of nearby era starts, else (b) last '<era>N年' before 改元; validated against era start years.
Usage: python3 -I era_change.py PID fr_from fr_to source_label out.jsonl   v0.2 (last 元年+干支; wider 改..元 gap)"""
import json,re,sys
sys.path.insert(0,'/mnt/project-files/terms/code')
from eras import ERAS,kan2int
pid,a,b,label,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]
L=[json.loads(l) for l in open(f'/tmp/dl/{pid}/{pid}.jsonl')]
ST='甲乙丙丁戊己庚辛壬癸';BR='子丑寅卯辰巳午未申酉戌亥'
gz=lambda y:ST[(y-4)%10]+BR[(y-4)%12]
STARTS={y for _,y in ERAS}
ERA_RE='|'.join(e for e,_ in ERAS)
def era_start(name):
    for e,y in ERAS:
        if re.fullmatch(e,name): return y
NUM='元一二三四五六七八九十廿卅'
DIS=re.compile('疫|疾|瘡|病|咳|死|惱|患')
REASON=re.compile(r'改[^。依]{0,8}元[。、]?\s*依[ニ三]?([^也。]{1,24})[也。]|依([^也。改崩年日]{1,24})改元')
rows=[]
for fr in range(a,b+1):
    t=''.join(x['contenttext'] for x in L[fr])
    for m in REASON.finditer(t):
        reason=m.group(1) or m.group(2)
        if not DIS.search(reason): continue
        pre=t[max(0,m.start()-90):m.start()+len(m.group())]
        yrs=[]
        # (a) 元年+干支, matched with era names in a wider window
        win=t[max(0,m.start()-140):m.end()+40]
        cands=[era_start(x) for x in re.findall(ERA_RE,win)]
        for g in re.findall('元年([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])',pre)[-1:]:  # last one before 改元
            yrs+=[('gz',y) for y in cands if y and gz(y)==g]
        # (b) last explicit era-year before 改元
        ex=list(re.finditer('('+ERA_RE+')(['+NUM+']+)年',pre))
        if ex:
            e=ex[-1]; s=era_start(e.group(1)); n=1 if e.group(2)=='元' else kan2int(e.group(2))
            if s and n: yrs.append(('era',s+n-1))
        year=None;how=None
        for h,y in yrs:
            if y in STARTS: year,how=y,h; break
        rows.append({'pid':pid,'source':label,'frame':fr,'reason_verbatim':reason,'year':year,'year_how':how,
                     'year_candidates':yrs,'year_sure':year is not None,'excerpt':t[max(0,m.start()-50):m.end()+5],'parser':'era_change v0.2'})
with open(out,'w') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(label,len(rows),'illness-reason era changes;',sum(r['year_sure'] for r in rows),'dated')
for r in rows: print(r['frame'],r['year'],r['year_how'],r['reason_verbatim'],'|',r['excerpt'][-60:])
