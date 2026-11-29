# Snowballing reproduction report (replay mode)

Re-derived from `SNOWBALLING_SEED_SET.md`, `snowballing_candidates_full.json`, `TIER1_LINKS.md`.

All figures are checked against the values reported in STATUS.md.

- [PASS] seeds parsed from SNOWBALLING_SEED_SET.md: got 20, expected 20
- [PASS] distinct seeds referenced in candidates: got 20, expected 20
- [PASS] primary-study candidates (non-survey): got 948, expected 948
- [PASS] surveys flagged: got 62, expected 62
- [PASS] Tier 1 (>=2 seeds): got 60, expected 60
- [PASS] Tier 2 (1 seed): got 888, expected 888
- [PASS] Tier 1 + Tier 2 == primary candidates: got 948, expected 948
- [PASS] Tier-1 INCLUDE decisions (TIER1_LINKS.md): got 17, expected 17
- [PASS] Tier-1 EXCLUDE decisions (TIER1_LINKS.md): got 43, expected 43
- [PASS] Tier-1 INCLUDE + EXCLUDE == 60: got 60, expected 60
- [PASS] RQ1 seed count: got 5, expected 5
- [PASS] RQ2 seed count: got 5, expected 5
- [PASS] RQ3 seed count: got 5, expected 5
- [PASS] RQ4 seed count: got 5, expected 5

  (info) 19 of the 1010 snowball candidates appear in the final corpus, per title match against Supplementary_Materials.xlsx's Included Studies sheet. That sheet has no equivalent of the main workbook's Notes column, so the Tier-1-vs-later-backfill breakdown available when running against the full project workbook is not reproducible from this file alone.

## Not reproducible offline
- Raw citing records before dedup (1126) and unique-after-dedup (1041): these are intermediate counts from the live Semantic Scholar retrieval and are not stored in the frozen JSON. They are documented in STATUS.md and can only be re-obtained via `--mode live` (which will now return a larger number, as the citation graph has grown).
- The 1,024 'new candidates' figure is the pre-triage count; the frozen JSON holds the post-triage 948 + 62 = 1,010.