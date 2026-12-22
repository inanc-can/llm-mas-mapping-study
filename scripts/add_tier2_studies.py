"""Add the Tier-2 snowball results to the supplementary data (corpus 112 -> 134).

Reads the author's confirmed decisions and coding in screening/tier2/fulltext_36.csv
and the four rechecked exclusions in screening/rq4d_rescreen.csv, and updates
data/Supplementary_Materials.xlsx and data/keywording_log_full.csv:

  Included Studies       + 22 rows, P113-P134 in T-ID order
  Excluded Studies       + 18 rows (14 of the 36 full texts, 4 rechecked List-1 papers)
  Classification Scheme  sub-category counts recomputed from Included Studies
  Screening Funnel, General Info, Summary   totals
  keywording_log_full.csv + 22 rows (143 in total)

Refuses to run twice.   Usage:  python3 scripts/add_tier2_studies.py
"""
import collections
import copy
import csv
import re

import openpyxl

from _paths import DATA_DIR, SCREENING_DIR

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
KWLOG = DATA_DIR / "keywording_log_full.csv"
HEADER_ROW = 4

VENUES = {
    "ICML 2026": "International Conference on Machine Learning (ICML 2026)",
    "ACL 2025": "Annual Meeting of the Association for Computational Linguistics (ACL 2025)",
    "ACL 2026": "Annual Meeting of the Association for Computational Linguistics (ACL 2026)",
    "EMNLP 2026": "Conference on Empirical Methods in Natural Language Processing (EMNLP 2026)",
    "Findings of EMNLP 2026": "Findings of the Association for Computational Linguistics: EMNLP 2026",
    "Findings of EACL 2026": "Findings of the Association for Computational Linguistics: EACL 2026",
    "ICLR 2025": "International Conference on Learning Representations (ICLR 2025)",
    "ICLR 2026": "International Conference on Learning Representations (ICLR 2026)",
    "NeurIPS 2025": "Conference on Neural Information Processing Systems (NeurIPS 2025)",
    "NeurIPS 2026": "Conference on Neural Information Processing Systems (NeurIPS 2026)",
    "KDD 2026": "ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD 2026)",
    "arXiv preprint": "arXiv.org",
}

# Short topic phrase for the "RQ Facet" column, in the style of P001-P112.
TOPIC = {
    "T018": "Parallel Team Execution and Dependency-Aware Agent Scheduling",
    "T019": "Cascading-Injection Robustness Benchmark",
    "T059": "Reasoning-Tree Auditing for Answer Aggregation",
    "T094": "Coalition Formation and Stability (Hedonic Games)",
    "T100": "Collusion Auditing",
    "T113": "Debate History Compression (Image-Based Context)",
    "T199": "Infected-Agent Detection and Propagation Containment",
    "T236": "Fault Injection and Reliability Evaluation",
    "T330": "Failure Attribution (Step-Level, from Execution Logs)",
    "T368": "Latent-State Synthesis of Parallel Branches",
    "T379": "Failure Attribution (Hypothesis Verification)",
    "T419": "Failure Attribution (Counterfactual Replay and Error Injection)",
    "T421": "Critical-Agent Selection and Committee Defense",
    "T473": "Selective Memory Sharing with Dynamic Access Control",
    "T521": "Utterance-Graph Anomaly Detection with Explanations",
    "T554": "Leader Policy Optimization (Hierarchical Coordination)",
    "T597": "Learned Team Configuration (Mode, Roles, Models)",
    "T617": "Multi-Agent Debate (Consensus Dynamics and Adaptive Stopping)",
    "T638": "Planner-Executor Robustness Benchmark",
    "T700": "Iterative Query Routing to Specialist Agents",
    "T749": "Meta-Agent Task Decomposition and Subtask Allocation",
    "T824": "Self-Replicating Prompt Injection between Agents",
}

LOG_FACET = {
    "RQ1": "Execution topologies & structural paradigms",
    "RQ2": "Coordination, state-sharing & modular memory",
    "RQ3": "Dynamic routing, adaptive control & negotiation",
    "RQ4": "Governance, observability, verification & failure recovery",
}
CRITERION_LABEL = {
    "IC1": "Inclusion criterion not met: no LLM multi-agent coordination",
    "IC2": "Inclusion criterion not met: no primary orchestration contribution",
    "EC2": "Embodied AI / robotics / spatial-navigation",
    "EC4": "Single-agent architecture / prompting strategy",
    "NO FULL TEXT": "Full text not available",
}
GROUP = "D. Forward-snowballing (Tier-2) exclusions"


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def append(ws, values):
    """Append a row with the cell styles of the row above it."""
    r = ws.max_row + 1
    for c, v in enumerate(values, start=1):
        cell, above = ws.cell(r, c), ws.cell(r - 1, c)
        cell.value = v or None
        cell._style = copy.copy(above._style)
    if ws.row_dimensions[r - 1].height:
        ws.row_dimensions[r].height = ws.row_dimensions[r - 1].height


def header(ws, row=HEADER_ROW):
    return {c.value: c.column for c in ws[row] if c.value}


def main():
    full = sorted(read(SCREENING_DIR / "tier2" / "fulltext_36.csv"), key=lambda r: r["ID"])
    inc = [r for r in full if r["DECISION"] == "Include"]
    exc = [r for r in full if r["DECISION"] == "Exclude"]
    assert (len(inc), len(exc)) == (22, 14)
    assert all(r["Coding confirmed by author"] and r["Keywords confirmed by author"] for r in inc)

    wb = openpyxl.load_workbook(WORKBOOK)
    ws = wb["Included Studies"]
    assert ws.max_row == HEADER_ROW + 112, "Tier-2 studies already added?"

    # Included Studies
    pid = {}
    for n, r in enumerate(inc, start=113):
        pid[r["ID"]] = f"P{n}"
        assert r["Sub-category"][:3] == r["RQ facet"][:3]
        append(ws, [f"P{n}", r["Title"], r["Authors"], int(r["Year"]), VENUES[r["Venue"]], r["DOI"],
                    r["Document type"], r["Research type"], r["Research method"],
                    f"{r['RQ facet'][:3]}: {TOPIC[r['ID']]}", r["Sub-category"]])
    ws["A1"] = "Appendix A -- Included Studies (n=134)"
    ws["A2"] = ws["A2"].value + " P113-P134 come from the Tier-2 snowball screening (screening/tier2/)."
    ws.auto_filter.ref = ws.auto_filter.ref and f"A{HEADER_ROW}:K{ws.max_row}"
    h = header(ws)
    subs = collections.Counter(ws.cell(r, h["Sub-Category"]).value for r in range(5, ws.max_row + 1))

    # Excluded Studies
    wx = wb["Excluded Studies"]
    for r in exc:
        m = re.match(r"(IC\d|EC\d)", r["REASON (if excluded)"])
        crit = m.group(1) if m else "NO FULL TEXT"
        reason = r["REASON (if excluded)"] if m else "Full text could not be obtained despite institutional access."
        append(wx, [GROUP, crit, CRITERION_LABEL[crit], r["Title"], r["Year"], r["Authors"], r["Venue"], r["DOI"],
                    f"{reason} ({r['ID']})"])
    pool = {r["t2_id"]: r for r in read(SCREENING_DIR / "tier2" / "tier2_candidates.csv")}
    rescreen = {r["id"]: r for r in read(SCREENING_DIR / "rq4d_rescreen.csv")}
    for rid, tid in (("R06", "T027"), ("R08", "T030"), ("R04", "T393"), ("R11", "T615")):
        a, p = rescreen[rid], pool[tid]
        assert a["author_decision"] == "Exclude"
        crit = a["author_reason"][:3]
        append(wx, [GROUP, crit, CRITERION_LABEL[crit], p["title"], p["year"], None, None, p["doi"],
                    f"{a['author_reason']} ({tid}, rechecked)"])
    n_exc = wx.max_row - HEADER_ROW
    assert n_exc == 157, n_exc
    wx["A1"] = f"Appendix B -- Excluded Full-Text-Stage Studies (n={n_exc})"
    crit = collections.Counter(wx.cell(r, 2).value for r in range(5, wx.max_row + 1))

    # Classification Scheme
    wc = wb["Classification Scheme"]
    for r in range(5, wc.max_row + 1):
        wc.cell(r, 3).value = type(wc.cell(r, 3).value)(subs.pop(wc.cell(r, 2).value))
    assert not subs, subs

    # Screening Funnel
    wf = wb["Screening Funnel"]
    last = wf.max_row
    assert wf.cell(last, 1).value == "Final corpus"
    for c in range(1, 4):
        wf.cell(last + 1, c)._style = copy.copy(wf.cell(last, c)._style)
        wf.cell(last, c)._style = copy.copy(wf.cell(last - 1, c)._style)
    num = type(wf.cell(last, 2).value)
    for c, v in enumerate(["Correction: Tier-2 snowballing inclusions", num(22),
                           "888 Tier-2 candidates, 73 already decided earlier -> 815 screened by title -> 110 by abstract -> 34, "
                           "minus 1 duplicate = 33, plus 7 title/abstract exclusions rechecked -> 40 at full text -> 22 included, 18 excluded"], 1):
        wf.cell(last, c).value = v
    for c, v in enumerate(["Final corpus", num(134), "93 - 8 + 9 + 16 + 2 + 22 = 134"], 1):
        wf.cell(last + 1, c).value = v
    wf["A2"] = wf["A2"].value.replace("112-paper", "134-paper")

    # General Info
    wg = wb["General Info"]
    for row in wg.iter_rows(min_col=1, max_col=3):
        if row[0].value in {f"EC{i}" for i in range(1, 8)}:
            row[2].value = type(row[2].value)(crit[row[0].value])
        if isinstance(row[0].value, str) and row[0].value.startswith("Full-text-stage exclusion counts"):
            row[0].value = (
                f"Full-text-stage exclusion counts above are computed directly from the 'Excluded Studies' sheet ({n_exc} total). "
                "See that sheet for the full per-criterion breakdown and every excluded title. Criteria were recoded 2026-11-29 from "
                "each row's written reason (scripts/recode_exclusions.py). Not listed above: "
                f"IC1 not met {crit['IC1']}, IC2 not met {crit['IC2']}, full text not available {crit['NO FULL TEXT']}, and "
                f"{crit['PENDING']} Tier-1 rows whose recorded reason is outside the protocol and is still to be re-decided. "
                "The Tier-2 screening added 18 of the exclusions (2026-12-22).")
    assert sum(crit.values()) == n_exc

    # Summary
    for row in wb["Summary"].iter_rows():
        for c in row:
            if isinstance(c.value, str):
                for a, b in (("final 112", "final 134"), ("112 rows", "134 rows"), ("139 rows", f"{n_exc} rows"),
                             ("10 stages", "11 stages"), ("30 of 121", "30 of 143"), ("30/121", "30/143")):
                    c.value = c.value.replace(a, b)
    wk = wb["Keywording Log (Sample)"]
    for a in ("A1", "A2"):
        wk[a] = wk[a].value.replace("30 of 121", "30 of 143").replace("121 rows", "143 rows")

    # Full keywording log
    log = read(KWLOG)
    assert len(log) == 121
    with open(KWLOG, encoding="utf-8", newline="") as f:
        eol = "\r\n" if "\r\n" in f.read() else "\n"
    for n, r in enumerate(inc, start=122):
        kws = [k.strip() for k in r["Keywords (2-4)"].split(";")]
        assert len(kws) in (3, 4)
        slug = "-".join(re.findall(r"[a-z0-9]+", r["Title"].lower())[:5])
        rq = r["RQ facet"][:3]
        log.append({
            "seq": n, "paper_id": f"{r['ID']}_{r['Year']}_{slug}", "rq": rq, "rq_facet_name": LOG_FACET[rq],
            "title": r["Title"], "year": r["Year"],
            "venue": "Preprint (arXiv)" if r["Document type"] == "Preprint" else
                     "Conference proceedings (PMLR)" if r["Venue"].startswith("ICML") else "Conference proceedings",
            "doi": r["DOI"], **{f"keyword_{i + 1}": k for i, k in enumerate(kws)},
            "coding_source": "full_text", "sub_category_new": r["Sub-category"],
            "notes": f"Published ID {pid[r['ID']]}. Tier-2 snowball screening 2026-12-22; keywords and coding drafted by an AI "
                     "assistant from the full text, reviewed and confirmed by the author."})
    with open(KWLOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]), lineterminator=eol, restval="")
        w.writeheader()
        w.writerows(log)
    wb.save(WORKBOOK)
    print("Included 134, excluded", n_exc, dict(crit))


if __name__ == "__main__":
    main()
