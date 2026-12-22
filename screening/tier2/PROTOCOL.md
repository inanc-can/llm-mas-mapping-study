# Tier-2 AI-assisted pre-screening: protocol

**Status:** approved and frozen by the author on 11 December 2026, before any AI label was produced. The AI run
uses the prompt below unchanged (SHA-256 prefix of the prompt text: `07f0f980df4a0308`); any later change is logged here with a date.

- 11 Dec 2026: an arXiv lookup stage was added to `fetch_tier2_abstracts.py` before the AI run (abstracts 621 -> 782
  of 815); the calibration sample keeps the same 80 records with the fuller abstracts. Prompt unchanged.

## Why

Forward snowballing produced 948 candidates. Tier 1 (60 papers cited by two or more seeds) was screened by hand.
Tier 2 (888 papers cited by a single seed) was left unscreened, which the report names as a limitation. This
procedure screens Tier 2 systematically, with an AI pre-screen as a **filter** and the author making every inclusion.

## Pool

`tier2_candidates.csv`: all 888 Tier-2 records. 73 are flagged in `prior_status` and are not screened again:
65 were already screened in the database search, 5 were already excluded at full text, 3 are already included.
**815 records are screened.** Abstracts come from `scripts/fetch_tier2_abstracts.py` (OpenAlex, then Semantic
Scholar). Result: 782 of 815 have an abstract (Semantic Scholar 431, OpenAlex 290, arXiv 61);
33 have none (20 without a DOI, 13 paywalled). Records without an abstract are screened on title and venue and cannot be labelled Exclude by the AI
unless the title alone settles it (e.g. clearly single-agent, clearly robotics).

## Steps

1. **Calibration (author, blind).** The author screens the 80 records in `calibration_sample.xlsx` (also as `.csv`;
   random sample of the 815, seed 20261211; 78 with an abstract) using the same criteria, before seeing any AI label.
2. **AI pre-screen.** The AI labels all 815 records with the prompt below. Labels for the calibration sample are
   kept in a separate file and not opened until step 1 is complete.
3. **Agreement check.** Compare step 1 with step 2 on the 80 records. The key figure is **recall**: of the records
   the author labels Include or Maybe, the share the AI also labels Include or Maybe. Proceed only if recall is at
   least 95%; otherwise revise the prompt (logged) and repeat on a fresh sample.
4. **Author screening.** The author reads every AI Include and Maybe (abstract, then full text) and decides.
   The AI never includes a paper.
5. **Exclusion spot-check.** The author checks a random 10% of AI Excludes; any paper the author would have kept
   is reported, with the implied miss rate.
6. **Reporting.** Method section: this procedure, model, recall and spot-check results. Repository: this
   protocol, the prompt, all AI labels, the author's decisions. Declaration of AI Use: this stage.

## Criteria applied (as in the report, Table 1, plus the author's recorded rules)

- IC1-IC4 and EC1-EC7 as in the report.
- R1: short formats are screened on content, not excluded for format. R2: peer-reviewed workshop papers are
  primary studies. R3: IC3 applies to the analysed system, not the analysis technique. R4: withdrawn papers are EC5.
- SE-origin rule (iteration log): an SE testbed is fine; a paper whose contribution is "a better way to do
  software development with agents" is EC1.
- Social-science or market simulations using LLM agents as a substrate (Unicoon, CompeteAI precedent): EC1.
- Vision or position papers with no concrete mechanism: IC2 not met.
- Inclusive when in doubt: an uncertain record is **Maybe**, never Exclude.

## Prompt (frozen 11 December 2026)

```
You are pre-screening candidate papers for a systematic mapping study of LLM-based multi-agent
orchestration. You do not decide inclusion; you flag which papers a human must read. When in doubt,
answer Maybe. A wrong Exclude is much worse than a wrong Include.

Include = plausibly meets all of:
 IC1 coordination across multiple LLM-based agents (presented, extended or analysed);
 IC2 primary contribution is a general-purpose orchestration mechanism: topology, coordination,
     routing, state/memory sharing, delegation, negotiation, governance, robustness, security,
     failure attribution or recovery, observability of multi-agent systems;
 IC3 the LLM agents are the coordinating entities of the studied system (for analysis tools,
     the analysed system counts);
 IC4 English, 2023 or later, conference/workshop/journal paper or preprint.
Exclude only if clearly one of:
 EC1 vertical-domain application of standard multi-agent ideas (incl. "agents for software
     development" whose contribution is SE-bound; social/market simulations using agents as a
     substrate);
 EC2 robotics manipulation, drone swarms, trajectory navigation, hardware;
 EC3 classical RL/game-theoretic algorithm coordinates and the LLM is auxiliary;
 EC4 single agent, prompting strategy or CoT pipeline without multi-agent interaction;
 EC5 non-primary record (editorial, index, correspondence, textbook, marketing) or withdrawn;
 EC6 survey, review or mapping study;
 IC1/IC2 not met: not about multiple LLM agents, or a vision paper with no concrete mechanism.

For each record output one CSV line:
t2_id,label,criterion,rq_guess,reason
label = Include | Maybe | Exclude
criterion = the deciding IC/EC for Exclude, "IC1-IC4" for Include, the doubtful criterion for Maybe
rq_guess = RQ1 topologies/structure | RQ2 coordination, state, memory | RQ3 routing, adaptive
           control, negotiation, behaviour studies | RQ4 governance, robustness, security, failure,
           observability | - for Exclude
reason = at most 20 words, from the title/abstract only
```

## AI run log

- **11 Dec 2026.** Frozen prompt applied to all 815 records by Claude Opus 5.5 (model ID `claude-opus-5-5`), as 8
  independent instances of about 102 records each (batch number in the output), title and abstract only, no web
  access. Result: Include 191, Maybe 208, Exclude 416. Labels for the 735 non-sample records are in
  `ai_labels.csv`; labels for the 80 calibration records are in `ai_labels_calibration_SEALED.csv`, which the
  author does not open until the calibration screening is complete.

## Amendment v2 (11 December 2026)

**Why.** Reviewing the v1 labels of the 735 non-calibration records, the author found systematic false
positives: single-agent workflow optimisation and model ensembles sent to Maybe because "multi-agent unclear",
single-domain applications, position papers and social/market simulations. The calibration screening had not
started and the calibration labels were sealed, so the recall test is unaffected.

**Change.** Rules R-a to R-e are added before the output instructions; everything else in v1 is unchanged.
v2 is applied to all 815 records. v1 labels are kept (`ai_labels_v1.csv`, `ai_labels_v1_calibration_SEALED.csv`).
v2 must pass the same 95% recall check on the calibration sample. SHA-256 prefix of the v2 prompt: `eed1b0f054310491`.

```
Additional rules (v2). Apply them before falling back to Maybe:
 R-a Exclude (IC1) unless the abstract describes two or more LLM agents that interact.
     Model ensembles, routing or voting between models, mixtures of experts, and optimising
     a single agent's workflow or design do not count as multiple agents.
 R-b Exclude (EC1) when the contribution is framed as solving one application domain's task
     (e.g. a diagnosis, finance, mobile-app or industrial assistant), unless the abstract
     claims and describes a domain-general coordination mechanism.
 R-c Exclude position papers, research agendas, vision papers without a concrete mechanism
     (IC2) and book chapters or textbooks (EC5).
 R-d Behaviour studies of interacting LLM agents (conformity, cooperation, negotiation or
     debate dynamics) are in scope (RQ3). Simulations that use LLM agents as a substrate to
     study human society, markets or social phenomena are EC1.
 R-e If still uncertain after R-a to R-d, answer Maybe.
```

- **11 Dec 2026 (v2).** Amended prompt v2 applied to all 815 records by the same model, same 8 batches.
  Result: Include 181, Maybe 113, Exclude 521. Files: `ai_labels.csv` (non-sample, with
  abstracts), `ai_labels_calibration_SEALED.csv` (sealed), `ai_review_include_maybe.xlsx` (268 non-sample
  Include/Maybe records for the author). v1 files kept with the suffix `_v1`.

## Calibration result (11 Dec 2026)

The author screened all 80 calibration records blind (title and abstract, in the author's swipe app; export in
`calibration_author_export.csv`, labels copied to `calibration_sample.csv`): Include 4, Maybe 1, Exclude 75.
Only then were the sealed AI labels opened.

| | AI v1 | AI v2 |
|---|---|---|
| Author Include/Maybe kept by AI (recall) | 5/5 | 5/5 |
| AI Include/Maybe that the author kept (precision) | 5/40 | 5/26 |

Recall is 100% for both versions, which meets the ≥95% rule, but it rests on only 5 positives (exact 95% CI
lower bound about 48%). v2 is used for the review set.

## Amendment v3: stage-2 critical pass (11 Dec 2026)

**Why.** After the calibration the author judged the v2 pass rate (294 of 815 Include/Maybe) too high
compared with the author's own screening, and asked for a more critical pass focused on whether a paper
proposes a novel, domain-general contribution to multi-agent systems.

**Change.** Rules S-a to S-e (below) are added to v2; they override R-d and R-e. v3 is applied only to the
294 records v2 labelled Include or Maybe (v2 Excludes stay excluded). Records are re-screened from title and
abstract, in 3 batches. SHA-256 prefix of the v3 prompt: `bf5544f8620c266a`.

**Caveat.** v3 was written after the author had seen the calibration results, so the calibration sample is no
longer an independent test of v3. Its recall on the calibration sample is reported, but a fresh blind
sample is needed to validate v3.

```
Stage-2 critical pass (v3). Every record below was already labelled Include or Maybe by an
earlier, more lenient pass. Judge it again, more critically. These rules override R-d and R-e:
 S-a Include only if the abstract claims a NOVEL contribution to LLM multi-agent systems:
     a new mechanism, architecture, framework, algorithm, protocol, attack or defence, or a new
     evaluation framework/benchmark built for multi-agent coordination.
 S-b The contribution must be domain-general. Exclude (EC1) if it is designed for, or only
     framed around, one vertical (medicine, finance, law, education, science, software
     engineering tasks, a specific game or app, robotics, manufacturing, ...), unless the
     abstract explicitly claims a general multi-agent mechanism evaluated beyond that domain.
 S-c Exclude (IC2) studies that only observe or measure behaviour of existing agents
     (conformity, cooperation, negotiation dynamics, scaling effects) without proposing a new
     artefact; reproductions; position papers; surveys; tutorials.
 S-d Exclude (IC1) if the "agents" are really models in an ensemble, router or pipeline,
     or a single agent.
 S-e Use Maybe only when the abstract genuinely cannot settle S-a to S-d (e.g. no abstract).
     When the contribution is clear but weak or generic, decide Include or Exclude.
```

## v3 result (11 Dec 2026)

v3 re-screened the 294 v2 Include/Maybe records (`ai_labels_v3_stage2.csv`): Include 166, Maybe 16, Exclude 112.
On the calibration sample v3 kept 4 of the author's 5 Include/Maybe records (it excluded T587 MAD-Fact as
evaluation-focused), so recall is 4/5 = 80%, below the 95% threshold. It still flags 14 of the 21 records the
author excluded and v2 flagged. v3 is therefore **not** adopted as a filter; v2 remains the screening basis.

## Full author screening of Tier 2 (export of 22 December 2026)

The author screened all 815 records in the app, title first and then abstract, starting blank and with no AI
labels shown. Decisions: `author_screening_full.csv`; approved records: `author_approved.csv`.

| Stage | In | Excluded | Kept |
|---|---|---|---|
| Title | 815 | 705 | 110 (109 Include, 1 Maybe) |
| Abstract | 110 | 76 | 34 |

- One of the 34 is a duplicate: T818 NetSafe is already in the corpus as P057. This leaves 33 new candidates.
- These are title/abstract decisions. Full-text screening has not been done.

AI labels against the 34 approvals (Include or Maybe counts as kept by the AI):

| Run | Kept by AI | Recall |
|---|---|---|
| v1 | 31/34 | 91% |
| v2 | 27/34 | 79% |
| v3 | 26/34 | 76% |

No run reaches the 95% threshold on the full set. v2 missed T055, T074, T146, T420, T445, T447 and T863.

Author consistency on the 80 calibration records, screened twice: 77 of 80 same outcome (Cohen's kappa 0.56).
Of the 5 kept in the calibration, T419 and T824 were kept again; T232 was excluded by title, and T587 and T702
by abstract. The two rounds differ in method: the calibration showed the abstract for every record, while this
round excluded by title first. The original calibration decisions are unchanged.

**Recheck of 7 List-1 papers (22 December 2026).** Seven papers on the supervisor-derived List 1 that the author had
excluded were rechecked against IC/EC (`RECHECK_7_LIST1.md`). The author included three (StepFinder, MAS-FIRE, PEAR) and
kept four excluded after reading the full text. New candidates: 33 + 3 = 36. The recall figures above use the
decisions made before this recheck.

## Full-text screening of the 36 candidates (decisions complete, 22 December 2026)

Decisions by the author, in `fulltext_36.csv`. First batch, 22 December 2026: 5 excluded, 31 open.

| Record | Reason |
|---|---|
| T863 RoleCraft-GLM | IC1 not met (author: "Not related to multi-agent systems") |
| T420 AGENTSAFE | IC1 not met (author: "Not related to multi-agent systems") |
| T447 AutoBackdoor | EC4 |
| T055 Atomic Task Graph | EC4 |
| T074 Breaking the Secret | EC2 |

**AI reading of the open papers (22 December 2026).** An AI assistant (Claude) read 30 of the 31 open papers from the
arXiv PDFs and added three columns to `fulltext_36.csv`: "AI view (not a decision)", "Evidence from the full text" and
"How much I read". For 13 papers some middle sections were skipped, and related work and appendices were mostly not read.
T200 was not read (paywalled). Based on this reading, the draft sub-category of T018 and T199 and the draft research
method of T445 were changed. The include/exclude decisions are made by the author.

**Second batch of author decisions (22 December 2026).** 7 excluded, 1 included (T368); 23 open. Total so far: 12 excluded,
1 included. Reasons in the author's words; mapping to criterion codes still to be confirmed by the author.

| Record | Author's reason |
|---|---|
| T146 EvoRoute | "Not multi agent process" |
| T215 Learning to Negotiate | "Not multi agent process" |
| T445 Authenticated Delegation | "Not multi agent process" |
| T502 DRAMA | IC3 not met and EC2 |
| T001 Theater of Mind | No novel contribution to multi-agent systems |
| T093 CoAgent | IC1 not met: agents need a shared goal |
| T200 Intention-behavior consistency | Full text could not be obtained despite institutional access |

**Second, critical AI reading (22 December 2026).** At the author's request, the AI assistant (Claude) read the complete
extracted text (body, related work and appendices) of the 24 papers not excluded, and judged each one again against
IC1-IC4, EC1-EC7 and earlier decisions on similar papers. Figures and some table numbers were lost in the text extraction.
The columns "AI view", "Evidence from the full text" and "How much I read" in `fulltext_36.csv` were replaced for these 24
papers; the earlier text is in the git history. These are suggestions; no decision was filled in or changed.

| Suggestion | Papers |
|---|---|
| Exclude | T461 BlockA2A (IC2, also IC3), T543 GAMA (IC2) |
| Lean exclude, precedents conflict | T330 StepFinder (IC2) |
| Borderline | T059 AgentAuditor (IC2) |
| Keep, mild doubt | T094, T113, T199, T368, T379, T473, T521, T554, T700 |
| Keep | T018, T019, T100, T236, T419, T421, T597, T617, T638, T749, T824 |

**Third batch of author decisions (22 December 2026).** 2 included: T059 AgentAuditor and T330 StepFinder. Total so far:
12 excluded, 3 included (T059, T330, T368), 21 open. For T059 the author agreed with this reasoning: a method that decides
how agents' outputs become one joint answer counts as coordination. T330 was kept after discussing the conflict between
Aegis (P093, included) and Who&When Pro and AgentFixer (excluded under IC2); that conflict is not resolved yet.

**Final author decisions (22 December 2026).** The author filled in all 24 rows of `second_reading_24.xlsx`.
T461 BlockA2A and T543 GAMA are excluded. The author gave no reason in the sheet; the criterion recorded (IC2) is the one
in the AI suggestion. The other 22 are included. **Result for the 36 candidates: 22 included, 14 excluded** (13 on a
criterion, 1 because the full text could not be obtained, T200). Criterion codes for the six
exclusions that had only a reason in words were proposed by the AI and confirmed by the author: T146, T215 and T001 IC2;
T445 and T093 IC1; T502 EC2.

The 22 by RQ (draft coding, not yet confirmed by the author): RQ1 1, RQ2 3, RQ3 7, RQ4 11.

AI labels against the 22 final inclusions (Include or Maybe counts as kept):

| Run | Records kept, of 815 | Final inclusions kept |
|---|---|---|
| v1 | 399 | 22/22 |
| v2 | 294 | 22/22 |
| v3 | 182 | 22/22 |

Every approved paper that an AI run missed at title/abstract level was later excluded at full text. Read this with care:
the sample is small (22 of 22 gives a one-sided 95% lower bound of about 87%), papers the author excluded by title or
abstract were not checked at full text apart from the 7 rechecked, and the same AI assistant gave suggestions before the
final decisions, so these are not independent of the AI. The title/abstract recall figures above remain the
independent comparison.

Full-text exclusions by criterion: IC1 4 (T863, T420, T445, T093), IC2 5 (T146, T215, T001, T461, T543), EC2 2 (T074, T502),
EC4 2 (T447, T055), full text not available 1 (T200). Total 14.

**Keyword rules for the Tier 2 papers (22 December 2026, approved by the author).** The 112 corpus papers have 3 or 4
keywords on contribution or mechanism; 32 of them join two or more ideas with " / ". For the 22 new papers: (1) four keywords,
three only if a fourth would be filler; (2) between them, cover mechanism, method, problem and what is distinctive;
(3) 2-4 words and one idea each, no "/"; (4) no generic terms or benchmark names; (5) reuse an existing phrase when the
meaning is the same; (6) keywords come before the sub-category, and a poor fit with the 22 sub-categories is noted, not
forced. The keywords in `fulltext_36.csv` were redrafted by the AI assistant (Claude) to these rules; the draft
sub-categories already existed at that point, so rule 6 was not followed for this set. The author reviews keywords and
coding in six batches of three or four papers (planned as 11 batches of two). Corpus keywords are unchanged. The alternative sub-category of T368 was changed from
RQ2-b to RQ2-c.

**Attribute rules for the Tier 2 papers (22 December 2026, approved by the author).** Based on Petersen et al. 2008 (Sec. 2.4-2.5)
and 2015 (Sec. 5.1.3, Table 7, Fig. 19).

- Research type (2015, Table 7): Evaluation Research = used in practice and empirically evaluated; Validation Research =
  empirically evaluated but not used in practice; Solution Proposal = new solution without an empirical evaluation;
  Philosophical Paper = conceptual framework, no evaluation; Opinion Paper = opinion only; Experience Paper = the authors'
  experience from practice, without an evaluation.
- Research method: must be consistent with the research type (2015, Fig. 19). If a paper uses several, code the main one.
- Venue, year and document type: those of the published version if there is one, otherwise the arXiv preprint.
- DOI: the publisher's; the arXiv DOI for preprints; blank if a published paper has none.
- Sub-category: one main sub-category per paper, from its keywords.
- A short reason is recorded for the research type and method, and for the sub-category (2008, Sec. 2.5).

All 22 papers are coded Validation Research and Experiment/Simulation. The AI assistant (Claude) drafted the values and
reasons from the full texts; the sub-categories stay drafts until the author has reviewed them in batches. This is one draft
and one review, not two independent codings. T419 (ICLR 2026) and T749 (ICLR 2025) were confirmed on OpenReview.
Open: P041 and P084 (Philosophical Paper with an empirical method), the ten Solution Proposals coded Prototyping, and the two
labels "Article" / "Journal Article" in the 112-paper corpus have not been checked against these rules.

**Coding review.** Confirmed codings are marked in the column "Coding confirmed by author" of `fulltext_36.csv`.
Batch 1 (22 December 2026): T018 RQ1-b, T473 RQ2-b, T113 RQ2-d, T368 RQ2-d. The author agreed with all four drafts.
Batch 2 (22 December 2026): T597 RQ1-d, T749 RQ3-b, T700 RQ3-b, T554 RQ3-c. T597 was drafted as RQ3-b; on rechecking the
definitions the AI assistant proposed RQ1-d (the model builds the whole team before execution), and the author agreed.
Batch 3 (22 December 2026): T059 RQ3-d, T617 RQ3-d, T094 RQ3-f, T100 RQ4-f. The author agreed with all four drafts. RQ3-c was
added as the alternative for T617.
Batch 4 (22 December 2026): T236 RQ4-a, T638 RQ4-a, T019 RQ4-a, T824 RQ4-c. T019 was drafted as RQ4-c; on rechecking, the AI
assistant proposed RQ4-a (its main contribution is a robustness benchmark, like T638), and the author agreed.
Batch 5 (22 December 2026): T421 RQ4-b, T199 RQ4-b, T521 RQ4-b. The author changed T421 from the draft RQ4-c to RQ4-b and
agreed with the other two.
Batch 6 (22 December 2026): T330 RQ4-d, T379 RQ4-d, T419 RQ4-d. The author agreed with all three drafts.

Result: the sub-category of all 22 papers is confirmed by the author: RQ1 2, RQ2 3, RQ3 6, RQ4 11. Three drafts changed during
the review: T597 and T019 (proposed by the AI assistant, author agreed) and T421 (author's change). The batches showed the
sub-categories and reasons, not the keywords, so the keywords are still AI drafts that the author has not reviewed.

**Keyword review.** The author reviews the keywords in four batches; confirmed ones are marked in the column "Keywords confirmed
by author". Batch 1 (22 December 2026): T018, T597, T473, T113, T368. The AI assistant proposed changes to T018, T113 and T368
(repeated or unclear phrases), and the author agreed.
Batch 2 (22 December 2026): T749, T700, T554, T059, T617, T094. The AI assistant proposed changes to T554 and T617 (repeated
phrases), and the author agreed.
Batch 3 (22 December 2026): T236, T638, T019, T421, T199, T521. The AI assistant proposed changes to T638, T199 and T521 (too
general, repeated, or taken from earlier work), and the author agreed.
Batch 4 (22 December 2026): T824, T330, T379, T419, T100. The AI assistant proposed changes to T824, T330 and T379 (repeated or
not specific enough), and the author agreed.

Result: the keywords and the sub-category of all 22 papers are now confirmed by the author. This replaces the statement above
that the keywords had not been reviewed.

**Added to the corpus (22 December 2026).** The 22 papers are P113-P134 in T-ID order (`scripts/add_tier2_studies.py`). The report draft
counts 40 full texts: the 36 above plus the four rechecked papers excluded after reading (T027, T030, T393, T615).
