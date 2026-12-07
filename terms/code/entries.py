"""Split chronicle column stream into entries (○/〇 and year headings) and date them.
Year logic: book headers (卷第N 起...年...盡) reset the year (forward jumps allowed);
'ERA N年' headings accepted if y in [cur,cur+1]; bare 'N年(season)(month)' headings accepted only
if they give exactly cur+1 under the current era; '改...爲ERA元年' switches era.
Detection tolerates glyph variants; stored text is verbatim."""
import json,re,sys
sys.path.insert(0,'/home/user/tc')
from eras import ERAS,kan2int
pid,src,out,body_start=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
init_era=sys.argv[5] if len(sys.argv)>5 else None  # e.g. 文武:697
KATA=re.compile(r'[゠-ヿ぀-ゟ〃=＝ヽヾ゛゜\.\-\*+,、・〓\s]')
def is_kunten(t): return (not t) or len(KATA.findall(t))/len(t)>0.5
cols=[json.loads(l) for l in open(src)]
stream=[];pos=[]
for c in cols:
    if c['frame']<body_start or is_kunten(c['text']): continue
    for ch in c['text']: stream.append(ch);pos.append(c['frame'])
S=''.join(stream)
ERA_RE='|'.join(e for e,_ in ERAS)
def era_start(name):
    for e,y in ERAS:
        if re.fullmatch(e,name): return y
N='[元一二三四五六七八九十廿卅]{1,3}'
MON=r'(?=([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])?(春|夏|秋|冬)(正月|[二三四五六七八九十]{1,2}月|閏))'
MONOPT=r'(?=([甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])?(春|夏|秋|冬)?(正月|[二三四五六七八九十]{1,2}月|閏))'
BOOK=re.compile(r'起[「」\]\[]?('+ERA_RE+r')?[「」]?('+N+r')[年歲歳](?:[^盡起]{0,14}盡[「」]?('+ERA_RE+r')?('+N+r')?)?')
EHEAD=re.compile(r'('+ERA_RE+r')('+N+r')[年歲歳]'+MONOPT)
BHEAD=re.compile(r'(?<![年月日自去以至限依從迄盡起])('+N+r')[年歲歳]'+MON)
CHG=re.compile(r'[爲為]('+ERA_RE+r')元[年歲歳]')
ev=[]
for m in BOOK.finditer(S): ev.append((m.start(),'book',m))
for m in EHEAD.finditer(S): ev.append((m.start(),'ehead',m))
for m in BHEAD.finditer(S): ev.append((m.start(),'bhead',m))
for m in CHG.finditer(S): ev.append((m.start(),'chg',m))
ev.sort(key=lambda e:(e[0],e[1]!='ehead'))
era=None;cur=None;bend=None
ST='甲乙丙丁戊己庚辛壬癸';BR='子丑寅卯辰巳午未申酉戌亥'
if init_era: n,y=init_era.split(':'); era=(n,int(y)); cur=int(y)
years=[];log={'book':0,'ehead':0,'bhead':0,'chg':0,'rej':0}
for p,k,m in ev:
    if k=='chg':
        era=(m.group(1),era_start(m.group(1))); log['chg']+=1; continue
    if k in('book','ehead'):
        if m.group(1): e=(m.group(1),era_start(m.group(1)))
        elif era: e=era
        else: log['rej']+=1; continue
        y=e[1]+kan2int(m.group(2))-1
        ok = (cur is None) or (k=='book' and y>=cur) or (k=='ehead' and cur<=y<=cur+1 and (bend is None or y<=bend))
        if ok:
            if k=='book':
                e2=(m.group(3),era_start(m.group(3))) if m.group(3) else e
                bend=e2[1]+kan2int(m.group(4))-1 if m.group(4) else y
            era=e
            if y!=cur: years.append((p,y,k,m.group(0)))
            cur=y; log[k]+=1
        else: log['rej']+=1
    else:
        if not era: continue
        y=era[1]+kan2int(m.group(1))-1
        gz=m.group(2)
        gz_ok = gz is not None and gz==ST[(y-4)%10]+BR[(y-4)%12]
        sak=re.match(r'[^。]{0,6}?(春|夏|秋|冬)(正月|[二三四五六七八九十]{1,2}月)[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]朔',S[m.end():m.end()+16]) or re.match(r'[^。]{0,4}?(春|夏|秋|冬)(正月|[二三四五六七八九十]{1,2}月)[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]朔',S[m.end(1)+1:m.end(1)+16])
        if cur is not None and ((y==cur+1 and (bend is None or y<=bend or sak)) or (gz_ok and cur<y<=cur+3)):
            if gz_ok: log['gz']=log.get('gz',0)+1
            years.append((p,y,k,m.group(0))); cur=y; log['bhead']+=1
SEP='[○〇」』]' if pid=='991093' else '[○〇]'  # Nihon koki in this edition separates items with 」/』
BOOKGAP=4  # bigger jumps = lost books / chronicle boundary, not missed headings
cuts=sorted(set([0]+[m.start() for m in re.finditer(SEP,S)]+[p for p,_,_,_ in years]+[len(S)]))
yi=0;ycur=None;n=0
with open(out,'w') as fo:
    for a,b in zip(cuts,cuts[1:]):
        while yi<len(years) and years[yi][0]<=a: ycur=years[yi][1]; yi+=1
        nxt=years[yi][1] if yi<len(years) else None
        t=S[a:b]
        if not t.strip('○〇」』'): continue
        hi=ycur if (ycur is None or nxt is None or nxt-ycur<=1 or nxt-ycur>BOOKGAP) else nxt-1
        fo.write(json.dumps({'pid':pid,'eid':f'{pid}-{n:05d}','year':ycur,'year_hi':hi,'year_sure':hi==ycur and ycur is not None,'frame':pos[a],'text':t},ensure_ascii=False)+'\n'); n+=1
ys=[y for _,y,_,_ in years]
gaps=[(a,b) for a,b in zip(ys,ys[1:]) if b-a>1]
print(pid,'entries',n,log,'range',ys[0] if ys else None,ys[-1] if ys else None,'n years',len(set(ys)),'gaps',gaps[:30],file=sys.stderr)
if len(sys.argv)>6:
    for p,y,k,g in years: print(y,k,g,repr(S[max(0,p-12):p+16]),file=sys.stderr)
