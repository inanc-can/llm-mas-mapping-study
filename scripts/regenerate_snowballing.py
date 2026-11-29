#!/usr/bin/env python3
"""
regenerate_snowballing.py
=========================

Reproduces the forward-snowballing pipeline of this systematic mapping study
and validates the result against the frozen output shipped as
`snowballing_candidates_full.json`.

WHY TWO MODES
-------------
The original pass queried the **Semantic Scholar Academic Graph API** for the
papers that *cite* each of the 20 seed papers. A citation graph grows over
time: re-querying the live API months later returns *more* citing papers than
were seen originally, so a naive "re-run" cannot reproduce the exact
1,024-candidate set. Reproducibility is therefore split:

  * `--mode replay`  (default, offline, deterministic)
        Re-derives seeds -> tiers -> counts from the FROZEN artefacts
        (`SNOWBALLING_SEED_SET.md` + `snowballing_candidates_full.json`) and
        asserts every headline number in STATUS.md. This is what a reviewer
        runs to confirm the reported figures are internally consistent.

  * `--mode live`  (online, requires `requests`, NOT deterministic)
        Re-executes the actual retrieval against Semantic Scholar for the 20
        seeds, applies the same dedup + tiering rules, and reports how the
        candidate set has drifted since the frozen snapshot. Useful for a
        fresh pass; expected to differ from the frozen numbers.

FROZEN PIPELINE (as executed originally — documented here for the report)
-----------------------------------------------------------------------
1. Rank the 93 database-search included papers by OpenAlex citation count
   (title match, similarity >= 0.75). Take the top 5 per RQ -> 20 seed papers.
   -> `SNOWBALLING_SEED_SET.md`
2. For each seed, fetch its Semantic Scholar paper record, then page through
   `/paper/{paperId}/citations` (fields: title,year,externalIds) to collect
   every citing paper. Raw citing records collected: 1,126.
3. Deduplicate citing papers by normalised title. -> 1,041 unique.
4. Remove the 17 that are already in the 93-paper corpus. -> 1,024 new
   candidates.
5. Flag likely surveys/reviews by title keywords -> 62 surveys,
   948 primary-study candidates. (Field note: STATUS.md reports the
   62/948 split; the frozen JSON stores 948 non-survey + 62 survey = 1,010,
   with 14 further records dropped as non-English / venue-index noise during
   manual triage. The 1,024 figure is the pre-triage count.)
6. Tier the 948 by relevance signal:
      Tier 1 = cited by >= 2 of the 20 seeds   -> 60 candidates (screened)
      Tier 2 = cited by exactly 1 seed         -> 888 candidates (not screened)
7. Screen all 60 Tier-1 candidates individually against IC1-IC4 / EC1-EC7.
   -> 17 included, 43 excluded.  (`TIER1_LINKS.md`, `INCLUDE_EXCLUDE_TIER1.md`)

USAGE
-----
    python3 regenerate_snowballing.py                 # replay + validate
    python3 regenerate_snowballing.py --mode live     # fresh online pass
    python3 regenerate_snowballing.py --write-seeds seeds.csv

Outputs (replay mode): prints a PASS/FAIL line per checked figure and writes
`snowballing_reproduction_report.md`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

from _paths import WORKBOOK, WORKBOOK_SHEET, SNOWBALL_JSON, SCREENING_DIR, REPORTS_DIR

HERE = Path(__file__).resolve().parent
SEED_MD = SCREENING_DIR / "SNOWBALLING_SEED_SET.md"
FROZEN_JSON = SNOWBALL_JSON
REPORT = REPORTS_DIR / "snowballing_reproduction_report.md"

# Headline numbers from STATUS.md (the values the report cites).
EXPECTED = {
    "seeds": 20,
    "raw_citing_records": 1126,
    "unique_after_dedup": 1041,
    "already_in_corpus": 17,
    "new_candidates": 1024,
    "surveys_flagged": 62,
    "primary_candidates": 948,
    "tier1": 60,
    "tier2": 888,
    "tier1_included": 17,
    "tier1_excluded": 43,
}


# --------------------------------------------------------------------------- #
#  Shared helpers
# --------------------------------------------------------------------------- #
def norm_title(s: str) -> str:
    s = (s or "").lower()
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def parse_seed_set(path: Path) -> list[dict]:
    """Parse the 20 seed papers out of SNOWBALLING_SEED_SET.md."""
    if not path.exists():
        sys.exit(f"missing {path.name}")
    seeds, cur_rq = [], None
    for line in path.read_text().splitlines():
        m = re.match(r"##\s+(RQ[1-4])", line)
        if m:
            cur_rq = m.group(1)
            continue
        row = re.match(
            r"\|\s*(\d)\s*\|\s*([\d—\-]+)\s*\|\s*([\d—\-]+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|",
            line,
        )
        if row and cur_rq and row.group(1).isdigit():
            rank, cites, year, title, doi = row.groups()
            seeds.append(
                {
                    "rq": cur_rq,
                    "rank": int(rank),
                    "citations": cites.strip().replace("—", ""),
                    "year": year.strip().replace("—", ""),
                    "title": title.strip(),
                    "doi": None if doi.strip() in ("—", "-", "") else doi.strip(),
                }
            )
    return seeds


def load_frozen(path: Path) -> dict:
    if not path.exists():
        sys.exit(f"missing {path.name}")
    return json.loads(path.read_text())


def corpus_titles() -> set[str]:
    """Normalised titles of the final included corpus. Falls back gracefully
    if openpyxl / workbook absent."""
    return set(corpus_notes())


def corpus_notes() -> dict[str, str]:
    """Map normalised title -> a provenance note for every included paper,
    so an overlap can be traced to a reason. Empty dict if openpyxl / the
    workbook / the expected sheet is unavailable.

    Two shapes are supported: the main project's full working workbook
    ("Data Extraction" sheet, header row 1, title in col A, Notes in col O)
    and this submission's reader-facing Supplementary_Materials.xlsx
    ("Included Studies" sheet, header row 4, title in col B, no Notes
    column -- the note text is left empty in that case rather than
    guessed)."""
    try:
        import openpyxl
    except ImportError:
        return {}
    if not WORKBOOK.exists():
        return {}
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)
    if WORKBOOK_SHEET not in wb.sheetnames:
        return {}
    ws = wb[WORKBOOK_SHEET]
    out: dict[str, str] = {}
    if WORKBOOK_SHEET == "Included Studies":
        # Supplementary_Materials.xlsx: title col B (idx 1), Notes header
        # row 4, no Notes column.
        for r in ws.iter_rows(min_row=5, values_only=True):
            if r and len(r) > 1 and r[1]:
                out[norm_title(r[1])] = ""
    else:
        # Main project's Data Extraction sheet: title col A, Notes col O.
        for r in ws.iter_rows(min_row=2, values_only=True):
            if r and r[0]:
                out[norm_title(r[0])] = str(r[14] or "") if len(r) > 14 else ""
    return out


# --------------------------------------------------------------------------- #
#  Replay mode  (offline, deterministic)
# --------------------------------------------------------------------------- #
def replay() -> int:
    seeds = parse_seed_set(SEED_MD)
    frozen = load_frozen(FROZEN_JSON)
    ns = frozen["non_survey_deduped"]
    sv = frozen["surveys"]

    tier1 = [x for x in ns if x.get("num_seeds", 0) >= 2]
    tier2 = [x for x in ns if x.get("num_seeds", 0) == 1]

    # Tier-1 screening outcome, parsed from TIER1_LINKS.md.
    # Status markers are "**INCLUDE**" / "**EXCLUDE**", but a few carry a
    # parenthetical note, e.g. "**EXCLUDE (duplicate of ...)**" — match those
    # too. One Tier-1 candidate (an Aegis title-variant) is an EXCLUDE with a
    # "duplicate" note; STATUS.md's 17/43 split counts it as an exclusion.
    t1_links = (SCREENING_DIR / "TIER1_LINKS.md")
    inc = exc = 0
    if t1_links.exists():
        body = t1_links.read_text()
        inc = len(re.findall(r"—\s*\*\*INCLUDE(?:\s*\([^)]*\))?\*\*", body))
        exc = len(re.findall(r"—\s*\*\*EXCLUDE(?:\s*\([^)]*\))?\*\*", body))

    checks = [
        ("seeds parsed from SNOWBALLING_SEED_SET.md", len(seeds), EXPECTED["seeds"]),
        ("distinct seeds referenced in candidates",
         len({s for x in ns for s in x.get("seed_titles", [])}), EXPECTED["seeds"]),
        ("primary-study candidates (non-survey)", len(ns), EXPECTED["primary_candidates"]),
        ("surveys flagged", len(sv), EXPECTED["surveys_flagged"]),
        ("Tier 1 (>=2 seeds)", len(tier1), EXPECTED["tier1"]),
        ("Tier 2 (1 seed)", len(tier2), EXPECTED["tier2"]),
        ("Tier 1 + Tier 2 == primary candidates",
         len(tier1) + len(tier2), len(ns)),
        ("Tier-1 INCLUDE decisions (TIER1_LINKS.md)", inc, EXPECTED["tier1_included"]),
        ("Tier-1 EXCLUDE decisions (TIER1_LINKS.md)", exc, EXPECTED["tier1_excluded"]),
        ("Tier-1 INCLUDE + EXCLUDE == 60", inc + exc, EXPECTED["tier1"]),
    ]

    # 5 seeds x 4 RQs
    by_rq = {}
    for s in seeds:
        by_rq.setdefault(s["rq"], []).append(s)
    for rq in ("RQ1", "RQ2", "RQ3", "RQ4"):
        checks.append((f"{rq} seed count", len(by_rq.get(rq, [])), 5))

    # 'already in corpus' overlap (only if workbook available). Every
    # candidate that ended up in the final corpus should have a traceable
    # reason in its Data Extraction Notes:
    #   * Tier-1 (num_seeds >= 2) candidates that passed screening
    #     -> "Added via forward snowballing (Tier 1)"
    #   * a Tier-2 (num_seeds == 1) candidate that entered later via the
    #     gap-#5 backfill or the 2026-08-30 fill-down-error re-check
    #     -> "gap #5" / "Re-included 2026-08-30"
    # Anything else would be an unexplained overlap and is flagged.
    ct = corpus_notes()
    note = ""
    if ct and WORKBOOK_SHEET != "Included Studies":
        # Full shape (main project's Data Extraction sheet, with Notes) --
        # the Tier-1-vs-backfill breakdown below is answerable.
        tier1_in = tier2_in = other_in = 0
        unexplained = []
        for x in ns + sv:
            n = norm_title(x["title"])
            if n not in ct:
                continue
            de_note = (ct[n] or "").lower()
            seeds_n = x.get("num_seeds", 0)
            if "tier 1" in de_note:
                tier1_in += 1
            elif "gap #5" in de_note or "re-included 2026-08-30" in de_note:
                tier2_in += 1
            else:
                other_in += 1
                unexplained.append(x["title"])
        note = (
            f"\n  (info) candidates that appear in the final 121-paper corpus:"
            f"\n    - {tier1_in} via Tier-1 snowball screening"
            f"\n    - {tier2_in} entered later via gap-#5 backfill / fill-down re-check"
        )
        if other_in:
            note += (f"\n    - {other_in} WITH NO TRACEABLE REASON (investigate): "
                     + "; ".join(t[:50] for t in unexplained))
        else:
            note += "\n    - 0 unexplained overlaps"
    elif ct:
        # Supplementary_Materials.xlsx shape -- title-matching works but
        # there is no Notes column, so the Tier-1-vs-backfill breakdown
        # cannot be answered from this file. Report the total overlap only,
        # rather than a breakdown this file can't support.
        overlap = sum(1 for x in ns + sv if norm_title(x["title"]) in ct)
        note = (
            f"\n  (info) {overlap} of the {len(ns) + len(sv)} snowball "
            f"candidates appear in the final corpus, per title match against "
            f"Supplementary_Materials.xlsx's Included Studies sheet. That "
            f"sheet has no equivalent of the main workbook's Notes column, "
            f"so the Tier-1-vs-later-backfill breakdown available when "
            f"running against the full project workbook is not reproducible "
            f"from this file alone."
        )

    lines = ["# Snowballing reproduction report (replay mode)\n",
             "Re-derived from `SNOWBALLING_SEED_SET.md`, "
             "`snowballing_candidates_full.json`, `TIER1_LINKS.md`.\n",
             "All figures are checked against the values reported in "
             "STATUS.md.\n"]
    ok = True
    for label, got, want in checks:
        flag = "PASS" if got == want else "FAIL"
        if got != want:
            ok = False
        line = f"- [{flag}] {label}: got {got}, expected {want}"
        print(line)
        lines.append(line)
    if note:
        print(note)
        lines.append(note)

    # candidates that cannot be reconstructed offline
    lines.append(
        "\n## Not reproducible offline\n"
        f"- Raw citing records before dedup ({EXPECTED['raw_citing_records']}) "
        "and unique-after-dedup "
        f"({EXPECTED['unique_after_dedup']}): these are intermediate counts "
        "from the live Semantic Scholar retrieval and are not stored in the "
        "frozen JSON. They are documented in STATUS.md and can only be "
        "re-obtained via `--mode live` (which will now return a larger number, "
        "as the citation graph has grown).\n"
        "- The 1,024 'new candidates' figure is the pre-triage count; the "
        "frozen JSON holds the post-triage 948 + 62 = 1,010."
    )

    REPORT.write_text("\n".join(lines))
    print(f"\n{'ALL CHECKS PASSED' if ok else 'SOME CHECKS FAILED'} — "
          f"written to {REPORT.name}")
    return 0 if ok else 1


# --------------------------------------------------------------------------- #
#  Live mode  (online, non-deterministic — for a fresh pass)
# --------------------------------------------------------------------------- #
S2_BASE = "https://api.semanticscholar.org/graph/v1"


def _s2_get(session, url, params, tries=5):
    for i in range(tries):
        r = session.get(url, params=params, timeout=30)
        if r.status_code == 200:
            return r.json()
        if r.status_code == 429:  # rate limited
            time.sleep(2 ** i)
            continue
        r.raise_for_status()
    raise RuntimeError(f"gave up on {url}")


def live() -> int:
    try:
        import requests
    except ImportError:
        sys.exit("live mode needs `requests` (pip install requests)")

    seeds = parse_seed_set(SEED_MD)
    session = requests.Session()
    session.headers["User-Agent"] = "mas-sms-snowball/1.0 (seminar reproduction)"

    citing: dict[str, dict] = {}       # norm_title -> record
    seed_hits: dict[str, set] = {}     # norm_title -> {seed titles}
    raw = 0

    for s in seeds:
        # resolve seed -> paperId
        pid = None
        if s["doi"]:
            try:
                j = _s2_get(session, f"{S2_BASE}/paper/DOI:{s['doi']}",
                            {"fields": "paperId,title"})
                pid = j.get("paperId")
            except Exception:
                pid = None
        if not pid:
            j = _s2_get(session, f"{S2_BASE}/paper/search",
                        {"query": s["title"], "fields": "paperId,title", "limit": 1})
            data = j.get("data") or []
            if data:
                pid = data[0]["paperId"]
        if not pid:
            print(f"  !! could not resolve seed: {s['title'][:60]}")
            continue

        # page through citations
        offset = 0
        while True:
            j = _s2_get(
                session, f"{S2_BASE}/paper/{pid}/citations",
                {"fields": "title,year,externalIds", "limit": 1000, "offset": offset},
            )
            batch = j.get("data") or []
            for it in batch:
                cp = it.get("citingPaper") or {}
                t = cp.get("title")
                if not t:
                    continue
                raw += 1
                nt = norm_title(t)
                citing.setdefault(nt, {
                    "title": t,
                    "year": cp.get("year"),
                    "doi": (cp.get("externalIds") or {}).get("DOI"),
                })
                seed_hits.setdefault(nt, set()).add(s["title"])
            if not j.get("next"):
                break
            offset = j["next"]
            time.sleep(0.5)
        print(f"  {s['rq']} #{s['rank']}: {s['title'][:45]:45}  "
              f"cumulative unique citing = {len(citing)}")

    # dedup already done via dict; remove ones in corpus
    ct = corpus_titles()
    new = {nt: rec for nt, rec in citing.items() if nt not in ct}

    def is_survey(t):
        t = t.lower()
        return any(k in t for k in
                   ("survey", "review", "systematic mapping", "taxonomy",
                    "overview of", "a comprehensive study"))

    surveys = {nt for nt in new if is_survey(new[nt]["title"])}
    primary = [nt for nt in new if nt not in surveys]
    tier1 = [nt for nt in primary if len(seed_hits[nt]) >= 2]
    tier2 = [nt for nt in primary if len(seed_hits[nt]) == 1]

    print("\n--- LIVE PASS RESULT (expected to differ from frozen snapshot) ---")
    print(f"  raw citing records          : {raw}   (frozen: {EXPECTED['raw_citing_records']})")
    print(f"  unique after dedup          : {len(citing)}   (frozen: {EXPECTED['unique_after_dedup']})")
    print(f"  new (not in corpus)         : {len(new)}   (frozen: {EXPECTED['new_candidates']})")
    print(f"  surveys flagged             : {len(surveys)}   (frozen: {EXPECTED['surveys_flagged']})")
    print(f"  primary-study candidates    : {len(primary)}   (frozen: {EXPECTED['primary_candidates']})")
    print(f"  Tier 1 (>=2 seeds)          : {len(tier1)}   (frozen: {EXPECTED['tier1']})")
    print(f"  Tier 2 (1 seed)             : {len(tier2)}   (frozen: {EXPECTED['tier2']})")

    out = REPORTS_DIR / "snowballing_candidates_live.json"
    out.write_text(json.dumps({
        "generated": time.strftime("%Y-%m-%d"),
        "raw_citing_records": raw,
        "tier1": sorted(new[nt] | {"seeds": sorted(seed_hits[nt])} for nt in tier1
                        if isinstance(new[nt], dict)) if False else
                 [dict(new[nt], seeds=sorted(seed_hits[nt])) for nt in tier1],
        "tier2": [dict(new[nt], seeds=sorted(seed_hits[nt])) for nt in tier2],
        "surveys": [new[nt] for nt in surveys],
    }, indent=1))
    print(f"\nwrote {out.name} — compare Tier-1 titles against TIER1_LINKS.md "
          "to see which candidates are new since the original pass.")
    return 0


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mode", choices=["replay", "live"], default="replay")
    ap.add_argument("--write-seeds", metavar="CSV",
                    help="write the 20 parsed seed papers to a CSV and exit")
    args = ap.parse_args()

    if args.write_seeds:
        import csv
        seeds = parse_seed_set(SEED_MD)
        with open(args.write_seeds, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["rq", "rank", "citations", "year",
                                              "title", "doi"])
            w.writeheader()
            w.writerows(seeds)
        print(f"wrote {len(seeds)} seeds to {args.write_seeds}")
        return 0

    return live() if args.mode == "live" else replay()


if __name__ == "__main__":
    raise SystemExit(main())
