# Response to the publication checklist (Habtom Kahsay Gidey)

Status as of 10 December 2026. For every checklist item: what was asked, what was done, the text before and
after (before = the submitted seminar PDF, after = the current build), the files touched, and what is still
open. Exact diffs are in the git history; `CHANGELOG.md` has the dated log.

**Overview**

| Item | Status |
|---|---|
| P1 Failure-attribution finding | Minimum fix done (lower bound everywhere). Better fix (rescreen of lists 1–3) prepared; 28 author decisions open. |
| P2 Priority claims, prior studies | Done |
| P3 Statements about own materials | Done |
| P4 One rule for publication years | Done |
| P5 Rebuild from real source, strip comments | Clean build; open: rescreen and AI-declaration TODOs, Overleaf comparison |
| P6 Front matter | Done |
| P7 | Not specified in the checklist; to clarify |
| S1 Exclusion reasons | Done (4 rows pending the rescreen) |
| S2 Snowball arithmetic | Done |
| S3 Four limitations | Done |
| S4 Corpus history | Done |
| S5 References | Done |
| S6 Small errors | Done |
| S7 Replication package | Done: public repo, licences, DOI 10.5281/zenodo.25068636 |

---

## What holds up: numbers after the corrections

The figures you reproduced still hold for the data as submitted. Corrections below change some of them:

| Figure | Submitted | Now | Why |
|---|---|---|---|
| Studies | 112 | 112 | — |
| Facets RQ1/RQ2/RQ3/RQ4 | 23/23/45/21 | 23/23/45/21 | — |
| Years 2024/2025/2026 | 8/50/54 | 8/45/59 | P4, version of record |
| Research type V/SP/Ph/E | 97/10/4/1 | 98/10/4/0 | S6, P001 recoded |
| Research method | 82/16/10/2/1/1 | 98/10/2/1/1 | Simulation and Experiment merged (coded inconsistently, see below) |
| Full-text exclusions | 140 | 139 | Mosaic was listed twice |

---

## P1. Rewrite the failure-attribution finding

**Done: the minimum fix.** The finding is now a lower bound in the Abstract, contribution 3, Results (Sec. 5.3
and the Fig. 6 caption), the validity section, the Discussion and the Conclusion. "No growth", "genuine,
specific gap", "unexplored area", "thinnest" and every "first" are gone. No sentence claims an absence or a trend
from two papers.

*Abstract.* Before:
> "…within RQ4, failure attribution and recovery was the thinnest sub-category, with only two papers. This is
> the first study to quantify this specific gap with an actual count rather than a narrative gesture…"

After:
> "…RQ4 was the smallest (21 papers, 19%). In the screened corpus, two studies have failure attribution or
> recovery as their primary contribution. The unscreened single-seed snowball pool contains at least 15 further
> candidate titles on this topic, 10 dated 2026, so this count is a lower bound for a sub-area that is growing."

*Results, RQ4 paragraph.* Before:
> "The sub-category failure attribution and recovery (RQ4-d) stands out as an unexplored area, with only two
> papers … Both were published in 2025, with none in 2024 or 2026. … RQ4-d's flat count against this growth
> suggests a genuine, specific gap."

After:
> "The smallest cell in the screened corpus is failure attribution and recovery (RQ4-d, 2 papers) … This count
> is a lower bound rather than a measure of the field: the unscreened Tier-2 snowball pool contains at least 15
> further candidate titles … 10 of them dated 2026, and two neighbouring mechanisms — blame assignment and
> transactional rollback — are coded under RQ2-e by the boundary rule in Section 4.5."

*Conclusion.* Before: "…it contained two papers, both published in 2025, with no growth since then. … this study
is, to my knowledge, the first to size that gap with an actual count." After: "…two studies have failure
attribution or recovery as their primary contribution, both published in 2026 … this count is a lower bound for a
sub-area that is growing."

**Your other points under P1:**
- **Category note.** "Deliberately kept as a small cell…" deleted from the Classification Scheme sheet.
- **RQ2-e / RQ4-d boundary.** Written down in Sec. 4.5 and in both rows of the Classification Scheme sheet:
  a paper is RQ4-d when its primary contribution is to diagnose a failure (locate the agent or step that caused
  it) or to detect and correct an error at run time; it is RQ2-e when responsibility assignment or output
  verification is built into the collaboration protocol or training signal, without a failure diagnosis as output.
  Under this rule SagaLLM (P069) and "Who Gets the Reward & Who Gets the Blame?" (P101) stay RQ2-e.
- **MASC year.** Recoded to Findings of ACL 2026 under P4; Aegis to ICLR 2026. Both RQ4-d papers are now 2026.
- **Anchor papers.** Confirmed absent from the 3,176 records. Who&When (ICML 2025) and Cemri et al. (NeurIPS 2025)
  are now cited in Related Work and the Discussion.

**Prepared: the better fix (rescreen of lists 1–3).** 28 records (15 Tier-2 titles, 6 abstract-stage
exclusions, 7 out-of-protocol Tier-1 exclusions).
- Full texts read for 23 of 28; per-paper notes in `screening/RQ4D_FULLTEXT_NOTES.md`; a proposed decision,
  criterion, sub-category and reason per row in `screening/rq4d_rescreen.csv`. The author columns are empty: only
  author decisions count.
- Four screening rules decided by the author along the way, recorded in `screening/RQ4D_RESCREEN.md`:
  short formats screened on content (R1); peer-reviewed workshop papers count as primary (R2, IC4 wording updated);
  IC3 applies to the analysed system, not the analysis tool (R3, IC3 wording updated); withdrawn papers are EC5 (R4).
- Proposed preview (not in the paper): RQ4-d 2 → 7, all additions dated 2026.
- Placeholders `[TODO: X/Y/Z]` in Results and Discussion will take the confirmed numbers
  (`scripts/summarize_rescreen.py`).
- **Open question for you:** lists 2 and 3 are screening errors, not new candidates. Correcting them into the map
  adds about 6 RQ4 papers (n = 118, RQ4 27), and RQ4 would no longer be the smallest facet
  (`reports/list23_impact_preview.md`). List 1 (Tier 2) was picked by title keywords, so it is not systematic;
  options include an AI-assisted pre-screen of all of Tier 2 with a validated recall check (protocol drafted on the
  branch `tier2-ai-screening`).

Files: `main.tex`, `sections/{introduction,related_work,method,results,discussion,conclusion}.tex`, workbook
(Classification Scheme), `screening/`, `reports/rq4d_tier2_candidates.md`, `reports/list23_impact_preview.md`.

## P2. Remove the priority claims and cite the two prior studies

**Done.** All four claims removed:

| Where | Before | After |
|---|---|---|
| Introduction | "to establish, for the first time, a protocol-driven map…" | "to establish a protocol-driven map…" |
| Related Work | "No prior study has produced a systematic, counted map…" | Replaced by the new paragraph below |
| Abstract | "This is the first study to quantify this specific gap…" | Removed (see P1) |
| Conclusion | "…the first to size that gap with an actual count." | "…this study gives a count for the screened corpus and states where it is incomplete." |

New Related Work paragraph ("Two recent studies are closest to this review…") on da Silva and Avelino (SBES 2026)
and Qi et al., "Beyond Individual Intelligence" (arXiv 2605.14892), with the difference to each: 3,176 records
against 436, and a mechanism-level scheme against broad categories. The Introduction points to it.

Files: `main.tex`, `introduction.tex`, `related_work.tex`, `conclusion.tex`, `references.bib`
(`dasilva2026sms`, `qi2026beyond`).

## P3. Correct three statements about your own materials

**Done.** Every "released" or "listed" now points to a file that exists.

| Statement | Before | After |
|---|---|---|
| Appendix A | "All 112 studies included in this mapping are listed in the References section" (27 entries) | Numbered list S1–S112 (authors, title, venue, year, DOI), generated from the Included Studies sheet |
| Keyword log | Workbook had a 30-row sample only | `data/keywording_log_full.csv`, all 121 rows (abstracts removed) |
| Iteration log | Promised, not in the folder | `data/iteration_log.md`, with a release note, dated resolutions of its open items and an ID mapping (working → published IDs) |

Files: `scripts/generate_included_list.py`, `report/sections/included_studies.tex`, `appendix.tex`, `data/`.

## P4. One rule for publication years

**Done.** All 13 Preprint rows plus P091 and P094 checked for a version of record
(`scripts/apply_version_of_record.py`, evidence URL per paper).
- Recoded: P088 (ICML 2026), P090 (TMLR 2026), P091 (ACL 2026), P093 Aegis (ICLR 2026), P094 MASC (Findings of ACL
  2026), P098 and P100 (ICLR 2026). Eight remain preprints.
- Years 8/50/54 → **8/45/59**; Fig. 3, Fig. 4 and every per-year sentence regenerated.
- The rule is now stated in Sec. 4.2: "publication year and venue are coded by the version of record as of
  29 November 2026, and studies with no peer-reviewed version by then are coded as preprints."
- Aegis and MASC references now cite the published versions.

## P5. Rebuild the PDF from the real source and strip the comments

**Done, except two open points.**
- `llncs.cls` and `splncs04.bst` added; a clean checkout builds with TeX Live 2026: 36 pages, no errors, no
  undefined references or citations, no "??", no BibTeX warnings, no overfull lines.
- 229 comment lines stripped (`scripts/strip_latex_comments.py`); no comment lines remain.
- The `\todo` placeholders you found (abstract, keywords, AI declaration, ORCID/e-mail) were filled from the
  submitted PDF or resolved.
- PDF metadata: title, author and keywords set.
- **Open:** red TODO markers remain by design for the rescreen numbers (X/Y/Z) and the updated AI declaration.
  The repository source did not exactly match the submitted PDF (abstract, keywords, AI declaration, one validity
  sentence); comparing against the original Overleaf source needs the author's download.

## P6. Fix the front matter

**Done.** Before: `ge82ced@mytum.de`, no ORCID. After: `inanc.can@tum.de`, ORCID 0009-0002-8476-4384 (also in
`CITATION.cff`). No seminar framing remains in the paper.

## P7

Blank in the checklist. To clarify in the meeting.

---

## S1. Recode the exclusion reasons

**Done.** `scripts/recode_exclusions.py` recoded 45 of the 48 EC7 rows from their written reasons; three genuine
duplicates remain EC7. An independent blind re-coding agreed on 47 of 48 rows; the one disagreement (CompeteAI,
reason "Title-only call…") was decided by the author as EC1 (social-science simulation, like Unicoon) and dated to
its version of record (ICML 2024). Three copied DOIs repaired; all 37 DOIs in these rows resolve to the row's title.

| Criterion | Before | After |
|---|---|---|
| EC7 | 48 | 3 |
| EC1 / EC2 / EC3 / EC4 / EC5 / EC6 | — | 62 / 5 / 9 / 7 / 7 / 20 |
| IC1 / IC2 not met | — | 4 / 18 |
| Pending the rescreen | — | 4 |
| Total | 140 | 139 (duplicate Mosaic row removed) |

General Info and the descriptive-validity text in Sec. 4.6 updated: the fill-down error persisted in groups B and
C and has now been recoded.

## S2. Complete the snowball arithmetic

**Done.** Sec. 4.3 now reads 1,126 → 1,041 unique → 17 already in corpus → 1,024 → 14 dropped in triage
(non-English, venue indexes) → 1,010 → 62 surveys → 948 (Tier 1: 60, Tier 2: 888). The 19 title matches are
16 Tier-1 inclusions plus 3 Tier-2 titles that entered through the database search (two in the fill-down
reinstatement, one in the gap check). "Gap check" is defined: a review of full-text exclusions without a recorded
reason, which reclassified 2 papers as Include.

Also clarified: the keywording pass removed 9 papers, 8 from the database search (IC2 4, IC1 1, EC1 2, EC7 1) and
1 snowball inclusion (TheBotCompany), so 93 − 8 + 9 + 16 + 2 = 112.

## S3. Add four missing limitations

**Done.** All four added to Sec. 4.6 and checked against the data: the search string's third facet has no term
for memory, communication, governance, verification, failure or security; 7 records dated 2023 out of 3,176 and
AutoGen, MetaGPT, ChatDev, CAMEL absent; 13 of 20 seeds with fewer than 10 citations, one seed later excluded;
single-facet assignment. Introduction: "increased from zero in 2023" reworded so it describes the search, not the
field.

## S4. Move the corpus history

**Done.** "Smallest at every stage … 14%, 17%, 19%" and "121 papers" removed from the Abstract, Results,
Discussion and Conclusion. Sec. 4.6 now says that between the 93-paper stage and the final corpus RQ4 grew from
13 to 21 and RQ3 from 32 to 45 while RQ1 stayed at 23, so facet shares depend on how far the search is pushed.
RQ3 = 32 is confirmed: the earliest saved workbooks give 23/25/32/13 for the 93 database-search papers (sum 93);
the project's status file had 31, a typo (its four counts summed to 92).

## S5. Clean the references

**Done.**
- Wieringa et al. cited where the classification is used (corrected to a Requirements Engineering 11(1) article).
- Added and cited: AutoGen, CrewAI, LangGraph, MetaGPT, TheBotCompany, Adaptive Graph Pruning, NetSafe,
  Topology Linearization, and the four borderline exclusions in Appendix B.
- "Active industrial use" (no source) → "widely used" with a footnote: each repository has more than 45,000
  GitHub stars as of 10 December 2026, with the four counts.
- Aegis working note removed; ChatDev cited as ACL 2024; G-Designer ICML 2025 (PMLR 267); SMoA PAKDD 2025.
- BibTeX capitals protected (SagaLLM, SMoA, OFA-MAS, G-Designer, LLM, …).
- **Tran et al. re-checked** against the paper: their "Unified Governance" paragraph cites no study, so the claim
  is now scoped to that paragraph. The sentence saying their ethics points "lack citations" was false and is removed.
  Before: "…they cite no studies that address this issue. Their points about ethical risks are important, but they
  also lack citations…" After: "…that paragraph cites no study of such mechanisms; elsewhere in the survey,
  failure handling appears only as a design consideration and in system descriptions such as Magentic-One's
  re-planning."

## S6. Fix the small errors

**Done.**
- Abstract "(45 papers, 40%,)" → "(45 papers, 40%)".
- Sec. 5.3's pointer to a non-existent worked example in Sec. 4.4 now points to the RQ2 example in Table 1.
- RQ4-d is "failure attribution and recovery" everywhere.
- IC4 now notes that no framework documentation or repository was returned or included.
- P001 recoded Evaluation Research → Validation Research (100 simulated debate runs per condition, a lab study).
  Table 2: 98 (88%) / 10 / 4 / 0; the Results say no study is Evaluation Research.
- P068 (AAMAS) recoded Other → Conference Paper; Fig. 4 now has 15 journal articles, matching the workbook.

## S7. Build the replication package

**Done.**
- `LICENSE` (MIT, scripts) and `LICENSE-DATA.md` (CC BY 4.0, text and data; Springer template files excluded).
- README rewritten: lists only files that exist, how to run each script and build the report; seminar framing and
  references to the private project folder removed.
- Publisher abstracts removed from the keywording sheet; DOIs kept. No released file contains abstracts.
- Repository public: https://github.com/inanc-can/llm-mas-mapping-study (history checked for private data first).
- Zenodo: concept DOI **10.5281/zenodo.25068636** (v1.1.2 = 10.5281/zenodo.25068637), cited in the Conclusion's
  data-availability statement, `CITATION.cff` and the README.

---

## Found during the cleanup (not on the checklist)

- **Duplicate exclusion.** Mosaic was listed twice in Excluded Studies (database search and Tier-1 snowball); the
  snowball row was removed (140 → 139).
- **Research method.** All 16 "Experiment" codes sat in the last coding batch (P086–P103); earlier benchmark papers
  were coded "Simulation". The two are now one category, "Experiment/Simulation" (98), explained in Sec. 4.4.
- **Spelling.** Document type "Conference paper" / "Conference Paper" unified.

## Still open

1. **Rescreen decisions** (P1): 28 rows, 4 papers need TUM access; then the X/Y/Z numbers.
2. **How to report lists 2/3 and Tier 2** (P1): your view needed.
3. **Declaration of AI Use and Sec. 4.5**: they understate the AI assistance recorded in the iteration log and
   used in this revision; to be rewritten once the AI policy (and the Tier-2 approach) is settled.
4. **P7**: what it was meant to be.
5. **Stage 1 date**: the 3 December target has passed.

---

## Update 22 December 2026: Tier-2 papers added (draft, 134 papers)

This replaces the P1 numbers and the "lower bound" wording above; the sections above describe the 112-paper version on `main`.

- All 815 undecided Tier-2 candidates were screened by the author: 110 kept by title, 34 by abstract, 33 without a duplicate; 7 earlier
  exclusions rechecked; 40 at full text; **22 included**.
- An AI pre-screen was tried and not used as a filter: it kept 76-91% of the papers the author approved, below the 95% target.
- Facets RQ1/RQ2/RQ3/RQ4: 23/23/45/21 -> **25/26/51/32**. RQ4 is now the second largest facet. RQ4-d: 2 -> **5**.
- IC2 now names governance, robustness, security and failure handling, as agreed. Four Tier-1 exclusions have to be rechecked against it.
- Open for you: how to treat the 13 records in lists 2 and 3.

**Later the same day: 140 papers.** 17 earlier exclusions on governance, failure, security or privacy were rechecked: 6 included, 9 excluded,
2 waiting for their full text (MAStitch, Mosaic). Facets are now **25/26/52/37**, RQ4-d **6**. Because this recheck looked mostly at RQ4
topics, the paper says that RQ4's final share is likely too high relative to the other facets.

**Then 139 papers.** APOLLO, a research platform without a new contribution, was excluded. Facets **25/26/51/37**.

**Then 133 papers.** Six more papers without a new contribution were excluded. Facets **23/25/50/35**.

**Then 132 papers.** One more study was excluded because no LLM coordinates its system (IC3). Facets **23/25/49/35**.

**Then 133 papers.** MAStitch was added after a full-text reading; Mosaic stays excluded. Facets **23/25/49/36**.
