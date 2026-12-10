# Lists 2 and 3: impact preview (not a decision)

**PREVIEW ONLY.** The decisions here are the AI-proposed decisions in `screening/rq4d_rescreen.csv`,
plus coding drafted by Claude (AI assistant) on 2026-12-10. The author has not decided any row yet
(`author_*` columns are empty). Nothing in the workbook, the CSV or the report has been changed.
Per-row coding, workbook locations and flags: `screening/list23_corrections.csv`.

**Update 2026-12-10:** Simulation and Experiment are now merged (Experiment/Simulation 98 before corrections), and Excluded Studies has 139 rows after removing the duplicate Mosaic row. Also since this preview, P001 was recoded to Validation Research (research types now
98/10/4/0 before corrections, 104/10/4/0 with them) and CompeteAI was recoded IC2 -> EC1 (base EC1 62, IC2 18).

Scope: rescreen rows R16–R28 only (list 2: abstract-stage exclusions; list 3: Tier-1 exclusions).
List 1 (R01–R15, Tier-2 titles) stays a separate targeted check and is **not** counted here.

## 1. Proposed outcome

| ID | List | Short title | Proposed | Coded as | Year (VoR) | Venue type |
|---|---|---|---|---|---|---|
| R16 | 2 | FAMAS (Spectrum-Based Failure Attribution) | Include | RQ4-d | 2026 | Journal (PACMSE / FSE) |
| R17 | 2 | FLKR (Failure Localization, code gen.) | Borderline, full text not reached | RQ4-d *if included* | 2026 | Conference (AAAI) |
| R18 | 2 | XAgen | Exclude EC5 | – | | |
| R19 | 2 | MAStitch | Include | RQ4-c | 2026 | Conference (AAMAS) |
| R20 | 2 | Adaptive Coopetition | Exclude EC5 | – | | |
| R21 | 2 | Cooperative Resilience | Exclude EC3 | – | | |
| R22 | 3 | Don't Trust Your Upstream (TOMA) | Include | RQ4-b | 2025 | Preprint |
| R23 | 3 | Mosaic | Exclude EC5 (duplicate row) | – | | |
| R24 | 3 | OpenEvoShield | Include | RQ4-c | 2026 | Preprint |
| R25 | 3 | Node Contribution Backpropagation (BPD) | Include | **RQ4-b** (CSV proposes RQ4-a) | 2026 (ICML; preprint 2025) | PMLR |
| R26 | 3 | When Agents Go Rogue (AcMAS) | Include | RQ4-c | 2026 (ICML) | PMLR |
| R27 | 3 | GraphTracer | Exclude EC5 (withdrawn) | – | | |
| R28 | 3 | DART | Exclude EC4 | – | | |

**Six proposed includes** (R16, R19, R22, R24, R25, R26, the same set as the CSV). All six are
RQ4, Validation Research. R17 is not counted. It appears as a +1 sensitivity line below.

Coding choices that differ from the CSV, or that are open:
- **R25 → RQ4-b, not RQ4-a.** BPD finds corrupting agents on the signed communication graph and
  removes them from the graph to stop propagation. That matches the RQ4-b definition ("detecting
  anomalies on the utterance graph, or restructuring the graph … to contain adversarial lateral
  movement") and its closest neighbour, G-Safeguard (P036). Under the CSV's RQ4-a,
  RQ4-a = 5 and RQ4-b = 5 (facet totals unchanged).
- **R24 RQ4-c vs RQ4-b**: its detector fuses node-, subgraph- and graph-level evidence. If it is coded
  RQ4-b, then RQ4-b = 7 and RQ4-c = 5.
- **Research method.** The Included Studies sheet codes database-search papers that ran benchmarks
  as *Simulation* and Tier-1 snowball papers that did the same as *Experiment*. The split follows the
  batch, not a rule. This preview follows the existing split: R16 and R19 (database search) are coded
  Simulation, and R22, R24, R25 and R26 (snowball) are coded Experiment. If all six were coded Experiment, the counts would be Simulation 82
  and Experiment 22.

## 2. Map with the six proposed includes (n = 112 → 118)

### Facets

| Facet | Now | Share | Preview | Share | Δ |
|---|---|---|---|---|---|
| RQ1 | 23 | 21% | 23 | 19% (19.5) | 0 |
| RQ2 | 23 | 21% | 23 | 19% (19.5) | 0 |
| RQ3 | 45 | 40% | 45 | 38% (38.1) | 0 |
| RQ4 | 21 | 19% | **27** | **23%** (22.9) | +6 |
| Total | 112 | | 118 | | +6 |

**RQ4 would no longer be the smallest facet.** RQ1 and RQ2 (23 each) would be the smallest.
RQ3 stays the largest.

### All 22 sub-categories

| Sub-category | Now | Preview | | Sub-category | Now | Preview |
|---|---|---|---|---|---|---|
| RQ1-a | 5 | 5 | | RQ3-a | 5 | 5 |
| RQ1-b | 6 | 6 | | RQ3-b | 6 | 6 |
| RQ1-c | 4 | 4 | | RQ3-c | 10 | 10 |
| RQ1-d | 8 | 8 | | RQ3-d | 8 | 8 |
| RQ2-a | 6 | 6 | | RQ3-e | 5 | 5 |
| RQ2-b | 3 | 3 | | RQ3-f | 7 | 7 |
| RQ2-c | 4 | 4 | | RQ3-g | 4 | 4 |
| RQ2-d | 4 | 4 | | RQ4-a | 4 | 4 (5 if R25 → RQ4-a) |
| RQ2-e | 6 | 6 | | RQ4-b | 4 | **6** (R22, R25) |
| | | | | RQ4-c | 3 | **6** (R19, R24, R26) |
| | | | | RQ4-d | 2 | **3** (R16) |
| | | | | RQ4-e | 5 | 5 |
| | | | | RQ4-f | 3 | 3 |

RQ4-d would no longer be the single smallest cell. At 3 it ties with RQ2-b and RQ4-f. With R17 it would be 4.
RQ3-c (10) stays the largest cell. No RQ4 cell exceeds one third of 27.

### Year (version of record)

| | 2024 | 2025 | 2026 |
|---|---|---|---|
| Corpus now | 8 | 45 | 59 |
| Preview | 8 | **46** | **64** |
| RQ4 now → preview | 0 → 0 | 9 → **10** | 12 → **17** |
| RQ4 without RQ4-d | 0 → 0 | 9 → **10** | 10 → **14** |
| RQ4-d | 0 → 0 | 0 → 0 | 2 → **3** |

RQ1–RQ3 by year are unchanged (RQ1 1/10/12, RQ2 4/8/11, RQ3 3/18/24). The Fig. 3 y-axis (ymax 65)
still fits a 2026 stack of 64.

### Venue type (Fig. 4; categories as in `scripts/apply_version_of_record.py::venue_type`)

| Venue type | Now | Preview | Added |
|---|---|---|---|
| Conference proceedings | 85 (76%) | 86 (73%) | R19 |
| Journal article (refereed) | 15 | 16 | R16 (Proc. ACM Softw. Eng. = FSE, typed Journal Article) |
| Preprint (arXiv) | 8 | 10 | R22, R24 |
| Conf. proc. (PMLR) | 4 | 6 | R25, R26 (ICML 2026) |

### Research type and method

| Research type | Now | Preview |
|---|---|---|
| Validation Research | 97 (87%) | 103 (87%) |
| Solution Proposal | 10 (9%) | 10 (8%) |
| Philosophical Paper | 4 (4%) | 4 (3%) |
| Evaluation Research | 1 (1%) | 1 (1%) |

Validation share per facet: RQ1 20/23, RQ2 20/23, RQ3 39/45 (unchanged); RQ4 18/21 (85.7%) →
**24/27 (88.9%)**. RQ4 would then have the *highest* share, not the lowest.

| Research method | Now | Preview |
|---|---|---|
| Simulation | 82 (73%) | 84 (71%) |
| Experiment | 16 | 20 |
| Prototyping | 10 | 10 |
| Academic case study | 2 | 2 |
| Mathematical analysis | 1 | 1 |
| N/A (conceptual/theoretical) | 1 | 1 |

### Sensitivity: R17 (FLKR) also included

n = 119; RQ4 = 28 (23.5%); RQ4-d = 4; 2026 = 65; conference proceedings = 87; Validation 104;
Simulation 85. Funnel +3 instead of +2 for the database-search correction.

## 3. Excluded Studies sheet after the corrections

Assumed changes: the four PENDING rows proposed for inclusion are removed (rows 118, 125, 128,
135). Mosaic row 124 changes from PENDING to EC5. GraphTracer row 121 changes from EC1 to EC5.
DART row 117 changes from IC2 to EC4.

| Criterion | Now | Preview |
|---|---|---|
| EC1 | 61 | 60 |
| EC2 | 5 | 5 |
| EC3 | 9 | 9 |
| EC4 | 7 | 8 |
| EC5 | 7 | 9 |
| EC6 | 20 | 20 |
| EC7 | 3 | 3 |
| IC1 not met | 4 | 4 |
| IC2 not met | 19 | 18 |
| PENDING | 5 | 0 |
| **Total** | **140** | **136** |

Group B (Tier-1 exclusions) would go from 43 to 39 rows. Two further points:
- **Mosaic is listed twice** (row 75, group A, EC5, and row 124, group B). Both rows carry the same DOI. If row 124 is
  dropped as a duplicate instead of being recoded, the total is 135 and EC5 is 8.
- The list-2 exclusions (R18 EC5, R20 EC5, R21 EC3, and R17 if excluded) are only in the
  Title & Abstract Screening sheet, which has no reason column. They now have full-text-stage reasons.
  If they are added to Excluded Studies (for example as a new group "D. Rescreen corrections"), the
  totals become EC5 11, EC3 10 and total 139 (140 with R17 excluded). The General Info sheet's EC
  counts and its "140 total" note need the same update.

## 4. Screening funnel

Now: 93 − 8 + 9 + 16 + 2 = 112.

The fill-down and gap-check corrections set the precedent here. The corrections are added after the 93 and the main funnel stays
unchanged (3,176 → 2,487 → 1,354 → 192 → 93):

| Option | Arithmetic | Side panel |
|---|---|---|
| **A (recommended): two new correction rows** | 93 − 8 + 9 + 16 + 2 **+ 2 + 4** = 118 | "+2 abstract-stage rescreen reinstatements (database search)"; "+4 Tier-1 rescreen reinstatements (out-of-protocol exclusions)" |
| B: fold list 3 into snowballing | 93 − 8 + 9 + **20** + 2 **+ 2** = 118 | snowballing row becomes "+20 (60 screened → 21 included, 1 later re-excluded)" |
| C: one combined row | 93 − 8 + 9 + 16 + 2 **+ 6** = 118 | "+6 targeted-rescreen corrections (2 abstract-stage, 4 Tier-1)" |

Under option A, the text has "five/six further corrections" instead of four. The snowballing subsection
can keep "17 inclusions and 43 exclusions" as the original outcome and add that a rescreen later
reinstated 4 of the 43. Under option B, the snowballing outcome becomes 21 included and 39 excluded,
"20 of the 60 Tier-1 candidates in the final corpus", and the title-match count of 19 becomes 23.
With R17, use +3 instead of +2 (n = 119).

In the workbook's Screening Funnel sheet, add the new correction rows and change the final row to
118 and its formula. The 192 (138 Include + 54 Maybe) stays as it is, because the two list-2 papers
were wrongly excluded at the abstract stage and enter as corrections, the same way as the 9
fill-down reinstatements.

## 5. Passages in the report that would change

old → new under the preview (six includes, option A). "Rewrite" means the claim itself no
longer holds and needs new wording, not only new numbers.

### Claims that stop being true (rewrite)

| File:line | Now | Change |
|---|---|---|
| main.tex:63–64 (Abstract) | "RQ4 was the smallest (21 papers, 19%)" | RQ4 = 27 (23%); RQ1 and RQ2 (23 each, 19%) are the smallest. **Rewrite.** |
| main.tex:65–68 (Abstract) | "two studies have failure attribution or recovery as their primary contribution" | three |
| sections/conclusion.tex:4 | "mapped 112 papers" | 118 |
| sections/conclusion.tex:7–8 | "RQ4 was the smallest, at 21 papers (19%)" | 27 (23%), not the smallest. **Rewrite.** |
| sections/conclusion.tex:8–9 | "two studies … both published in 2026" | three, all 2026 (FAMAS: preprint 2025, FSE 2026) |
| sections/results.tex:142–143 | "RQ3 … 45 of the 112 papers (40%); RQ4 is the smallest, at 21 papers (19%)" | 45 of 118 (38%); RQ4 27 (23%). **Rewrite** "smallest". |
| sections/results.tex:174–178 (Fig. 5 caption) | "the 112 included papers"; RQ4 "(the smallest)" | 118; drop "(the smallest)" or move it to RQ1/RQ2 |
| sections/results.tex:234 | "RQ4 is the smallest facet, containing 21 papers (19%)" | 27 (23%). **Rewrite.** |
| sections/results.tex:239–245 | "The smallest cell in the screened corpus is … RQ4-d, 2 papers: Aegis … MASC" | RQ4-d = 3, tied smallest with RQ2-b and RQ4-f. Add FAMAS. **Rewrite.** |
| sections/results.tex:249–256 (rescreen paragraph) | "raise the RQ4-d count from 2 to 2+X … These studies … are not part of the 112-paper map" | Lists 2/3 are now **in** the map. X/Y/Z refer to list 1 only and the base is 3, not 2. **Rewrite.** |
| sections/results.tex:348–351 (Fig. 6 caption) | "n=112 … The smallest cell … is RQ4-d … (n=2)" | n=118; RQ4-d (n=3), tied smallest |
| sections/discussion.tex:4–6 | "RQ1 and RQ2 have 23 … RQ3 has 45, and RQ4 has 21 … why RQ4 is smaller than the other facets" | RQ4 27. **The framing question of the section no longer holds. Rewrite.** |
| sections/discussion.tex:57–62 | "overall thinness of RQ4, compared to RQ1–RQ3 … developmental lag" | RQ4 is larger than RQ1/RQ2. **Rewrite.** (RQ4's earliest paper is still 2025, so the "younger facet" point survives.) |
| sections/discussion.tex:64–67 | "zero papers in 2024 to 9 in 2025 and 12 in 2026" | 0 → 10 → 17 |
| sections/discussion.tex:68–73 | "RQ4 is not significantly less rigorous … RQ4 has 18 out of 21 (85.7%)" | 24 out of 27 (88.9%), now the highest share |
| sections/method.tex:585–589 | the search string "under-samples exactly the facets that the map reports as smaller" (RQ2, RQ4) | RQ4 is no longer reported as smaller. **Rewrite.** |
| sections/method.tex:600–618 (interpretive validity) | "RQ4 grew from 13 to 21"; "RQ4-d count of 2 papers"; "results are reported separately and are not added to the 112-paper map" | 13 → 27; 3; lists 2/3 corrected into the map, list 1 reported separately. **Rewrite.** |
| sections/discussion.tex:82–83 | "its two papers both date from 2026" | three papers, all 2026 |

### Numbers only

| File:line | Now → preview |
|---|---|
| main.tex:59 | "112 papers were classified" → 118 |
| main.tex:63 | "RQ3 … (45 papers, 40%)" → (45 papers, 38%) |
| sections/introduction.tex:11 | "8 in 2024, 45 in 2025, and 59 in the first half of 2026" → 8, 46, 64 (check the "first half" wording: R26 v1 is dated 7 July and R24 is an arXiv 2607 ID) |
| sections/introduction.tex:43 | "map of 112 papers" → 118 |
| sections/introduction.tex:51 | "(2 papers)" → (3 papers) |
| sections/conclusion.tex:6–7 | "45 papers (40%)" → 45 papers (38%) |
| sections/results.tex:8 | "8 papers from 2024, 45 from 2025, and 59 from 2026" → 8 / 46 / 64 |
| sections/results.tex:14 | "conference proceedings (85 of 112, 76%)" → 86 of 118 (73%) |
| sections/results.tex:17 | "Simulation … 82 out of 112 cases (73%)" → 84 out of 118 (71%) |
| sections/results.tex:20 | "87% … Validation Research" → 87% (103/118, unchanged when rounded) |
| sections/results.tex:54 (Fig. 3) | RQ4 coordinates (2025,9) (2026,12) → (2025,10) (2026,17) |
| sections/results.tex:58 | Fig. 3 caption n=112 → 118 |
| sections/results.tex:84–85 (Fig. 4) | (85, Conf.) (15, Journal) (8, Preprint) (4, PMLR) → (86) (16) (10) (6) |
| sections/results.tex:88 | Fig. 4 caption n=112 → 118 |
| sections/results.tex:95, 101–104 (Table 2) | n=112 → 118; 97 (87%) → 103 (87%); 10 (9%) → 10 (8%); 4 (4%) → 4 (3%); 1 (1%) unchanged |
| sections/results.tex:131 (Fig. research method) | (82, Simulation) (16, Experiment) → (84) (20) |
| sections/results.tex:135 | Fig. caption n=112 → 118 |
| sections/results.tex:169 (Fig. 5) | (21,RQ4) → (27,RQ4) |
| sections/results.tex:185 | "mapping of the 112 papers" → 118 |
| sections/results.tex:220 | "45 papers (40% of the corpus)" → 45 (38%) |
| sections/results.tex:261 (Table 3 caption) | n=112 → 118 |
| sections/results.tex:293–297 (Table 3) | RQ4 header (21) → (27); RQ4-b 4 → 6; RQ4-c 3 → 6; RQ4-d 2 → 3 |
| sections/results.tex:341–344 (Fig. 6) | title "RQ4 (21)" → "RQ4 (27)"; (4,RQ4-b) (3,RQ4-c) (2,RQ4-d) → (6) (6) (3) |
| sections/discussion.tex:25–28 | "RQ4's 21 papers … RQ4-b, 4 … RQ4-c, 3 … RQ4-d, 2" → 27; 6; 6; 3 |
| sections/discussion.tex:30–35 | "holds two papers … Aegis … MASC. Both first appeared as preprints in 2025 and were published in 2026" → three (add FAMAS, which also follows this pattern: arXiv Sep 2025, FSE 2026); "The rest of RQ4 grew from zero … to 9 in 2025 and 10 in 2026" → 10 and 14 |
| sections/discussion.tex:38 | "The count of two" → three |
| sections/discussion.tex:48–55 | X/Y/Z placeholders: now list 1 only. "The rescreen also included Z RQ4 studies that had been excluded at the Tier-1 stage" becomes a statement that 4 Tier-1 and 2 abstract-stage records were corrected into the map; remove the todo about recoding the Excluded Studies rows once that is done. |
| sections/method.tex:262–263, 279–280, 294–299, 305–306 (Fig. 2 funnel) | "Final corpus: 112" → 118; side panel adds "+2 abstract-stage rescreen reinstatements" and "+4 Tier-1 rescreen reinstatements"; "93 − 8 + 9 + 16 + 2 = 112" → "93 − 8 + 9 + 16 + 2 + 2 + 4 = 118"; caption "112 studies", "four corrections – three additive, one subtractive" → 118; six corrections, five additive, one subtractive |
| sections/method.tex:333–345 | "final count of 112 … through four further corrections … 93 − 8 + 9 + 16 + 2 = 112" → 118, six corrections, new formula, plus one sentence on the rescreen reinstatements |
| sections/method.tex:381–390 (snowball outcome) | Option A: keep 17/43 and add "4 of the 43 were later reinstated by the targeted rescreen (out-of-protocol reason)". Option B: 21/39, "20 of the 60", title match 19 → 23 |
| sections/method.tex:401, 428 | "Each of the 112 included papers"; "all 112 entries" → 118 |
| sections/method.tex:487, 498, 505, 512, 519, 528 (Table 1) | caption n=112 → 118; RQ1 23 (21%) → 23 (19%); RQ2 23 (21%) → 23 (19%); RQ3 45 (40%) → 45 (38%); RQ4 21 (19%) → 27 (23%); footnote "87% … (n=112)" → 87% (n=118) |
| sections/method.tex:547 | "single screener on 112 papers" → 118 |
| sections/method.tex:602–603 | "RQ4 grew from 13 to 21 papers" → 13 to 27 |
| sections/method.tex:606 | "RQ4-d count of 2 papers" → 3 |
| sections/appendix.tex:7 | "All 112 studies … S1–S112" → 118, S1–S118 |
| sections/included_studies.tex (list, ends at S112 line 114) | six new entries S113–S118 (P113–P118) |

Not changed: the 22 sub-categories, the 4–8 cells per facet, RQ3 as the largest facet, RQ3-c as the
largest cell, the RQ1-d trend sentence, RQ4's earliest year (2025), the 3,176 / 2,487 / 1,354 / 192 / 93
funnel, and "28 candidates" in the rescreen description.

### Workbook sheets that would follow (not report text)

Included Studies (title "n=112", six new rows), Classification Scheme counts (RQ4-b 6, RQ4-c 6,
RQ4-d 3), Screening Funnel, Summary ("112 rows", "140 rows"), General Info EC counts and the "140
total / 5 pending" note, Excluded Studies (see section 3). Keywording log: six new rows if the full
log covers corrections.

## 6. Data problems found

1. **Mosaic (R23) is counted twice** in Excluded Studies (rows 75 and 124, same DOI), so 140 overstates the
   number of distinct full-text exclusions by one. A second duplicate pair outside this rescreen:
   "A Knowledge-driven Adaptive Collaboration of LLMs …" (rows 10 and 103).
2. **List 2 has 6 rows; by title only 4 or 5 fit RQ4-d.** R20 (Adaptive Coopetition) is the odd one out. Its
   title is about a reasoning method with verifier signals, "resilient" is the only keyword match, and the
   workbook record is an AAAI *Student Abstract*. R21 (Cooperative Resilience) matches RQ4-a
   (resilience), not RQ4-d. The supervisor's count of 5 is consistent with dropping R20.
3. **List 2 may be incomplete.** Other abstract-stage exclusions whose titles name failure diagnosis
   or debugging of the MAS itself were not rescreened: *DiLLS: Interactive Diagnosis of LLM-based
   Multi-agent Systems via Layered Summary of Agent Behaviors* (T&A row 887), *Interactive Debugging
   and Steering of Multi-Agent AI Systems* (row 1335) and *AgentDiagnose: An Open Toolkit for
   Diagnosing LLM Agent Trajectories* (row 300). Most other "fault/diagnosis/root cause" hits are
   vertical (AIOps, medical, power grid).
4. **No reasons at the abstract stage.** The Title & Abstract Screening sheet has no reason column, so
   "no reason recorded" applies to all 1,162 abstract-stage exclusions, not only these six.
5. **GraphTracer (R27) and DART (R28) are not PENDING rows.** They are coded EC1 and IC2 now, so the
   proposed recodes (EC5 withdrawn, EC4) shift the criterion totals even though they stay excluded.
6. **Research-method coding follows the source batch.** Database-search papers that ran benchmarks are
   coded Simulation, and snowball papers that did the same are coded Experiment (P086–P103).
7. **Venue/year evidence differs from the notes.** The notes say "NDSS 2026" for R22, but no NDSS
   listing was found and arXiv has no venue (kept as a 2025 preprint). R25 is ICML 2026, so its year
   moves 2025 → 2026 against the CSV. R16 is in PACMSE (FSE 2026), which the venue-type mapping
   counts as a journal.
8. **Date cut-off.** R24 (arXiv 2607.19351) and R26 (v1 7 July 2026) are at or after the 7 July 2026
   query date. They are fine as snowball finds, but results.tex:9–11 says 2026 papers are cut off after 7 July.
9. Minor issues: the workbook title of R20 has a typo ("ResilienMulti-Agent"). R19's first author is spelled
   Waknin (ACM/Crossref) and Vaknin (Scopus). The arXiv v1 title of R22 is "Tipping the Dominos…".
