# Changelog

Tracks changes made while preparing the seminar report for publication,
following the publication checklist from the supervisor (Habtom Kahsay Gidey).

- **Stage 1:** citable report, target 3 Dec 2026
- **Stage 2:** peer-reviewed submission (EASE 2027 main target, ECSA 2027 fallback)

Each entry names the checklist item (P1–P7, S1–S7) it addresses. Git history
holds the exact diffs; this file is the human-readable summary.

## AI-written text marked (2026-12-23, branch `tier2-ai-screening`)
- Every sentence of the report was compared with the submitted seminar version (9d2b009 and its PDF). Text written by AI is in `\ai{...}` (blue),
  AI changes inside the author's sentences in `\aiedit{...}` (orange), AI-made tables behind `\aitable`. Switch: `\aimarkstrue` / `\aimarksfalse` in main.tex.
- The wording did not change. Not marked: deletions, chart values (table values only partly), the generated list in Appendix A, the references.
- `scripts/check_report_numbers.py` ignores the marks.

## Rewrite for the 133-paper draft (2026-12-22, branch `tier2-ai-screening`)
- Rewrote the passages affected by the late changes: abstract, third contribution, criteria, corrections, rechecks, coding, validity, Discussion
  of RQ4, Conclusion, AI declaration (draft). All are AI drafts for the author to reword, marked `>>> REWRITE` in the source.
- Corrected facts: 46 (not 45) snowball candidates are in the corpus; two (not one) of the 20 seeds were later excluded; the Method and the AI
  declaration now state the AI's part in the keywording as recorded in `data/iteration_log.md`.
- The four borderline exclusions in Appendix B stay excluded (author decision); recorded in the Decision Log (75 -> 79 entries).
- New limitation: the contribution rule was checked against all included studies but only 17 earlier exclusions.
- Layout: criteria split into two tables, screening figure no longer overlaps. New `scripts/make_tum_latex_zip.sh` for ShareLaTeX @ TUM.

## Checklist status

### Must fix
| Item | Task | Status |
|---|---|---|
| P1 | Rewrite the failure-attribution (RQ4-d) finding as a lower bound / rescreen | ☑ minimum fix; ◐ rescreen proposed, awaiting author decisions |
| P2 | Remove the four priority claims; cite da Silva & Avelino and "Beyond Individual Intelligence" | ☑ (review wording) |
| P3 | Correct statements about own materials (S1–S112 list, full logs) | ☑ (iteration log needs cleanup before public release) |
| P4 | One rule for publication years (version of record); regenerate Fig. 3 | ☑ |
| P5 | Rebuild PDF from real source; strip TODOs and comments; add llncs.cls / splncs04.bst | ◐ clean build, no warnings (36 pp.); open: rescreen/AI TODOs, Overleaf comparison |
| P6 | Front matter: tum.de address, ORCID, remove seminar framing | ☑ |
| P7 | (not specified in checklist) | — |

### Should fix
| Item | Task | Status |
|---|---|---|
| S1 | Recode EC7 exclusion reasons | ☑ (5 rows pending rescreen) |
| S2 | Complete snowball arithmetic in Sec. 4.3 | ☑ |
| S3 | Add four missing limitations to Sec. 4.6 | ☑ (review wording) |
| S4 | Move corpus history out of abstract, results, conclusion | ☑ |
| S5 | Clean the references | ☑ |
| S6 | Fix the small errors | ☑ |
| S7 | Build the replication package (licence, README, DOI) | ◐ licences, README, CITATION done; Zenodo DOI is yours |

## Log

### 2026-11-29
- Baseline: put the seminar submission folder under git version control,
  unchanged from the version submitted for the seminar.

### 2026-11-29 — P2, P3, P4

**P4: publication years by version of record (EC7)**
- Checked all 13 rows typed Preprint plus P091 and P094 for peer-reviewed versions.
  `scripts/apply_version_of_record.py` applies the result to the workbook and lists the evidence URL per paper.
- Recoded: P088 (ICML 2026), P090 (TMLR 2026), P091 (ACL 2026), P093 Aegis (ICLR 2026),
  P094 MASC (Findings of ACL 2026), P098 (ICLR 2026), P100 (ICLR 2026).
  Still preprints: P087, P089, P092, P095, P096, P097, P099, P101 (P097 and P101 have only NeurIPS 2025 workshop listings).
- Counts per year change from 8/50/54 to **8/45/59**. RQ3 by year: 3/18/24 (was 3/21/21); RQ4: 0/9/12 (was 0/11/10).
- **Both RQ4-d papers are now 2026, not 2025.** Discussion and Conclusion corrected; the "no growth" sentences were removed because they are no longer true. P1 still needs the lower-bound rewrite.
- Venue types (Fig. 4): conference proceedings 84 (was 81), journal 16 (was 15), preprint 8 (was 13), PMLR 4 (was 3).
- Updated Fig. 3, Fig. 4, Sec. 1 and Sec. 5.1 text; aegis2025 and masc2025 bib entries now cite the published versions.

**P2: priority claims**
- Abstract ported from the submitted PDF into main.tex (the source only had a TODO placeholder), without "This is the first study…"; stray comma in "(45 papers, 40%,)" fixed (S6).
- Removed "for the first time" (Introduction), "no systematic approach… has been identified" (Introduction), "No prior study has produced…" (Related Work), "the first to size that gap" (Conclusion).
- Added Related Work paragraph on da Silva & Avelino (SBES 2026) and Qi et al. "Beyond Individual Intelligence" (arXiv 2605.14892), with bib entries `dasilva2026sms` and `qi2026beyond`, plus a pointer from the Introduction.

**P3: statements about own materials**
- New `scripts/generate_included_list.py` writes `report/sections/included_studies.tex` (S1–S112); Appendix A now inputs it instead of pointing at the 27-entry reference list.
- The full keywording log, the merge/split/rename decisions and the iteration log are not in this folder. Introduction, Sec. 4.5 and Conclusion now describe what ships (keywording sample, classification scheme, per-paper coding). If the full logs exist in the main project folder, add them and restore the stronger wording.

Not verified: the LaTeX has not been compiled (no TeX installation on this machine).

### 2026-11-29 — P3: full logs added

- `data/keywording_log_full.csv`: all 121 rows of the "Keywording Log" sheet from the main project workbook
  (`~/Desktop/Research/Seminar MAS Systematic Mapping/data/Seminar MAS Papers - Draft Extraction.xlsx`),
  abstract column removed (S7). Years and IDs are as at keywording time (seq numbers, pre-P4 years).
- `data/iteration_log.md`: copied unchanged from `classification/keywording/iteration_log.md` in the main project.
- Introduction, Sec. 4.5 and Conclusion restored to "complete keyword log and iteration log released";
  the workbook's Keywording Log (Sample) note now points to the two files.

**Before the repo goes public, clean up `data/iteration_log.md`:** it is a raw working log with open TODOs, an
unfilled step-3/step-4 template, stale counts, and seq/P-numbers that differ from the final IDs. It also records
AI assistance (AI-proposed keywords for seq 59–120, RQ3/RQ4 scheme built by reviewing an AI-derived scheme, an
AI-subagent blind re-classification), which the Declaration of AI Use must match. Lines ~301–303 and ~382 bear
directly on P1 (RQ4-d).

### 2026-11-29 — P1: RQ4-d as a lower bound (minimum fix)

- Verified the checklist's numbers from `snowballing_candidates_full.json`: 15 Tier-2 titles on failure attribution,
  fault injection, fault tolerance or recovery, 10 dated 2026. List in `reports/rq4d_tier2_candidates.md`.
- Confirmed by title search that Who&When (ICML 2025) and "Why Do Multi-Agent LLM Systems Fail?" (NeurIPS 2025)
  are not in Raw Search Results or Title & Abstract Screening; both now cited (`zhang2025whichagent`, `cemri2025whyfail`).
- Reworded as a lower bound in the Abstract, contribution 3, Related Work, Results (RQ4 paragraph and Fig. caption),
  validity section, Discussion and Conclusion. Removed "unexplored area", "clear gap", "thinnest", "how little work",
  "treated as the more robust claim" and the RQ4-d trend claims.
- Added the RQ2-e / RQ4-d boundary rule to Sec. 4.x (classification) and to both rows of the Classification Scheme sheet;
  deleted the "Deliberately kept as a small cell" note.
- Not done: the better fix (screen lists 1–3 against IC1–IC4 and report the new count per year).

### 2026-11-29 — P1: targeted RQ4-d rescreen (proposed)

- `screening/rq4d_rescreen.csv` + `screening/RQ4D_RESCREEN.md`: 28 records from checklist lists 1–3, abstracts
  from arXiv/Crossref/web, each with an AI-proposed decision, criterion, sub-category and reason. Author columns empty.
- Proposed: 14 include, 7 borderline, 4 exclude, 3 uncertain. RQ4-d would go from 2 to 7 (2025: 1, 2026: 6),
  up to 12–13 if the borderline/uncertain rows are included.
- Paper text and workbook counts NOT changed: waiting for author decisions and a choice on how to report
  (separate targeted rescreen recommended, to avoid biasing the 112-paper map toward RQ4).
- Found DOI mix-ups in Excluded Studies Tier-1 rows (S1).

### 2026-11-29 — P1: rescreen reported separately

- Decision (author): report the targeted rescreen as a separate result; the 112-paper map stays unchanged.
- Sec. 4 validity: describes the rescreen (28 candidates, three source lists, criteria, reasons in
  `screening/rq4d_rescreen.csv`) and why it is kept out of the map.
- Sec. 5 (RQ4 paragraph) and Discussion: result sentences with `\todo{X/Y/Z}` placeholders.
- `scripts/summarize_rescreen.py` computes X, Y, Z from the author columns once filled
  (`--proposed` gives a preview from the AI-proposed columns: X=5, Y=4, Z=8; not for the paper).
- Still open: author decisions in the CSV; fill placeholders; recode the out-of-protocol Tier-1 exclusions;
  then decide whether the Abstract/Conclusion mention the rescreen.

### 2026-11-29 — P5, P6, S1

- `AUTHOR_REVIEW.md`: one list of everything waiting on the author.
- P5: `scripts/strip_latex_comments.py` removed 229 comment lines from main.tex and sections/ (history keeps them).
  AI declaration ported from the submitted PDF (the source had a TODO); a `\todo` notes it is not yet updated
  for the publication revision. PDF title/author/keywords set via `\hypersetup`. The submitted PDF matches the
  copy in `~/Desktop/.../CAN_Submission/`; the `İnanç_CAN_Report_Latex` folder next to it is empty.
  Not done: llncs.cls / splncs04.bst (need a download), compile check (no TeX here).
- P6: `\orcidID{\todo{ORCID}}` and `\email{\todo{TUM e-mail}}` slots. No seminar framing remains in the paper text.
- S1: `scripts/recode_exclusions.py` recoded 45 of the 48 EC7 rows from their written reasons. New totals:
  EC1 61, EC2 5, EC3 9, EC4 7, EC5 7, EC6 20, EC7 3, IC1 not met 4, IC2 not met 19, pending rescreen 5 (= 140).
  Fixed 3 copied DOIs. General Info counts and note updated; Sec. 4.6 descriptive validity now says the error persisted
  and was recoded.

### 2026-11-29 — S2, S3, S4

- S2: Sec. 4.3 now runs 1,126 → 1,041 unique → 17 already in corpus → 1,024 → 14 dropped in triage (non-English /
  venue-index) → 1,010 → 62 surveys → 948 (60 Tier 1 / 888 Tier 2). "Gap check" defined (review of full-text
  exclusions lacking a reason; 2 reclassified Include). The 19 title matches = 16 Tier-1 inclusions + 3 Tier-2 titles
  that entered via the database search (Accountability-Based Tactic and Topology Linearization in the fill-down
  reinstatement, Cost of Consensus in the gap check), verified against STATUS.md.
- S3: four limitations added to Sec. 4.6 (search-string facet, 7 records from 2023 and missing AutoGen/MetaGPT/ChatDev/
  CAMEL, 13 of 20 seeds < 10 citations with one seed later excluded, single-facet assignment); all four facts checked
  against the workbook and seed list. Introduction's "from zero in 2023" reworded.
  Note: `data/iteration_log.md` says ChatDev, MetaGPT and AgileCoder "remain in" the corpus; they do not.
- S4: corpus-history percentages removed from Abstract, Results, Discussion and Conclusion; Sec. 4.6 now gives the
  93-stage → final counts (RQ4 13 → 21, RQ3 31 → 45, RQ1 23 → 23; from STATUS.md, which has RQ3 = 31 where the
  checklist says 32).

### 2026-11-29 — S5 references

- Wieringa et al. now cited where the research-type classification is used (Sec. 4, Sec. 5).
- Added and cited: AutoGen (COLM 2024), MetaGPT (ICLR 2024), CrewAI and LangGraph (repos), TheBotCompany (arXiv 2603.25928),
  Adaptive Graph Pruning (ECAI 2025), NetSafe (Findings ACL 2025), Topology Linearization (IEEE TNSE 2026), and the four
  Appendix-B borderline exclusions (metadata from Crossref).
- "Active industrial use" replaced by "widely used" (no source available); Background's "industrial adoption" dropped.
- ChatDev cited as ACL 2024; G-Designer venue ICML 2025 (PMLR 267); SMoA venue PAKDD 2025 (LNCS, pp. 54–65).
- BibTeX capitals protected (SagaLLM, SMoA, OFA-MAS, G-Designer, LLM, …). Aegis working note was already removed under P4.
- Not done: re-checking the Tran et al. "cite no studies" sentence (listed in AUTHOR_REVIEW.md).

### 2026-11-29 — S6 small errors

- Abstract stray comma: fixed earlier (P2).
- Sec. 5 RQ2 paragraph pointed to a worked example in Sec. 4.4 that does not exist; it now points to the RQ2 example
  paper in Table 1 (the four-tier hierarchical memory paper).
- RQ4-d is now "failure attribution and recovery" everywhere (the remaining "self-correction" mentions name MASC's method).
- IC4: notes that no framework documentation or repository was returned by the search or included.
- P068 (AAMAS 2026) recoded Other -> Conference Paper. Fig. 4 and Sec. 5.1: conference 85 (76%), journal 15,
  preprint 8, PMLR 4. `apply_version_of_record.py` no longer counts "Other" as a journal.
- P001 (only Evaluation Research, method Simulation): left for the author (AUTHOR_REVIEW.md).

### 2026-11-29 — S7 replication package

- `LICENSE` (MIT, copied from the main project) for scripts; `LICENSE-DATA.md` (CC BY 4.0) for text, data and records.
- README rewritten as a replication-package README: lists only files that exist, all scripts and how to run them,
  how to build the report; seminar framing and pointers to the main project folder removed.
- `CITATION.cff` added (no DOI yet).
- Publisher abstracts removed from the Keywording Log (Sample) sheet (the full log CSV already omits them);
  no other sheet holds abstracts.
- Conclusion: "Data availability" paragraph with a `\todo{Zenodo DOI}` placeholder.
- Not done: Zenodo deposit and DOI (needs the repo public; listed in AUTHOR_REVIEW.md).

### 2026-11-29 — P5 class files

- Added `report/llncs.cls` (v2.26, 2025-02-25) and `report/splncs04.bst` from CTAN's `llncs.zip` (CC BY 4.0, Springer-Verlag).
  The class defines `\orcidID`, which the front matter now uses. README build instructions updated.
- Still not compiled here (no TeX installation).

### 2026-11-30 — first clean build

- Built locally with TeX Live 2026 (BasicTeX): 36 pages, no errors, no undefined citations or references.
- Fixed: BibTeX volume/number clash in `keydecision2026`; duplicate PDF link targets between Sections 1–2 and
  Appendices A–B (`\theHsection` in the appendix); long DOIs in Appendix A (`\sloppy`). Overfull lines 21 -> 7 (minor).
- Remaining red markers are the author TODOs (ORCID, e-mail, rescreen X/Y/Z, AI declaration, Zenodo DOI).
- `report/main.pdf` is git-ignored until the TODOs are resolved.

### 2026-11-30 — full read-through of the compiled PDF

Fixed:
- Discussion: RQ4 growth said "9 in 2025 and 10 in 2026"; after the P4 recoding RQ4 is 0/9/12 (the 10 was RQ4 without RQ4-d).
- Sec. 4.3 and 4.6: the 8 keywording-pass exclusions were described as all failing IC2; one was a duplicate journal
  version (EC7). Now "seven that did not meet IC2 and one duplicate journal version (EC7)", matching the iteration log.
- Discussion: Cemri et al. was called a "benchmark paper"; it is a failure-analysis study. Reworded.
- Sec. 4.6: the sentence "The RQ facets themselves, by contrast, were fixed a priori" had been left dangling after the
  rescreen paragraph; moved next to the facet-share sentence it contrasts with.
- Sec. 4.1: "(see Section 5.1.3)" pointed to Petersen et al.'s section but read as this paper's; now "§5.1.3 of [22]".
- Sec. 5.1 year sentence reordered; Fig. 2 "gap-check" -> "gap check" to match the text.
- References: Wieringa et al. is a Requirements Engineering 11(1) article, not a tech report; restored capitals in
  "Evaluation-Aligned … Multi-LLM" and "On Automated Failure Attribution".
Rebuilt: 36 pages, no errors, no undefined citations or references.

### 2026-11-30 — Discussion order

- RQ4 lag discussion reordered: hypothesis -> "Two observations support this reading. First … Second …" ->
  the alternative reading and the limited-timeframe caveat. "This small increase" changed to "the growth seen here"
  (the paragraph before calls it rapid); "Data over a longer period…" moved to the caveat. Rebuilt, 36 pages, no errors.

### 2026-11-30 — last two read-through points

- Full-text count: the per-paper keywording log marks exactly 10 of 112 papers `+full_text`, so Sec. 4.5's
  "10 papers (approximately 9%)" is correct and unchanged. The iteration log's "~11" also lists seq 33, which the
  per-paper log codes as abstract-only; noted for the iteration-log cleanup.
- Sec. 4.2 date range: no longer says all searches were limited to 2023 onward. Only the Scopus string has a year
  filter (2023–2027); IEEE and ACM had none and IC4 was applied in screening. 3 IEEE records dated before 2023 and
  4 Scopus records dated 2027 are in the raw results; none is in the final corpus (checked by title).

### 2026-12-02 — keywording-pass exclusions: 8 vs 9

- The keywording log has 121 rows and the corpus 112: 9 papers left at the keywording pass, while Sec. 4.3/4.6 said 8.
  Both were true: 8 database-search studies plus TheBotCompany, a Tier-1 snowball inclusion already netted in
  "16 snowball studies" (17 − 1). The funnel arithmetic 93 − 8 + 9 + 16 + 2 = 112 is correct.
- Text now says this explicitly (Sec. 4.3 funnel, Sec. 4.5 log description, Sec. 4.6 descriptive validity), and the
  breakdown matches the recoded Excluded Studies sheet: IC2 4, IC1 1, EC1 2, EC7 1 (was "seven that did not meet IC2").
- Screening Funnel sheet: note on the −8 row updated to the same breakdown. Rebuilt: 36 pages, no errors.

### 2026-12-02 — P6 done

- Front matter: `\orcidID{0009-0002-8476-4384}` and `\email{inanc.can@tum.de}` (was the mytum.de address in the seminar PDF).
  Same ORCID and e-mail added to `CITATION.cff`.

### 2026-12-02 — P4: rule stated in Method

- Sec. 4.2 (after the criteria table): years and venues are coded by the version of record as of 29 Nov 2026;
  studies without a peer-reviewed version by then are coded as preprints. Previously only Appendix A stated the rule.

### 2026-12-02 — S1 independent check

- A separate agent, blind to the script's rules and results, re-coded the 48 originally-EC7 rows from their reason
  text alone: 47 of 48 agree with `recode_exclusions.py`. The disagreement is CompeteAI ("Title-only call; user excluded
  on reconsideration"): coded IC2 by the script, "no criterion stated" by the check. Listed in AUTHOR_REVIEW.md.
- All 37 DOIs in these rows resolve (Crossref / DataCite) to the row's own title, including the 4 repaired ones; 11 rows have no DOI.

### 2026-12-10 — P1: full-text pass over the 28 rescreen candidates

- Full texts read where reachable (arXiv, AAMAS, conference pages, Crossref); notes per paper in
  `screening/RQ4D_FULLTEXT_NOTES.md`, access level in a new `fulltext_access` column. Author columns untouched.
- Proposals revised for 10 rows. GraphTracer (R27) is withdrawn by its authors (methodological error) -> proposed Exclude.
  AgentFixer (R08) -> Include RQ4-d; RAC (R10) and DART (R28) -> Exclude EC4; XAgen (R18), Mosaic (R23),
  Adaptive Coopetition (R20) -> Exclude EC5; AgentChaos (R06) -> Include RQ4-a.
- Preview (proposed, not for the paper): RQ4-d 2 -> 7, all five additions dated 2026; R03 and R17 (likely RQ4-d) need TUM access.

### 2026-12-10 — S6: P001 recoded

- P001 ("Tipping the Balance") recoded Evaluation Research -> Validation Research (author decision): its abstract
  describes 100 simulated debate runs per condition on court decisions, a lab/simulation study, not use in practice.
- Table 2: 98 (88%) / 10 / 4 / 0. Results now state that no study is Evaluation Research; Discussion RQ3 share
  40/45 (88.9%); Table 1 note 88%. Rebuilt with no errors.

### 2026-12-10 — S1: CompeteAI reason recorded

- Excluded Studies row 115 (CompeteAI): reason was "Title-only call; user excluded on reconsideration." (no criterion).
  Author decision: EC1, computational social-science simulation, consistent with Unicoon. Year/venue corrected to the
  version of record (ICML 2024, PMLR 235). Totals: EC1 61 -> 62, IC2 not met 19 -> 18 (General Info updated).
  Every full-text exclusion now has a reason that names a criterion (5 rows remain PENDING the rescreen).

### 2026-12-10 — S5: Tran et al. claims checked

- Read Tran et al. (arXiv 2501.06322v1, the only version). Their "Unified Governance" paragraph (Sec. 6.1) calls failure
  detection/recovery mechanisms vital and cites nothing; elsewhere failures appear only as a design consideration
  (citing MetaGPT for failure modes) and in system descriptions (Magentic-One re-planning, via a blog link).
- Discussion now scopes the claim to that paragraph. Removed the sentence that their ethics points "lack citations":
  false, their Sec. 6.3 cites Zhang et al. 2024c, Zhou et al. 2024b and others.
- Related Work: straight quotes around their section titles replaced with LaTeX quotes. Rebuilt with no errors.

### 2026-12-10 — Rescreen rules R1, R2 (author)

- R1: short formats (CHI Extended Abstracts, AAAI student abstracts) screened on content, not excluded for format.
- R2: peer-reviewed workshop papers are primary studies. IC4 now reads "conference (including peer-reviewed workshop)
  or journal papers", matching the two workshop papers already in the corpus (P070, P079).
- R3: IC3 applies to the analysed system, not the analysis technique (failure-attribution papers). Clarifying sentence
  added to IC3 in Table 1.
- R4: papers withdrawn by their authors are excluded under EC5 (R27 GraphTracer).

### 2026-12-10 — S5: "widely used" frameworks sourced

- Introduction: footnote with GitHub stars as of 10 Dec 2026 (AutoGen 61,986; CrewAI 61,701; LangGraph 46,113;
  MetaGPT 71,614, all via the GitHub API). PyPI downloads not used: uneven (MetaGPT ~2.5k/month) and inflated by
  dependencies (LangGraph).

### 2026-12-10 — Data fixes (author decisions)

- Mosaic was listed twice in Excluded Studies (database-search EC5 row and a Tier-1 snowball PENDING row, same DOI).
  Snowball row removed; database row notes the duplicate; funnel note explains it. Excluded total 140 -> 139
  (Appendix B, README, Summary, General Info); PENDING 5 -> 4. Rescreen R23 marked Duplicate; open: under rule R1
  the database row should rest on content (IC2) rather than format (EC5).
- Research Method: Simulation (82) and Experiment (16) merged into "Experiment/Simulation" (98). The 16 Experiment
  codes were all in P086-P103 (last coding batch), so the split was not applied consistently. Method Sec. 4.4 explains
  the merge; Results text and Fig. research method updated.
- Document Type: "Conference paper" (41 rows) unified to "Conference Paper".

### 2026-12-10 — S7: release preparation

- `data/iteration_log.md`: status-at-release note (working vs published IDs, counts as of each entry, files not in
  this repo, AI records kept unchanged); every open TODO/checkbox given a dated resolution checked against the data;
  empty step-3/step-4 templates replaced by pointers to where the work is recorded; ID mapping table (121 working
  IDs -> published P001-P112 or excluded) appended. No historical entry rewritten; the human second-coder check is
  recorded as not carried out.
- `LICENSE-DATA.md`: Springer LNCS template files (`llncs.cls`, `splncs04.bst`) excluded from CC BY 4.0.
- Repository made public on 2026-12-10 (author decision); history scanned beforehand for private data and credentials (none found). Zenodo deposit not yet made.
- Zenodo archiving of releases v1.1.0/v1.1.1 failed (webhook accepted, processing failed). Added .zenodo.json with a single licence (cc-by-4.0); CITATION.cff lists two licences, which Zenodo cannot map.
- Zenodo: release v1.1.2 archived as 10.5281/zenodo.25068637; concept DOI (all versions) 10.5281/zenodo.25068636 used in the Conclusion's data-availability statement, CITATION.cff (version 1.1.2) and a README badge.

### 2026-12-10 — P5 tidy-up (no final version built)

- Build is clean: no undefined references or citations, no "??", BibTeX without warnings, all 44 bib entries cited,
  no comment lines in the source, no build artefacts tracked; PDF metadata (title, author, keywords) set.
- All 7 overfull lines removed: venue and research-method figures narrowed; search-string table (Table, Sec. 4.2)
  narrowed with header "Yield"; `microtype` added for the small text overflows. Back to 36 pages.
- Still open by design: TODO markers for the rescreen (X/Y/Z) and the AI declaration; changes.pdf not regenerated;
  Overleaf source comparison needs the author's download.

### 2026-12-10 — S4: RQ3 at the 93-paper stage is 32

- Recounted from the earliest saved project workbooks (BACKUP-2026-09-07, -before-P019-exclusion,
  -before-suggestions-sheet, -before-kwlog-fill): the first 93 rows of Data Extraction (the database-search includes;
  rows 94-121 are the 17 snowball, 2 gap-check and 9 fill-down additions) give RQ1 23 / RQ2 25 / RQ3 32 / RQ4 13 = 93.
  STATUS.md's 31 was a typo (its counts summed to 92). Sec. 4.6 now says RQ3 grew from 32 to 45, as the checklist said.

### 2026-12-22 — Draft of the 134-paper version (branch `tier2-ai-screening`, no PDF built)

- Supervisor agreed to adding the Tier-2 papers (reported by the author). Corpus 112 -> 134; the 22 new studies are P113-P134 (S113-S134).
- Data (`scripts/add_tier2_studies.py`): Included Studies +22; Excluded Studies 139 -> 157 (14 of the 36 full texts and the 4
  rechecked List-1 papers); Classification Scheme, Screening Funnel, General Info and Summary updated; keywording log 121 -> 143 rows.
- Facets 23/23/45/21 -> 25/26/51/32. RQ4 is no longer the smallest facet but the second largest. RQ4-d 2 -> 5.
- Text: abstract, contribution 3, Results (all counts, figures, tables, facet paragraphs), Discussion of RQ4, Conclusion rewritten.
  "Lower bound" and "Tier 2 not screened" statements removed. Method: Tier-2 screening with flow table, AI pre-screening trial,
  coding and keyword rules, facet counts at three stages, bias checks. 19 new references. AI declaration extended (draft).
- A first explanation for the growth of RQ4 (search string lacks its vocabulary) was dropped after checking the 22 titles and abstracts:
  5 of 11 new RQ4 studies and 6 of 11 others have no orchestration term, so wording does not separate the facets.
- `scripts/check_report_numbers.py` compares the report source with the workbook.
- Open: see "134-paper draft" in AUTHOR_REVIEW.md.

### 2026-12-22 — IC2 clarified (author, with supervisor's agreement)

- IC2 names the RQ4 topics and requires a contribution about the multi-agent system itself (Table of criteria, General Info sheet).
  Sec. 4.3 says that the wording was clarified after screening and why Who&When Pro and AgentFixer are out.
- Checked the IC2 exclusions against it. No decision changed. BlockA2A also fails IC3; GAMA protects data from the cloud model, not a
  multi-agent system. Four Tier-1 security or privacy papers need an author recheck (AUTHOR_REVIEW.md).

### 2026-12-22 — Recheck of 17 earlier exclusions: 134 -> 140 papers (branch, no PDF built)

- Author decisions on R16-R28, FlowSteer, IP Leakage Attacks, PrivAct, Shadows in the Code: 7 include, 9 exclude, Mosaic open.
  MAStitch is accepted but on hold until its full text is read. Six studies added as P135-P140 (S135-S140).
- Data (`scripts/add_recheck_studies.py`): Included 134 -> 140; Excluded 157 -> 156 (4 rows now included, 3 abstract-stage exclusions now
  excluded at full text); no PENDING rows left; GraphTracer EC1 -> EC5, DART IC2 -> EC4, Shadows in the Code IC2 -> EC1; keywording log 143 -> 149.
- Facets 25/26/51/32 -> 25/26/52/37. RQ4-b 7 -> 10, RQ4-c 4 -> 5, RQ4-d 5 -> 6, RQ3-c 11 -> 12.
- Text: all counts, tables and figures; new subsection "Recheck of Earlier Exclusions"; rule R5 with the note that it was set after screening;
  bias toward RQ4 stated (without both rechecks RQ4 would hold 29 of 131). The TODO in Sec. 4.6 is resolved. 6 new references.
- Version of record: ACM (FAMAS), AAAI student abstract (Adaptive Coopetition), ICML 2026 (P139, P140), arXiv (P137, P138).

### 2026-12-22 — Rule R5 checked against the 134 earlier papers (suggestions only)

- `screening/R5_CHECK_134.md` and `screening/r5_check_134.csv`: 117 keep, 7 lean exclude, 8 discuss, 2 with an EC3 question. Mostly from
  abstracts; parts of the full text for 8 papers. No data or paper change; the author columns are empty.

### 2026-12-22 — APOLLO (P016) excluded: 140 -> 139 papers (author decision)

- Reason: IC2 not met, a configurable research platform built from existing components without a new mechanism, evaluation or finding.
  Same ground as FlowForge (excluded 2026-09-09) and XAgen. Workbook IDs keep a gap at P016; S-numbers after S15 move up by one.
- Data (`scripts/apply_r5_exclusions.py`): Excluded 156 -> 157, IC2 26 -> 27, new funnel row. RQ3 52 -> 51, RQ3-e 5 -> 4.
- Text: all counts; Sec. 4.3 describes the check of the 134 earlier studies, with a TODO for the 16 papers still open.

### 2026-12-22 — Six more papers excluded: 139 -> 133 (author decision)

- P033, P044, P047, P052, P067, P077 excluded under IC2 (rule R5) after the author read their full texts. All were Solution Proposals.
- Excluded 157 -> 163. Facets 25/26/51/37 -> 23/25/50/35; RQ1-a 5 -> 3, RQ2-a 6 -> 5, RQ3-e 4 -> 3, RQ4-e 5 -> 4, RQ4-f 4 -> 3. Smallest cell now 3.
- Validation Research 91% -> 95%; Sec. 4.3 says that the rule lowers the share of papers without an evaluation. 10 flagged papers still open.

### 2026-12-22 — P028 excluded: 133 -> 132 papers (author decision)

- Reason: IC3 not met. Linear prediction models with SPSA-based consensus coordinate the system; LLMs only execute tasks. It passes rule R5.
- Excluded 163 -> 164 (first row under IC3). RQ3 50 -> 49, RQ3-b 8 -> 7. Workbook group F and the funnel row renamed to "check of included studies".
- 9 flagged papers still open.

### 2026-12-22 — Check of the 134 earlier studies closed: corpus stays at 132 (author decision)

- P004, P005, P007, P023, P046, P048, P055, P070, P084 confirmed as included. Of 17 flagged papers, 8 were excluded and 9 kept.
- Sec. 4.3 states this and its TODO is removed. Open: research type of P070.

### 2026-12-22 — P070 SALLMA retyped: Validation Research -> Solution Proposal (author decision)

- The paper presents an architecture with a proof of concept and calls its observations anecdotal. Validation 125 -> 124 (94%), Solution Proposal 3 -> 4 (3%).
- Research method also changed: Experiment/Simulation -> Prototyping (125 -> 124, 3 -> 4), like the other three Solution Proposals.

### 2026-12-22 — Recheck of 17 earlier exclusions closed: 132 -> 133 papers (author decisions)

- MAStitch (R19) added as P141, RQ4-c, after its full text had been read. Keywords as confirmed earlier.
- Mosaic (R23) stays excluded, against the AI suggestion. Criterion EC5 -> IC2, because rule R1 judges short papers on content; reason drafted by the AI assistant, accepted by the author.
- Data (`scripts/close_recheck.py`): Excluded still 164 (EC5 8 -> 7, IC2 33 -> 34), recheck row 6 -> 7, log 150 rows. RQ4 35 -> 36, RQ4-c 5 -> 6.
- Text: Sec. on the recheck, all counts, one sentence on MAStitch in the Results, AI declaration (three decisions against the AI suggestion).

### 2026-12-22 — Workbook: all decisions documented (no decision or count changed)

- Every full-text decision in the screening files was compared with the Included and Excluded Studies sheets: all match.
- New sheets (`scripts/document_decisions.py`): Decision Rules (IC2 wording, SE-origin rule, R1-R5), Tier-2 Screening (888 candidates),
  Decision Log (75 entries with AI suggestion, author decision and reason).
- IC3 and IC4 in General Info now match the wording in the paper; the source note in Excluded Studies pointed to a file that does not exist.
- Then removed a duplicate: KAMAC ("A Knowledge-driven Adaptive Collaboration of LLMs ...") was listed twice in Excluded Studies (database search and
  Tier 1, both EC1). The database row is kept, as for Mosaic. Excluded 164 -> 163 (EC1 63 -> 62); corpus unchanged at 133.
