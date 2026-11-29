# Changelog

Tracks changes made while preparing the seminar report for publication,
following the publication checklist from the supervisor (Habtom Kahsay Gidey).

- **Stage 1:** citable report, target 3 Dec 2026
- **Stage 2:** peer-reviewed submission (EASE 2027 main target, ECSA 2027 fallback)

Each entry names the checklist item (P1–P7, S1–S7) it addresses. Git history
holds the exact diffs; this file is the human-readable summary.

## Checklist status

### Must fix
| Item | Task | Status |
|---|---|---|
| P1 | Rewrite the failure-attribution (RQ4-d) finding as a lower bound / rescreen | ☐ |
| P2 | Remove the four priority claims; cite da Silva & Avelino and "Beyond Individual Intelligence" | ☑ (review wording) |
| P3 | Correct statements about own materials (S1–S112 list, full logs) | ◐ list done; full logs not available |
| P4 | One rule for publication years (version of record); regenerate Fig. 3 | ☑ |
| P5 | Rebuild PDF from real source; strip TODOs and comments; add llncs.cls / splncs04.bst | ☐ |
| P6 | Front matter: tum.de address, ORCID, remove seminar framing | ☐ |
| P7 | (not specified in checklist) | — |

### Should fix
| Item | Task | Status |
|---|---|---|
| S1 | Recode EC7 exclusion reasons | ☐ |
| S2 | Complete snowball arithmetic in Sec. 4.3 | ☐ |
| S3 | Add four missing limitations to Sec. 4.6 | ☐ |
| S4 | Move corpus history out of abstract, results, conclusion | ☐ |
| S5 | Clean the references | ☐ |
| S6 | Fix the small errors | ☐ |
| S7 | Build the replication package (licence, README, DOI) | ☐ |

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
