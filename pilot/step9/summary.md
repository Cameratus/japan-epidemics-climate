# Step 9 — event years vs central-Japan tree-ring δ18O (first pass)

**Climate series.** Nakatsuka et al. 2020, *Climate of the Past* 16:2153–2172, doi:10.5194/cp-16-2153-2020. NOAA file japan2020d18o-noaa.txt (downloaded 2026-12-07, 2617 years, 612 BCE–2005 CE, no missing values). It is a composite of 67 samples, given as anomalies from the 1961–1990 mean. Stored in pilot/raw/noaa (not in git).
- *From the paper:* the authors state that simple averaging does not give reliable low-frequency (multi-decadal) signals, because of age trends and level offsets; they correct for these with δ2H.
- I therefore high-passed the series (value minus the centred 31-year running mean) and test only year-to-year signals.
- *Sign:* higher δ18O ≈ lower summer relative humidity, i.e. a drier summer. This is inferred from the isotope model in the paper; I did not find it stated as a sentence there.

**Events.** The event year is year_structural (Adam's decision 2026-12-07). An entry counts if at least one record has a grounded excerpt.
- Primary set: entries that qualify in both runs.
- Sensitivity sets: entries that qualify in either run; both runs with the verifier's "odrzucic" (reject) excluded.
- Scope 698–1467.

**Method.** Superposed epoch analysis at lags −5…+5. p-values come from 10,000 random draws of the same number of years from 698–1467, two-sided.
- Two series: the signed anomaly, and the absolute anomaly. The absolute anomaly tests "extreme in either direction", because both drought and cold, wet summers can cause famine.
- No correction for multiple testing (11 lags × 2 series); about 1 nominally "significant" lag per row is expected by chance.

## Results (both runs, signed / absolute)

| Set | n years | Lag 0 | Lag −1 | Nominal p<0.05 |
|---|---|---|---|---|
| 飢饉 kikin "famine" (positive control) | 142 | −0.01 / +0.01 | −0.00 / −0.02 | lag −5 signed (+0.19) |
| 地震 jishin "earthquake" (negative control) | 278 | +0.01 / +0.05 | −0.05 / +0.02 | lags +1, +5 signed; lag 0 absolute |
| Fujikawa 痘瘡 "smallpox", model records | 7 | +0.27 / −0.12 | −0.20 / +0.01 | lag −2 absolute (n too small) |
| Fujikawa 痘瘡, all table rows (compiler's table) | 37 | +0.08 / −0.04 | −0.05 / +0.08 | none |

SD of the high-passed series is 0.6–0.8‰ (exact value in sea_results.json). All composites are tiny relative to it, and the sensitivity sets give the same picture.

## Reading
1. **The positive control fails.** Famine years as defined here carry no δ18O signal, and the earthquake control produces about as many "hits" as the famine control. In this form the method does not separate the two.
2. **Likely cause (hypothesis, partly checked):** 87 of the 142 famine years fall in 698–900, which is about every other year.
   - These are mostly court records of relief to individual provinces (賑給 shinkyū, "relief distribution"), often far from central Japan. They are not large famines.
   - After 900 the density falls to 4–15 per century: a change in recording, not in climate.
3. **Single well-known cases look plausible.**
   - 1180 (drought before the Yōwa famine of 1181): high-passed δ18O +1.18.
   - 1230–31 (Kangi famine): +0.50 and +0.80.
   - 1459 (before the Chōroku–Kanshō famine of 1460–61): +0.59.
   - These are anecdotes chosen from literature I already know, not a test.
4. **Fujikawa:** n=7 from the model is useless. The 37 compiler's table rows give a null result.

## What would make the comparison meaningful (not done)
- Define famine severity or extent: number of provinces, 天下 / 諸國 tenka / shokoku ("the whole realm" / "all provinces"), or multi-year sequences. This needs stable place extraction, which the model does not yet deliver (miejsca/zasieg differ in about 5% of entries between runs).
- Restrict to the region of the δ18O series (Kinai and Tōkai) or use regional series.
- Model the change in recording density over time, e.g. test within periods or against per-century baselines.
- Use the integrated δ18O+δ2H reconstruction from the same paper for longer timescales (to check if it is on NOAA).
- Earthquake "hits" at +1/+5 are consistent with chance. Corrected tests (FDR or a block bootstrap) are needed before reading anything.
