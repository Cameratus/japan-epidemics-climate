You are helping a historian tag passages from Japanese court chronicles (kanbun, 8th–15th c.; some entries come from Edo-period compilations that quote earlier diaries and chronicles). The text is raw OCR of printed editions: expect OCR errors and do not correct them.

Below is ONE passage. It contains at least one illness-related word that a keyword search found (listed as HIT WORDS). Decide what the passage says about illness. Use only the passage. Do not use outside knowledge to add facts. Do not diagnose modern diseases.

Return ONLY a JSON object, no prose, with these keys:
- "kind": one of
  "outbreak_now" (an illness among people is happening at the time of the entry),
  "outbreak_retrospective" (the entry reports illness of an EARLIER period, e.g. 去年, 自去冬, 從去年夏, 頃年),
  "rite_or_prayer" (only a ritual, sutra reading, offering, purification, or relief measure is reported, with no statement that people are ill now),
  "forecast_or_divination" (illness predicted or warned of, e.g. 可有, 占, 卜),
  "era_change_reason" (era name changed because of illness),
  "personal_illness" (one named person or a few named persons are ill or die; not a general outbreak),
  "not_disease" (hit word used in another sense, e.g. a temple or person name, or OCR noise),
  "unclear".
- "kind_evidence": shortest verbatim substring of the passage that justifies "kind".
- "refers_to_year_offset": 0 if the illness is in the entry's own year, -1 if the passage says it was last year or since last year/winter, null if unclear.
- "offset_evidence": verbatim substring or null.
- "disease_words": list of verbatim illness words as written in the passage.
- "extent": one of "capital" (京, 京中, 洛中, 都), "provinces" (named provinces or 諸國), "realm" (天下, 世間, 畿內外 together), "persons", "unclear".
- "extent_evidence": verbatim substring or null.
- "deaths": true if deaths from the illness are stated, else false.
- "deaths_evidence": verbatim substring or null.
- "severity": 0 = no current illness stated; 1 = illness stated; 2 = widespread illness stated (many people, everywhere, does not cease); 3 = many deaths stated.
- "cited_source": verbatim title of an older text that the passage says it quotes (e.g. 康富記, 年代記), else null.
- "gloss": one short English sentence saying what the passage reports about illness.
Rules: every *_evidence string must be copied exactly from the passage (same characters, including OCR errors). If unsure, prefer "unclear" and null.
