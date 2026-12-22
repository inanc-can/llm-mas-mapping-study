"""Move included studies that the author excluded in the R5 check to the exclusions.

Reads author_decision / author_reason in screening/r5_check_134.csv and updates
data/Supplementary_Materials.xlsx and data/keywording_log_full.csv. Workbook IDs
are not renumbered, so a removed ID leaves a gap; S-numbers in Appendix A follow
from scripts/generate_included_list.py. Can be run again after new decisions:
studies that were already moved are skipped.

Usage:  python3 scripts/apply_r5_exclusions.py
"""
import collections
import copy
import csv
import re

import openpyxl

from _paths import DATA_DIR, SCREENING_DIR
from add_recheck_studies import LABEL, criterion
from add_tier2_studies import append, header, read

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
KWLOG = DATA_DIR / "keywording_log_full.csv"
GROUP = "F. Included studies excluded in the check of included studies (2026-12-22)"
STAGE = "Correction: check of included studies"
OLD_GROUP = "F. Included studies excluded in the check against rule R5 (2026-12-22)"
OLD_STAGE = "Correction: check of included studies against rule R5"
LABEL = {**LABEL, "IC3": "Inclusion criterion not met: no LLM agent coordinates the system"}
BEFORE = "93 - 8 + 9 + 16 + 2 + 22 + 7"


def main():
    decided = {r["id"]: r for r in read(SCREENING_DIR / "r5_check_134.csv") if r["author_decision"] == "Exclude"}
    wb = openpyxl.load_workbook(WORKBOOK)
    ws, wx = wb["Included Studies"], wb["Excluded Studies"]
    col = header(ws)
    val = lambda r, name: ws.cell(r, col[name]).value
    todo = [(i, r) for i in decided for r in range(5, ws.max_row + 1) if ws.cell(r, 1).value == i]
    if not todo:
        print("Nothing to move.")
        return

    for r in range(5, wx.max_row + 1):
        if wx.cell(r, 1).value == OLD_GROUP:
            wx.cell(r, 1).value = GROUP
    moved, crit_of = {}, {}
    for i, r in sorted(todo, key=lambda t: -t[1]):
        reason = decided[i]["author_reason"]
        c = criterion(reason)
        moved[val(r, "Title").lower()] = i
        crit_of[i] = c
        append(wx, [GROUP, c, LABEL[c], val(r, "Title"), str(val(r, "Year")), val(r, "Authors"),
                    val(r, "Venue (Source Title)"), val(r, "DOI"), f"{reason} ({i})"])
        ws.delete_rows(r)
    n = sum(1 for r in range(5, ws.max_row + 1) if ws.cell(r, 1).value)
    ex = [r for r in range(5, wx.max_row + 1) if wx.cell(r, 4).value]
    out = sum(1 for r in ex if wx.cell(r, 1).value == GROUP)
    assert n == 141 - out
    crit = collections.Counter(wx.cell(r, 2).value for r in ex)
    late = collections.Counter(wx.cell(r, 2).value for r in ex if wx.cell(r, 1).value == GROUP)
    parts = "; ".join(f"{k} not met {v}" for k, v in sorted(late.items()))

    ws["A1"] = f"Appendix A -- Included Studies (n={n})"
    note = " IDs missing from the sequence were excluded later (Excluded Studies, group F)."
    if note not in ws["A2"].value:
        ws["A2"] = ws["A2"].value + note
    wx["A1"] = f"Appendix B -- Excluded Full-Text-Stage Studies (n={len(ex)})"
    for s in (ws, wx):
        if s.auto_filter.ref:
            s.auto_filter.ref = re.sub(r"\d+$", str(s.max_row), s.auto_filter.ref)

    subs = collections.Counter(val(r, "Sub-Category") for r in range(5, ws.max_row + 1))
    wc = wb["Classification Scheme"]
    for r in range(5, wc.max_row + 1):
        if wc.cell(r, 2).value:
            wc.cell(r, 3).value = type(wc.cell(r, 3).value)(subs[wc.cell(r, 2).value])

    wf = wb["Screening Funnel"]
    last = wf.max_row
    assert wf.cell(last, 1).value == "Final corpus"
    if wf.cell(last - 1, 1).value not in (STAGE, OLD_STAGE):
        for k in range(1, 4):
            wf.cell(last + 1, k)._style = copy.copy(wf.cell(last, k)._style)
            wf.cell(last, k)._style = copy.copy(wf.cell(last - 1, k)._style)
        last += 1
    for k, v in enumerate([STAGE, -out, f"Earlier included studies checked again, mainly for a new contribution (rule R5): {out} excluded by the "
                           f"author ({parts}; screening/R5_CHECK_134.md)"], 1):
        wf.cell(last - 1, k).value = v
    for k, v in enumerate(["Final corpus", n, f"{BEFORE} - {out} = {n}"], 1):
        wf.cell(last, k).value = v
    wf["A2"] = re.sub(r"\d+-paper", f"{n}-paper", wf["A2"].value)

    for row in wb["General Info"].iter_rows(min_col=1, max_col=3):
        a = row[0].value
        if a in {f"EC{k}" for k in range(1, 8)}:
            row[2].value = type(row[2].value)(crit[a])
        elif isinstance(a, str) and a.startswith("Full-text-stage exclusion counts"):
            a = re.sub(r"\(\d+ total\)", f"({len(ex)} total)", a)
            a = re.sub(r"IC1 not met \d+, IC2 not met \d+(, IC3 not met \d+)?",
                       f"IC1 not met {crit['IC1']}, IC2 not met {crit['IC2']}, IC3 not met {crit['IC3']}", a)
            a = re.sub(r" The check of included studies.*$", "", a)
            row[0].value = a + f" The check of included studies added {out} ({parts})."
    for row in wb["Summary"].iter_rows():
        if row[0].value == "Screening Funnel":
            row[1].value = re.sub(r"final \d+", f"final {n}", row[1].value)
            row[2].value = f"{last - 4} stages"
        elif row[0].value == "Included Studies":
            row[2].value = f"{n} rows"
        elif row[0].value == "Excluded Studies":
            row[2].value = f"{len(ex)} rows"

    flag = lambda i: f"EXCLUDED 2026-12-22 ({crit_of[i]}{', rule R5' if crit_of[i] == 'IC2' else ''}). Former ID {i}; not part of the corpus."
    wk = wb["Keywording Log (Sample)"]
    kc = {c.value: c.column for c in wk[4]}
    for r in range(5, wk.max_row + 1):
        i = moved.get(str(wk.cell(r, kc["title"]).value).lower())
        if i:
            wk.cell(r, kc["sub_category_new"]).value = None
            wk.cell(r, kc["notes"]).value = flag(i)
    log = read(KWLOG)
    with open(KWLOG, encoding="utf-8", newline="") as f:
        eol = "\r\n" if "\r\n" in f.read() else "\n"
    hit = 0
    for r in log:
        i = moved.get(r["title"].lower())
        if i:
            hit += 1
            r["sub_category_new"], r["notes"] = "", (r["notes"] + "  ||  " if r["notes"] else "") + flag(i)
    assert hit == len(moved), hit
    with open(KWLOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]), lineterminator=eol)
        w.writeheader()
        w.writerows(log)
    wb.save(WORKBOOK)
    print(f"Moved {sorted(moved.values())}. Included {n}, excluded {len(ex)}", dict(crit))


if __name__ == "__main__":
    main()
