# Waiting for you

Items only you can decide or supply. Tick them off here; details are in `CHANGELOG.md`. Links and data for each: `DECISION_DATA.md`.
Red `[TODO: …]` markers in the PDF show every placeholder still open in the paper.

## 134-paper draft (branch `tier2-ai-screening`, 2026-12-22)
- [x] **IC2 wording:** clarified 2026-12-22 (Habtom agreed, reported by the author). It now names governance topics and requires that the
  contribution concerns the multi-agent system itself. The wording was drafted by Claude: check it.
- [x] **Who&When Pro / AgentFixer out, Aegis / StepFinder / VerifyMAS in:** explained in Sec. 4.3 from your recorded reasons.
- [ ] **4 Tier-1 exclusions to recheck against the clarified IC2** (TODO in Sec. 4.6). All four were excluded as "doesn't cleanly fit as a
  primary orchestration contribution": FlowSteer (planning-time attacks on multi-agent systems), IP Leakage Attacks Targeting LLM-Based
  Multi-Agent Systems, PrivAct (privacy training of agents), Shadows in the Code (software-development agents; EC1 may apply).
- [ ] **17 earlier exclusions** (R16-R28 plus FlowSteer, IP Leakage Attacks, PrivAct, Shadows in the Code; TODO in Sec. 4.6):
  decide them in `screening/fulltext_screening_17.csv`; reasons are in `screening/FULLTEXT_SCREENING_17.md`. Any inclusion changes the counts.
  R23 needs its full text first; R19 should be re-read. If papers are added, report that this second look covered mostly RQ4 topics.
- [ ] **Rule R5 (new contribution, 2026-12-22):** applied only to the 17 papers so far. Decide whether to check the 134
  included papers against it (first candidates: P016, P033, P039, P052, P061, P077 and the other Solution Proposals). If it is used,
  add it to Table 1 / Sec. 4 and say it was set after screening.
- [ ] **Independent AI review of the 17 papers:** see `screening/independent_review/COMPARISON.md`. FlowSteer and IP Leakage Attacks stay
  excluded (author, 2026-12-22); write down the reason, and check that it does not also apply to P134 Prompt Infection, and mention this review in the AI declaration if it is used.
- [ ] **AI declaration, addition:** Claude read the main text of 15 of these 17 papers and suggested decisions (2026-12-22).
- [ ] **AI declaration** (2 TODOs): check each statement, put it in your own words, and say how you reviewed the AI-drafted text.
- [ ] **Text drafted by Claude to reword:** abstract; Results Sec. 5.3 (new sentences, all of RQ4); Method: Tier-2 screening, AI trial,
  coding/keyword rules, Sec. 4.6 additions; Discussion of RQ4; Conclusion.
- [ ] **PDF not built yet:** page layout of the new tables and the funnel figure is unchecked.

The RQ4-d items below about X/Y/Z are replaced by this section, except for rows R16-R28.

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
