"""Compare Fujiki (ed.) 日本中世気象災害史年表稿 epidemic-term rows with our series, 901-1467.
Fujiki text uses mostly modern glyphs; we MATCH with an explicit variant list (old+new forms),
the stored text is never changed. Year = era start + era year - 1 (era table eras.py), so it is
comparable with our era-based years (Gregorian code in Fujiki shifts late-lunar-year rows).
Outputs terms/fujiki/: fujiki_epi_rows_v0.1.csv, compare_fujiki_v0.1.json"""
import csv, json, re, sys, collections
sys.path.insert(0, '/mnt/project-files/terms/code')
from eras import _E, pat
P = '/mnt/project-files/terms/'
ROWS = sys.argv[1]
# disease-specific variants (strict); kana names; mortality phrases
STRICT = r'疫|癘|瘡|疱|皰|痘|疹|咳|痢|瘧|霍乱|霍亂|時気|時氣|天行|もがさ|モガサ|はしか|ハシカ|しはぶき|シハブキ|しわぶき|えやみ|エヤミ|ゑやみ|わらはやみ|ワラハヤミ|疫神'
BROAD = STRICT + r'|天下病|世間病|病患|病悩|病惱|病事|病死|疾病|流行|はやり|ハヤリ|死者多|死者衆|頓死|多死|病'
GROUP = [('pestilence', r'疫|癘|えやみ|エヤミ|ゑやみ'), ('eruptive', r'瘡|疱|皰|痘|疹|もがさ|モガサ|はしか|ハシカ'),
         ('respiratory', r'咳|しはぶき|シハブキ|しわぶき'), ('bowel', r'痢|霍乱|霍亂'), ('fever', r'瘧|時気|時氣|天行|わらはやみ|ワラハヤミ')]
ERA = [(re.compile(pat(n).replace('國', '[國国]')), y) for n, y in sorted(_E, key=lambda e: -len(e[0]))]
TYPO = {'健保': '建保'}  # obvious era typos in Fujiki (logged)
def era_year(s):
    m = re.match(r'^(\D+)(\d+)$', s)
    if not m: return None
    name, n = m.group(1), int(m.group(2))
    name = TYPO.get(name, name)
    for rx, y in ERA:
        if rx.fullmatch(name): return y + n - 1
    return None
R = list(csv.DictReader(open(ROWS, encoding='utf-8')))
out, miss = [], collections.Counter()
for r in R:
    gy = int(r['greg_year']); gfix = ''
    if gy < 890:  # 7-digit code typo, e.g. 1500718 for 15000718
        gy = int(r['greg'][:4]); gfix = 'greg7'
    ey = era_year(r['era'])
    if ey is None: miss[r['era']] += 1
    y = ey if ey is not None else gy
    if not (901 <= y <= 1467): continue
    t = r['text']
    if re.search(BROAD, t):
        grp = [g for g, rx in GROUP if re.search(rx, t)]
        out.append(dict(rid=r['rid'], year=y, year_src='era' if ey else 'greg', greg=r['greg'], greg_fix=gfix,
                        era=r['era'], month=r['month'], leap=r['leap'], day=r['day'], region=r['region'],
                        strict=bool(re.search(STRICT, t)), groups='|'.join(grp), text=t,
                        orig_source=r['orig_source'], edition=r['edition'], pages=r['pages']))
with open(P + 'fujiki/fujiki_epi_rows_v0.1.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
fs = sorted({o['year'] for o in out if o['strict']}); fb = sorted({o['year'] for o in out})
S = json.load(open(P + 'step10/series_v0.4.json'))['series']
C = json.load(open(P + 'step7/compare_698_1467.json'))['years']
sets = {'ours_llm_outbreak': S['llm_outbreak'], 'ours_llm_severe': S['llm_severe'], 'ours_chronicle_terms': C['chronicles'],
        'ours_diaries': C['diaries'], 'fujikawa': C['fujikawa'], 'ogashima': C['ogashima']}
sets = {k: sorted(y for y in v if 901 <= y <= 1467) for k, v in sets.items()}
union_ours = sorted(set(sets['ours_llm_outbreak']) | set(sets['ours_chronicle_terms']) | set(sets['ours_diaries']))
res = {'n_fujiki_rows_total': len(R), 'n_epi_rows_broad': len(out), 'n_epi_rows_strict': sum(o['strict'] for o in out),
       'unmatched_eras': dict(miss), 'fujiki_strict_years': fs, 'fujiki_broad_years': fb, 'per_century': {}, 'overlap': {}}
F = set(fs)
for k, v in list(sets.items()) + [('ours_union_chron_diary', union_ours)]:
    V = set(v)
    res['overlap'][k] = dict(n=len(V), fujiki_strict=len(F), both=len(F & V), only_fujiki=sorted(F - V), only_this=sorted(V - F),
                             jaccard=round(len(F & V) / len(F | V), 3) if F | V else None)
for c in range(900, 1500, 100):
    lo, hi = max(c, 901), min(c + 99, 1467)
    inr = lambda s: {y for y in s if lo <= y <= hi}
    res['per_century'][str(c)] = {k: len(inr(v)) for k, v in list(sets.items()) + [('ours_union_chron_diary', union_ours), ('fujiki_strict', fs), ('fujiki_broad', fb)]}
# sources behind Fujiki-only years
U = set(union_ours)
src = collections.Counter(re.sub(r'[\d]+$', '', o['orig_source']) for o in out if o['strict'] and o['year'] not in U)
res['fujiki_only_years_sources'] = src.most_common(40)
res['fujiki_strict_sources_all'] = collections.Counter(re.sub(r'[\d]+$', '', o['orig_source']) for o in out if o['strict']).most_common(40)
res['fujiki_strict_editions'] = collections.Counter(o['edition'] for o in out if o['strict']).most_common(25)
json.dump(res, open(P + 'fujiki/compare_fujiki_v0.1.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: res[k] for k in ['n_fujiki_rows_total', 'n_epi_rows_broad', 'n_epi_rows_strict', 'unmatched_eras']}, ensure_ascii=False))
for k, v in res['overlap'].items(): print(k, {kk: vv for kk, vv in v.items() if kk not in ('only_fujiki', 'only_this')}, 'only_fujiki', len(v['only_fujiki']), 'only_this', len(v['only_this']))
print(json.dumps(res['per_century'], ensure_ascii=False))
print('fujiki-only sources', res['fujiki_only_years_sources'][:20])
