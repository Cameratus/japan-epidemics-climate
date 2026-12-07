# Ogashima parser v0.2 — what changed and effect (2026-12-07)

Error types found in v0.1 undated entries (kikin 35 / jishin 125):
1. junk clusters in the era band (stray OCR marks レ, V, 〇, running head 飢饑之部) were opening a new era context and wiping the year;
2. kōki cells with OCR junk (千→チ/下, 二→ニ, 一→-/ー, 十→+, 年→幹) not recognised as kōki;
3. era present, kōki cell missing.

Fixes (one per type):
1. era-band clusters classified era / kōki / junk; junk ignored and logged (seglog_*.txt);
2. kōki = numeral-like cluster (≥60% numeral chars + 千/百 marker); repairs applied ONLY to the numeric field, every repair flagged;
3. era arithmetic: kōki base per era name (kōki − year number) from ≥2 clean kōki readings of the SAME compilation; fills missing kōki (flagged) and flags conflicts.

Result (scope 698–1467):            v0.1        v0.2
  famine entries / undated           170 / 25    156 / 4
  earthquake entries / undated       1038 / 105  1013 / 17
  kōki column vs era arithmetic conflicts: famine 4, earthquakes 7 (flagged, not resolved)
  chronological back-jumps >1 yr: 1 each. Famine: 慶雲三年 column kōki 1362 (=702) vs era arithmetic 706 → conflict caught.
  Earthquakes: 正平三年 1348 after 1352 is not an error: Northern and Southern court era names are interleaved.
Remaining known failure: frames 339, 340, 352 (long aftershock lists in compressed layout) – ~70 date cells whose
"地震" body got attached to neighbours. Affects counts per year, not which years have earthquakes.
