# Check of the 134 earlier included papers against rule R5 (2026-12-22)

**Author decisions so far:** all seven "lean exclude" papers (P016, P033, P044, P047, P052, P067, P077) excluded under IC2 on 2026-12-22, after
the author read their full texts; the corpus went from 140 to 133. P028 excluded under IC3 on the same day (no LLM coordinates the system), 133 to 132.
The 8 papers to discuss and P046 (EC3 question) stay included. All 17 flagged papers are decided.

Suggestions by an AI assistant (Claude), as written before these decisions. Decide in `r5_check_134.csv`
(columns `author_decision`, `author_reason`), which also gives a one-line reason for every paper.

**Rule R5:** a paper must add a new method or mechanism, new evidence on how multi-agent systems behave, or a new measurement that
leads to a conclusion. Known parts combined in one tool are not enough. The rule asks whether there is a contribution, not how large it is.

| Result | Papers |
|---|---|
| Keep | 117 |
| Lean exclude | 7 |
| Discuss (could go either way) | 8 |
| R5 met, but another criterion is in doubt | 2 |

## How far this check can be trusted

- Most papers were judged from the **abstract**. For 8 papers, parts of the full text were read, and P016 was read in full (text supplied by the author). For P085 and P110 no abstract was
  available, only the keywords in the keywording log.
- Five of the seven "lean exclude" papers (P044, P047, P052, P067, P077) were judged from abstracts because no open full text was found. **Read their full text before excluding them.**
- One AI reader, no second opinion. The abstracts state what authors claim, so a "keep" means a contribution is claimed, not proven.
- The rule was set after screening. If it is applied, it must be applied to all papers and reported as a change made afterwards.

## Lean exclude (7)

| Paper | Cell | Why | Argument against | Confidence | Read |
|---|---|---|---|---|---|
| **P016** [APOLLO: An Open Platform for LLM-Based Multi-agent Interaction Research](https://doi.org/10.1007/978-3-031-97177-8_10) | RQ3-e | A demonstration paper for a configurable research platform. Agents answer in fixed turns until they agree or reach a turn limit; retrieval, toxicity detection and model hosting are existing components. No evaluation, and both use cases are hypothetical. | The optional turn summaries could reduce context, but the paper does not present or test them as a new mechanism. | high | full text |
| **P033** [Facilitating Trustworthy Human-Agent Collaboration in LLM-based Multi-Agent System oriented Software Engineering](https://doi.org/10.1145/3696630.3728717) | RQ4-f | Uses the known RACI responsibility matrix for humans and agents. No evaluation, and one agent in the example is hypothetical. Also written for software engineering, so EC1 could apply. | First use of RACI for multi-agent systems, with three added rules. | high | parts of the full text |
| **P044** [Large Model-Driven Multi-Agent Task Orchestration and Collaboration System for Complex Tasks](https://doi.org/10.1109/IC2ECT66838.2025.11291040) | RQ1-a | A generic pattern: split the task, assign agents, use feedback. The abstract names no new mechanism and no results. | The full text may describe a specific mechanism. | medium | abstract |
| **P047** [LLM-Guided Multi-Agent Collaboration for Complex Task Automation](https://doi.org/10.1109/ICERECT65215.2025.11377466) | RQ1-a | A generic pattern: one LLM supervises several agents. The abstract names no new mechanism and gives no figures. | It reports better efficiency than earlier systems; the full text may support this. | medium | abstract |
| **P052** [Mediators: An Interactive Human-AI Negotiation System for Collective Decision-Making with Multi-Agent Learning](https://doi.org/10.1145/3772363.3798903) | RQ3-e | An interactive system that joins reinforcement learning, LLM dialogue, retrieval and a physical table. Presented as a platform, with no finding in the abstract. Strategies come from reinforcement learning, so EC3 could also apply. | The combination of trained strategies and spoken negotiation is unusual. | medium | abstract |
| **P067** [Revolutionizing Multi-agent Systems: The Role of Agentic RAG in Dynamic Data Ingestion and Real-Time Reasoning](https://doi.org/10.1007/978-3-031-94940-1_13) | RQ2-a | Combines existing agent types (ReAct, LLMCompiler, Chain-of-Abstraction) with retrieval. No new coordination between agents is described. | You kept it after reading the full text earlier, and it claims gains over standard retrieval. | medium | abstract |
| **P077** [Synergetic Adaptive Orchestration and Governance: A Unified Framework for Production-Grade Multi-Agent Systems](https://doi.org/10.1109/SoutheastCon63549.2026.11476668) | RQ4-e | Joins known parts (free-energy optimisation, decentralised identifiers, credentials, a gateway) in one framework. The abstract reports no evaluation. | The multi-perspective risk score may be new. | medium | abstract |

## Discuss (8)

| Paper | Cell | Why | Argument against | Confidence | Read |
|---|---|---|---|---|---|
| **P004** [A Large Language Model-Enabled Framework for Simulating Multi-Agent Cooperative Game](https://doi.org/10.1109/BigData66926.2025.11401542) | RQ3-f | Simulation framework using known learning rules. The result, that cooperation emerges and stabilises, may only confirm what these rules are known to do. | It is evidence about cooperation, which R5 accepts. | low | abstract |
| **P005** [A Large Language Model-Enabled Multi-Agent Collaboration Method for Complex Task Solving](https://doi.org/10.1109/ISCTIS70043.2026.11572301) | RQ1-a | Role hierarchy, compressed messages and feedback routing: mostly familiar parts, but with measured gains. | A compressed reasoning-state exchange could count as a mechanism. It is also the RQ1 example in the classification table. | low | abstract |
| **P007** [A Trustworthy Agentic Multi-LLM Network: Challenges, Solutions, and a Use Case](https://doi.org/10.1109/MWC.2026.3666842) | RQ4-e | Blockchain voting on LLM answers, built for wireless networks. The combination is claimed as a first. EC1 may be the bigger question. | It is the RQ4 example in the classification table; the voting step is independent of networks. | low | parts of the full text |
| **P023** [Controlled Benchmarking of Memory Topologies in LLM-Based Multi-Agent Systems: Quality, Efficiency, and Privacy Trade-Offs](https://doi.org/10.1109/USBEREIT70063.2026.11580460) | RQ2-b | A benchmark of four memory layouts. The abstract describes the protocol but states no conclusion; R5 needs one. | The full text probably reports which layout wins. | medium | abstract |
| **P048** [LLM-Powered Multi-Agent Systems: A Technical Framework for Collaborative Intelligence Through Optimized Knowledge Retrieval and Communication](https://doi.org/10.1109/AIRC64931.2025.11077480) | RQ2-d | General framework with large claimed gains; the abstract does not say what the new retrieval mechanism is. | The full text may define it. | low | abstract |
| **P055** [Modular Task Decomposition and Dynamic Collaboration in Multi-Agent Systems Driven by Large Language Models](https://doi.org/10.1109/ISPDS67367.2025.11390999) | RQ1-a | Task splitting, routing and a consistency constraint, largely assembled from cited techniques. The data set (web search) does not fit the measured task success well. | It states a method and beats five baselines, and R5 does not judge quality. | low | parts of the full text |
| **P070** [SALLMA: A Software Architecture for LLM-Based Multi-Agent Systems](https://doi.org/10.1109/SATrends66715.2025.00006) | RQ1-c | Applies a known software pattern to multi-agent systems. The authors call their evidence anecdotal. If kept, its research type should be Solution Proposal, not Validation. | A named two-layer architecture that later work (P105) builds on. | low | parts of the full text |
| **P084** [Towards Engineering LLM-Enhanced Multi-agent Systems: A Critical Examination of Roles](https://doi.org/10.1007/978-3-032-18011-7_12) | RQ1-c | Compares the role concept in older and LLM-based systems and proposes a role model without evaluating it. Partly a survey (EC6). | The gap analysis is a finding about how these systems are engineered. | low | parts of the full text |

## Another criterion is in doubt (2)

| Paper | Cell | Why | Argument against | Confidence | Read |
|---|---|---|---|---|---|
| **P028** [Decentralized adaptive task allocation for dynamic multi-agent systems](https://doi.org/10.1038/s41598-025-21709-9) | RQ3-b | R5 is met, but coordination is done by a classical algorithm; LLMs only execute the tasks. The authors say the design is 'not tailored to LLMs per se'. EC3 seems to apply. | You included it as a task-allocation mechanism for LLM workloads. | medium | parts of the full text |
| **P046** [LLM-Driven Social Influence for Cooperative Behavior in Multi-Agent Systems](https://doi.org/10.1109/ACCESS.2025.3548451) | RQ3-f | R5 is met, but the agents follow a game-theoretic model and the LLM only writes the influencing messages. EC3 may apply; needs the full text. | The LLM influence is the main idea of the paper. | low | abstract |

## What would change if all seven were excluded

- 140 -> 133 papers: RQ1 23, RQ2 25, RQ3 50, RQ4 35. The order of the facets stays the same.
- All seven are Solution Proposals; only three of the ten would remain. Validation Research would rise from 90% to 95%.
- RQ1-a, RQ3-e and RQ4-f would fall to 3 papers each, so the sentence "no cell holds fewer than four papers" would no longer hold.
- **Risk:** in this corpus the rule works almost like a rule against papers without an evaluation. A mapping study normally keeps Solution
  Proposals as a research type of their own, so a reviewer may ask why they were removed.
