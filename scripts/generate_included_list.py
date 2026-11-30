"""Checklist item P3: generate the numbered list of included studies (S1-S112).

Reads the Included Studies sheet of data/Supplementary_Materials.xlsx and
writes report/sections/included_studies.tex, which Appendix A inputs.
S-numbers follow the workbook IDs in order (P001 -> S1, ..., P112 -> S112).

Usage:  python3 scripts/generate_included_list.py
"""
import re

import openpyxl

from _paths import DATA_DIR, ROOT

WORKBOOK = DATA_DIR / "Supplementary_Materials.xlsx"
OUT = ROOT / "report" / "sections" / "included_studies.tex"
HEADER_ROW = 4

LATEX_ESCAPES = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
    "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}
QUOTES = {"“": "``", "”": "''", "‘": "`", "’": "'",
          "–": "--", "—": "---", " ": " "}


def tex(text):
    text = "".join(LATEX_ESCAPES.get(ch, ch) for ch in str(text).strip())
    for k, v in QUOTES.items():
        text = text.replace(k, v)
    return re.sub(r"\s+", " ", text)


def authors(raw):
    """Shorten to 'First Author et al.' when there are more than three authors."""
    if not raw:
        return ""
    raw = str(raw).strip()
    if ";" in raw or " and " in raw:
        parts = re.split(r";| and ", raw)
    else:  # "First Last, First Last, ..." style
        parts = raw.split(",")
    parts = [p.strip() for p in parts if p.strip()]
    if len(parts) > 3:
        return tex(parts[0]) + " et al."
    return tex("; ".join(parts)).rstrip(".")


def main():
    ws = openpyxl.load_workbook(WORKBOOK, read_only=True)["Included Studies"]
    rows = list(ws.iter_rows(min_row=HEADER_ROW, values_only=True))
    cols = {name: i for i, name in enumerate(rows[0])}
    studies = [r for r in rows[1:] if r[cols["ID"]]]
    studies.sort(key=lambda r: r[cols["ID"]])

    lines = [
        "\\begingroup\\small\\sloppy",
        "\\begin{description}\\setlength{\\itemsep}{1pt}",
    ]
    for n, r in enumerate(studies, start=1):
        entry = []
        a = authors(r[cols["Authors"]])
        if a:
            entry.append(a if a.endswith(".") else a + ".")
        entry.append(tex(r[cols["Title"]]).rstrip(".") + ".")
        venue = r[cols["Venue (Source Title)"]]
        entry.append((tex(venue) + ", " if venue else "") + str(r[cols["Year"]]) + ".")
        doi = r[cols["DOI"]]
        if doi:
            entry.append("\\url{https://doi.org/" + str(doi).strip() + "}")
        lines.append(f"  \\item[{{[S{n}]}}] " + " ".join(entry) + f" ({r[cols['ID']]})")
    lines += ["\\end{description}", "\\endgroup", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(studies)} studies to {OUT}")


if __name__ == "__main__":
    main()
