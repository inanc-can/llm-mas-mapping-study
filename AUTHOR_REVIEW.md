# Waiting for you

Items only you can decide or supply. Tick them off here; details are in `CHANGELOG.md`. Links and data for each: `DECISION_DATA.md`.
Red `[TODO: …]` markers in the PDF show every placeholder still open in the paper.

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

- [ ] **CompeteAI exclusion reason (S1).** Excluded Studies row "CompeteAI: Understanding the Competition Behaviors…"
  has the reason "Title-only call; user excluded on reconsideration." It is coded IC2 not met, but the reason states no
  criterion (flagged by the independent re-coding check). Write the real reason and confirm the code.
- [ ] **P001 research type (S6).** P001 ("Tipping the Balance") is the only Evaluation Research paper but its method
  is Simulation; Evaluation Research means a technique assessed in practical use. If you recode it to Validation
  Research, Table 2 becomes 98 / 10 / 4 / 0 and the "single paper" sentences in Sec. 5.1 and the Discussion change.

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

- [ ] **Tran et al. claim (S5).** The Discussion says Tran et al. "cite no studies" addressing failure recovery.
  Re-read their "Unified Governance" section before this goes public.
- [ ] **"Widely used" frameworks (S5).** The Introduction no longer claims "active industrial use" (no source);
  it now says the frameworks are widely used, citing the papers/repos. Add an adoption source if you want the stronger claim.

## Before the repo goes public
- [ ] Clean up `data/iteration_log.md` (open TODOs, empty step-3/4 templates, stale counts, old seq/P numbers; its
  "~11 papers needed full text" includes seq 33, which the per-paper log codes as abstract-only, so the paper's 10 stands).
- [ ] Check the licence files (S7): `LICENSE` (MIT, scripts) and `LICENSE-DATA.md` (CC BY 4.0), both "Copyright (c) 2026 İnanç Can".
- [ ] **Deposit on Zenodo (S7)** once the above is done: make the repo public, link it to Zenodo, create a release,
  then put the DOI in `report/sections/conclusion.tex` (`\todo{Zenodo DOI}`), `README.md` and `CITATION.cff`.
