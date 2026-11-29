"""Checklist item P4: code every included study by its version of record (EC7).

Updates the Included Studies sheet (and matching rows in the Keywording Log
sample) of data/Supplementary_Materials.xlsx, then prints the per-year and
per-venue-type counts used for Fig. 3 and Fig. 4.

Lookups were done on 2026-11-29 for the 13 rows typed "Preprint" plus the two
rows the checklist flagged (P091, P094). Rows not listed below were checked
and have no peer-reviewed version yet (P087, P089, P092, P095, P096, P099), or
only a non-archival NeurIPS 2025 workshop listing (P097, P101).

Usage:  python3 scripts/apply_version_of_record.py [--dry-run]
"""
import collections
import sys

import openpyxl

from _paths import DATA_DIR

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"

# id -> (year, venue, doi, document type, evidence URL)
VERSION_OF_RECORD = {
    "P088": (2026, "International Conference on Machine Learning (ICML 2026)", None,
             "Conference Paper", "https://icml.cc/virtual/2026/poster/62216"),
    "P090": (2026, "Transactions on Machine Learning Research", None,
             "Journal Article", "https://mlanthology.org/tmlr/2026/jain2026tmlr-collaborative/"),
    "P091": (2026, "Annual Meeting of the Association for Computational Linguistics (ACL 2026)",
             "10.18653/v1/2026.acl-long.650", "Conference Paper", "https://doi.org/10.18653/v1/2026.acl-long.650"),
    "P093": (2026, "International Conference on Learning Representations (ICLR 2026)", None,
             "Conference Paper", "https://iclr.cc/virtual/2026/poster/10006419"),
    "P094": (2026, "Findings of the Association for Computational Linguistics: ACL 2026",
             "10.18653/v1/2026.findings-acl.1168", "Conference Paper",
             "https://aclanthology.org/2026.findings-acl.1168/"),
    "P098": (2026, "International Conference on Learning Representations (ICLR 2026)", None,
             "Conference Paper",
             "https://proceedings.iclr.cc/paper_files/paper/2026/hash/62d9ece9e48573b663bc048176cfbff3-Abstract-Conference.html"),
    "P068": (2026, "Proceedings of the 25th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2026)", None,
             "Conference Paper", "workbook venue field (checklist S6: was typed Other)"),
    "P100": (2026, "International Conference on Learning Representations (ICLR 2026)", None,
             "Conference Paper",
             "https://proceedings.iclr.cc/paper_files/paper/2026/hash/688964ef60e83fb3c3efebdffe2f06f7-Abstract-Conference.html"),
}

HEADER_ROW = 4  # Included Studies: title rows 1-3, header on row 4


def venue_type(doc_type, venue):
    """Map workbook Document Type to the four Fig. 4 categories."""
    d = (doc_type or "").lower()
    v = (venue or "").lower()
    if d == "preprint":
        return "Preprint (arXiv)"
    if d in ("journal article", "article"):
        return "Journal article (refereed)"
    if "machine learning research" in v or "pmlr" in v or "international conference on machine learning" in v:
        return "Conf. proc. (PMLR)"
    return "Conference proceedings"


def main(dry_run):
    wb = openpyxl.load_workbook(WORKBOOK)
    ws = wb["Included Studies"]
    cols = {c.value: c.column for c in ws[HEADER_ROW]}

    changed = []
    rows = []
    for r in range(HEADER_ROW + 1, ws.max_row + 1):
        pid = ws.cell(r, cols["ID"]).value
        if not pid:
            continue
        if pid in VERSION_OF_RECORD:
            year, venue, doi, dtype, _ = VERSION_OF_RECORD[pid]
            old = ws.cell(r, cols["Year"]).value
            ws.cell(r, cols["Year"]).value = year
            ws.cell(r, cols["Venue (Source Title)"]).value = venue
            if doi:
                ws.cell(r, cols["DOI"]).value = doi
            ws.cell(r, cols["Document Type"]).value = dtype
            changed.append((pid, old, year, venue))
        rows.append({
            "id": pid,
            "year": int(ws.cell(r, cols["Year"]).value),
            "rq": ws.cell(r, cols["RQ Facet"]).value.split(":")[0],
            "sub": ws.cell(r, cols["Sub-Category"]).value.split(" ")[0],
            "vtype": venue_type(ws.cell(r, cols["Document Type"]).value,
                                ws.cell(r, cols["Venue (Source Title)"]).value),
        })

    # Keep the keywording-log sample consistent (year column is text there).
    kw = wb["Keywording Log (Sample)"]
    kcols = {c.value: c.column for c in kw[4]}
    for r in range(5, kw.max_row + 1):
        pid = str(kw.cell(r, kcols["paper_id"]).value or "")[:4]
        if pid in VERSION_OF_RECORD:
            kw.cell(r, kcols["year"]).value = str(VERSION_OF_RECORD[pid][0])

    for pid, old, new, venue in changed:
        print(f"{pid}: {old} -> {new}  ({venue})")
    print()
    print("n =", len(rows))
    print("Per year:", dict(sorted(collections.Counter(x["year"] for x in rows).items())))
    print("Facet x year (Fig. 3):")
    for rq in ("RQ1", "RQ2", "RQ3", "RQ4"):
        c = collections.Counter(x["year"] for x in rows if x["rq"] == rq)
        print(f"  {rq}: " + " ".join(f"{y}={c.get(y, 0)}" for y in (2024, 2025, 2026)))
    c = collections.Counter(x["year"] for x in rows if x["rq"] == "RQ4" and x["sub"] != "RQ4-d")
    print("  RQ4 without RQ4-d: " + " ".join(f"{y}={c.get(y, 0)}" for y in (2024, 2025, 2026)))
    c = collections.Counter(x["year"] for x in rows if x["sub"] == "RQ4-d")
    print("  RQ4-d: " + " ".join(f"{y}={c.get(y, 0)}" for y in (2024, 2025, 2026)))
    print("Venue type (Fig. 4):", dict(collections.Counter(x["vtype"] for x in rows)))

    if not dry_run:
        wb.save(WORKBOOK)
        print("\nSaved", WORKBOOK)


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
