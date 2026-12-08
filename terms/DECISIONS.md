# Terms study — decision log

- 2026-12-07 Adam: do a nosology-agnostic study of the sources' own disease terms over time, then compare with climate; avoid Fujikawa-driven selection bias.
- 2026-12-07 Claude (step 1): scoping of disease-neutral pools in terms/SCOPING.md. Ogashima 疫癘之部 verified to exist (PID 770752 fr 275–308). Kokushi taikei chronicles verified downloadable via NDL Lab. Awaiting Adam's pick of pool before bulk work.
- 2026-12-07 ~14:00 UTC Adam went to sleep (~9–10 h); coordinator: proceed with the most defensible pool, model-free only, log every choice, leave hard-to-reverse choices for the morning.
- Claude: primary pool = chronicle full text (Kokushi taikei 1901, NDL Lab OCR), starting with layer 1 (続日本紀 991092; 日本後紀/続日本後紀/文徳実録 991093; 三代実録 991094). Compiler lists (Ogashima 疫癘之部, Fujikawa 疫病年表) used only as comparison. Reversible.
- Claude: segmentation (code/segment.py): reading order from NDL boxes; headnotes = boxes entirely above the main text block (per-frame threshold); kunten-only columns (>50% kana) dropped from the matching stream. Verbatim characters kept.
- Claude: entries split at ○/〇 (Nihon kōki also 」/』, which that edition uses as item separators). Dating (code/entries.py): book headers 起…盡, era headings, bare N年+season headings, sexagenary-year check, 改…爲ERA元年. Glyph variants (寶/寳/賓…) used ONLY for detecting headings. Entries in blocks between missed headings get year..year_hi (year_sure=false). Era table to 889 from Claude's knowledge: to be checked against an authoritative table.
- Claude: term counting = ENTRIES containing a verbatim string (seed list v0.1 in code/term_counts.py; groups are reading aids, not a nosology). No normalization; variant glyphs are separate terms.
- Claude: candidate discovery without a model: all n-grams containing a sickness-radical character (U+7592–U+7675) — step3/candidate_ngrams_radical104.csv. Needs human confirmation.
- Claude: record-type tags (forecast/ritual/welfare/personal/event) by deterministic cue lists (code/record_types.py) — reading aid; only 'event' goes to climate tests.
- Claude: Ogashima 疫癘之部 parsed with a copy of the pilot parser (code/ogashima_eki.py: era cluster may carry a date tail). Fujikawa 疫病年表 parsed by heading regex (code/fujikawa_ekibyo.py). Pilot code/outputs untouched.
- Claude: layer 2 added: Nihon kiryaku 後篇 (991095 fr 395–602) and Hyakurenshō (991104 fr 7–180), dated by entries2.py v0.2 (best monotone path over year-heading candidates). v0.2 was worse than v0.1 on Shoku Nihongi (±1-year shifts), so layer 1 keeps v0.1.
- Claude: era table extended to 1260; validated against 112 era/year pairs from Ogashima and Fujikawa (3 disagreements = Fujikawa OCR digits).
- Claude: spine (code/spine.py) = one chronicle per period, to avoid double counting.
- Claude: climate test lag −1 looked at because famine showed it: post hoc; ~30 tests uncorrected. Exploratory only.
- OPEN for Adam: how to extend the pool after 1036 (Hyakurenshō is thin and abridged).
- 2026-12-08 Adam: go with NDL chronicles (A) AND try diaries (B). Card closed on his words.
- Claude: B access: container cannot reach wwwap.hi.u-tokyo.ac.jp; the built-in browser on Adam's Mac can. Direct calls to the site's search API return 403, so only the normal search UI, at human pace. Terms (faq/db.html): academic use only; no modification/redistribution of search results without permission; cite the DB. => raw hit lists stay in /mnt/project-files/terms/shiryo (gitignored); only derived counts go to git.
- Claude: DB text uses partly modern glyphs (e.g. 読経, not 讀經) → B terms must be searched in the DB's own forms; glyph-variant comparisons only within NDL pool.
- Claude: kokiroku denominators per 25 yr collected (terms/shiryo/denominators_kokiroku.json). Very uneven (1000–1024: 34 days; 1100–1124: 8,922).
- 2026-12-08 Adam: goal is NOT proving smallpox; goal = what the sources say about epidemics vs independent climate + an epidemic series with original terms and source attribution (for philological critique and term history). LLM context step = tagging, with a Japanologist collaborator.

## 2026-12-08 — B: diary yearly counts saved
- terms/shiryo/kokiroku_yearly_counts.json: per-western-year counts of diary day-records for 24 terms (derived counts only; raw hits not kept, per DB terms).
- Era→year conversion done with an era-start table 889–1492; post-1470 eras skipped; table for 1260–1467 to be validated against compiler pairs.
- 時行 flagged as frequently non-disease; not used as a disease series without KWIC check.
