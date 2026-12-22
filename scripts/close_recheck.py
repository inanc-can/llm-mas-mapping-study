"""Close the recheck of 17 earlier exclusions: add MAStitch (R19), recode Mosaic (R23).

Both were open until their full texts were available. MAStitch becomes P141 in
data/Supplementary_Materials.xlsx and row 150 of data/keywording_log_full.csv.
Mosaic stays excluded; its criterion changes from EC5 (format) to the author's
content reason in screening/fulltext_screening_17.csv.

Run after apply_r5_exclusions.py; refuses to run twice.
Usage:  python3 scripts/close_recheck.py
"""
import collections
import csv
import re

import openpyxl

from _paths import SCREENING_DIR
from add_recheck_studies import KWLOG, LABEL, WORKBOOK, criterion
from add_tier2_studies import LOG_FACET, append, header, read

TITLE = "MAStitch: Unifying Local and Global Perspectives for Anomaly Detection in Multi-Agent Systems"
AUTHORS = ("Lior Vaknin; Yarin Yerushalmi Levi; Ron Solomon; Jaidip Kotak; Amit Giloni; Chiara Picardi; "
           "Roman Vainshtein; Yuval Elovici; Asaf Shabtai")
VENUE = "Proceedings of the 25th International Conference on Autonomous Agents and Multiagent Systems (AAMAS 2026)"
DOI = "10.65109/BMJZ4532"
KEYWORDS = ["log-based threat detection", "local-global log analysis", "training-free detection"]


def main():
    dec = {r["id"]: r for r in read(SCREENING_DIR / "fulltext_screening_17.csv")}
    assert dec["R19"]["author_decision"] == "Include" and dec["R23"]["author_decision"] == "Exclude"
    wb = openpyxl.load_workbook(WORKBOOK)

    ws = wb["Included Studies"]
    assert not any(ws.cell(r, 1).value == "P141" for r in range(5, ws.max_row + 1)), "MAStitch already added"
    wc = wb["Classification Scheme"]
    sub = next(wc.cell(r, 2).value for r in range(5, wc.max_row + 1)
               if str(wc.cell(r, 2).value).startswith(dec["R19"]["author_subcategory"]))
    append(ws, ["P141", TITLE, AUTHORS, 2026, VENUE, DOI, "Conference Paper", "Validation Research", "Experiment/Simulation",
                f"{sub[:3]}: Local/Global LLM-Analyser Threat Detection", sub])
    n = sum(1 for r in range(5, ws.max_row + 1) if ws.cell(r, 1).value)
    ws["A1"] = f"Appendix A -- Included Studies (n={n})"
    ws["A2"] = ws["A2"].value.replace("P135-P140 come from", "P135-P141 come from")
    subs = collections.Counter(ws.cell(r, header(ws)["Sub-Category"]).value for r in range(5, ws.max_row + 1))
    for r in range(5, wc.max_row + 1):
        if wc.cell(r, 2).value:
            wc.cell(r, 3).value = type(wc.cell(r, 3).value)(subs[wc.cell(r, 2).value])

    wx = wb["Excluded Studies"]
    hit = [r for r in range(5, wx.max_row + 1) if str(wx.cell(r, 4).value).startswith("Mosaic:")]
    assert len(hit) == 1
    c = criterion(dec["R23"]["author_reason"])
    wx.cell(hit[0], 2).value, wx.cell(hit[0], 3).value = c, LABEL[c]
    wx.cell(hit[0], 9).value = (f"{dec['R23']['author_reason']} (R23) [Until 2026-12-22 excluded under EC5 as an extended abstract. "
                                "Also returned as a Tier-1 forward-snowballing candidate; recorded once, here.]")
    crit = collections.Counter(wx.cell(r, 2).value for r in range(5, wx.max_row + 1) if wx.cell(r, 4).value)

    for s in (ws, wx):
        if s.auto_filter.ref:
            s.auto_filter.ref = re.sub(r"\d+$", str(s.max_row), s.auto_filter.ref)

    wf = wb["Screening Funnel"]
    for r in range(5, wf.max_row + 1):
        if wf.cell(r, 1).value == "Correction: recheck of earlier exclusions":
            wf.cell(r, 2).value = 7
            wf.cell(r, 3).value = ("17 earlier exclusions reread at full text (6 from the abstract stage of the database search, 11 from "
                                   "Tier 1, one of them also a database record) -> 7 included (3 database, 4 Tier 1), 10 excluded")
    last = wf.max_row
    assert wf.cell(last, 1).value == "Final corpus"
    wf.cell(last, 2).value = n
    wf.cell(last, 3).value = wf.cell(last, 3).value.replace("+ 22 + 6 ", "+ 22 + 7 ").replace("= 132", f"= {n}")
    wf["A2"] = re.sub(r"\d+-paper", f"{n}-paper", wf["A2"].value)
    assert sum(wf.cell(r, 2).value for r in range(9, last)) == n

    for row in wb["General Info"].iter_rows(min_col=1, max_col=3):
        a = row[0].value
        if a in {f"EC{k}" for k in range(1, 8)}:
            row[2].value = type(row[2].value)(crit[a])
        elif isinstance(a, str) and a.startswith("Full-text-stage exclusion counts"):
            row[0].value = re.sub(r"IC2 not met \d+, IC3", f"IC2 not met {crit['IC2']}, IC3", a)
    for row in wb["Summary"].iter_rows():
        if row[0].value == "Screening Funnel":
            row[1].value = re.sub(r"final \d+", f"final {n}", row[1].value)
        elif row[0].value == "Included Studies":
            row[2].value = f"{n} rows"
        for cell in row:
            if isinstance(cell.value, str):
                cell.value = cell.value.replace("30 of 149", "30 of 150").replace("30/149", "30/150")
    wk = wb["Keywording Log (Sample)"]
    for a in ("A1", "A2"):
        wk[a] = wk[a].value.replace("30 of 149", "30 of 150").replace("149 rows", "150 rows")

    log = read(KWLOG)
    assert len(log) == 149
    with open(KWLOG, encoding="utf-8", newline="") as f:
        eol = "\r\n" if "\r\n" in f.read() else "\n"
    log.append({"seq": 150, "paper_id": "R19_2026_mastitch-unifying-local-and-global", "rq": sub[:3], "rq_facet_name": LOG_FACET[sub[:3]],
                "title": TITLE, "year": 2026, "venue": "Conference proceedings", "doi": DOI,
                **{f"keyword_{k + 1}": v for k, v in enumerate(KEYWORDS)}, "coding_source": "full_text", "sub_category_new": sub,
                "notes": "Published ID P141. Recheck of earlier exclusions 2026-12-22; keywords and coding drafted by an AI assistant from the "
                         "abstract, confirmed by the author, and checked against the full text by the AI assistant."})
    with open(KWLOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]), lineterminator=eol, restval="")
        w.writeheader()
        w.writerows(log)
    wb.save(WORKBOOK)
    print("Included", n, "excluded", sum(crit.values()), dict(crit))


if __name__ == "__main__":
    main()
