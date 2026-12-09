"""Entry segmentation + dating v0.2 (model-free) for chronicle OCR streams.
Dating = best monotone path through ALL candidate year headings (dynamic programming):
candidates: book headers (卷…起ERA N年), era headings (ERA N年 + month), bare headings (N年 + season/month/day);
a bare N年 gets one candidate value per era in which N is valid. Score: heading strength (+ sexagenary-year match
next to the heading, + column start) minus penalty for skipped years; years never go backwards.
Glyph classes used only to detect headings; stored text is verbatim."""
import json,re,sys,bisect
sys.path.insert(0,'/home/user/tc')
from eras import ERAS,kan2int
pid,src,out,f0,f1,ylo,yhi=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7])
SEP=sys.argv[8] if len(sys.argv)>8 else '[○〇]'
KATA=re.compile(r'[゠-ヿ぀-ゟ〃=＝ヽヾ゛゜\.\-\*+,、・〓\s]')
def is_kunten(t): return (not t) or len(KATA.findall(t))/len(t)>0.5
stream=[];pos=[];cst=[]
for l in open(src):
    c=json.loads(l)
    if not(f0<=c['frame']<=f1) or is_kunten(c['text']): continue
    cst.append(len(stream))
    for ch in c['text']: stream.append(ch);pos.append(c['frame'])
S=''.join(stream)
ST='甲乙丙丁戊己庚辛壬癸';BR='子丑寅卯辰巳午未申酉戌亥'
def gz(y): return ST[(y-4)%10]+BR[(y-4)%12]
E2=sorted(ERAS,key=lambda t:t[1]); ends={}
for (e,y),(e2,y2) in zip(E2,E2[1:]+[('',E2[-1][1]+40)]): ends[e]=max(y,y2)
from eras import ENDS; ends.update(ENDS)
ERA_RE='|'.join(e for e,_ in ERAS)
N='[元一二三四五六七八九十廿卅]{1,3}'
MO=r'(?:[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])?(?:春|夏|秋|冬)?(?:正月|[二三四五六七八九十]{1,2}月|閏)'
pats=[('book',re.compile(r'卷[^起。]{0,8}起[「」\]\[]?('+ERA_RE+r')[「」]?('+N+r')[年歲歳]'),3.0),
 ('ehead',re.compile(r'('+ERA_RE+r')('+N+r')[年歲歳](?='+MO+')'),2.0),
 ('bare',re.compile(r'(?<![年月日自去以至限依從迄盡起今同])()('+N+r')[年歲歳](?=(?:[甲乙丙丁戊己庚辛壬癸][子丑寅卯辰巳午未申酉戌亥])?(?:春|夏|秋|冬)(?:正月|[二三四五六七八九十]{1,2}月|閏)|(?:正月|[二三四五六七八九十]{1,2}月)[一二三四五六七八九十廿卅朔]{1,3}日)'),1.0)]
cand=[]
for kind,rx,w in pats:
    for m in rx.finditer(S):
        p=m.start(); n=kan2int(m.group(2))
        cs=cst[bisect.bisect_right(cst,p)-1]; pre=S[max(cs,p-6):p]; atcol=(p-cs)<=5
        eras=[(e,y) for e,y in ERAS if re.fullmatch(e,m.group(1))] if m.group(1) else [(e,y) for e,y in ERAS if y+n-1<=ends[e]]
        for e,y0 in eras:
            y=y0+n-1
            if not(ylo<=y<=yhi): continue
            g=gz(y); after=S[m.end():m.end()+3]
            bonus=(1.5 if (g[0] in pre and g[1] in pre) or after.startswith(g) else 0)+(0.5 if atcol else 0)
            cand.append((p,y,w+bonus,kind,m.group(0)))
cand.sort()
# DP: best path, y non-decreasing, strictly increasing between chosen nodes
K=400; best=[0.0]*len(cand); prev=[-1]*len(cand)
for i,(p,y,w,k,g) in enumerate(cand):
    best[i]=w-0.3*max(0,y-ylo); 
    for j in range(max(0,i-K),i):
        pj,yj,_,_,_=cand[j]
        if yj<y and pj<p:
            s=best[j]+w-0.6*(y-yj-1)
            if s>best[i]: best[i]=s;prev[i]=j
i=max(range(len(cand)),key=lambda i:best[i]-0.3*max(0,yhi-cand[i][1]))
path=[]
while i>=0: path.append(cand[i]); i=prev[i]
path=path[::-1]
cuts=sorted(set([0]+[m.start() for m in re.finditer(SEP,S)]+[p for p,*_ in path]+[len(S)]))
yi=0;ycur=None;n=0
with open(out,'w') as fo:
    for a,b in zip(cuts,cuts[1:]):
        while yi<len(path) and path[yi][0]<=a: ycur=path[yi][1]; yi+=1
        nxt=path[yi][1] if yi<len(path) else None
        t=S[a:b]
        if not t.strip('○〇」』'): continue
        hi=ycur if (ycur is None or nxt is None or nxt-ycur<=1 or nxt-ycur>4) else nxt-1
        fo.write(json.dumps({'pid':pid,'eid':f'{pid}-{n:05d}','year':ycur,'year_hi':hi,'year_sure':hi==ycur and ycur is not None,'frame':pos[a],'text':t,'dating':'entries2 v0.2'},ensure_ascii=False)+'\n'); n+=1
ys=[y for _,y,*_ in path]
gaps=[(a,b) for a,b in zip(ys,ys[1:]) if b-a>1]
print(pid,f0,f1,'entries',n,'cands',len(cand),'path',len(path),'range',ys[0],ys[-1],'gaps',gaps,file=sys.stderr)
