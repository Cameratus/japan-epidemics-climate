EPIDEMIC PASSAGES IN JAPANESE CHRONICLES, 698-1467
Version 0.1 (draft), December 2026
Prepared by Adam Izdebski, Nicolaus Copernicus University in Torun.
This is a draft for expert review. The classifications have not yet been checked by a specialist.

FILES
  japan_epidemic_passages_698-1467_v0.1.xlsx   (sheet "passages"; this text is also in sheet "README")
  japan_epidemic_passages_698-1467_v0.1.csv    (same data, UTF-8)

WHAT THE TABLE CONTAINS
- 1,072 rows: one for each passage in the printed chronicles, 698-1467, that contains an illness word.
- Texts: the Kokushi taikei editions (1901-05) and others, as read by the National Diet Library (NDL) optical character recognition (OCR).
- Nothing in the table comes from the court-diary database of the Historiographical Institute, University of Tokyo.
- The Japanese text is the OCR exactly as delivered, not corrected or normalised. Every row can be checked against the NDL page image (columns ndl_pid and ndl_frame).

COLUMNS
  record_id                    Our identifier: NDL volume (PID) and entry number.
  year_ce                      Western year, taken from the nearest preceding era-year heading. It may be off by 1-2 years; see known_issue_checked.
  source                       The chronicle.
  ndl_pid, ndl_frame           NDL Digital Collections volume (https://dl.ndl.go.jp/pid/<PID>) and the number of the page image (frame) in its viewer.
  passage_ocr_verbatim         The entry text as read by OCR.
  illness_words                Illness words found in the passage, exactly as written.
  record_type_draft            Draft classification: outbreak_now, outbreak_retrospective, personal_illness, rite_or_prayer, forecast_or_divination, era_change_reason, not_disease, unclear, runs_disagree.
  type_evidence_verbatim       The words in the passage that support the classification (checked to occur in the text).
  refers_to_other_year_offset  If the passage speaks of another year: the difference in years.
  extent_draft                 provinces / capital / realm / persons.
  deaths_mentioned_draft       Whether deaths are mentioned.
  severity_draft_0to3          A rough draft grade.
  cited_source                 A text the passage quotes, if named.
  english_gloss_machine        A machine-written English summary, not a translation.
  known_issue_checked          Errors we have found and checked by hand.

HOW THE CLASSIFICATIONS WERE MADE
- A computer language model (Claude Haiku 5.5, by Anthropic) read each passage with fixed instructions (prompt "JP-EPI-TAG v0.1").
- It had to support every answer with a quotation from the passage.
- We ran it twice and kept only the answers on which both runs agreed. The two runs agreed on 94% of passages; where they disagreed, the type is "runs_disagree".
- Please treat all "_draft" columns and the English summaries as provisional.
