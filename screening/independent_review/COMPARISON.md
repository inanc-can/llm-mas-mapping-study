# Independent AI review of the 17 full-text screened papers (2026-12-22)

Three separate AI reviewers (Claude agents) each read a different group of papers and decided from the criteria, rules
R1-R5 and the author's earlier decisions on *other* papers. This is a second AI opinion, not a second human reviewer.
**It changes no decision.** Full reports: `reviewer_A.md`, `reviewer_B.md`, `reviewer_C.md`. In them the papers are numbered
P01-P17; these numbers are not the study IDs P001-P134.

| No. | ID | Paper | Reviewer | First AI suggestion | Author |
|---|---|---|---|---|---|
| P01 | R16 | FAMAS | Include RQ4-d (high) | Include RQ4-d | Include |
| P02 | R17 | Failure Localization in Code Generation | Exclude EC1 (medium) | Exclude EC1 | not confirmed |
| P03 | R18 | XAgen | Exclude IC2 (medium, borderline) | Exclude IC2 | not confirmed |
| P04 | R19 | MAStitch | Provisional include RQ4-c (low, abstract only) | Include RQ4-c | Include |
| P05 | R20 | Adaptive Coopetition | Include RQ3-c (high) | Include RQ3-c | Include |
| P06 | R21 | Cooperative Resilience | Exclude IC1 (low, borderline) | Exclude IC2 | not confirmed |
| P07 | R22 | Don't Trust Your Upstream | Include RQ4-b (high) | Include RQ4-b | Include |
| P08 | R23 | Mosaic | Provisional include RQ4-f (low, abstract only) | Open, leaning Exclude | not confirmed |
| P09 | R24 | OpenEvoShield | Include RQ4-b (high on scope, medium on reliability) | Include RQ4-b | Include |
| P10 | R25 | Node Contribution Backpropagation | Include RQ4-b (high) | Include RQ4-b | Include |
| P11 | R26 | When Agents Go Rogue | Include RQ4-c (medium-high) | Include RQ4-c | Include |
| P12 | R27 | GraphTracer | Exclude EC5 (high) | Exclude EC5 | not confirmed |
| P13 | R28 | DART | Exclude EC4 (high) | Exclude EC4 | not confirmed |
| P14 | FLOW | FlowSteer | **Include** RQ4-b (medium) | Include RQ4-b | **Exclude** |
| P15 | IPL | IP Leakage Attacks | **Include** RQ4-c (medium) | Include RQ4-c | **Exclude** |
| P16 | PRIV | PrivAct | Exclude IC2 (low, borderline) | Exclude IC2 | not confirmed |
| P17 | SHAD | Shadows in the Code | Exclude EC1 (medium, borderline) | Exclude EC1 | not confirmed |

**After this review** the author confirmed: FlowSteer and IP Leakage Attacks stay excluded under IC2; the reasons are in `../FULLTEXT_SCREENING_17.md`.

## Agreement

- Reviewer and author: 7 of the 9 decisions the author has made. The two differences are FlowSteer and IP Leakage Attacks.
- Reviewer and first AI suggestion: 16 of 16 on include or exclude (Mosaic was left open). All nine include codes are the
  same; one exclusion criterion differs (Cooperative Resilience, IC1 against IC2).
- Do not read the second figure as strong evidence: both opinions come from AI models of the same family.

## Limits

- **Not fully blind.** The review package contained no earlier opinion on these papers, but all three reviewers report that some
  earlier chat messages from the author reached them as background. For FlowSteer and IP Leakage Attacks, reviewer B saw the
  author's decision and still disagreed. The view that tools alone should be excluded may have influenced the XAgen result.
  The author's short message that the rest should be included may also have reached reviewers A and C.
- MAStitch and Mosaic were judged from their abstracts only.
- Reference lists and some appendix parts were not read; each report says what was skipped.

## New points raised by the reviewers

- **OpenEvoShield (reliability).** Its NeurIPS checklist describes a different system, "PropGuard", and says results are from
  single runs without error bars. Checked in the paper text: both correct. Not an exclusion criterion, but worth knowing.
- **When Agents Go Rogue.** When tasks change and the normal profile is not updated, F1 is 0.49 and every normal agent is flagged
  (their domain-shift table). Checked: correct.
- **MAStitch.** An earlier paper was excluded because its full text could not be obtained. For consistency MAStitch needs its full text too.
- **FlowSteer and IP Leakage Attacks.** P134 Prompt Infection is included and similar. The paper needs a stated reason for the
  difference, or P134 should be checked against the same reason.
