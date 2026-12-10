"""Classify Nichiren disease hits (nichiren_hits_v0.1.csv) by rule into: false (はしか = はしかず/
はしかみ 'not equal to'/'ginger', 天行 = bodhisattva practice), quotation (sutra citation),
historical (past epochs: Bussho, Kobo 818...), contemporary (去年/今年/近年/正嘉/正元/世間/國中...),
other. Writing year = colophon 'eraN年…月…日 日蓮' found in frames with the same running-head
title (editorial, flagged). Rules are a first pass for a Japanologist to correct."""
import csv, re, json, collections, glob, sys
sys.path.insert(0, '/mnt/project-files/terms/code')
from nichiren import ERX, EY, kan, TITLE
P = '/mnt/project-files/terms/'
D = sys.argv[1]
col = {}
for f in sorted(glob.glob(f'{D}/1131122_*.txt')):
    t = open(f, encoding='utf-8').read().replace('\n', '')
    m = TITLE.match(t); title = m.group(1) if m else ''
    for x in re.finditer(ERX.pattern + r'.{0,6}?月.{0,6}?日.{0,4}?日蓮', t):
        mm = ERX.match(x.group(0))
        if mm and kan(mm.group(2)): col.setdefault(title, []).append(EY[mm.group(1)] + kan(mm.group(2)) - 1)
def cls(r):
    k, t = r['kwic'], r['term']
    if t == 'はしか' or (t == '天行' and re.search(r'菩薩|地', k)): return 'false'
    if re.search(r'弘仁|欽明|守屋|物部|蘇我|用明|三代の國王|天竺|摩竭提|阿闍世|漢土|陳の世', k): return 'historical'
    if re.search(r'去年|今年|近年|正嘉|正元|此世間|國に充滿|此國|日本國の|萬民既|大半', k): return 'contemporary'
    if re.search(r'經ニ云|經に云|經ニ|云云|云ク|所謂|七難|疾疫ノ難|若有|金光明|仁王|藥師|大集', k): return 'quotation'
    return 'other'
R = list(csv.DictReader(open(P + 'nichiren/nichiren_hits_v0.1.csv', encoding='utf-8')))
out = []
for r in R:
    if r['kind'] != 'disease': continue
    r['class'] = cls(r); ys = col.get(r['title'], [])
    r['colophon_year'] = collections.Counter(ys).most_common(1)[0][0] if ys and r['title'] else ''
    out.append(r)
with open(P + 'nichiren/nichiren_disease_classified_v0.1.csv', 'w', newline='', encoding='utf-8') as fo:
    w = csv.DictWriter(fo, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(collections.Counter(r['class'] for r in out))
for r in out:
    if r['class'] == 'contemporary': print(r['frame'], r['title'][:12], r['colophon_year'], r['near_exprs'], '|', r['kwic'][20:80])
