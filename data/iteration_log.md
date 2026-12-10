# Keywording -- iteration log

Chronological record of every decision that shaped the second-level
classification scheme. Required by Petersen (2015) SS5.2: *"record the
information at all stages of the process ... the process is iterative and may
require revisions."* Each entry: date, what changed, why.

> **Status at release (2026-12-10).** This is the working log as kept during
> keywording (September 2026). Entries are left as written; where an item was
> open at the time, a dated *Resolved* note now records what happened.
>
> - **IDs.** `seq N` and the `P0NN` numbers in this log are the *working IDs*
>   of the 121-paper set (`data/keywording_log_full.csv`, columns `seq` /
>   `paper_id`). The published corpus renumbers the 112 retained papers
>   P001-P112. The table at the end of this file maps every working ID to its
>   published ID.
> - **Counts.** Counts are as of the date of each entry. Final published
>   figures: 112 papers, RQ1 23 / RQ2 23 / RQ3 45 / RQ4 21, 22 sub-categories.
>   Later changes are in `CHANGELOG.md` (e.g. research type 98/10/4/0 after the
>   P001 recode; 139 full-text exclusions after a duplicate row was removed).
> - **Files named here but not in this repository** (working files of the
>   author's private project folder): `STATUS.md`, `KEYWORDING_PROCESS.md`,
>   `CLASSIFICATION_AUDIT_PROMPT.md`, `RQ_OVERVIEW.md`,
>   `CLASSIFICATION_SUBCATEGORIES.md`, `APPENDIX_EXCLUDED_STUDIES.md`,
>   `prior_scheme_for_comparison.csv`, `scratchpad/fork_scheme.md`, and the
>   working-workbook sheets `Data Extraction`, `After Screening`, `Overview`,
>   `KW Suggestions (AI)`, `Keywording Clusters`, `Sub-Category Map`. Their
>   released counterparts are the sheets of `data/Supplementary_Materials.xlsx`
>   and `data/keywording_log_full.csv`.
> - **AI involvement** recorded in this log (AI-proposed keywords for seq
>   59-120, the AI-derived prior scheme used for RQ3/RQ4, Audit 2's blind
>   re-classification) is kept unchanged as the record the Declaration of AI
>   Use must match.

Decision verbs: **create** / **split** / **merge** / **rename** / **move
paper** / **drop keyword**. This log also records **corpus** and **RQ-facet**
changes made during the keywording pass, since re-reading abstracts and full
text surfaced screening and RQ-coding errors.

---

## 2026-09-07 -- setup

- Input: 121-paper final included set (post database search + snowballing
  + fill-down-error re-check), read from `Data Extraction`.
- Top-level facets RQ1-RQ4 fixed a priori from the study's research questions
  (a deliberate deviation from Petersen's fully emergent form -- to be stated
  as such in the methods section). Keywording derives the **second level only**,
  performed within each RQ.
- Existing 22-label AI-derived scheme set aside in
  `prior_scheme_for_comparison.csv`; not consulted during steps 1-3.

---

## Corpus changes during the keywording pass (2026-09-07 / -08)

The keywording process = re-reading every abstract (and full text where the
abstract was unclear, per Petersen 2015 SS5.1.3). This surfaced four papers
that should not have passed full-text screening and a spread of RQ-coding
errors. Petersen SS5.2 expects the process to be iterative; these are
recorded here and propagated to `Data Extraction` (cols J/L/P/Q),
`After Screening` (Full-Text Screening + Reason), and the `Keywording Log`.

### Corpus size: 121 -> 112

| # | Paper (seq) | Decision | Criterion | Date |
|---|---|---|---|---|
| 1 | Assessing Agentic AI & AI Agents ... (seq 19) | **EXCLUDE** | IC2 not met -- terminology-clarification + platform-comparison paper; no generalizable orchestration abstraction proposed ("Modern MAS" is conceptual framing, not an architecture). Full-text re-read. | 2026-09-07 |
| 2 | Unicoon: Hypergraph-based MA Simulation of Information Cocoons (seq 93) | **EXCLUDE** | IC2/EC1 -- computational social-science simulation of information cocoons / opinion polarization; agents are a substrate for studying a social-media phenomenon, not an orchestration abstraction. Same class as excluded rows 164, 147. | 2026-09-08 |
| 3 | Enabling Fairness Across Multi-modal and Multi-agent Applications / HMFS (seq 35) | **EXCLUDE** | IC1/IC2 -- a GPU/compute fair-scheduling algorithm for serving requests to a heterogeneous LLM/VLM model pool; the "agents" are compute consumers, no agent-coordination mechanism. Infrastructure contribution (IEEE EDGE). Abstract + venue. | 2026-09-08 |
| 4 | GMAgent: Graph-oriented MA Collaboration for Text-attributed Graph Analysis (seq 43) | **EXCLUDE** | EC1/IC2 -- method for text-attributed graph analysis (node classification / link prediction on Cora/Arxiv/DBLP/PubMed; GNN baselines); GNN<->LLM "collaboration" resolves graph-ML prediction disagreements; vertical-bound. Abstract + official repo. Parallel to Unicoon. | 2026-09-08 |
| 5 | Toward Scalable LLM-Based MA Collaboration: A Dynamic Task Graph Approach ... (seq 90) | **EXCLUDE** | EC7 (duplicate/versioning) -- extended JOURNAL version (Electronics 2026, MDPI '†' extended-paper marker) of the DynTaskMAS ICAPS 2025 paper (seq 33, **retained**). Same framework name, same 4 components (relabelled), same core authors (Yu/Ding/Sato), identical experimental results. Count the study once, keep the original conference version. | 2026-09-08 |
| 6 | Dynamic, Efficient, and Generalizable Multi-Agent Communication ... (seq 32) | **EXCLUDE** | IC2 -- vision / position paper ("introduces a vision", "spark a new research direction"); no implemented system, no evaluation; argues for a paradigm rather than proposing a concrete orchestration abstraction. | 2026-09-08 |
| 7 | Enabling Synergistic Knowledge Sharing and Reasoning ... (seq 36) | **EXCLUDE** | IC2 -- 2023 proposal, no concrete orchestration mechanism specified, no evaluation reported ("potential benefits ... include"). Combines CoT/ReAct/ToT with a MAS knowledge-sharing layer but neither is made concrete or tested. | 2026-09-08 |
| 8 | TheBotCompany: Self-Organizing MAS for Continuous Software Development (seq 97) | **EXCLUDE** | EC1/IC2 -- every evaluation embedded in the software-development vertical (4 SE projects + 5 ProjDevBench; SE baselines: Claude Code / SWE-Agent / ChatDev / MetaGPT; SE metrics: LOC, test count, OJ scores). The self-organizing-team mechanism is stated as general but neither demonstrated nor evaluated outside SE; paper's own External Validity section concedes the task set "may not represent the broader distribution of real-world tasks". Full-text checked. **See SE-origin rule below.** | 2026-09-08 |
| 9 | FlowForge: Guiding the Creation of Multi-Agent Workflows with Design Space Visualization ... (seq 39) | **EXCLUDE** | IC2 -- an interactive VISUALIZATION TOOL for a human to design multi-agent workflows (design-space exploration + a design-pattern catalogue), + a user study. Not an orchestration mechanism the agents use; an offline human design aid (TVCG, a visualization venue). Distinguished from the other tool/platform papers retained (P016 APOLLO, P067 MAESTRO, P045 AMBIPOM) which each run or measure a MAS. Found during RQ1 clustering. | 2026-09-09 |

`After Screening`: 112 Include / 140 Exclude, reconciled 1:1 with
`Data Extraction` (112 non-excluded rows). All 9 to be added to
`APPENDIX_EXCLUDED_STUDIES.md` [TO DO -- 131 -> 140 exclusions].
*Resolved:* all exclusions are in the `Excluded Studies` sheet of
`Supplementary_Materials.xlsx` (Appendix B of the report).

**Note (descriptive validity):** P019's exclusion had to be re-applied on
2026-09-08 after an earlier write was silently reverted -- `make_keywording_template.py
--into-workbook` does `load_workbook -> wb.save` and overwrote a manual
`Data Extraction` edit made between runs. The script is no longer run in
`--into-workbook` mode. Worth naming as a tooling/process slip in the report
(same family as the fill-down error -- caught by a reconciliation check, not
by the tool).

### RQ-facet re-assignments (no corpus change)

Re-reading surfaced papers whose *coded RQ facet* did not match their
*primary contribution*. Consistent principle applied throughout: code the
facet of the mechanism the paper contributes, not the topic it touches.

| Paper (seq) | From | To | Reason | Date |
|---|---|---|---|---|
| NetSafe (seq 63) | RQ1 | **RQ4** | A security study (topological attack-vulnerability of MAS); reads governance/robustness, not execution topology. | 2026-09-08 |
| TALM (seq 85) | RQ2 | **RQ1** | Distinctive contribution is the dynamic tree topology + subtree-local re-reasoning; the long-term memory is a standard consolidating vector store. Full-text checked. | 2026-09-08 |
| Towards Engineering LLM-Enhanced MAS: Roles (seq 91) | RQ2 | **RQ1** | Contribution is a role-based structural architecture (roles as first-class runtime entities) -- a structural paradigm, not coordination/memory. | 2026-09-08 |
| Orchestrator: Active Inference (seq 106) | RQ2 | **RQ3** | Free-energy-minimization coordination optimization = adaptive control. Same VFE family as SAOG (seq 83). Full-text checked. | 2026-09-08 |
| Agent-as-a-Graph (seq 12) | RQ1 | **RQ3** | A retriever for runtime agent/tool selection (vector search + wRRF reranking + KG traversal), evaluated on LiveMCPBench (Recall@5/nDCG@5). Authors' own keywords list "Agent Routing". Full-text checked. | 2026-09-08 |
| Impact of Communication Masking (seq 47) | RQ2 | **RQ3** | An emergent-behaviour finding (network topology x information-masking on collective performance); fits the RQ3 social/behavioural-study wing (P004/P014/P046/P080/P099). | 2026-09-08 |
| DynTaskMAS ICAPS (seq 33) | RQ3 | **RQ1** | Reconciled with its journal twin (seq 90, Electronics 2026) -- both = the same work (arXiv 2503.07675, identical 4 components DTGG/APEE/SACMS/AWM, identical results). seq 90 subsequently **excluded as EC7** (see exclusion table #5); seq 33 retained, coded RQ1. | 2026-09-08 |
| HERA / Experience as a Compass (seq 98) | RQ2 | **RQ3** | Contribution is a centralized orchestrator optimizing query-specific agent topologies via GRPO -- adaptive routing/control, not a memory/state primitive. Multi-agent RAG is the application; the "experience library" is an optimization medium. Adaptive-topology cluster (P002/P010/P040/P074). Full-text checked; author read + confirmed. | 2026-09-08 |

### Research Type corrections (no corpus change)

| Paper (seq) | From | To | Reason | Date |
|---|---|---|---|---|
| Who Gets the Reward & Who Gets the Blame? (seq 110) | Solution Proposal | **Philosophical Paper** | Paper states "leaving empirical validation for future work" -- no experiments; a theoretical framework. Full-text checked. | 2026-09-08 |
| Impact of Communication Masking (seq 47) | Validation Research | **Philosophical Paper** | An empirical study of a phenomenon, no technique validated. | 2026-09-08 |
| Strategic Learning Under Linguistic Constraints (seq 81) | (was Solution Proposal) | **Philosophical Paper** | 2 formal frameworks (CCNE, LUG) + proofs + confirmatory experiments; the contribution is the framework, experiments validate it. Full-text checked. Applied (DE col J = Philosophical Paper). | 2026-09-08 |

*Checked and left unchanged:* seq 32 (vision paper -- excluded anyway),
seq 99 (Collaborative QA: analytical model + confirmatory experiments --
**author decision to KEEP as Validation Research and KEEP RQ2**; the
network-science framing and the 100-LLM experiments were judged sufficient
for Validation). seq 26 (Cooperative Scheduling: dual-mechanism, **KEEP
RQ2** -- the tiered-memory half is the codeable RQ2 contribution).

### Corpus facet totals after the above (2026-09-09, FINAL for screening/RQ)

After the 2026-09-08 totals (RQ1 24 / RQ2 24 / RQ3 44 / RQ4 21 = 113), two more
changes on 2026-09-09 during clustering:
- P039 FlowForge **EXCLUDED** (exclusion table #9) -- RQ1 24 -> 23, corpus 113 -> 112.
- P099 Collaborative QA moved **RQ2 -> RQ3** (emergent-behaviour study of
  hallucination propagation; same case as P047) -- RQ2 23 -> 22... then note:
  RQ2 shows 23 in the final scheme because the count below is the *sub-category*
  reconciliation. Actual: RQ2 23 / RQ3 45 after the P099 move.

**FINAL: RQ1 23 / RQ2 23 / RQ3 45 / RQ4 21 = 112.**
Research Type: Validation ~98 / Solution Proposal ~10 / Philosophical 4 /
Evaluation 1 (minus P039 which was Solution Proposal -> Validation ~97 /
Solution Proposal ~9; recompute at the propagation batch).
*Resolved:* recomputed as Validation 97 / Solution Proposal 10 / Philosophical
4 / Evaluation 1; after the 2026-12-10 recode of P001 to Validation Research:
98 / 10 / 4 / 0.

**Figures, STATUS.md, `Overview` sheet, `APPENDIX_EXCLUDED_STUDIES.md` are
all still at n=121 -- regenerate / update in a batch [TO DO].**
*Resolved:* the report figures and the released workbook are at n=112.

---

## Screening-review batch -- RESOLVED 2026-09-08

| Paper (seq) | Decision | Note |
|---|---|---|
| DynTaskMAS (seq 33 + 90) | **Exclude seq 90** (Electronics 2026) as EC7; keep seq 33 (ICAPS 2025). | Same study, extended journal re-publication. See exclusion table above (#5). |
| TheBotCompany (seq 97) | **Exclude** (EC1/IC2). | See exclusion table (#8) and SE-origin rule below. |
| seq 32 (Dynamic/Efficient/Generalizable MA Comms) | **Exclude** (IC2 -- vision paper). | See exclusion table (#6). |
| seq 36 (Enabling Synergistic Knowledge Sharing, 2023) | **Exclude** (IC2 -- no mechanism/eval). | See exclusion table (#7). |

---

## SE-origin (software-engineering) rule -- settled 2026-09-08

**The question.** Several corpus papers originate in software-engineering
research or evaluate only on SE tasks. TheBotCompany (seq 97) was excluded
partly for this; ChatDev, MetaGPT, AgileCoder and others remain in. A
reviewer will ask for the rule that separates them.

**IC2 as written** (Overview sheet): the primary contribution must be *a
generalizable orchestration abstraction*, not *"a vertical-domain application
using off-the-shelf concepts"*. IC1 requires *multi-agent LLM coordination*
as the subject.

**The rule applied (three tests, all must hold to stay IN):**

1. **Abstraction test.** The paper's *primary, named contribution* is an
   orchestration mechanism/abstraction (a topology, a coordination protocol,
   a routing/selection mechanism, a memory/state primitive, a governance
   mechanism) -- described in domain-independent terms. A contribution whose
   description only makes sense inside one domain fails.
2. **Transferability test.** The mechanism is *presented and argued* as
   applicable beyond the evaluation domain -- ideally with at least a partial
   cross-domain demonstration, an explicit domain-general framing backed by a
   domain-independent formulation, or adoption/extension by later
   domain-general work.
3. **Evaluation-embedding test (the EC1 line).** Evaluation *may* use an SE
   task set as the testbed, but the paper must not be *about* solving an SE
   problem. If removing the SE framing leaves no paper -- i.e. the
   contribution is "a better way to do software development with agents" --
   it is EC1.

**Why ChatDev / MetaGPT / AgileCoder pass:** each contributes a *named,
domain-independent orchestration paradigm* -- ChatDev: phase-structured
role pipeline (analyst/designer/coder/tester) as a *general* communicative-
agent pattern, adopted as a baseline across the non-SE literature (it appears
as a baseline in this corpus's non-SE papers); MetaGPT: SOP-encoded
role specialization with a structured messaging/subscription mechanism,
likewise a general pattern; AgileCoder: a dynamic-team lifecycle. In each,
software development is the demonstrator, and the orchestration pattern is
the export -- it is routinely cited and reused outside SE.

**Why TheBotCompany fails:** its contributions -- a Strategy->Execution->
Verification state machine for *milestone-driven development*, persistent
worker hire/retire *based on project needs*, human issue-filing into a
*development* workflow -- are framed around, and evaluated only on,
continuous software delivery. Every baseline and metric is SE-specific
(ProjDevBench, LOC, OJ scores, test counts). The paper's own External
Validity section concedes the task distribution is narrow. Nothing is
demonstrated or argued concretely outside SE. It fails tests 2 and 3.
(The self-organizing-team *idea* is general, but "a general idea also
present here" is not the same as "the paper's contribution is a general
abstraction" -- cf. the same distinction applied to P019.)

**Why TALM (seq 85) and FEDOT.MAS (seq 38) pass:** TALM's contribution is a
dynamic tree topology + subtree-local re-reasoning -- a general MAS
structural mechanism, positioned against AutoGen/MetaGPT/ChatDev/AgentNet;
code generation is the testbed and the tree/recovery design is
domain-independent (test 1 + 2 hold; the eval-embedding is a testbed, not
the subject). FEDOT.MAS generates *executable MAS code from a task
description* with a multi-stage validation pipeline -- the contribution is
MAS generation, general by construction; scientific-research tasks are the
demonstrator.

**Recorded outcome:** no further exclusions from this rule at 112 papers.
Cross-Team/Croto (seq 62) was re-checked and stays IN -- its "teams of
teams" structural paradigm is demonstrated on both software development and
story generation (test 2 satisfied by a cross-domain demonstration).

**For the report (validity / methods):** state this three-test rule
explicitly, note that TheBotCompany is the case closest to the line, and
that the ChatDev/MetaGPT-vs-TheBotCompany distinction turns on whether the
orchestration pattern is exported and reused beyond SE (it is, for the
former) versus framed and bounded by SE (the latter). This is a concrete
instance of the "IC2/EC1 boundary requires reviewer judgment; a meaningful
fraction of calls were reversed on individual review" point already in the
validity section.

## RQ-review queue -- CLOSED 2026-09-08

All flagged RQ questions resolved:

- **Applied (RQ changed):** seq 63 (->RQ4), 85 (->RQ1), 91 (->RQ1), 106
  (->RQ3), 12 (->RQ3), 47 (->RQ3), 33 (->RQ1, reconcile), 98 (->RQ3).
- **Checked, unchanged:** seq 26 (dual-mechanism, keep RQ2 -- tiered memory
  is the codeable RQ2 contribution); seq 75 (SagaLLM: RQ2 context-management
  with an RQ4 flavour -- author kept RQ2); seq 92 (MA-CF: role-structured
  pipeline in RQ2 -- kept); seq 99 (kept RQ2); seq 105 (MA-RAG: kept RQ3,
  planner does dynamic step-count so it is not a fixed pipeline); seq 109
  (HILA: RQ3 with human-oversight flavour -- kept RQ3).
- Remaining softer observations in `Keywording Log` notes (e.g. "RQ2 but
  RQ4 flavour") are recorded for the report's discussion of the RQ
  boundaries, not open decisions.

**Screening + RQ coding is now frozen at 112 papers / RQ1 23 · RQ2 23 ·
RQ3 44 · RQ4 21. Proceed to step 3 (clustering).**
*(RQ3 44 was written before the P099 move; final RQ3 = 45, see above.)*

---

## 2026-09-07 / -08 -- step 1: keyword extraction  (author + AI-assisted)

- Seq 1-58: keywords extracted by the **author** (typed directly into the
  `Keywording Log`).
- Seq 59-120: AI proposed candidate keywords in the `KW Suggestions (AI)`
  sheet; the author reviewed each against the abstract, edited where
  necessary, marked a `Decision` per row, then the confirmed keywords were
  written to the `Keywording Log`. **Declaration of AI Use implication:** for
  these rows the keyword *extraction* was AI-proposed / author-verified, not
  author-originated -- state this precisely (see
  `KEYWORDING_PROCESS.md` SS6, route 2).
- [x] All 112 (post-exclusion) abstracts read; 2-4 keywords each recorded.
  *(Checked 2026-12-10 in `keywording_log_full.csv`: every retained row has
  keywords; the only rows without are excluded seq 19, 32, 93.)*
- [x] `coding_source` recorded for every seq 60-120 row (`abstract`, or
  `+full_text` where the abstract was unclear).
- **Papers coded with `coding_source = +full_text`** (abstract insufficient
  to settle a flag -- Petersen SS5.1.3 "if the abstracts are not clear"):
  retained -- seq 33, 73, 81, 85, 91, 98, 99, 104, 105, 106, 110; excluded
  after full-text/repo check -- seq 90, 32, 36, 97, 35, 43, and seq 12 (RQ
  re-assign) / 47 (RQ + Research Type). ~11 retained papers of 112 (~10%)
  needed more than the abstract -- a reportable number for the methods
  section.
- **Cleanup still needed in `Keywording Log`:** seq 32 `keyword_1 = "x"`
  (vision paper -- replace with `SKIP` or 3 keywords); seq 1 keywords are
  topical, do not capture the human-in-the-loop contribution (revise); seq 56
  had a keyword in `sub_category_new` (move to `keyword_4`); `coding_source`
  blank for seq 1-58 (batch-fill `abstract`, mark any that needed more).
  *Resolved (checked 2026-12-10 in `keywording_log_full.csv`):* seq 1 keywords
  revised 2026-09-08 (see its note); seq 56 `sub_category_new` holds its
  sub-category; `coding_source` is filled for all 121 rows; seq 32 was
  excluded, so its placeholder keyword is not used.

## 2026-09-07 -- step 3: clustering  (author)

*Resolved:* the clustering decisions (merges, splits, renames, moves) are
recorded in the 2026-09-09 entry below ("Deviations from the prior AI
scheme").

## 2026-09-07 -- step 4: comparison to prior scheme

*Resolved:* the comparison was done in Audit 1, check F (2026-09-09 entry
below: 74% semantic agreement, with the differences listed); final count RQ1 4
/ RQ2 5 / RQ3 7 / RQ4 6 = 22. Per-category counts reconcile with the
`Classification Scheme` sheet of the released workbook. The original checklist
follows for the record.

- [x] Author-derived scheme compared against `prior_scheme_for_comparison.csv`.
- [x] Per-category counts reconcile with `Data Extraction` col M after col M
  is updated to the author-derived scheme.
- [x] `prior_scheme_for_comparison.csv` is stale (built at n=121) -- the 8
  excluded papers and the 7 RQ moves are NOT reflected in it. Regenerate it
  (read-only, safe) before the step-4 comparison, OR compare against the
  pre-exclusion version and note the 8 removed rows by hand.
  Excluded col-M values that no longer count: P019 RQ1-e, Unicoon RQ1-d,
  HMFS (seq35) RQ3-*, GMAgent (seq43) RQ1-*, DynTaskMAS-journal (seq90)
  RQ1-d, seq32 RQ1-*, seq36 RQ2-*, TheBotCompany (seq97) RQ1-b.
- [x] Figures regenerated (`generate_map_visualizations.py`,
  `generate_classification_schema_graphic.py`). *(The report's figures are
  now drawn in LaTeX from the n=112 counts.)*

---

## Cross-cutting keyword themes noted during step 1 (for step-3 clustering)

Recurring keyword strings / mechanism families seen while coding -- to guide
per-RQ clustering later:

- **Adaptive / generated communication topology** -- the largest cross-cutting
  family, ~15 papers spanning RQ1/RQ2/RQ3: P002 (Q-table), P010 (AGP), P015
  (AnyMAC), P018 (ARG-DESIGNER), P027 (AgentPrune), P028 (DAGP), P032 (vision),
  P033/P090 (DynTaskMAS), P040 (G-Designer), P064 (OFA-MAS), P074 (RUMAD), P079
  (SMoA), P094 (NeuralFSM), P096 (EvoMAS), P113 (AgentDropout). **Biggest
  step-3 decision:** one cross-RQ sub-category, or is the RQ-level coding
  wrong for some?
- **Sycophancy / debate failure modes** -- P013, P014, P023, P100, P101, P107,
  P112.
- **RQ4-c Failure attribution & recovery** *(prior-scheme label; RQ4-d in the
  final scheme)* (the prior scheme's thinnest cell,
  2 papers): P102 (Aegis) + P103 (MASC) both fit here -- would take it to 4,
  materially softening the "thinnest cell" map finding. Check at step 3.
- **"Trust"** appears in ~6 distinct mechanism-roles -- do NOT collapse:
  infra/blockchain (P007, P030, P083), consensus weight (P051), routing
  directory (P055), access-control gate (P059, P120), message-credibility
  (P078), commitment semantics (P042).
- **Empirical social-behaviour studies** (findings, not mechanisms), spanning
  RQ2/RQ3: P004, P014, P046, P047, P080, P088, P089, P099, P111, P112.
- **Thin generic "we built an LLM MAS framework" papers** (a map finding about
  field maturity in its own right): P050, P053, P054, P036 (2023).
- **Platform / tool contribution type**, cross-RQ: P016 (APOLLO), P039
  (FlowForge), P045 (AMBIPOM), P058 (Mediators), P067 (MAESTRO).
- **Name collisions to keep straight in the data:** two unrelated "MAESTRO"
  (P067 observability platform vs P104 RL training / CLPO); "Agent-as-Tool"
  (P095) vs "Agent-as-a-Graph" (P012).

---

## 2026-09-09 -- clustering (step 3) COMPLETE + two independent audits

### The author-derived scheme (22 sub-categories, 112 papers)

Built by the author in batches of 5 (RQ1, RQ2) and by deep review of the prior
AI-derived scheme (RQ3, RQ4). Written to `Data Extraction` col M, `Keywording
Log.sub_category_new`, and the `Keywording Clusters` tab (one row per
sub-category: label + one-sentence definition + pooled keywords + count).

| RQ | sub-categories | n |
|---|---|---|
| RQ1 | a Static/hand-designed · b Runtime-adaptive · c Reference architectures · d Automatically generated | 23 |
| RQ2 | a Memory architectures · b Shared/selective memory sharing · c Structured/formal comms protocols · d Comms efficiency & redundancy reduction · e Reflection, alignment & credit assignment | 23 |
| RQ3 | a Adaptive graph/topology routing · b Expert/agent selection · c Learned & rule-guided coordination control · d Debate dynamics & failure modes · e Negotiation & bargaining · f Cooperation emergence & social norms · g Communication & language effects | 45 |
| RQ4 | a Robustness & resilience to faulty/malicious agents · b Topology-based security · c Runtime threat detection & adversarial defense · d Failure attribution & recovery · e Trust, verification & accountability infrastructure · f Observability & human oversight | 21 |

Counts per sub-category (largest -> smallest): RQ3-c 10 · RQ1-d 8 · RQ3-d 8 ·
RQ3-f 7 · RQ2-a 6 · RQ2-e 6 · RQ3-b 6 · RQ1-b 6 · RQ3-a 5 · RQ1-a 5 · RQ4-e 5 ·
RQ3-e 5 · RQ2-c 4 · RQ1-c 4 · RQ2-d 4 · RQ4-b 4 · RQ3-g 4 · RQ4-a 4 · RQ4-c 3 ·
RQ2-b 3 · RQ4-f 3 · RQ4-d 2.

**Deviations from the prior AI scheme (n=121, 22 sub-cats):**
- merged tiered + procedural memory -> RQ2-a; folded thin "knowledge sharing &
  alignment" (P008, P066) into RQ2-e
- split prior RQ3-f into RQ3-f (cooperation) + RQ3-g (communication/language
  effects) -- the behavioural wing has two distinct families
- split prior RQ4 "Security" (7) into RQ4-b topology-based + RQ4-c runtime
  adversarial -- topology-based security is the single most coherent RQ4
  sub-family (the graph is the attack surface)
- moves driven by the RQ re-assignments: P068, P056, P087, P106 -> RQ3-c;
  P107 -> RQ3-d; P088 e->f; P012 -> RQ3-b; P098/P099/P047 into their RQ3 cells
- P114 accountability tactic -> RQ4-e (audit + responsibility infrastructure,
  not human oversight); P071 ResMAS -> RQ4-a (resilience objective)

### Audit 1 -- 26-check structured self-audit (`CLASSIFICATION_AUDIT_PROMPT.md`)

- **A. Reconciliation:** one FLAG -> FIXED. P113 AgentDropout still carried the
  prior-scheme col-M value `RQ1-c Learned/generated topology` and a blank
  `sub_category_new` (the RQ1 apply script's title-match missed it). Corrected
  to `RQ1-d Automatically generated architecture` (the author's batch-4
  assignment). RQ1-d 7 -> 8.
- **B. Granularity:** all PASS. Every RQ in [4,8] cells; no cell > 1/3 of its RQ
  (RQ3-c is the largest at 22%); RQ4-d at 2 documented as the thin-cell finding;
  distributions have real spread.
- **C. Coherence:** RQ3-c (10) flagged as the least tight cell (RL / MARL /
  symbolic / active-inference / distributed control / moderation / teammate-
  adaptation / human-deferral). Holds by its definition ("a policy governs the
  coordination loop") but a step-4 split into learned vs rule-guided/control-
  theoretic is a defensible option. No unresolved `notes` flags.
- **D. Contribution-type:** the 3 platform papers (P016, P058, P067) are placed
  by purpose, not lumped -- accept; note "research platform" as an orthogonal
  contribution type in the report. Study + mechanism together in a cell (RQ3-d,
  RQ3-f, RQ3-g, RQ4-a) is intended (the study motivates the fix).
- **E. Cross-RQ consistency:** the topology family split across RQ1/2/3/4 is
  principled (why the topology matters differs per RQ). "Trust" (8 papers) and
  "credit assignment" (4 papers) split into distinct mechanism-roles per RQ --
  not accidental.
- **F. Comparison to prior scheme:** 74% semantic agreement (paper's cell means
  the same thing). Prior-scheme errors the author review caught: P088 (misfiled
  as negotiation -- it's a cooperation game), P063 (was RQ1 "reference
  architecture" -- it's a security study), P012 (was RQ1 task-graph -- it's
  agent retrieval).
- **G. Map findings:** RQ4-d (2) is a genuine research-gap signal (both papers
  use the same "Who&When"-style benchmark, an emerging niche). RQ3 behavioural
  wing = 19/45 (42%) -- a headline finding. RQ1 auto-generated trends up
  2024->2026 (1/3/4) vs static flat -- a visible paradigm shift.

### Audit 2 -- independent blind re-classification (subagent fork)

A fresh agent was given ONLY the 112 abstracts + extracted keywords + the RQ
scopes, with an explicit instruction not to read the author scheme, the prior
scheme, `RQ_OVERVIEW.md`, or `iteration_log.md`. It re-clustered all four RQs
and re-assigned every paper from scratch. Output: `scratchpad/fork_scheme.md`.

- It independently built **the same 22 sub-categories** (4/5/7/6 per RQ) with
  the same boundaries -- including the same splits the author made (RQ3-f ->
  f+g, RQ4 security -> b+c, tiered+procedural memory merged, RQ4-d kept thin).
- It independently flagged **RQ3-c as the least coherent cell** ("considered
  splitting learned vs rule-guided but members resist a clean cut").
- **Independent sub-category agreement: 110/112 = 98%** (after aligning the
  arbitrary RQ1 letter labels -- both schemes lettered RQ1 differently but put
  the same papers in the same cells).
- **The 2 genuine disagreements, both within RQ1:** P062 Cross-Team (author
  RQ1-b runtime-adaptive / fork RQ1-a hand-designed -- is the multi-team
  structure authored or dynamic?); P079 SMoA (author RQ1-d auto-generated /
  fork RQ1-c runtime-adaptive -- does sparsification generate a topology or
  adapt one live?). **Author reviewed both and KEPT the original placements**
  -- P062 stays RQ1-b (cross-team joint solution-path exploration is a dynamic
  coordination pattern), P079 stays RQ1-d (sparsification produces a reduced
  communication structure as its output artefact).
- It independently flagged the same RQ-level questions the author's own notes
  carry: P099 (-> RQ3, author already moved it), P075 SagaLLM (-> RQ4, author
  keeps RQ2-e as a straddler -- persistent-context-management is an RQ2
  primitive), P105 MA-RAG (weak in RQ3), P087 Moderator (borderline RQ4).
  **No changes adopted** -- all are considered calls the author has made.
- The fork needed full text for **0** papers (all placements from abstract +
  keywords).

### Outcome

Scheme frozen at **22 sub-categories / 112 papers**, unchanged after both
audits (one mechanical fix: P113 col-M). For the report's validity section:
the 98% independent-blind-agreement result directly addresses Petersen's
SS2.2 concern that classification is unreliable across coders.

**Remaining before step 5 (the map):** update `CLASSIFICATION_SUBCATEGORIES.md`
+ the `Sub-Category Map` sheet to the author-derived scheme; run the human
inter-coder reliability check (`SECONDCODER_*`, gap #4) on the sub-category
scheme -- the one reliability action Petersen SS5.4 requires that is still
outstanding.
*Status 2026-12-10:* both files were superseded by the `Classification
Scheme` sheet of the released workbook. A human second-coder check has not
been carried out.

---

## ID mapping: working IDs -> published IDs (added 2026-12-10)

| seq | working ID | published ID | title |
|---|---|---|---|
| 1 | P001 | P001 | “Tipping the Balance”: Human Intervention in Large Language Model M... |
| 2 | P002 | P002 | (P)rior(D)yna(F)low: A Priori Dynamic Workflow Construction via Mul... |
| 3 | P003 | P003 | A Hybrid, Multi-Layered Memory Architecture for Collaborative Reaso... |
| 4 | P004 | P004 | A Large Language Model-Enabled Framework for Simulating Multi-Agent... |
| 5 | P005 | P005 | A Large Language Model-Enabled Multi-Agent Collaboration Method for... |
| 6 | P006 | P006 | A Software Synapse for a Multi-Agent System Based on Large Language... |
| 7 | P007 | P007 | A Trustworthy Agentic Multi-LLM Network: Challenges, Solutions, and... |
| 8 | P008 | P008 | ACT: Knowledgeable Agents to Design and Perform Complex Tasks |
| 9 | P009 | P009 | Adaptive Goal Negotiation Network : From Role Emergence to Executio... |
| 10 | P010 | P010 | Adaptive Graph Pruning for Multi-Agent Communication |
| 11 | P011 | P011 | Adaptive Semantic Gates for Reliable Multi-Agent LLMs |
| 12 | P012 | P012 | Agent-as-a-Graph: Knowledge Graph-Based Tool and Agent Retrieval fo... |
| 13 | P013 | P013 | AgentCDM: Enhancing Multi-Agent Collaborative Decision-Making via A... |
| 14 | P014 | P014 | An Empirical Study of Group Conformity in Multi-Agent Systems |
| 15 | P015 | P015 | AnyMAC: Cascading Flexible Multi-Agent Collaboration via Next-Agent... |
| 16 | P016 | P016 | APOLLO: An Open Platform for LLM-Based Multi-agent Interaction Rese... |
| 17 | P017 | P017 | Architecting Multi-Model Agentic AI Systems: A Taxonomy and Referen... |
| 18 | P018 | P018 | Assemble Your Crew: Automatic Multi-agent Communication Topology De... |
| 19 | P019 | excluded | Assessing Agentic AI & AI Agents Concepts and Platforms Through the... |
| 20 | P020 | P019 | AutoAgents: A Framework for Automatic Agent Generation |
| 21 | P021 | P020 | Cognitive Grounding for Perspective Integration in Multi-LLM Systems |
| 22 | P022 | P021 | ConfidenceCal: Enhancing LLMs Reliability through Confidence Calibr... |
| 23 | P023 | P022 | CONSENSAGENT: Towards Efficient and Effective Consensus in Multi-Ag... |
| 24 | P024 | P023 | Controlled Benchmarking of Memory Topologies in LLM-Based Multi-Age... |
| 25 | P025 | P024 | Cooperation, Competition, and Maliciousness: LLM-Stakeholders Inter... |
| 26 | P026 | P025 | Cooperative Scheduling and Hierarchical Memory Model for Multi-Agen... |
| 27 | P027 | P026 | CUT THE CRAP: AN ECONOMICAL COMMUNICATION PIPELINE FOR LLM-BASED MU... |
| 28 | P028 | P027 | DAGP: Difficulty-Aware Graph Pruning for LLM-Based Multi-Agent System |
| 29 | P029 | P028 | Decentralized adaptive task allocation for dynamic multi-agent systems |
| 30 | P030 | P029 | Decentralized Multi-Agent System with Trust-Aware Communication |
| 31 | P031 | P030 | Dynamic Consensus Communication Mechanism for Large Language Model-... |
| 32 | P032 | excluded | Dynamic, Efficient, and Generalizable Multi-Agent Communication for... |
| 33 | P033 | P031 | DynTaskMAS: A Dynamic Task Graph-driven Framework for Asynchronous ... |
| 34 | P034 | P032 | EMSP: Enhancing Multi-Agent Service Performance Based on Historical... |
| 35 | P035 | excluded | Enabling Fairness Across Multi-modal and Multi-agent Applications |
| 36 | P036 | excluded | Enabling Synergistic Knowledge Sharing and Reasoning in Large Langu... |
| 37 | P037 | P033 | Facilitating Trustworthy Human-Agent Collaboration in LLM-based Mul... |
| 38 | P038 | P034 | FEDOT.MAS: Generating Multi-Agent Systems for Complex Tasks with Mu... |
| 39 | P039 | excluded | FlowForge: Guiding the Creation of Multi-Agent Workflows with Desig... |
| 40 | P040 | P035 | G-Designer: Architecting Multi-agent Communication Topologies via G... |
| 41 | P041 | P036 | G-Safeguard: A Topology-Guided Security Lens and Treatment on LLM-b... |
| 42 | P042 | P037 | G2CP: A Graph-Grounded Communication Protocol for Verifiable and Ef... |
| 43 | P043 | excluded | GMAgent: A Graph-oriented Multi-agent Collaboration Framework for T... |
| 44 | P044 | P038 | GroupDebate: Enhancing the Efficiency of Multi-Agent Debate Using G... |
| 45 | P045 | P039 | How to Steer Your Multi-Agent System: Human-LLM Collaborative Planning |
| 46 | P046 | P040 | I Want to Break Free! Persuasion and Anti-Social Behavior of LLMs i... |
| 47 | P047 | P041 | Impact of Communication Masking on Problem Solving in LLM Agent Net... |
| 48 | P048 | P042 | Influencing LLM Multi-Agent Dialogue via Policy-Parameterized Prompts |
| 49 | P049 | P043 | KABB: Knowledge-Aware Bayesian Bandits for Dynamic Expert Coordinat... |
| 50 | P050 | P044 | Large Model-Driven Multi-Agent Task Orchestration and Collaboration... |
| 51 | P051 | P045 | Learning Collaborative Reasoning Strategies Through Trust-Weighted ... |
| 52 | P052 | P046 | LLM-Driven Social Influence for Cooperative Behavior in Multi-Agent... |
| 53 | P053 | P047 | LLM-Guided Multi-Agent Collaboration for Complex Task Automation |
| 54 | P054 | P048 | LLM-Powered Multi-Agent Systems: A Technical Framework for Collabor... |
| 55 | P055 | P049 | MAMA: A Decentralized Multi-Agent Model AI Framework for Dynamic Kn... |
| 56 | P056 | P050 | Many Minds, One Path: LLM-Augmented Consensus Decision for Distribu... |
| 57 | P057 | P051 | MASTER: Multi-Agent Security Through Exploration of Roles and Topol... |
| 58 | P058 | P052 | Mediators: An Interactive Human-AI Negotiation System for Collectiv... |
| 59 | P059 | P053 | MIN-Trust: A Minimum Necessary Information Trust Orchestration Fram... |
| 60 | P060 | P054 | MiTa: A Hierarchical Multi-Agent Collaboration Framework with Memor... |
| 61 | P061 | P055 | Modular Task Decomposition and Dynamic Collaboration in Multi-Agent... |
| 62 | P062 | P056 | Multi-Agent Collaboration via Cross-Team Orchestration |
| 63 | P063 | P057 | NetSafe: Exploring the Topological Safety of Multi-agent System |
| 64 | P064 | P058 | OFA-MAS: One-for-All Multi-Agent System Topology Design based on Mi... |
| 65 | P065 | P059 | On the Resilience of LLM-Based Multi-Agent Collaboration with Fault... |
| 66 | P066 | P060 | OSC: Cognitive Orchestration through Dynamic Knowledge Alignment in... |
| 67 | P067 | P061 | Peeking Under the Hood of Multi-Agent Systems |
| 68 | P068 | P062 | ProAgent: Building Proactive Cooperative Agents with Large Language... |
| 69 | P069 | P063 | Reflective Multi-Agent Collaboration based on Large Language Models |
| 70 | P070 | P064 | Reputation as a Solution to Cooperation Collapse in LLM-based MASs |
| 71 | P071 | P065 | ResMAS: Resilience Optimization in LLM-based Multi-agent Systems |
| 72 | P072 | P066 | Rethinking the Reliability of Multi-agent Systems: A Perspective fr... |
| 73 | P073 | P067 | Revolutionizing Multi-agent Systems: The Role of Agentic RAG in Dyn... |
| 74 | P074 | P068 | RUMAD: Reinforcement-Unifying Multi-Agent Debate |
| 75 | P075 | P069 | SagaLLM: Context Management, Validation, and Transaction Guarantees... |
| 76 | P076 | P070 | SALLMA: A Software Architecture for LLM-Based Multi-Agent Systems |
| 77 | P077 | P071 | Selective Memory Sharing in Multi-Agent LLM Teams via AgentGym-RL |
| 78 | P078 | P072 | SentinelNet: Safeguarding Multi-Agent Collaboration Through Credit-... |
| 79 | P079 | P073 | SMoA: Improving Multi-agent Large Language Models with Sparse Mixtu... |
| 80 | P080 | P074 | Strategic Communication and Language Bias in Multi-agent LLM Coordi... |
| 81 | P081 | P075 | Strategic Learning Under Linguistic and Contextual Constraints: A T... |
| 82 | P082 | P076 | Symbolic Guidance for LLM Agents in Distributed Multiagent Coordina... |
| 83 | P083 | P077 | Synergetic Adaptive Orchestration and Governance: A Unified Framewo... |
| 84 | P084 | P078 | Talk Structurally, Act Hierarchically: A Collaborative Refinement F... |
| 85 | P085 | P079 | TALM: Dynamic Tree-Structured Multi-Agent Framework with Long-Term ... |
| 86 | P086 | P080 | The Hidden Strength of Disagreement: Unraveling the Consensus-Diver... |
| 87 | P087 | P081 | The Moderator Mechanism: A Novel Design in Distributed Multi-Agent ... |
| 88 | P088 | P082 | The Power of Stories: Narrative Priming in Networked Multi-Agent LL... |
| 89 | P089 | P083 | The Role of Social Learning and Collective Norm Formation in Foster... |
| 90 | P090 | excluded | Toward Scalable LLM-Based Multi-Agent Collaboration: A Dynamic Task... |
| 91 | P091 | P084 | Towards Engineering LLM-Enhanced Multi-agent Systems: A Critical Ex... |
| 92 | P092 | P085 | Towards higher quality and fewer hallucinations: A multi-agent coll... |
| 93 | P093 | excluded | Unicoon: Hypergraph-based Multi-Agent Simulation of Information Coc... |
| 94 | P094 | P086 | NeuralFSM: Adaptive Multi-Agent Coordination via Learning Finite-St... |
| 95 | P095 | P087 | Small Model as Master Orchestrator: Learning Unified Agent-Tool Orc... |
| 96 | P096 | P088 | Evolutionary Generation of Multi-Agent Systems |
| 97 | P097 | excluded | TheBotCompany: Self-Organizing Multi-agent Systems for Continuous S... |
| 98 | P098 | P089 | Experience as a Compass: Multi-agent RAG with Evolving Orchestratio... |
| 99 | P099 | P090 | Collaborative QA using Interacting LLMs. Impact of Network Structur... |
| 100 | P100 | P091 | When Identity Skews Debate: Anonymization for Bias-Reduced Multi-Ag... |
| 101 | P101 | P092 | Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate |
| 102 | P102 | P093 | Aegis: Automated Error Generation and Attribution for Multi-Agent S... |
| 103 | P103 | P094 | Metacognitive Self-Correction for Multi-Agent System via Prototype-... |
| 104 | P104 | P095 | Maestro: Learning to Collaborate via Conditional Listwise Policy Op... |
| 105 | P105 | P096 | MA-RAG: Multi-Agent Retrieval-Augmented Generation via Collaborativ... |
| 106 | P106 | P097 | Orchestrator: Active Inference for Multi-Agent Systems in Long-Hori... |
| 107 | P107 | P098 | Unlocking the Power of Multi-Agent LLM for Reasoning: From Lazy Age... |
| 108 | P108 | P099 | You Only Align Once: Propagating Cooperative Behaviors in Multi-Age... |
| 109 | P109 | P100 | Adaptive Collaboration with Humans: Metacognitive Policy Optimizati... |
| 110 | P110 | P101 | Who Gets the Reward&Who Gets the Blame? Evaluation-Aligned Training... |
| 111 | P111 | P102 | Strategic Tradeoffs Between Humans and AI in Multi-Agent Bargaining |
| 112 | P112 | P103 | The Cost of Consensus: Isolated Self-Correction Prevails Over Ungui... |
| 113 | P113 | P104 | AgentDropout: Dynamic Agent Elimination for Token-Efficient and Hig... |
| 114 | P114 | P105 | An Accountability-Based Architectural Tactic for Agent Cooperation ... |
| 115 | P115 | P106 | Beyond Single-Framework Architectures: A Systematic Evaluation and ... |
| 116 | P116 | P107 | Can an Individual Manipulate the Collective Decisions of Multi-Agents? |
| 117 | P117 | P108 | Designing Generative Multi-Agent Systems for Resilience |
| 118 | P118 | P109 | LEGOMem: Modular Procedural Memory for Multi-agent LLM Systems for ... |
| 119 | P119 | P110 | Symmetry-based authority allocation for enhanced multi-agent decisi... |
| 120 | P120 | P111 | The Trust Paradox in LLM-Based Multi-Agent Systems: When Collaborat... |
| 121 | P121 | P112 | Topology Linearization for Multi-Agent Systems Security: Mitigating... |
