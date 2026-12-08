# Step 9b — famine tags in code and drought-tagged famines vs δ18O (2026-12-08)

Code: code/famine_tags.py (tagger "famine_tags v0.1").
Outputs:
- step9b/famine_tags.jsonl: 152 entries, every match stored with its position.
- sea_by_cause.json, sea_by_headline_cause.json
- era_inconsistent.json

## Tags (exact substring match on body_verbatim; no model; text not normalised)

| Tag | Patterns | Entries |
|---|---|---|
| drought | 旱 kan "drought", 不雨 fu-u "no rain" | 32 (headline only: 11) |
| rain/flood | 霖雨 rin'u "long rains", 淫雨, 大雨, 大水, 洪水, 霖 | 15 (6) |
| wind/storm | 大風, 暴風, 風雨, 颶風 | 10 (1) |
| cold | 寒, 霜, 雪, 冷 | 3 |
| epidemic | 疫 eki "epidemic" | 35 (18) |
| relief | 賑 shin "relief" | 81 |
| tax exemption | 免 men | 9 |
| rice | 稻/稲 ine, 米 kome | 25 |
| five grains | 五穀 gokoku | 11 |
| grain, generic | 穀 koku | 33 |
| millet | 粟 awa, 黍 kibi, 稗 hie | 4 |
| wheat/barley | 麥/麦 mugi | 0 |
| beans | 豆 mame | 3 |

- Scale: 81 entries name 天下/諸國 etc. or ≥3 provinces; 53 name a central province.
- Provinces named per entry: 66 entries name none, 31 name one, and the maximum is 25.

## Result

| Set | n years | Famine year (lag 0) | Year before (lag −1) |
|---|---|---|---|
| Drought anywhere in body | 32 | +0.02 | −0.03 |
| Drought not rain | 29 | +0.05 | −0.02 |
| Drought in compiler's headline | 11 | −0.04 | −0.03 |
| Rain/flood in headline | 6 | −0.11 | +0.40 |

Values are in ‰. The null distribution is stratified by century. Nothing is distinguishable from chance at lag 0 or −1.

δ18O (high-passed) at the 11 drought-headline years:

| Year | Value |
|---|---|
| 719 | −0.91 |
| 908 | +0.34 |
| 917 | +0.32 |
| 1082 | +0.94 |
| 1185 | −0.28 |
| 1257 | +0.04 |
| 1322 | −0.24 |
| 1349* | −1.29 |
| 1360 | −0.39 |
| 1362 | +0.74 |
| 1369 | +0.13 |

\*Corrected year; see the structural year errors below.

Even years in which the compiler names a great drought (大旱 taikan) show both signs.

## Caveats found while doing this
1. **Body ≠ one year.** Long bodies mix several months and sometimes the previous year. For example, 1231: 去年自六月至七月六十日間大旱, kyonen roku-gatsu yori shichi-gatsu ni itaru rokujū-nichi no aida taikan, "last year, from the 6th to the 7th month, 60 days of great drought". So a tag in the body may belong to another year. Headline-only tags avoid this but leave n=11.
2. **Structural year errors.** An era-arithmetic audit of 1,117 Ogashima entries finds 8 that are inconsistent within their era (era_inconsistent.json).
   - Example: 正平四年 Shōhei 4 has kōki read by OCR as 二千十年, which gives 1350; the correct year is 1349.
   - Example: 慶雲三年 Keiun 3 gives 702; the correct year is 706.
   - Fix for parser v0.3: prefer era arithmetic over kōki when the era base is well established.
3. **Power.** With SD 0.71‰ and n=11, only effects larger than about 0.4‰ are detectable.
4. **Rice-centred records** (Adam, 2026-12-08): no 麥 mugi "wheat/barley" anywhere in the scroll. Grain terms may reflect what the bureaucracy recorded, not what was grown. This is a candidate separate study.

## Reading (hypothesis)
Even drought-attributed famine years do not line up with high δ18O in this composite. Either:
- (a) the drought was regional and outside the sampled area,
- (b) high-frequency δ18O in this series is not a good drought indicator for these years, or
- (c) the year attribution of events within Ogashima's entries is too loose.

The climate-series side (which Nakatsuka series, which variables he correlates) sits in the terminology thread.
