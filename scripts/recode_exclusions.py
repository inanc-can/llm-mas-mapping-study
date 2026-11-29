"""Checklist item S1: recode exclusion criteria from each row's written reason.

Groups B and C of the Excluded Studies sheet were all coded EC7 ("Secondary
study / survey (snowball stage)") by a fill-down error. This assigns the
criterion that the row's own Reason text states, and repairs DOIs that were
copied from neighbouring rows. Prints old -> new for every changed row and
the new per-criterion totals.

Usage:  python3 scripts/recode_exclusions.py [--dry-run]
"""
import collections
import re
import sys

import openpyxl

from _paths import DATA_DIR, SCREENING_DIR

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
HEADER_ROW = 4

LABELS = {
    "EC1": "Vertical-domain application",
    "EC3": "Classical RL / game theory coordinates; LLM auxiliary",
    "EC6": "Secondary study / survey",
    "EC7": "Duplicate / versioning",
    "IC1": "Inclusion criterion not met: no LLM multi-agent coordination",
    "IC2": "Inclusion criterion not met: no primary orchestration contribution",
    "PENDING": "Excluded outside EC1-EC7; under targeted rescreen (screening/rq4d_rescreen.csv)",
}

# Ordered rules: first match on the Reason text wins.
RULES = [
    (r"doesn't cleanly fit RQ4 governance", "PENDING"),
    (r"^Duplicate|Duplicate title-variant|extended journal version", "EC7"),
    (r"survey|comprehensive review|systematic review", "EC6"),
    (r"IC3/EC3|classical MARL", "EC3"),
    (r"vertical|computational social-science|text-attributed graph|deep search", "EC1"),
    (r"^IC1/IC2|Not clearly LLM-MAS|no MAS coordination|not multi-agent-specific", "IC1"),
    (r"position|roadmap|vision|conceptual|agenda|perspective|methodological audit|"
     r"doesn't cleanly fit as a primary|not a primary|no concrete orchestration|"
     r"visualization tool|terminology clarification|Title-only call", "IC2"),
]


def classify(reason):
    for pattern, code in RULES:
        if re.search(pattern, reason or "", re.I):
            return code
    return None


def doi_from_tier1_links():
    """title -> DOI from screening/TIER1_LINKS.md (doi.org links only)."""
    text = (SCREENING_DIR / "TIER1_LINKS.md").read_text(encoding="utf-8")
    out = {}
    for title, url in re.findall(r"\*\*\[(.+?)\]\((.+?)\)\*\*", text):
        m = re.match(r"https://doi\.org/(.+)", url)
        if m:
            out[title.strip()] = m.group(1)
    return out


# arXiv IDs looked up 2026-11-29 for rows whose DOI was copied from another row
# and whose TIER1_LINKS entry has no DOI.
KNOWN_DOIS = {
    "Don't Trust Your Upstream": "10.48550/arXiv.2512.04129",
    "OpenEvoShield": "10.48550/arXiv.2607.19351",
    "Securing Multi-Agent Systems Against Corruptions": "10.48550/arXiv.2510.19420",
    "When Agents Go Rogue": "10.48550/arXiv.2607.06807",
}


def main(dry_run):
    wb = openpyxl.load_workbook(WORKBOOK)
    ws = wb["Excluded Studies"]
    cols = {c.value: c.column for c in ws[HEADER_ROW]}
    tier1 = doi_from_tier1_links()

    rows = [r for r in range(HEADER_ROW + 1, ws.max_row + 1) if ws.cell(r, cols["Title"]).value]
    doi_count = collections.Counter(ws.cell(r, cols["DOI"]).value for r in rows if ws.cell(r, cols["DOI"]).value)

    unresolved = []
    for r in rows:
        title = ws.cell(r, cols["Title"]).value
        old = ws.cell(r, cols["Criterion"]).value
        if old == "EC7":
            new = classify(ws.cell(r, cols["Reason"]).value)
            if new is None:
                unresolved.append(title)
            elif new != old:
                ws.cell(r, cols["Criterion"]).value = new
                ws.cell(r, cols["Criterion Label"]).value = LABELS[new]
                print(f"{old} -> {new:7s} {title[:80]}")
            else:
                ws.cell(r, cols["Criterion Label"]).value = LABELS[new]
        doi = ws.cell(r, cols["DOI"]).value
        if doi and (doi_count[doi] > 1 or any(title.startswith(k) for k in KNOWN_DOIS)):
            fixed = tier1.get(title.strip()) or next(
                (v for k, v in KNOWN_DOIS.items() if title.startswith(k)), None)
            if fixed and fixed != doi:
                ws.cell(r, cols["DOI"]).value = fixed
                print(f"   DOI {doi} -> {fixed}  ({title[:60]})")

    totals = collections.Counter(ws.cell(r, cols["Criterion"]).value for r in rows)
    print("\nTotals:", dict(sorted(totals.items())))
    if unresolved:
        print("UNRESOLVED (left as EC7):", unresolved)

    gi = wb["General Info"]
    for row in gi.iter_rows():
        label = str(row[0].value or "").strip()
        for code in ("EC1", "EC2", "EC3", "EC4", "EC5", "EC6", "EC7"):
            if label.startswith(code) and isinstance(row[2].value, (int, float)):
                print(f"General Info {code}: {row[2].value} -> {totals.get(code, 0)}")
                row[2].value = totals.get(code, 0)

    if not dry_run:
        wb.save(WORKBOOK)
        print("\nSaved", WORKBOOK)


if __name__ == "__main__":
    main("--dry-run" in sys.argv)
