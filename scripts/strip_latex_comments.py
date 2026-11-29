"""Checklist item P5: remove working-note comments from the LaTeX source.

arXiv publishes the source, so comments must not ship. Removes full-line
comments and trailing comments that start with an unescaped '%' after
whitespace. A '%' directly after text (used to suppress a line-end space)
is kept. Collapses runs of blank lines left behind. Edits files in place;
the previous versions stay in git history.

Usage:  python3 scripts/strip_latex_comments.py
"""
import re

from _paths import ROOT

REPORT = ROOT / "report"
FILES = [REPORT / "main.tex"] + sorted((REPORT / "sections").glob("*.tex"))

FULL_LINE = re.compile(r"^\s*(?<!\\)%")
TRAILING = re.compile(r"(?<=\s)(?<!\\)%.*$")


def strip(text):
    out = []
    for line in text.splitlines():
        if FULL_LINE.match(line):
            continue
        line = TRAILING.sub("", line).rstrip()
        out.append(line)
    cleaned = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip("\n") + "\n"
    return cleaned


def main():
    for path in FILES:
        before = path.read_text(encoding="utf-8")
        after = strip(before)
        removed = before.count("\n") - after.count("\n")
        path.write_text(after, encoding="utf-8")
        print(f"{path.relative_to(ROOT)}: {removed} lines removed")


if __name__ == "__main__":
    main()
