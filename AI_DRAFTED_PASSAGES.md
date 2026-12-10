# Passages Claude drafted during the publication revision

Purpose: so that the Declaration of AI Use can truthfully say *"I used AI to adjust the wording of sentences I
had written and to suggest corrections. Where AI proposed new passages during the revision, I rewrote them
myself."* Rewrite each passage in group A in your own words (keep the facts and numbers). Tick it off here when
done; Claude can then check that numbers and citations are still right.

Line numbers are as of 10 Dec 2026 (commit after `38a88f8`); they shift as you edit, so search for the first words.

## A. New text: rewrite in your own words (15)

| ✓ | File:line | Starts with | Origin |
|---|---|---|---|
| [ ] | `report/sections/related_work.tex:62` | "Two recent studies are closest to this review." (whole paragraph, to ~line 78) | S-feedback, related work |
| [ ] | `report/sections/method.tex:475` | "One boundary needed an explicit rule." (to "…are coded RQ2-e.") | RQ2-e/RQ4-d rule |
| [ ] | `report/sections/method.tex:237` | "Following EC7, a study that exists as both a preprint…" (2 sentences) | P4 |
| [ ] | `report/sections/method.tex:170` | IC3: "For studies whose contribution analyses such systems…" (1 sentence) | Rescreen rule R3 |
| [ ] | `report/sections/method.tex:430` | "For Research Method, benchmark experiments and simulation runs…" (paragraph) | Data fix, method merge |
| [ ] | `report/sections/method.tex:344` | "…a gap check reclassified 2 further studies. The gap check was a review…" | S2 |
| [ ] | `report/sections/method.tex:367` | Snowballing numbers: "…yielding 1,126 citing records. Of…" (to the Tier-1/Tier-2 split) | S2 |
| [ ] | `report/sections/method.tex:~593–607` | The four limitations: "…only when they also used a coordination word…", "Second, the databases returned only 7 records…", "Third, 13 of the 20 snowball seeds…", single-facet assignment | S3 |
| [ ] | `report/sections/method.tex:541` / `:565` | Keywording-pass sentences: "…excluded in the keywording pass: eight from the database search and one snowball inclusion…" | P3 (8 vs 9) |
| [ ] | `report/sections/discussion.tex:10` | "Tran et al. discuss governance in an open-problems paragraph…" | S5 |
| [ ] | `report/sections/results.tex:16` | "Most studies evaluate their contribution by running it…" (1 sentence) | Method merge |
| [ ] | `report/sections/results.tex:20` | "…and no study is Evaluation Research: none evaluates a technique in real practical use." | S6, P001 |
| [ ] | `report/sections/introduction.tex:7` | Footnote: "Each of the four repositories has more than 45,000 GitHub stars…" | S5 |
| [ ] | `report/sections/method.tex:~606–627` | Interpretive-validity passage: "…facet shares depend on how far the search is pushed…" through "…biased toward RQ4." | P1 |
| [ ] | `report/sections/discussion.tex:~37–56` | RQ4-d paragraph: "The count of two should be read as a lower bound…", Tier-2 candidates, Who&When / Cemri et al. sentence | P1 |

## B. Wait until after the rescreen (these get rewritten anyway when the numbers are final)

| File:line | Starts with |
|---|---|
| `report/main.tex:~66–68` | Abstract: "…so this count is a lower bound for a sub-area that is growing." |
| `report/sections/introduction.tex:~51–56` | Contribution 3: "…count is a lower bound: the unscreened snowball pool holds at least 15…" |
| `report/sections/results.tex:~244–256` | "…This count is a lower bound…" and "The targeted rescreen of 28…" (X/Y/Z placeholders) |
| `report/sections/results.tex:352` | Fig. 6 caption: "…lower bound (see text)." |
| `report/sections/discussion.tex:49–56` | "A targeted rescreen of 28 of these candidates included X further…" |
| `report/sections/conclusion.tex:~10–12` | "…a lower bound for a sub-area that is growing." |

## C. Small factual edits: covered by "adjusting wording and corrections" (no rewrite needed)

- IC4 wording "(including peer-reviewed workshop)" (`method.tex:175`)
- Number changes: 140 → 139 (Appendix B, README), Table 2 (98/10/4/0), 86.7% → 88.9%, 87% → 88%,
  Figure 5 (Experiment/Simulation 98), version-of-record years and venues
- Related Work quote marks, P6 ORCID and e-mail, CITATION.cff

## Not writing, but must be in the declaration anyway

- AI proposed screening/rescreen decisions with reasons; the author decided (`screening/rq4d_rescreen.csv`,
  `screening/list23_corrections.csv`).
- AI looked up publication metadata (DOIs, versions of record) and read full texts to summarise them
  (`screening/RQ4D_FULLTEXT_NOTES.md`).
- AI ran consistency checks: independent re-check of S1 codes and DOIs (47/48, 37/37); blind re-classification
  recorded in `data/iteration_log.md` (98% agreement).
- AI proposed keywords for part of the corpus (iteration log, seq 59–120) and an initial RQ3/RQ4 scheme that the
  author reviewed; Sec. 4.5 must say this (currently "brainstorming tool … rather than an independent coding pass").
- AI edited the data files (workbook, CSVs) and LaTeX under the author's decisions; every change is in `CHANGELOG.md`
  and git history.
- Tools: Claude Sonnet 5 (seminar), Claude Opus 5.5 (publication revision).
