# Screening Tier 2 in the paper-screener app

The two CSVs load into the author's swipe app (paper-screener, https://paper-screener.vercel.app).
In both files every record is pre-set to "maybe" at title stage, so the app goes straight to the
abstract stage, where title and abstract are shown together.

- `calibration_for_app.csv` holds the 80 calibration records and **no AI labels**, so screening stays blind.
- `review_for_app.csv` holds the 268 non-sample records that AI v2 labelled Include or Maybe, with the AI suggestion and reason.

Do not use the app's own "Run AI" function: it would use a different model and prompt from the frozen protocol.
After screening, export the CSV from the app. The abstract_screening_status column (included/excluded/maybe)
becomes author_label in the screening files. t2_id is kept for matching.
