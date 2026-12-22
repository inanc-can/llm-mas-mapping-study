"""Add the results of the recheck of 17 earlier exclusions (corpus 134 -> 140).

Reads the author's decisions in screening/fulltext_screening_17.csv and updates
data/Supplementary_Materials.xlsx and data/keywording_log_full.csv:

  Included Studies       + 6 rows, P135-P140
  Excluded Studies       - 4 rows now included, + 3 rows (excluded at the abstract stage before,
                         now at full text), 6 rows with the author's criterion and reason
  Classification Scheme, Screening Funnel, General Info, Summary   totals
  keywording_log_full.csv + 6 rows (149 in total)

R19 (MAStitch) is accepted by the author but on hold until its full text is read;
R23 (Mosaic) is still open. Neither is changed here.

Refuses to run twice.   Usage:  python3 scripts/add_recheck_studies.py
"""
import collections
import copy
import csv
import re

import openpyxl

from _paths import DATA_DIR, SCREENING_DIR
from add_tier2_studies import CRITERION_LABEL, HEADER_ROW, LOG_FACET, append, header, read

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
KWLOG = DATA_DIR / "keywording_log_full.csv"
LABEL = {**CRITERION_LABEL, "EC1": "Vertical-domain application", "EC5": "Withdrawn by its authors (not a valid primary record)"}
ON_HOLD = {"R19"}

# Bibliographic data by version of record (EC7), looked up 2026-12-22 (Crossref, arXiv, paper PDFs).
# R16, R20: version returned by the database search. R25, R26: ICML 2026 according to the PDF and arXiv.
# R22: the PDF carries an NDSS 2026 template, but NDSS's list of accepted papers does not show it -> preprint.
STUDIES = {
    "R16": dict(title="Spectrum-Based Failure Attribution for Multi-agent Systems",
                authors="Yu Ge; Linna Xie; Zhong Li; Yu Pei; Tian Zhang", year=2026,
                venue="Proceedings of the ACM on Software Engineering", doi="10.1145/3797113", doc="Journal Article",
                topic="Failure Attribution (Spectrum Analysis of Repeated Runs)",
                kw=["spectrum-based failure attribution", "repeated trajectory replay", "agent behaviour metrics", "suspicious action ranking"]),
    "R20": dict(title="Adaptive Coopetition: Leveraging Coarse Verifier Signals for Resilient Multi-Agent LLM Reasoning (Student Abstract)",
                authors="Rui Jerry Huang; Anastasia Miin; Wendy Liu", year=2026,
                venue="Proceedings of the AAAI Conference on Artificial Intelligence", doi="10.1609/aaai.v40i48.42222",
                doc="Conference Paper", topic="Bandit-Guided Choice between Collaboration and Competition",
                kw=["collaborate-or-compete selection", "bandit-guided coordination", "coarse verifier signals", "peer feedback refinement"]),
    "R22": dict(title="Don't Trust Your Upstream: Exploiting LLM Multi-Agent System via Topology-Guided Adversarial Propagation",
                authors="Ruichao Liang; Le Yin; Jing Chen; Yebo Feng; Cong Wu; Xiaoyu Zhang; Huangpeng Gu; Zijian Zhang; Yang Liu",
                year=2025, venue="arXiv.org", doi="10.48550/arXiv.2512.04129", doc="Preprint",
                topic="Topology-Guided Multi-Hop Attack and Topology-Trust Defense",
                kw=["topology reconnaissance", "topology-guided attack planning", "multi-hop contamination", "topology-trust defense"]),
    "R24": dict(title="OpenEvoShield: Dual Non-Stationary Continual Defense for Open-World Multi-Agent System Attacks",
                authors="Litian Zhang; Chaozhuo Li; Yuting Zhang; Zejian Chen; Bingyu Yan; Qiwei Ye", year=2026,
                venue="arXiv.org", doi="10.48550/arXiv.2607.19351", doc="Preprint",
                topic="Continual Attack Detection on the Communication Graph",
                kw=["continual attack detection", "normal-behaviour drift", "multi-level graph scoring", "unseen attack detection"]),
    "R25": dict(title="Securing Multi-Agent Systems Against Corruptions via Node Contribution Backpropagation",
                authors="Chengcan Wu; Zhixin Zhang; Mingqian Xu; Zeming Wei; Meng Sun", year=2026,
                venue="International Conference on Machine Learning (ICML 2026)", doi="10.48550/arXiv.2510.19420", doc="Conference Paper",
                topic="Malicious-Agent Detection by Backward Contribution Tracing",
                kw=["signed interaction graph", "backward contribution tracing", "malicious agent isolation"]),
    "R26": dict(title="When Agents Go Rogue: Activation-Based Detection of Malicious Behaviors in Multi-Agent Systems",
                authors="Haowen Xu; Xue Tan; Lei Ma; Zhihao Zhang; Chao Wang; Qingze Wang; Ping Chen; Jun Dai; Xiaoyan Sun", year=2026,
                venue="International Conference on Machine Learning (ICML 2026)", doi="10.48550/arXiv.2607.06807", doc="Conference Paper",
                topic="Activation-Based Detection and Restoration of Compromised Agents",
                kw=["activation-based detection", "asynchronous agent execution", "compromised agent restoration"]),
}
# Tier-1 rows already in the Excluded Studies sheet: start of the title there.
REMOVE = {"R22": "Don't Trust Your Upstream", "R24": "OpenEvoShield", "R25": "Securing Multi-Agent Systems Against", "R26": "When Agents Go Rogue"}
CHANGE = {"R27": "GraphTracer", "R28": "DART: Semantic", "FLOW": "FlowSteer", "IPL": "IP Leakage Attacks", "PRIV": "PrivAct", "SHAD": "Shadows in the Code"}
ADD = {  # abstract-stage exclusions from the database search, now excluded at full text
    "R17": ("Failure Localization in Multi-Agent Code Generation via Knowledge-Guided and Transferable Reasoning", "2026",
            "Geng M.; Gu S.; Liu Z.; Xu C.; Qu Z.; Wang H.", "Proceedings of the AAAI Conference on Artificial Intelligence", "10.1609/aaai.v40i1.36993"),
    "R18": ("XAgen: An Explainability Tool for Identifying and Correcting Failures in Multi-Agent Workflows", "2026",
            "Wang, Xinru and Yin, Ming and Koh, Eunyee and Dogan, Mustafa Doga",
            "Proceedings of the Extended Abstracts of the 2026 CHI Conference on Human Factors in Computing Systems", "10.1145/3772363.3798531"),
    "R21": ("Cooperative Resilience in Artificial Intelligence Multiagent Systems", "2025",
            "Chacon-Chamorro, Manuela and Felipe Giraldo, Luis and Quijano, Nicanor and Vargas-Panesso, Vicente and others",
            "IEEE Transactions on Artificial Intelligence", "10.1109/TAI.2025.3567371"),
}
GROUP = "E. Recheck of abstract-stage exclusions (2026-12-22)"


def criterion(reason):
    return re.match(r"(IC\d|EC\d)", reason).group(1)


def main():
    dec = {r["id"]: r for r in read(SCREENING_DIR / "fulltext_screening_17.csv")}
    inc = [i for i, r in dec.items() if r["author_decision"] == "Include" and i not in ON_HOLD]
    exc = {i for i, r in dec.items() if r["author_decision"] == "Exclude"}
    assert set(inc) == set(STUDIES) and exc == set(CHANGE) | set(ADD)

    wb = openpyxl.load_workbook(WORKBOOK)
    ws = wb["Included Studies"]
    assert ws.max_row == HEADER_ROW + 134, "Recheck studies already added?"
    scheme = {wb["Classification Scheme"].cell(r, 2).value[:5]: wb["Classification Scheme"].cell(r, 2).value
              for r in range(5, wb["Classification Scheme"].max_row + 1) if wb["Classification Scheme"].cell(r, 2).value}

    # Included Studies
    titles = {str(ws.cell(r, 2).value).lower() for r in range(5, ws.max_row + 1)}
    pid = {}
    for n, i in enumerate(inc, start=135):
        s, sub = STUDIES[i], scheme[dec[i]["author_subcategory"]]
        assert s["title"].lower() not in titles
        pid[i] = f"P{n}"
        append(ws, [pid[i], s["title"], s["authors"], s["year"], s["venue"], s["doi"], s["doc"], "Validation Research",
                    "Experiment/Simulation", f"{sub[:3]}: {s['topic']}", sub])
    ws["A1"] = "Appendix A -- Included Studies (n=140)"
    ws["A2"] = ws["A2"].value + " P135-P140 come from the recheck of 17 earlier exclusions (screening/FULLTEXT_SCREENING_17.md)."
    ws.auto_filter.ref = ws.auto_filter.ref and f"A{HEADER_ROW}:K{ws.max_row}"
    subs = collections.Counter(ws.cell(r, header(ws)["Sub-Category"]).value for r in range(5, ws.max_row + 1))

    # Excluded Studies
    wx = wb["Excluded Studies"]

    def find(start):
        hit = [r for r in range(5, wx.max_row + 1) if str(wx.cell(r, 4).value).startswith(start)]
        assert len(hit) == 1, (start, hit)
        return hit[0]

    for i, start in CHANGE.items():
        r, c = find(start), criterion(dec[i]["author_reason"])
        wx.cell(r, 2).value, wx.cell(r, 3).value, wx.cell(r, 9).value = c, LABEL[c], dec[i]["author_reason"]
    for i, start in REMOVE.items():
        wx.delete_rows(find(start))
    for i, (title, year, authors, venue, doi) in ADD.items():
        c = criterion(dec[i]["author_reason"])
        append(wx, [GROUP, c, LABEL[c], title, year, authors, venue, doi, f"{dec[i]['author_reason']} ({i})"])
    rows = [r for r in range(5, wx.max_row + 1) if wx.cell(r, 4).value]
    n_exc = len(rows)
    assert n_exc == 156 == wx.max_row - HEADER_ROW, n_exc
    wx["A1"] = f"Appendix B -- Excluded Full-Text-Stage Studies (n={n_exc})"
    if wx.auto_filter.ref:
        wx.auto_filter.ref = re.sub(r"\d+$", str(wx.max_row), wx.auto_filter.ref)
    crit = collections.Counter(wx.cell(r, 2).value for r in rows)
    assert "PENDING" not in crit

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
    new = ["Correction: recheck of earlier exclusions", num(6),
           "17 earlier exclusions reread at full text (6 from the abstract stage of the database search, 11 from Tier 1, one of them also a "
           "database record) -> 6 included (2 database, 4 Tier 1), 9 excluded, 2 open until their full text is available (MAStitch, Mosaic)"]
    for c, v in enumerate(new, 1):
        wf.cell(last, c).value = v
    for c, v in enumerate(["Final corpus", num(140), "93 - 8 + 9 + 16 + 2 + 22 + 6 = 140"], 1):
        wf.cell(last + 1, c).value = v
    wf["A2"] = wf["A2"].value.replace("134-paper", "140-paper")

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
                f"IC1 not met {crit['IC1']}, IC2 not met {crit['IC2']}, full text not available {crit['NO FULL TEXT']}. "
                "The Tier-2 screening added 18 of the exclusions; the recheck of 17 earlier exclusions removed 4 and added 3 (2026-12-22).")
    assert sum(crit.values()) == n_exc

    # Summary and keywording sample
    for row in wb["Summary"].iter_rows():
        for c in row:
            if isinstance(c.value, str):
                for a, b in (("final 134", "final 140"), ("134 rows", "140 rows"), ("157 rows", f"{n_exc} rows"),
                             ("11 stages", "12 stages"), ("30 of 143", "30 of 149"), ("30/143", "30/149")):
                    c.value = c.value.replace(a, b)
    wk = wb["Keywording Log (Sample)"]
    for a in ("A1", "A2"):
        wk[a] = wk[a].value.replace("30 of 143", "30 of 149").replace("143 rows", "149 rows")

    # Full keywording log
    log = read(KWLOG)
    assert len(log) == 143
    with open(KWLOG, encoding="utf-8", newline="") as f:
        eol = "\r\n" if "\r\n" in f.read() else "\n"
    for n, i in enumerate(inc, start=144):
        s, sub = STUDIES[i], scheme[dec[i]["author_subcategory"]]
        slug = "-".join(re.findall(r"[a-z0-9]+", s["title"].lower())[:5])
        log.append({
            "seq": n, "paper_id": f"{i}_{s['year']}_{slug}", "rq": sub[:3], "rq_facet_name": LOG_FACET[sub[:3]],
            "title": s["title"], "year": s["year"],
            "venue": {"Preprint": "Preprint (arXiv)", "Journal Article": "Journal article"}.get(
                s["doc"], "Conference proceedings (PMLR)" if "ICML" in s["venue"] else "Conference proceedings"),
            "doi": s["doi"], **{f"keyword_{k + 1}": v for k, v in enumerate(s["kw"])},
            "coding_source": "full_text", "sub_category_new": sub,
            "notes": f"Published ID {pid[i]}. Recheck of earlier exclusions 2026-12-22; keywords and coding drafted by an AI assistant "
                     "from the full text (R16 and R20: from the arXiv version), confirmed by the author."})
    with open(KWLOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(log[0]), lineterminator=eol, restval="")
        w.writeheader()
        w.writerows(log)
    wb.save(WORKBOOK)
    print("Included 140, excluded", n_exc, dict(crit))


if __name__ == "__main__":
    main()
