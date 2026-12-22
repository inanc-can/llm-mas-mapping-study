# Recheck of 7 List-1 papers against IC1-IC4 and EC1-EC7 (22 December 2026)

Drafted by an AI assistant (Claude) as input for the author. **These are proposals, not decisions.**
The author excluded all seven in the Tier-2 screening of 22 December 2026 (six by title, MTTR-A by abstract).
Sources: abstracts, arXiv full-text HTML (targeted passages) and `../RQ4D_FULLTEXT_NOTES.md`.

| ID | Paper | Proposal | Confidence | Sub-category | Basis |
|---|---|---|---|---|---|
| T330 / R01 | StepFinder | Include | High | RQ4-d | Root-cause step attribution on multi-agent traces (Who&When). IC3 met under rule R3. Same type as P093 Aegis. |
| T236 / R05 | MAS-FIRE | Include | High | RQ4-a | 15 fault types, including inter-agent coordination faults, on MetaGPT, Table-Critic and CAMEL; compares architectures. Same type as P059. |
| T393 / R04 | Who&When Pro | Include | Medium-high | RQ4-d | 15 frameworks, single- and multi-agent (MetaGPT, MacNet, DyLAN, debate, Magentic-One, others). Responsible-agent accuracy is scored on multi-agent traces; the taxonomy has coordination failures. Multi-agent share of traces not stated in the text read. |
| T027 / R06 | AgentChaos | Include | Medium | RQ4-a | Four of five systems are multi-agent (AutoGen, MAD, MapCoder, EvoMAC). Faults are injected at the LLM API, not in the coordination. |
| T638 / R15 | PEAR | Include | Medium | RQ4-a (RQ4-c possible) | Attacks on planner-executor MAS and the effect of planner, executor and memory. Benchmark study, no new mechanism. |
| T030 / R08 | AgentFixer | Include, borderline | Low-medium | RQ4-d | CUGA has eight agents and the root-cause tools report affected agents, but most of the 15 detectors check single prompts or outputs, and only CUGA is tested. |
| T615 / R11 | MTTR-A | Exclude | Medium-high | - | IC1/IC3 not met: the experiment is one three-node LangGraph pipeline (retrieval, drift check, recovery) with simulated latencies. No LLM call or interacting agents found in the described nodes. Replaces the earlier proposal (Include RQ4-f). |

## Titles and author decisions

| ID | Full title | Title stage | Abstract stage |
|---|---|---|---|
| T330 | StepFinder: A Temporal Semantic Framework for Failure Attribution in Multi-Agent Systems | excluded | not reached |
| T236 | MAS-FIRE: Fault Injection and Reliability Evaluation for LLM-Based Multi-Agent Systems | excluded | not reached |
| T393 | Who&When Pro: Can LLMs Really Attribute Failures in AI Agents? | excluded | not reached |
| T027 | AgentChaos: Chaos Engineering for Agent Systems via Programmatic Fault Injection | excluded | not reached |
| T638 | PEAR: Planner-Executor Agent Robustness Benchmark | excluded | not reached |
| T030 | AgentFixer: From Failure Detection to Fix Recommendations in Agentic Systems | excluded | not reached |
| T615 | MTTR-A: Measuring Cognitive Recovery Latency in Multi-Agent Systems | included | excluded |

## Points for the author

1. **IC2 does not name RQ4 topics.** IC2 lists orchestration, state, routing, topologies, memory and delegation, not
   governance, observability, verification or failure recovery. Read literally, these papers and much of the RQ4 corpus
   would fail IC2. The proposals above read IC2 together with RQ4, as the corpus does.
2. **Precedents conflict for evaluation studies.** Included: P057, P059, P093, P107. Excluded: "When collaboration
   fails" (Scientific Reports 2026), as a benchmark/attack study rather than an orchestration proposal. PEAR is closest
   to this conflict.
3. **A related exclusion has a doubtful reason.** "Assessing and Enhancing the Robustness of LLM-Based Multi-Agent
   Systems Through Chaos Engineering" (CAIN 2025) is excluded under EC4 with the note "Single-Agent Generation",
   which does not fit its title. Including AgentChaos means rechecking it.

## Author decisions (22 December 2026)

| Decision | Papers |
|---|---|
| Include | T330 StepFinder, T236 MAS-FIRE, T638 PEAR |
| Exclude, after the author read the full text | T393 Who&When Pro, T027 AgentChaos, T030 AgentFixer, T615 MTTR-A |

The author differs from the AI proposal on Who&When Pro, AgentChaos and AgentFixer. The original screening decisions stay in
`author_screening_full.csv`, with these in the `recheck_decision` column.

| Excluded | Reason |
|---|---|
| T615 / R11 | IC1 not met: no interacting LLM agents in the experiment |
| T030 / R08 | IC2 not met: mostly checks single prompts and outputs |
| T027 / R06 | IC2 not met: faults hit the LLM API, not agent coordination |
| T393 / R04 | IC2 not met: covers agents in general, not specifically multi-agent systems |

The reasons were worded by the AI assistant and adopted by the author.
