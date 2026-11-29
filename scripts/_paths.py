"""
Shared path resolution for the analysis scripts.

All scripts live in scripts/ and address project files through these constants
so they can be run from anywhere:

    python3 scripts/generate_map_visualizations.py     # from project root
    cd scripts && python3 generate_map_visualizations.py

ROOT is the project root (the parent of scripts/).
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = ROOT / "data"
FIGURES_DIR = ROOT / "figures"
SCREENING_DIR = ROOT / "screening"
REPORTS_DIR = ROOT / "reports"
RELIABILITY_DIR = ROOT / "reliability"
CLASSIFICATION_DIR = ROOT / "classification"
KEYWORDING_DIR = CLASSIFICATION_DIR / "keywording"

SNOWBALL_JSON = DATA_DIR / "snowballing_candidates_full.json"

# In the main project this points at the full working workbook
# ("Seminar MAS Papers - Draft Extraction.xlsx", sheet "Data Extraction").
# This submission copy ships the reader-facing Supplementary_Materials.xlsx
# instead, whose "Included Studies" sheet has a different shape (no header
# row 1, no "Notes" column). regenerate_snowballing.py's corpus_notes()
# lookup checks for this and skips gracefully rather than assuming the
# original shape -- see that function's docstring.
WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
WORKBOOK_SHEET = "Included Studies"

# `Data Extraction` normally holds only the included corpus, but a paper can be
# excluded post-extraction (Exclusion Status filled in col P, 0-indexed 15).
# Figure/analysis scripts must skip those rows.
DE_EXCLUSION_STATUS_IDX = 15   # 0-indexed column P in `Data Extraction`


def is_excluded_de_row(row) -> bool:
    """True if a `Data Extraction` row (values tuple) is marked excluded."""
    if len(row) <= DE_EXCLUSION_STATUS_IDX:
        return False
    v = row[DE_EXCLUSION_STATUS_IDX]
    return bool(v) and str(v).strip().lower().startswith("exclud")


def included_de_rows(ws):
    """Yield value-tuples of `Data Extraction` rows that are in the corpus."""
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not row or not row[0]:
            continue
        if is_excluded_de_row(row):
            continue
        yield row
