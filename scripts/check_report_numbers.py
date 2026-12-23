"""Check the report source against the supplementary data, without building the PDF.

Recomputes the corpus counts from data/Supplementary_Materials.xlsx and checks
that the tables, figures and key sentences in report/ state the same numbers.
Also checks citations, cross-references and brace balance.

Usage:  python3 scripts/check_report_numbers.py
"""
import collections
import csv
import re
import sys

import openpyxl

from _paths import DATA_DIR, ROOT
from apply_version_of_record import venue_type

REPORT = ROOT / "report"
FACETS = ("RQ1", "RQ2", "RQ3", "RQ4")
problems = []


def check(ok, what):
    print(("[PASS] " if ok else "[FAIL] ") + what)
    if not ok:
        problems.append(what)


def unmark(s):
    """Drop the \\ai{...} and \\aiedit{...} marks (AI-written text) but keep their content."""
    while m := re.search(r"\\ai(?:edit)?\{", s):
        i, depth = m.end(), 1
        while depth:
            if s[i] == "\\":
                i += 1
            else:
                depth += (s[i] == "{") - (s[i] == "}")
            i += 1
        s = s[:m.start()] + s[m.end():i - 1] + s[i:]
    return s


def main():
    wb = openpyxl.load_workbook(DATA_DIR / "Supplementary_Materials.xlsx", read_only=True)
    rows = list(wb["Included Studies"].iter_rows(min_row=4, values_only=True))
    col = {n: i for i, n in enumerate(rows[0])}
    S = [r for r in rows[1:] if r[0]]
    get = lambda name: [r[col[name]] for r in S]
    n = len(S)
    sub = collections.Counter(x[:5] for x in get("Sub-Category"))
    fac = collections.Counter(x[:3] for x in get("Sub-Category"))
    year = collections.Counter((x[:3], int(y)) for x, y in zip(get("Sub-Category"), get("Year")))
    val = collections.Counter(x[:3] for x, t in zip(get("Sub-Category"), get("Research Type"))
                              if t == "Validation Research")
    rtype, meth = collections.Counter(get("Research Type")), collections.Counter(get("Research Method"))
    ven = collections.Counter(venue_type(d, v) for d, v in zip(get("Document Type"), get("Venue (Source Title)")))
    pct = lambda k, digits=0: f"{100 * k / n:.{digits}f}"

    tex = {p.stem: p.read_text(encoding="utf-8") for p in [REPORT / "main.tex", *(REPORT / "sections").glob("*.tex")]}
    preamble, body = tex["main"].split("\\begin{document}")  # the marks are defined in the preamble
    tex = {k: unmark(v).replace("{}+", "+") for k, v in tex.items() if k != "main"}
    tex["main"] = preamble + "\\begin{document}" + unmark(body)
    flat = {k: re.sub(r"\s+", " ", v) for k, v in tex.items()}
    res, dis, met = flat["results"], flat["discussion"], flat["method"]

    check(all(r[col["RQ Facet"]][:3] == r[col["Sub-Category"]][:3] for r in S), "facet and sub-category agree in every row")
    check(len({r[0] for r in S}) == n and len({r[1].lower() for r in S}) == n, "IDs and titles are unique")
    for s, k in sorted(sub.items()):
        check(re.search(rf"{s} & [^\\]*(?:\\&[^\\]*)*& {k} \\\\", res) is not None and f"({k},{s})" in res, f"{s} = {k} (table and figure)")
    for f in FACETS:
        check(f"title={{{f} ({fac[f]})}}" in res and f"({fac[f]},{f})" in res, f"{f} = {fac[f]} (figures)")
        check(f"{fac[f]} ({pct(fac[f])}\\%)" in met, f"{f} = {fac[f]} ({pct(fac[f])}%) (classification table)")
        ys = " ".join(f"({y},{year[f, y]})" for y in (2024, 2025, 2026))
        check(ys in res, f"{f} by year {ys}")
        share = f"{f} has {val[f]} out of {fac[f]} ({100 * val[f] / fac[f]:.1f}\\%)"
        check(share in dis, share)
    for y in (2024, 2025, 2026):
        tot = sum(year[f, y] for f in FACETS)
        check(re.search(rf"{tot} (papers )?(from|in) {y}", res) and re.search(rf"{tot} in {y}", flat["introduction"]), f"{y}: {tot} papers")
    for t in ("Validation Research", "Solution Proposal", "Philosophical Paper"):
        check(f"{t} & {rtype[t]} ({pct(rtype[t])}\\%)" in res, f"{t} {rtype[t]} ({pct(rtype[t])}%)")
    for m, label in (("Experiment/Simulation", "{Experiment/Simulation}"), ("Prototyping", "Prototyping"),
                     ("Academic case study", "{Academic case study}"), ("Mathematical analysis", "{Mathematical analysis}")):
        check(f"({meth[m]},{label})" in res, f"{m} {meth[m]}")
    for k in ven.values():
        check(re.search(rf"\({k},\{{", res) is not None, f"venue count {k}")
    print("      venue types:", dict(ven))
    check(f"{rtype['Evaluation Research']}" == "0", "no Evaluation Research")
    check(flat["included_studies"].count("\\item[") == n, f"Appendix A lists {n} studies")
    nexc = sum(1 for r in wb["Excluded Studies"].iter_rows(min_row=5, values_only=True) if r[3])
    check(f"Of the {nexc} studies" in flat["appendix"], f"Appendix B: {nexc} exclusions")
    scheme = {r[1][:5]: r[2] for r in wb["Classification Scheme"].iter_rows(min_row=5, values_only=True) if r[1]}
    check(scheme == dict(sub), "Classification Scheme sheet matches Included Studies")
    for k in ("main", "introduction", "method", "results", "conclusion", "appendix"):
        check(re.search(rf"\b{n}\b", flat[k]) is not None, f"{k} states n = {n}")

    parts = re.search(r"\$([\d +-]+)\$\\\\\$= (\d+)\$", met)
    check(parts and eval(parts[1]) == int(parts[2]) == n, f"flow figure adds up to {n}")
    log = (DATA_DIR / "keywording_log_full.csv").read_text(encoding="utf-8-sig")
    nlog = sum(1 for _ in csv.DictReader(log.splitlines()))
    check(f"(all {nlog} rows" in met, f"keywording log: {nlog} rows")

    body = "\n".join(tex.values())
    for m in re.finditer(r"(?<!first )\b(n ?= ?1(?:12|34)|1(?:12|34)[- ]papers?|of 1(?:12|34)|lower bound|not screened|unscreened)\b", body):
        check(False, "stale wording: " + body[max(0, m.start() - 40):m.end() + 40].replace("\n", " "))
    bib = (REPORT / "references.bib").read_text(encoding="utf-8")
    keys = re.findall(r"^@\w+\{([^,]+),", bib, re.M)
    cited = {c.strip() for g in re.findall(r"\\cite\{([^}]*)\}", body) for c in g.split(",")}
    check(len(keys) == len(set(keys)), "no duplicate bibliography keys")
    check(not cited - set(keys), f"all {len(cited)} cited keys exist {sorted(cited - set(keys)) or ''}")
    check(not set(keys) - cited, f"all bibliography entries are cited {sorted(set(keys) - cited) or ''}")
    labels, refs = re.findall(r"\\label\{([^}]*)\}", body), set(re.findall(r"\\ref\{([^}]*)\}", body))
    check(len(labels) == len(set(labels)) and not refs - set(labels), f"cross-references resolve {sorted(refs - set(labels)) or ''}")
    for k, v in tex.items():
        v = re.sub(r"\\[{}%]", "", v)
        env = collections.Counter(re.findall(r"\\begin\{(\w+\*?)\}", v)) == collections.Counter(re.findall(r"\\end\{(\w+\*?)\}", v))
        check(v.count("{") == v.count("}") and env, f"{k}: braces and environments balance")
    print(f"\n{body.count(chr(92) + 'todo{')} \\todo markers in the source.")
    print("ALL CHECKS PASSED" if not problems else f"{len(problems)} PROBLEM(S)")
    return bool(problems)


if __name__ == "__main__":
    sys.exit(main())
