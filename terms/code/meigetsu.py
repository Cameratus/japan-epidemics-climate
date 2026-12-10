"""Meigetsuki (明月記, Fujiwara no Teika) term hits, NDL Lab OCR of Kokusho kankokai ed.
vol.2 (PID 991254, 1207-1226) and vol.3 (PID 991255, 1227-1235). Vol.1 (1180-1206) is not
served by NDL Lab ("PID not allowed"). Year per frame from the page running head
(era+year+month), fuzzy-matched to eras 1206-1236 because OCR garbles heads (水元=承元,
嘉錄/嘉珠=嘉禄, 嘉藏=嘉禎); missing/garbled heads carry the previous year forward.
Text is never changed; matching uses the same explicit variant list as fujiki_compare.py.
Usage: python3 -I meigetsu.py <dir with 991254/ 991255/> ; writes terms/meigetsu/."""
import sys, os, re, json, glob, csv, collections
P = '/mnt/project-files/terms/'
ERAS = [('建永', 1206), ('承元', 1207), ('建暦', 1211), ('建曆', 1211), ('建保', 1213), ('承久', 1219), ('貞応', 1222), ('貞應', 1222),
        ('元仁', 1224), ('嘉禄', 1225), ('嘉祿', 1225), ('安貞', 1227), ('寛喜', 1229), ('寬喜', 1229), ('貞永', 1232), ('天福', 1233),
        ('文暦', 1234), ('文曆', 1234), ('嘉禎', 1235)]
KAN = {'元': 1, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9, '十': 10}
def kan(s):
    if s == '元': return 1
    if s.startswith('十'): return 10 + (KAN.get(s[1:], 0) if len(s) > 1 else 0)
    return KAN.get(s, None)
HEAD = re.compile(r'^(.{2})(元|[一二三四五六七八九十]{1,2})年')
STRICT = r'疫|癘|瘡|疱|皰|痘|疹|咳|痢|瘧|霍乱|霍亂|時気|時氣|天行|もがさ|モガサ|はしか|ハシカ|しはぶき|シハブキ|えやみ|エヤミ|わらはやみ|疫神'
GROUP = [('pestilence', r'疫|癘'), ('eruptive', r'瘡|疱|皰|痘|疹'), ('respiratory', r'咳|しはぶき|シハブキ'), ('bowel', r'痢|霍'), ('fever', r'瘧|時氣|時気|天行')]
def era_guess(two):
    best = None
    for n, y in ERAS:
        sc = sum(a == b for a, b in zip(two, n))
        if sc and (best is None or sc > best[0]): best = (sc, n, y)
    return best
def main(d):
    hits, frames, log = [], [], []
    for pid in ['991254', '991255']:
        prev = None
        for f in sorted(glob.glob(f'{d}/{pid}/{pid}_*.txt')):
            fr = int(re.search(r'_(\d+)\.txt$', f).group(1)); t = open(f, encoding='utf-8').read()
            m = HEAD.match(t.strip()); y = None; how = 'carry'
            if m:
                g = era_guess(m.group(1)); n = kan(m.group(2))
                if g and n: 
                    cand = g[2] + n - 1
                    if 1206 <= cand <= 1236 and (prev is None or 0 <= cand - prev <= 6): y, how = cand, f'head:{m.group(0)}->{g[1]}'
            if y is None: y = prev
            prev = y if y else prev
            frames.append((pid, fr, y, how))
            if y is None: continue
            for mm in re.finditer(STRICT, t):
                a, b = max(0, mm.start() - 25), mm.end() + 25
                hits.append(dict(pid=pid, frame=fr, year=y, year_how=how, term=mm.group(0),
                                 groups='|'.join(g for g, rx in GROUP if re.search(rx, mm.group(0))),
                                 kwic=t[a:b].replace('\n', ''), ndl_url=f'https://dl.ndl.go.jp/pid/{pid}/1/{fr}'))
    os.makedirs(P + 'meigetsu', exist_ok=True)
    with open(P + 'meigetsu/meigetsu_hits_v0.1.csv', 'w', newline='', encoding='utf-8') as fo:
        w = csv.DictWriter(fo, fieldnames=list(hits[0])); w.writeheader(); w.writerows(hits)
    fy = collections.Counter(y for _, _, y, _ in frames if y)
    hy = collections.Counter(h['year'] for h in hits)
    tc = collections.Counter(h['term'] for h in hits)
    json.dump({'frames': len(frames), 'frames_dated_by_head': sum(1 for x in frames if x[3] != 'carry'),
               'frames_per_year': dict(sorted(fy.items())), 'hits_per_year': dict(sorted(hy.items())),
               'term_counts': tc.most_common()}, open(P + 'meigetsu/meigetsu_summary_v0.1.json', 'w'), ensure_ascii=False, indent=1)
    print('frames', len(frames), 'head-dated', sum(1 for x in frames if x[3] != 'carry'), 'hits', len(hits))
    print('frames/yr', dict(sorted(fy.items())))
    print('hits/yr', dict(sorted(hy.items())))
    print('terms', tc.most_common(25))
if __name__ == '__main__': main(sys.argv[1])
