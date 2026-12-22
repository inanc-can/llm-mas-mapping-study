# Replication package: A Systematic Mapping Study of LLM-Based Multi-Agent Orchestration

Report, data and scripts for *A Systematic Mapping Study of LLM-Based Multi-Agent Orchestration:
Topologies, Coordination, Control, and Governance* (İnanç Can, Technical University of Munich).

Archived version: DOI to be added on deposit (Zenodo).

## Contents

```
README.md                    this file
LICENSE                      MIT licence (scripts/)
LICENSE-DATA.md              CC BY 4.0 (report text, data, screening records)
CITATION.cff                 how to cite this package
CHANGELOG.md                 changes since the seminar submission, by checklist item
requirements.txt             Python dependency (openpyxl)

report/
  MAS_SMS_report.pdf         seminar version of the report (before the revisions in CHANGELOG.md)
  main.tex, sections/*.tex   LaTeX source (Springer LNCS)
  llncs.cls, splncs04.bst    Springer LNCS class v2.26 and BibTeX style (from CTAN, CC BY 4.0)
  references.bib             bibliography
  sections/included_studies.tex   Appendix A list S1-S133, generated from the workbook

data/
  Supplementary_Materials.xlsx    search results (3,176 records), title/abstract screening, screening funnel,
                                  included studies (133) with coding, excluded studies (164) with reasons,
                                  classification scheme (22 sub-categories), keywording-log sample,
                                  rigor self-assessment
  keywording_log_full.csv         complete per-paper keywording log (150 rows; publisher abstracts omitted)
  iteration_log.md                record of every create / merge / split / rename decision in the scheme
  snowballing_candidates_full.json  frozen forward-snowballing yield (948 primary candidates + 62 surveys)

screening/
  SNOWBALLING_SEED_SET.md     the 20 forward-snowballing seeds
  TIER1_LINKS.md              decision for each of the 60 Tier-1 candidates
  rq4d_rescreen.csv           targeted rescreen of 28 failure-attribution / recovery candidates
  RQ4D_RESCREEN.md            how that rescreen was done
  tier2/                      Tier-2 snowball screening: protocol, AI labels, author decisions, coding of the 36 full texts

reports/
  snowballing_reproduction_report.md   output of regenerate_snowballing.py
  rq4d_tier2_candidates.md             failure/recovery titles in the Tier-2 pool (compiled before it was screened)

scripts/
  regenerate_snowballing.py     reproduces and checks the forward-snowballing numbers (Sec. 4.3)
  apply_version_of_record.py    codes publication years by version of record; prints Fig. 3/4 counts
  recode_exclusions.py          assigns each exclusion the criterion its written reason states
  generate_included_list.py     writes Appendix A (S1-S133) from the workbook
  add_tier2_studies.py          adds the 22 Tier-2 studies and 18 exclusions to the workbook and keywording log
  add_recheck_studies.py        adds the 6 studies from the recheck of 17 earlier exclusions, updates their exclusion reasons
  apply_r5_exclusions.py        moves included studies the author excluded in the R5 check to the exclusions
  close_recheck.py              adds MAStitch (P141) and records the content reason for excluding Mosaic
  document_decisions.py         rebuilds the workbook sheets Decision Rules, Tier-2 Screening and Decision Log
  check_report_numbers.py       checks the report's numbers against the workbook (no PDF build needed)
  summarize_rescreen.py         counts the targeted RQ4-d rescreen from the author decisions
  make_changes_pdf.sh           builds report/changes.pdf with changes since a commit marked (latexdiff)
  strip_latex_comments.py       removes working-note comments from the LaTeX source
  _paths.py                     shared paths
```

## Reproducing the numbers

```
pip install -r requirements.txt
python3 scripts/regenerate_snowballing.py              # replay + validate, offline and deterministic
python3 scripts/apply_version_of_record.py --dry-run   # per-year and venue-type counts (Fig. 3, Fig. 4)
python3 scripts/summarize_rescreen.py                  # targeted RQ4-d rescreen counts
python3 scripts/check_report_numbers.py                # report text, tables and figures against the workbook
```

Run from the repository root. `regenerate_snowballing.py --mode live` repeats the Semantic Scholar
retrieval; it returns more records than the frozen file because the citation graph keeps growing.

## Building the report

From `report/`: `pdflatex main && bibtex main && pdflatex main && pdflatex main`. The Springer class
and style files are included (llncs v2.26, https://ctan.org/pkg/llncs, CC BY 4.0, Springer-Verlag).

## Licence

Scripts: MIT (`LICENSE`). Report text, data and screening records: CC BY 4.0 (`LICENSE-DATA.md`).
Bibliographic metadata of the screened studies (titles, authors, venues, DOIs) comes from IEEE Xplore,
the ACM Digital Library, Scopus and Semantic Scholar; publisher abstracts are not redistributed.
