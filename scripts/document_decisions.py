"""Write the decision sheets of data/Supplementary_Materials.xlsx from the screening files.

Adds or rebuilds three sheets, so that the workbook alone documents every decision:

  Decision Rules     rules the author set during screening, with date and scope
  Tier-2 Screening   title, abstract and full-text decision for all 888 Tier-2 candidates
  Decision Log       every full-text decision and recheck of December 2026, with the AI
                     suggestion, the author's decision and the reason

It changes no decision. It fails if a decision in the screening files does not match the
Included or Excluded Studies sheet. Can be run again at any time.

Usage:  python3 scripts/document_decisions.py
"""
import re

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

from _paths import SCREENING_DIR
from add_recheck_studies import ADD, CHANGE, KWLOG, WORKBOOK
from add_tier2_studies import read

DATE = "2026-12-22"
RULES = [
    ("IC2 clarified", DATE, "IC2",
     "Governance topics (robustness, security, verification, accountability, observability, failure attribution and recovery) are named. "
     "The contribution has to concern the multi-agent system itself, not single prompts, the underlying model, or agents in general.",
     "Set after screening. Earlier exclusions under the old wording were looked at again in the recheck of 17 exclusions."),
    ("SE-origin rule", "2026-09-08", "EC1",
     "Software engineering as a test bed is fine if the primary contribution is an orchestration mechanism. A study whose contribution is "
     "tied to software development is excluded under EC1. Full three-part test: data/iteration_log.md.",
     "All studies."),
    ("R1 Short formats", "2026-12-10", "EC5",
     "Extended abstracts and student abstracts are not excluded for their format alone; they are judged on content like full papers.",
     "Applied to XAgen, Adaptive Coopetition and Mosaic."),
    ("R2 Workshop papers", "2026-12-10", "IC4", "Full peer-reviewed workshop papers count as primary studies.", "All studies; IC4 wording updated."),
    ("R3 Scope of IC3", "2026-12-10", "IC3",
     "For studies that analyse LLM multi-agent systems (e.g. failure attribution), IC3 applies to the analysed system, not to the analysis technique.",
     "All studies; IC3 wording updated."),
    ("R4 Withdrawn papers", "2026-12-10", "EC5", "A paper withdrawn by its authors is not a valid primary record.", "Applied to GraphTracer."),
    ("R5 New contribution", DATE, "IC2",
     "A paper has to add a new method or mechanism, new evidence on how multi-agent systems behave, or a new measurement that leads to a "
     "conclusion. A tool that only combines known parts, or a measurement without a conclusion, does not meet IC2. The rule asks whether "
     "there is a contribution, not how large it is.",
     "Set after screening. Applied to the 17 rechecked exclusions, then checked against the 134 studies included before (mostly from "
     "abstracts, by an AI assistant): 17 flagged, 8 excluded by the author (7 under this rule, 1 under IC3), 9 confirmed."),
]


def norm(t):
    return re.sub(r"[^a-z0-9]", "", str(t).lower())


def main():
    wb = openpyxl.load_workbook(WORKBOOK)
    included = [r for r in wb["Included Studies"].iter_rows(min_row=5, values_only=True) if r[0]]
    excluded = [r for r in wb["Excluded Studies"].iter_rows(min_row=5, values_only=True) if r[3]]
    inc, exc = {norm(r[1]): r for r in included}, {}
    for r in excluded:
        exc.setdefault(norm(r[3]), r)

    def lookup(table, title):
        k = norm(title)
        return table.get(k) or next((v for a, v in table.items() if a.startswith(k[:45])), None)

    def outcome(title, decision):
        """Result in the workbook; stops if it contradicts the author's decision."""
        i, x = lookup(inc, title), lookup(exc, title)
        if decision == "Include":
            assert i and not x, title
            return f"Included as {i[0]}, {i[10][:5]}", ""
        assert x and not i, title
        code = x[1] + (" not met" if x[1].startswith("IC") else "")
        return f"Excluded: {code}", x[8]

    # Decision Log
    log = []
    add = lambda *v: log.append([len(log) + 1, *v])
    full = {r["ID"]: r for r in read(SCREENING_DIR / "tier2" / "fulltext_36.csv")}
    for r in full.values():
        res, why = outcome(r["Title"], r["DECISION"])
        add("Tier-2 full text", r["ID"], r["Title"], r["AI view (not a decision)"] or "None (not read by AI)", r["DECISION"], res, why)
    for r in read(SCREENING_DIR / "rq4d_rescreen.csv"):
        if r["list"] == "1" and r["author_decision"] == "Exclude":
            res, why = outcome(r["title"], "Exclude")
            add("Tier-2 recheck of title/abstract exclusions", r["id"], r["title"], r["proposed_decision"], "Exclude", res, why)
    # This file uses short titles: take the full ones from the keywording log and the exclusion lists.
    title_of = {r["paper_id"].split("_")[0]: r["title"] for r in read(KWLOG) if r["paper_id"].startswith("R")}
    title_of |= {**CHANGE, **{i: v[0] for i, v in ADD.items()}, "R23": "Mosaic: A Multi-Level Framework"}
    for r in read(SCREENING_DIR / "fulltext_screening_17.csv"):
        res, why = outcome(title_of[r["id"]], r["author_decision"])
        ai = "Include (RQ4-f), after reading the full text" if r["id"] == "R23" else r["suggestion"]
        title = (lookup(inc, title_of[r["id"]]) or (None, None, None))[1] or lookup(exc, title_of[r["id"]])[3]
        add("Recheck of 17 earlier exclusions", r["id"], title, ai, r["author_decision"], res, why or r["author_reason"])
    for r in read(SCREENING_DIR / "r5_check_134.csv"):
        if r["author_decision"]:
            res, why = outcome(r["title"], r["author_decision"])
            add("Check of 134 included studies (rule R5)", r["id"], r["title"], r["suggestion"], r["author_decision"], res,
                why or r["author_reason"])
    for start in ("Key Decision-Makers in Multi-Agent Debates", "Personality-Aware Multiagent Large Language Models",
                  "Understanding the Information Propagation Effects", "When collaboration fails"):
        title = lookup(exc, start)[3]
        res, why = outcome(title, "Exclude")
        add("Borderline exclusions listed in Appendix B", None, title, "Suggested a recheck under the clarified IC2", "Exclude", res,
            "Kept excluded by the author without a recheck. Reason recorded earlier: " + why)
    add("Coding change", "P070", lookup(inc, "SALLMA: A Software Architecture for LLM-Based Multi-Agent Systems")[1],
        "Solution Proposal, Prototyping", "Change", "Research type and method changed",
        "Validation Research -> Solution Proposal; Experiment/Simulation -> Prototyping. The paper presents an architecture with a proof "
        "of concept and calls its observations anecdotal.")

    # Tier-2 Screening
    author = {r["t2_id"]: r for r in read(SCREENING_DIR / "tier2" / "author_screening_full.csv")}
    word = {"included": "Include", "excluded": "Exclude", "maybe": "Maybe", "": None}
    tier2 = []
    for c in read(SCREENING_DIR / "tier2" / "tier2_candidates.csv"):
        a = author.get(c["t2_id"])
        row = [c["t2_id"], c["title"], c["year"], c["doi"], c["prior_status"] or None]
        if a:
            f = full.get(c["t2_id"])
            decision = f["DECISION"] if f else ("Exclude" if a["recheck_decision"] == "excluded" else None)
            row += [word[a["author_title_decision"]], word[a["author_abstract_decision"]], decision,
                    outcome(f["Title"] if f else c["title"], decision)[0] if decision else None, a["note"] or None]
        else:
            assert c["prior_status"], c["t2_id"]
            row += [None] * 5
        tier2.append(row)
    assert len(author) == 815 and sum(1 for r in tier2 if r[7]) == 40

    # Write the sheets
    def sheet(name, title, note, head, rows, widths):
        if name in wb.sheetnames:
            del wb[name]
        ws = wb.create_sheet(name)
        ws["A1"], ws["A2"] = title, note
        ws["A1"].font, ws["A2"].font = Font(bold=True, size=14), Font(italic=True)
        for k, h in enumerate(head, 1):
            c = ws.cell(4, k, h)
            c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="2A78D6")
        for r in rows:
            ws.append(r)
        for row in ws.iter_rows(min_row=4):
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        for k, w in zip("ABCDEFGHIJ", widths):
            ws.column_dimensions[k].width = w
        ws.freeze_panes = "A5"
        ws.auto_filter.ref = f"A4:{ws.cell(4, len(head)).column_letter}{ws.max_row}"

    sheet("Decision Rules", "Decision Rules", "Rules the author set while screening, in addition to the criteria in 'General Info'.",
          ["Rule", "Date", "Criterion", "Rule text", "Scope"], RULES, [22, 12, 11, 90, 60])
    sheet("Tier-2 Screening", f"Tier-2 Snowball Screening (n={len(tier2)})",
          "Author decisions for every Tier-2 candidate. 73 were already decided earlier; 815 were screened by title, then abstract. For 7 "
          "records excluded by title or abstract, the author went back and decided at full text (see Note). No reasons were recorded for "
          "title and abstract exclusions. Source: screening/tier2/.",
          ["ID", "Title", "Year", "DOI", "Already decided", "Title decision", "Abstract decision", "Full-text decision", "Result", "Note"],
          tier2, [8, 70, 7, 32, 22, 11, 12, 12, 26, 50])
    sheet("Decision Log", f"Decision Log, December 2026 (n={len(log)})",
          f"Every full-text decision and recheck made by the author up to {DATE}, next to the AI suggestion. AI suggestions are not decisions. "
          "Earlier full-text decisions are in 'Included Studies' and 'Excluded Studies'. No separate reason was recorded for most Tier-2 "
          "inclusions.",
          ["No", "Stage", "Record", "Title", "AI suggestion", "Author decision", "Result", "Reason"], log, [6, 26, 9, 60, 26, 11, 24, 90])

    # Text elsewhere in the workbook
    wb["Excluded Studies"]["A2"] = (
        "Every study that reached full-text screening and was excluded, with the criterion that decided it. Title/abstract-stage exclusions "
        "are in 'Title & Abstract Screening' (database search) and 'Tier-2 Screening'; the December 2026 decisions are also in 'Decision Log'.")
    for row in wb["General Info"].iter_rows(min_col=1, max_col=2):
        if row[0].value == "IC3" and "analysed" not in row[1].value:
            row[1].value += (" For studies whose contribution analyses such systems (e.g. failure attribution), IC3 applies to the system "
                             "being analysed, not to the analysis technique.")
        elif row[0].value == "IC4":
            row[1].value = row[1].value.replace("English-language conference/journal papers", "English-language conference (including "
                                                "peer-reviewed workshop) or journal papers")
    ws = wb["Summary"]
    known = {ws.cell(r, 1).value: r for r in range(8, ws.max_row + 1)}
    for name, what, size, where in (
            ("Decision Rules", "Rules set during screening, with date and scope", f"{len(RULES)} rows", "Method Sec. 4.3"),
            ("Tier-2 Screening", "Title, abstract and full-text decision per Tier-2 candidate", f"{len(tier2)} rows", "Method, snowballing"),
            ("Decision Log", "Full-text decisions and rechecks of December 2026, with reasons", f"{len(log)} rows", "Method, recheck")):
        r = known.get(name) or ws.max_row + 1
        for k, v in enumerate((name, what, size, where), 1):
            if name not in known:
                ws.cell(r, k)._style = ws.cell(r - 1, k)._style.__copy__()
            ws.cell(r, k).value = v
    wb.save(WORKBOOK)
    print(f"Decision Rules {len(RULES)}, Tier-2 Screening {len(tier2)}, Decision Log {len(log)}; all match the study sheets.")


if __name__ == "__main__":
    main()
