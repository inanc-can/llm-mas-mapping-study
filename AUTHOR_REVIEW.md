# Waiting for you

Items only you can decide or supply. Tick them off here; details are in `CHANGELOG.md`. Links and data for each: `DECISION_DATA.md`.
Red `[TODO: …]` markers in the PDF show every placeholder still open in the paper.

## 132-paper draft (branch `tier2-ai-screening`, 2026-12-22)
- [x] **IC2 wording:** clarified 2026-12-22 (Habtom agreed, reported by the author). It now names governance topics and requires that the
  contribution concerns the multi-agent system itself. The wording was drafted by Claude: check it.
- [x] **Who&When Pro / AgentFixer out, Aegis / StepFinder / VerifyMAS in:** explained in Sec. 4.3 from your recorded reasons.
- [x] **17 earlier exclusions rechecked (2026-12-22):** 6 added as P135-P140 (corpus 140), 9 excluded, 2 open. Decisions and reasons are in
  `screening/fulltext_screening_17.csv`.
- [ ] **MAStitch (R19):** you accepted it (RQ4-c), but nobody has read the full text. Get the PDF (https://doi.org/10.65109/BMJZ4532); if it holds,
  it becomes number 141.
- [ ] **Mosaic (R23):** still open. Get the PDF (https://doi.org/10.1145/3772363.3798830), then decide.
- [ ] **Don't Trust Your Upstream (P137) venue:** coded as a 2025 arXiv preprint. Its PDF carries an NDSS 2026 template, but the paper was not
  found in NDSS's list of accepted papers. Correct year and venue if you know better.
- [ ] **FAMAS (P135) and Adaptive Coopetition (P136):** the version of record is cited, but the arXiv version was read (the published
  Adaptive Coopetition record is a 3-page student abstract). Sec. 4.3 says so.
- [ ] **Rule R5 on the 134 earlier papers (checked 2026-12-22, suggestions only):** 117 keep, 7 lean exclude (all excluded by you 2026-12-22, after reading them), 8 to discuss (P004, P005, P007, P023, P048, P055, P070, P084), 2 with an EC3 question (P028, P046). Read
  `screening/R5_CHECK_134.md`, decide in `screening/r5_check_134.csv`. After deciding, run
  `scripts/apply_r5_exclusions.py`, then update the counts. Sec. 4.3 has a TODO for the 9 open papers (P028 excluded under IC3 on 2026-12-22).
- [x] **Independent AI review of the 17 papers:** `screening/independent_review/COMPARISON.md`; described in Sec. 4.3 and the AI declaration (draft).
- [ ] **AI declaration, addition:** a paragraph on the recheck and the AI review was drafted by Claude. Check it and reword it.
- [ ] **AI declaration** (2 TODOs): check each statement, put it in your own words, and say how you reviewed the AI-drafted text.
- [ ] **Text drafted by Claude to reword:** abstract; Results Sec. 5.3 (new sentences, all of RQ4); Method: Tier-2 screening, AI trial,
  recheck of earlier exclusions, coding/keyword rules, Sec. 4.6 additions; Discussion of RQ4; Conclusion.
- [ ] **PDF not built yet:** page layout of the new tables and the funnel figure is unchecked.

The RQ4-d items below about X/Y/Z are replaced by this section.

## Decisions and data
- [ ] **RQ4-d rescreen (P1).** Fill `author_decision`, `author_subcategory`, `author_reason` for all 28 rows
  in `screening/rq4d_rescreen.csv` (see `screening/RQ4D_RESCREEN.md` and the full-text notes in
  `screening/RQ4D_FULLTEXT_NOTES.md`; R03, R07, R13, R17, R23 need your TUM access). Then run
  `python3 scripts/summarize_rescreen.py` and put X, Y, Z into the `\todo{}` markers in Sec. 4 validity,
  Sec. 5 (RQ4) and the Discussion. Recode the five Tier-1 rows excluded as "doesn't cleanly fit RQ4 … as scoped".
- [ ] **Abstract / Conclusion:** decide whether they mention the rescreen result.
- [ ] **OPEN TOPIC: how to report the rescreen lists (P1).** Lists 2 and 3 (abstract-stage and Tier-1 exclusions)
  are corrections of in-scope screening, so their includes arguably enter the 112-paper map (like the gap check);
  a preview is being prepared (`screening/list23_corrections.csv`, `reports/list23_impact_preview.md`).
  List 1 (15 Tier-2 titles, picked by title keywords + by hand) is not systematic. Options: A) report it as a
  labelled targeted check; B) also screen a random sample of ~100 of the 888 Tier-2 records (~1–1.5 days, gives a
  per-facet estimate; recommended before EASE); C) screen all 888; D) keyword filter for all facets. Discuss with Habtom.
- [ ] **Real LaTeX source (P5).** The source in this repo is not exactly what built the submitted PDF
  (the abstract, keywords, AI declaration and one validity sentence differed; `CAN_Submission/…_Latex` on the
  Desktop is empty). If the original is in Overleaf, download it so we can check nothing else differs.


## Text to read and put in your own words
- [ ] **Declaration of AI Use.** The submitted version (now in `report/sections/ai_declaration.tex`) says
  "I asked AI never to write text itself." That is no longer true for the publication revision: Claude drafted
  the Related Work paragraph on da Silva & Avelino / Qi et al., the lower-bound wording for RQ4-d, the boundary
  rule, the rescreen description, the proposed rescreen decisions, and the version-of-record lookups. Rewrite the
  declaration to match, and check it against the seminar/venue AI policy (ask Habtom what is allowed).
- [ ] **Sec. 4 classification vs. iteration log.** Sec. 4 says the AI was only "a brainstorming tool … rather than
  conducting an independent coding pass". `data/iteration_log.md` records AI-proposed keywords for seq 59–120,
  an RQ3/RQ4 scheme built by reviewing an AI-derived scheme, and an AI-subagent blind re-classification (98%
  agreement). Make the two agree.
- [ ] **Paragraphs Claude drafted** (review wording): Related Work "Two recent studies are closest…";
  the RQ4-d lower-bound sentences (Abstract, Intro contribution 3, Results, Discussion, Conclusion);
  the RQ2-e/RQ4-d boundary rule (Sec. 4); the rescreen paragraph (Sec. 4 validity); limitations added under S3.


## Before the repo goes public
- [x] Clean up `data/iteration_log.md` (done 2026-12-10; see CHANGELOG).
- [x] Check the licence files (S7) (done 2026-12-10; LNCS template files excluded from CC BY).
- [x] **Deposit on Zenodo (S7)** done 2026-12-10: concept DOI 10.5281/zenodo.25068636 (v1.1.2 = 10.5281/zenodo.25068637).
