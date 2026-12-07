# Ogashima, 日本災異志, PID 770752 — access and OCR check (2026-12-07)

- https://lab.ndl.go.jp/dl/api/book/770752 -> 200. NDL metadata: 小鹿島果 編, published "1893" (PROJECT.md says 1894: discrepancy, unresolved), callNo 44-145, 450 frames.
- https://lab.ndl.go.jp/dl/api/book/fulltext/770752 -> 200, 4,016,896 bytes zip, 902 entries (per-frame txt+json, merged txt/jsonl).
- Access label on dl.ndl.go.jp/pid/770752: NOT VERIFIED (page is a JS app; label not read). Fulltext being served is strong but indirect evidence of インターネット公開.
- TOC (NDL): 第一巻 飢饉之部 1–90p frames 0015–0059; 第九巻 地震之部 1–168p frames 0327–0411; 第七巻 疫癘之部 0275–0308.
  Note NDL TOC spells 第五巻 霖雨之部 (PROJECT.md has 霪雨).
- Layout: table with columns era-year | kōki year (written out, e.g. 一千三百六十二年 = kōki 1362 = 702 CE) | month/day | entry + source in brackets.
- Flat .txt interleaves columns badly (see frame 16 and 328 samples in thread). Row reconstruction must use the JSON coordinates.
