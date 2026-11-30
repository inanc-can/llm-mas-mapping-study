#!/bin/sh
# Build report/changes.pdf: the paper with changes since a given commit marked
# (deleted text red/struck through, new text blue/underlined).
# Usage: sh scripts/make_changes_pdf.sh [base-commit]   (default: 9d2b009, the seminar submission)
# Needs TeX Live with latexdiff and latexpand.
set -e
BASE=${1:-9d2b009}
ROOT=$(cd "$(dirname "$0")/.." && pwd)
TMP=$(mktemp -d)
git -C "$ROOT" archive "$BASE" report | tar -x -C "$TMP" && mv "$TMP/report" "$TMP/old"
cp -R "$ROOT/report" "$TMP/new"
(cd "$TMP/old" && latexpand main.tex > "$TMP/old_flat.tex")
(cd "$TMP/new" && latexpand main.tex > "$TMP/new_flat.tex")
latexdiff --config="PICTUREENV=(?:picture|tikzpicture|axis|DIFnomarkup)[\w\d*@]*" --math-markup=whole \
  "$TMP/old_flat.tex" "$TMP/new_flat.tex" > "$TMP/new/changes.tex"
cd "$TMP/new"
pdflatex -interaction=nonstopmode changes >/dev/null
bibtex changes >/dev/null
pdflatex -interaction=nonstopmode changes >/dev/null
pdflatex -interaction=nonstopmode changes >/dev/null
cp changes.pdf "$ROOT/report/changes.pdf"
echo "Wrote $ROOT/report/changes.pdf (changes since $BASE)"
