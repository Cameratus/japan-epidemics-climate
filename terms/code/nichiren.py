"""Nichiren's writings (高祖遺文録, 1935 one-volume ed., NDL PID 1131122, NDL Lab OCR) as a
TESTIMONY layer: every disease/famine term hit with KWIC, the work title from the frame running
head, and the era-year expressions found near the hit (the years the passage talks about).
Writing dates are editorial and not extracted here; passages are rhetoric, not counts.
Text never changed; variant list as in fujiki_compare.py plus famine terms.
Usage: python3 -I nichiren.py <dir with 1131122_*.txt>  -> terms/nichiren/"""
import sys, re, glob, csv, json, os, collections
P = '/mnt/project-files/terms/'
DIS = r'疫|癘|瘡|疱|皰|痘|疹|咳|痢|瘧|霍亂|時氣|天行|もがさ|はしか|しはぶき|えやみ|やくびやう|疫病'
FAM = r'飢饉|飢渇|餓死|飢|饑'
ERAS = [('貞應', 1222), ('貞応', 1222), ('元仁', 1224), ('嘉祿', 1225), ('嘉禄', 1225), ('安貞', 1227), ('寛喜', 1229), ('寬喜', 1229),
        ('貞永', 1232), ('天福', 1233), ('文曆', 1234), ('嘉禎', 1235), ('曆仁', 1238), ('延應', 1239), ('仁治', 1240), ('寛元', 1243),
        ('寶治', 1247), ('宝治', 1247), ('建長', 1249), ('康元', 1256), ('正嘉', 1257), ('正元', 1259), ('文應', 1260), ('文応', 1260),
        ('弘長', 1261), ('文永', 1264), ('建治', 1275), ('弘安', 1278)]
NUM = {'元': 1, '一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}
def kan(s):
    if s == '元': return 1
    if '十' in s:
        a, _, b = s.partition('十'); return (NUM.get(a, 1) if a else 1) * 10 + (NUM.get(b, 0) if b else 0)
    return NUM.get(s)
ERX = re.compile('(' + '|'.join(n for n, _ in ERAS) + r')(元|[一二三四五六七八九十]{1,3})年')
EY = dict(ERAS)
TITLE = re.compile(r'^(.{1,20}?)[（(]遺')
def main(d):
    rows = []
    for f in sorted(glob.glob(f'{d}/1131122_*.txt')):
        fr = int(re.search(r'_(\d+)\.txt$', f).group(1)); t = open(f, encoding='utf-8').read().replace('\n', '')
        m = TITLE.match(t); title = m.group(1) if m else ''
        dates = [(x.start(), EY[x.group(1)] + kan(x.group(2)) - 1, x.group(0)) for x in ERX.finditer(t) if kan(x.group(2))]
        for kind, rx in (('disease', DIS), ('famine', FAM)):
            for h in re.finditer(rx, t):
                near = [(abs(p - h.start()), y, s) for p, y, s in dates if abs(p - h.start()) <= 150]
                near.sort()
                rows.append(dict(frame=fr, title=title, kind=kind, term=h.group(0),
                                 near_years='|'.join(str(y) for _, y, _ in near[:3]), near_exprs='|'.join(s for _, _, s in near[:3]),
                                 kwic=t[max(0, h.start() - 40):h.end() + 40], ndl_url=f'https://dl.ndl.go.jp/pid/1131122/1/{fr}'))
    os.makedirs(P + 'nichiren', exist_ok=True)
    with open(P + 'nichiren/nichiren_hits_v0.1.csv', 'w', newline='', encoding='utf-8') as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    dis = [r for r in rows if r['kind'] == 'disease']
    S = {'n_hits': len(rows), 'n_disease': len(dis), 'n_famine': len(rows) - len(dis),
         'disease_terms': collections.Counter(r['term'] for r in dis).most_common(),
         'disease_hits_with_near_year': sum(1 for r in dis if r['near_years']),
         'near_years_disease': collections.Counter(int(y) for r in dis for y in r['near_years'].split('|')[:1] if y).most_common(),
         'near_years_famine': collections.Counter(int(y) for r in rows if r['kind'] == 'famine' for y in r['near_years'].split('|')[:1] if y).most_common(),
         'titles_most_disease': collections.Counter(r['title'] for r in dis).most_common(15)}
    json.dump(S, open(P + 'nichiren/nichiren_summary_v0.1.json', 'w'), ensure_ascii=False, indent=1)
    for k, v in S.items(): print(k, v if not isinstance(v, list) else v[:20])
if __name__ == '__main__': main(sys.argv[1])
