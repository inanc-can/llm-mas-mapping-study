#!/bin/sh
# Pack the paper for ShareLaTeX @ TUM (New Project -> Upload Project).
# main.tex sits at the top level; no build files and no PDFs are included.
# Usage: sh scripts/make_tum_latex_zip.sh   -> tum_latex/MAS_mapping_study.zip (not committed)
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd)
OUT="$ROOT/tum_latex/MAS_mapping_study.zip"
mkdir -p "$ROOT/tum_latex"
rm -f "$OUT"
cd "$ROOT/report"
zip -q -X "$OUT" main.tex references.bib llncs.cls splncs04.bst sections/*.tex
unzip -l "$OUT"
