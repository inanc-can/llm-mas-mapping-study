# Screening Tier 2 in the paper-screener app

The two CSVs load into the author's swipe app (paper-screener, https://paper-screener.vercel.app).
In both files every record is pre-set to "maybe" at title stage, so the app goes straight to the
abstract stage, where title and abstract are shown together.

- `calibration_for_app.csv` holds the 80 calibration records and **no AI labels**, so screening stays blind.
- `review_for_app.csv` holds the 268 non-sample records that AI v2 labelled Include or Maybe, with the AI suggestion and reason.

Do not use the app's own "Run AI" function: it would use a different model and prompt from the frozen protocol.
After screening, export the CSV from the app. The abstract_screening_status column (included/excluded/maybe)
becomes author_label in the screening files. t2_id is kept for matching.

## review_v3_for_app.csv

The 164 non-sample records that the v3 stage-2 pass kept (148 Include, 16 Maybe; 13 without abstract).
The AI badge shows the v3 label and reason. v3 was not adopted (calibration recall 4/5), so the
104 records v2 flagged but v3 dropped still need a check (see PROTOCOL.md). Same format and
workflow as review_for_app.csv.

## tier2_all_815_for_app.csv

All 815 Tier-2 records for full manual screening, title stage first, then abstract, in t2_id order.
No AI labels and no earlier decisions: the author chose to start blank, so the 80 calibration records
are screened a second time. The original calibration decisions stay in calibration_sample.csv.
An export can be reloaded to resume.
