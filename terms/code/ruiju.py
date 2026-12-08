"""Ruijū kokushi (PID 950692) book 173 災異七 疾疫 section: topical, so dated with its own sequential parser.
Headings: [EMPEROR天皇]ERA N年 or bare N年 (current era) followed by month. Year must not go backwards
(section is chronological) and must lie 698-892. Entries split at each year heading and each 'M月+ganzhi'.
Verbatim text kept. v0.1"""
import json,re,sys,bisect
sys.path.insert(0,'/home/user/tc'); from eras import ERAS,ENDS,kan2int
pid='950692'; f0,f1=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]
KATA=re.compile(r'[゠-ヿ぀-ゟ〃=＝ヽヾ゛゜\.\-\*+,、・〓\s]')
stream=[];pos=[]
for l in open('/mnt/project-files/terms/step2/cols_950692.jsonl'):
    c=json.loads(l)
    if not f0<=c['frame']<=f1: continue
    t=re.sub(r'^類.{0,2}國.{0,2}卷百七十三.{0,4}異七','',c['text'])  # running head
    if not t or len(KATA.findall(t))/len(t)>0.5: continue
    for ch in t: stream.append(ch); pos.append(c['frame'])
S=''.join(stream)
ERA_RE='|'.join(e for e,_ in ERAS); N='[元一二三四五六七八九十廿卅]{1,3}'
MON='(?:閏)?(?:正|[一二三四五六七八九十]{1,2})月'
GZ='[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥]'
yrx=re.compile('('+ERA_RE+')?('+N+')[年歲](?=(?:春|夏|秋|冬)?'+MON+')')
mrx=re.compile(MON+GZ)
cuts=[];era=None;era_y0=None;cur=None;years={}
yrx2=re.compile('(..)?('+N+')[年歲](?=(?:春|夏|秋|冬)?'+MON+')')
def fuzzy(two):  # one-character OCR error in a two-character era name
    out=[]
    for e,y in ERAS:
        names=[e] if '[' not in e else []
        plain=re.sub(r'\[([^\]])[^\]]*\]',r'\1',e)
        if len(plain)==2 and sum(a==b for a,b in zip(plain,two))==1: out.append((e,y))
    return out
for m in yrx2.finditer(S):
    g1,g2=m.group(1),m.group(2)
    exact=[(e,y) for e,y in ERAS if g1 and re.fullmatch(e,g1)]
    done=False
    for k in range(len(g2),0,-1):          # numeral suffixes: OCR doubling like 八八十四
        n=kan2int(g2[-k:]) if g2[-k:][0]!='十' or k==len(g2) or True else None
        if exact:
            e,y0=exact[0]; y=y0+n-1
            if 698<=y<=892 and (cur is None or y>=cur-1): era,era_y0,cur=e,y0,y; years[m.start()]=y; done=True; break
        elif era is not None:
            y=era_y0+n-1
            if cur<=y<=min(892,cur+15): cur=y; years[m.start()]=y; done=True; break
    if not done and g1 and cur is not None:
        fz=[(e,y0) for e,y0 in fuzzy(g1) if cur<=y0+kan2int(g2)-1<=cur+15]
        if fz:
            e,y0=min(fz,key=lambda t:t[1]); era,era_y0=e,y0; cur=y0+kan2int(g2)-1; years[m.start()]=cur
ys=sorted(years)
cuts=sorted(set([0]+ys+[m.start() for m in mrx.finditer(S)]+[len(S)]))
n=0
with open(out,'w') as fo:
    for a,b in zip(cuts,cuts[1:]):
        i=bisect.bisect_right(ys,a)-1
        if i<0: continue
        y=years[ys[i]]; t=S[a:b]
        if len(t)<3: continue
        fo.write(json.dumps({'pid':pid,'eid':f'{pid}-{n:05d}','year':y,'year_hi':y,'year_sure':True,'frame':pos[a],'text':t,'dating':'ruiju v0.1'},ensure_ascii=False)+'\n'); n+=1
print('entries',n,'year headings',len(ys),'range',years[ys[0]],years[ys[-1]],file=sys.stderr)
