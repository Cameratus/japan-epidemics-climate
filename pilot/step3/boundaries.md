# Step 3 — chapter and table boundaries (2026-12-07)

Canonical text = NDL line boxes (`NNNNNNN.json`). Verified: per-frame `.txt` is exactly the concatenation of the
JSON `contenttext` in id order (frames 65, 66: char counts equal), so grounding can be done against boxes.
NDL JSON contains exact duplicate boxes (frame 65: 3, 66: 1, 67: 9) -> they are ALSO duplicated in the .txt.

## Fujikawa 1912, smallpox (痘瘡) — implemented in code/fujikawa_rows.py v0.1
Chapter: 痘瘡 starts frame 59 (p.85). Section 疫史 frame 62 (p.91). Section 痘科 heading on frame 67.
CORRECTION to step 1: the table does not end at 1342 and frame 67 is not only 痘科 — the table runs on
frame 67 up to 天保九年 (1838) and only then the prose and the 痘科 heading follow.

Table start, three independent signals (all present):
1. prose ends with 「…年次ヲ擧グレバ左ノ如シ」 ("listing the years, they are as follows");
2. header boxes 〔年次〕〔紀元〕〔西暦〕〔備考〕;
3. geometry: prose lines start at y≈935–960 and run to ≈2670; table cells start at fixed y bands:
   era 1020–1270 | kōki 1340–1520 | CE 1600–1790 | source 1840–1900 | remark ≥1900.
Table end: first long box starting in the prose band (y<1000) after the table:
   「以上、擧グルトコロハ、痘瘡流行ノ年次ヲ示スモノニシテ…」 ("the above shows the years of smallpox epidemics…"), frame 67 box 110.
Row assignment: each era cell is a row anchor (x); other cells go to the nearest anchor within 32 px;
boxes further away = continuation lines of a remark (flagged), attached to the row on their right
(also across frames: frame 66 boxes 3–7 continue the 天平寶字七年 row of frame 65).
Period sub-headers (奈良朝時代, 平安朝時代, 鑑倉時代[sic, OCR for 鎌倉], 室町時代, 江戶時代) sit in the kōki band.
Running heads (痘瘡 / 疫史) and page numbers are outside x 650–3450 and are dropped.

Result: 56 rows total, 37 within 735–1467. Date check (kōki − 660 == CE):
- CE unparsable (OCR): 正曆四年 'カルニ', 永久元年 '- 一二 -', 康治二年 '- 一四三', 安元元年 '- 一一五' (一 read as '-').
- mismatch: 天保九年 kōki 2498 (=1838) vs CE 一八三三 (out of scope anyway).
- 永久元年 kōki 一七七二 = 1112, but Eikyū 1 is normally 1113: OCR or Fujikawa? UNVERIFIED, check IIIF image.

## Ogashima 1893/4 (not yet implemented — step 4)
Famine scroll 飢饉之部 frames 15–59; earthquake scroll 地震之部 frames 327–411 (NDL TOC).
Geometry (frame 16): era name split into single-character boxes at y≈680–1040; kōki year written out
(一千三百六十二年) in a narrow parallel column at the same y; month y≈1060–1250; entry text from y≈1430.
Compiler's own voice is marked explicitly: 「○按スルニ…」 ("○ Note: considering …") – seen in both scrolls.
Source in round brackets after each excerpt: (續日本紀), (日本書紀), (類聚國史)…
