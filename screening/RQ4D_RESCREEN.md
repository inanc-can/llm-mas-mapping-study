# RQ4-d targeted rescreen (checklist P1, better fix)

**Status: PROPOSED, waiting for author decisions.** The decisions in `rq4d_rescreen.csv` were drafted
by an AI assistant (Claude) from abstracts on 2026-11-29. Fill in `author_decision`,
`author_subcategory` and `author_reason` for every row; only author decisions count.

**Update 2026-12-10:** full texts were read where reachable and the proposals revised; see
`RQ4D_FULLTEXT_NOTES.md` (GraphTracer R27 is withdrawn by its authors; R03, R07, R13, R17, R23 need TUM access). Record this
step in the Declaration of AI Use.

## What was screened (28 records)

| List | Source | n |
|---|---|---|
| 1 | Unscreened Tier-2 snowball titles on failure attribution, fault injection, fault tolerance or recovery (`reports/rq4d_tier2_candidates.md`) | 15 |
| 2 | Abstract-stage exclusions whose title matches RQ4-d, no reason recorded (Title & Abstract Screening sheet) | 6 |
| 3 | Tier-1 exclusions with the out-of-protocol reason "doesn't cleanly fit RQ4 … as scoped" (5), plus two Tier-1 exclusions on failure tracing / recovery (GraphTracer, DART) | 7 |

Abstracts came from arXiv and Crossref; for 7 records only a web summary was available and for 4
only the title (marked in the `evidence` column). The checklist estimated 50–90 records; list 1
here uses a narrower title filter, so widening it is an option.

## Proposed outcome

| Proposed | n |
|---|---|
| Include | 14 |
| Borderline (needs full text or a rule call) | 7 |
| Exclude | 4 |
| Uncertain (no abstract found) | 3 |

**RQ4-d specifically**

| | 2025 | 2026 | total |
|---|---|---|---|
| Current corpus | 0 | 2 | 2 |
| + proposed Include (R01 StepFinder, R02 VerifyMAS, R04 Who&When Pro, R16 FAMAS, R27 GraphTracer) | 1 | 4 | **7** |
| + Borderline (R08 AgentFixer, R10 RAC, R17 FLKR, R18 XAgen, R28 DART) | | 5 | up to 12 |
| + Uncertain (R03 Intention-behavior) | | 1 | up to 13 |

The other proposed includes land in RQ4-a (MAS-FIRE, PEAR, Node Contribution Backpropagation),
RQ4-b (Don't Trust Your Upstream), RQ4-c (MAStitch, OpenEvoShield, When Agents Go Rogue),
RQ4-f (MTTR-A) and RQ3/RQ1 (DRAMA). Every List-3 record proposed for inclusion is an RQ4 paper,
which supports the checklist's point that the out-of-protocol exclusions removed governance work.

## Decisions for the author before the paper changes

1. **Confirm or change each row** in `rq4d_rescreen.csv`, with a reason.
2. **How to report it.** This pass rescreened only failure/recovery-related candidates, so adding
   the includes to the 112-paper corpus would bias facet shares toward RQ4. Recommended: report it
   as a separate targeted rescreen (Sec. 4.6 / 5.3: "a targeted rescreen of N candidates adds X
   RQ4-d studies, Y of them from 2026") and keep the main map at 112. Merging is only sound if the
   rest of the Tier-2 pool is screened too.
3. **Date cut-off.** Several candidates have arXiv IDs from July–August 2026 (e.g. AgentChaos
   2608.x, OpenEvoShield 2607.x, When Agents Go Rogue 2607.x), after the 7 July 2026 database query.
   They entered through forward snowballing; state the snowballing date in Sec. 4.3.
4. **Data errors found on the way (S1):** in the Excluded Studies sheet several Tier-1 rows carry
   another paper's DOI (e.g. "Don't Trust Your Upstream" shows 10.48550/arXiv.2601.07978, which is the
   long-term-memory paper; "When Agents Go Rogue" shows the "Lord of the Flies" DOI).

## Screening rules decided by the author (2026-12-10)

- **R1 Short formats.** CHI Extended Abstracts and AAAI student abstracts are not excluded for their format alone;
  they are screened on content like full papers. (Affects R18 XAgen, R20 Adaptive Coopetition, R23 Mosaic.)
- **R2 Workshop papers.** Full peer-reviewed workshop papers count as primary studies (Petersen et al. 2015 count
  peer-reviewed workshops as peer-reviewed venues; the corpus already includes P070 SALLMA and P079 TALM). IC4 wording
  updated to say so. (Affects R08 AgentFixer.)
- **R3 IC3 scope.** For studies that analyse LLM multi-agent systems (e.g. failure attribution), IC3 applies to the
  system being analysed, not to the analysis technique. Consistent with P093 Aegis. IC3 wording updated.
  (Affects R01 StepFinder, R02 VerifyMAS, R16 FAMAS.)
- **R4 Withdrawn papers.** A paper withdrawn by its authors is excluded under EC5 (not a valid primary record), with
  the withdrawal date and stated reason in the exclusion note. (Affects R27 GraphTracer.)
- **R5 New contribution (2026-12-22).** A paper must add a new method or mechanism, new evidence about how multi-agent
  systems behave, or a new measurement that leads to a conclusion. A tool that only combines known parts does not meet
  IC2. Full wording and scope: `FULLTEXT_SCREENING_17.md`. (Affects R18 XAgen, possibly R23 Mosaic.)
