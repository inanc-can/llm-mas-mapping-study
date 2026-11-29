"""Checklist item P1: summarize the targeted RQ4-d rescreen.

Reads screening/rq4d_rescreen.csv and reports counts from the AUTHOR columns
(author_decision, author_subcategory). Rows without an author decision are
listed as pending and not counted. Prints the numbers that fill the
\\todo{} placeholders in the report (Sec. 4 validity, Sec. 5 RQ4, Discussion).

Usage:  python3 scripts/summarize_rescreen.py [--proposed]
        --proposed  counts the AI-proposed columns instead (preview only,
                    never for the paper)
"""
import collections
import csv
import sys

from _paths import SCREENING_DIR

CSV = SCREENING_DIR / "rq4d_rescreen.csv"


def main(use_proposed):
    rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
    dec_col, sub_col = ("proposed_decision", "proposed_subcategory") if use_proposed \
        else ("author_decision", "author_subcategory")

    pending = [r["id"] for r in rows if not r[dec_col].strip()]
    decided = [r for r in rows if r[dec_col].strip()]
    if use_proposed:
        print("PREVIEW from AI-proposed columns -- not for the paper.\n")
    print(f"Records screened: {len(rows)}  (decided: {len(decided)}, pending: {len(pending)})")
    if pending:
        print("Pending:", ", ".join(pending))
    print("Decisions:", dict(collections.Counter(r[dec_col].strip().capitalize() for r in decided)))

    inc = [r for r in decided if r[dec_col].strip().lower() == "include"]
    by_sub = collections.Counter(r[sub_col].strip().split(" ")[0] for r in inc)
    print("Included by sub-category:", dict(sorted(by_sub.items())))

    d = [r for r in inc if r[sub_col].strip().startswith("RQ4-d")]
    years = collections.Counter(r["year"] for r in d)
    print(f"\nRQ4-d added: {len(d)}  by year: {dict(sorted(years.items()))}")
    print(f"RQ4-d in corpus (2, both 2026) + rescreen = {2 + len(d)}")
    rq4 = [r for r in inc if r[sub_col].strip().startswith("RQ4")]
    print(f"All RQ4 added: {len(rq4)}")
    by_list = collections.Counter(r["list"] for r in rq4)
    print("RQ4 added by source list:", dict(sorted(by_list.items())))


if __name__ == "__main__":
    main("--proposed" in sys.argv)
