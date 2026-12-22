# Full-text screening of 17 earlier exclusions: suggestions

Written by Claude (AI assistant) on 2026-12-22 for the author's decisions, revised the same day for rule R5.
**The suggestions are not screening decisions.** Decisions are in the `author_*` columns of
`fulltext_screening_17.csv`. This replaces the suggestions for R16-R28 in `rq4d_rescreen.csv`,
which is left unchanged.

## Author decisions so far (2026-12-22)

- **Include (7):** R16, R19, R20, R22, R24, R25, R26, with the suggested sub-categories and keywords. They are P135-P140
  (`scripts/add_recheck_studies.py`) and, for R19 MAStitch, P141 (`scripts/close_recheck.py`), added after its full text had been read.
- **Exclude (1):** R23 Mosaic (IC2), decided after the full text had been read by the AI assistant, which then suggested including it (RQ4-f: fault-injection
  experiment with 30 runs per condition; outcome-only checks miss failures that process metrics find). Reason (wording proposed by the AI assistant, accepted by
  the author): most metrics come from earlier work, one example system, artificial faults; about evaluating a system, not coordinating or governing it.
- **Exclude (2):** FlowSteer and IP Leakage Attacks, against the suggestion below; confirmed by the author after the
  independent AI review, which also suggested including them. Reasons (wording proposed by the AI assistant, accepted by the author):
  - FlowSteer: IC2 not met: the contribution is mainly a crafted user prompt. In the paper's own ablation most of the effect comes from the persuasive text, and the workflow hints alone do almost nothing. Differs from P134 (Prompt Infection), whose malicious prompt copies itself from agent to agent. (Author decision 2026-12-22, full-text stage.)
  - IP Leakage Attacks: IC2 not met: the paper is about stealing a developer's design (prompts, tools, topology), not about how the multi-agent system is coordinated or governed. Differs from P134 (Prompt Infection), where malicious instructions spread and change what the agents do. (Author decision 2026-12-22, full-text stage.)
- **Exclude (7), as suggested:** R17 (EC1), R18 (IC2), R21 (IC2), R27 (EC5), R28 (EC4), PrivAct (IC2), Shadows in the Code (EC1).
- **Open:** none. All 17 papers are decided.

The suggestions below are kept as written before these decisions. Data and paper were updated on 2026-12-22 (134 -> 140 studies).
The forecast of 143 below assumed all nine suggested includes.

## Rule R5: new contribution (decided by the author, 2026-12-22)

A paper must contribute something new about multi-agent systems. At least one of these is enough:

1. a new method or mechanism (to detect, attribute, defend or coordinate);
2. new evidence that helps explain how multi-agent systems behave;
3. a new way to measure, **if it leads to a conclusion**.

A tool that only combines known parts, or a measurement that leads to no conclusion, does not meet IC2. The rule asks
whether there is a contribution, not how large or how good it is. A new method presented as a tool still counts.

**To report in the paper:** the rule was set after screening. So far it has been applied only to these 17 papers,
not to the 134 included ones.

**Criteria used:** IC1-IC4 with IC2 as clarified on 2026-12-22, EC1-EC7, author rules R1-R5, and earlier
decisions on similar papers.

**What was read.** Main text of 15 papers, from text extracted from the PDFs. Figures were not viewed and some table
cells were lost in extraction. Appendices were mostly only searched for specific points, or not used. For rule R5,
R17, R18, R20, R24 and R26 were read in full (again); for the other papers with a full text, the passages on
contributions and findings were checked again. R19 and R23 could not be downloaded; they rest on their abstracts, and
for R19 also on its first pages read on 2026-12-10.

**Result:** 9 Include, 7 Exclude, 1 open until the full text is read.

| ID | Paper | Suggestion | Cell or criterion | New contribution (R5) | Alternative | Confidence |
|---|---|---|---|---|---|---|
| R16 | [Spectrum-Based Failure Attribution (FAMAS)](https://arxiv.org/abs/2509.13782) | Include | RQ4-d | yes | - | high |
| R17 | [Failure Localization in Multi-Agent Code Generation (FLKR)](https://doi.org/10.1609/aaai.v40i1.36993) | Exclude | EC1 | yes, but for code generation | Include RQ4-d | medium |
| R18 | [XAgen](https://arxiv.org/abs/2512.17896) | Exclude | IC2 | no | Include RQ4-f | medium |
| R19 | [MAStitch](https://doi.org/10.65109/bmjz4532) | Include | RQ4-c | yes (from the abstract) | - | medium |
| R20 | [Adaptive Coopetition (AdCo)](https://arxiv.org/abs/2510.18179) | Include | RQ3-c | yes | RQ3-d | medium |
| R21 | [Cooperative Resilience](https://arxiv.org/abs/2409.13187) | Exclude | IC2 | not about LLM multi-agent systems | EC3 | medium |
| R22 | [Don't Trust Your Upstream (TOMA)](https://arxiv.org/abs/2512.04129) | Include | RQ4-b | yes | - | high |
| R23 | [Mosaic](https://doi.org/10.1145/3772363.3798830) | Open: read first | IC2? | unclear | - | low |
| R24 | [OpenEvoShield](https://arxiv.org/abs/2607.19351) | Include | RQ4-b | yes | RQ4-c | medium |
| R25 | [Node Contribution Backpropagation (BPD)](https://arxiv.org/abs/2510.19420) | Include | RQ4-b | yes | RQ4-a | high |
| R26 | [When Agents Go Rogue (AcMAS)](https://arxiv.org/abs/2607.06807) | Include | RQ4-c | yes | - | medium |
| R27 | [GraphTracer](https://arxiv.org/abs/2510.10581) | Exclude | EC5 | not assessed | - | high |
| R28 | [DART](https://arxiv.org/abs/2605.23311) | Exclude | EC4 | yes, but single agent | - | high |
| FLOW | [FlowSteer](https://arxiv.org/abs/2605.11514) | Include | RQ4-b | yes | RQ4-c | high |
| IPL | [IP Leakage Attacks (MASLEAK)](https://arxiv.org/abs/2505.12442) | Include | RQ4-c | yes | RQ4-b | medium |
| PRIV | [PrivAct](https://arxiv.org/abs/2602.13840) | Exclude | IC2 | yes, but in the models | - | medium |
| SHAD | [Shadows in the Code (IMBIA)](https://arxiv.org/abs/2511.18467) | Exclude | EC1 | yes, but for software development | IC2 | medium |

## If all nine includes were accepted

134 -> 143 papers: RQ1 25, RQ2 26, RQ3 52, RQ4 40. RQ4 stays second. RQ4 cells: a 7, b 11, c 7, d 6, e 5, f 4.

**Bias to report.** Eight of the nine would go to RQ4. These 17 were re-checked because they relate to RQ4 or to the
IC2 clarification; earlier exclusions on RQ1-RQ3 topics did not get the same second look. The RQ4 share would
therefore grow partly because of where we looked, and the paper has to say so.

## Per paper

### R16 Spectrum-Based Failure Attribution (FAMAS): Include, RQ4-d (high)

- **Read:** main text (arXiv v1, not the 2026 ACM version)
- **What it does:** Replays a failed task 20 times, turns the logs into agent-action-state triples, and ranks which action most likely caused the failure. Tested on Who&When (184 failure logs, 127 systems): 57.6% agent-level and 29.4% action-level accuracy.
- **What is new (R5):** yes. New method: first spectrum-based attribution for multi-agent systems, with its own ranking formula. Conclusion: beats 12 baselines.
- **Why:** The whole paper is about finding the agent and action behind a multi-agent failure. Same type as P121, P123 and P124. The attribution tool is not an LLM coordinator, but rule R3 applies IC3 to the analysed system.
- **Weak point / counter-argument:** One benchmark; about 105 minutes per failure; needs the system to be re-run.
- **Changed from the earlier suggestion:** no

### R17 Failure Localization in Multi-Agent Code Generation (FLKR): Exclude, EC1 (medium)

- **Read:** full main text (PDF supplied by the author, 2026-12-22)
- **What it does:** Finds the agent responsible for a failure in multi-agent code generation by comparing each agent's work with a library of known coding strategies. 78% top-1 accuracy against 35% for the best baseline; 76% on 70 other software tasks.
- **What is new (R5):** yes, but for code generation. New method and a new benchmark. The method compares agents with known coding strategies, so the novelty is tied to code generation.
- **Why:** Problem, strategy library, encoder (CodeBERT), benchmark and generalisation test are all about code. Under the SE-origin rule the contribution cannot be separated from software development.
- **Weak point / counter-argument:** Counter-argument: with the coding knowledge removed it still reaches 57%, above the 35% baseline, so part of the method may be general. The authors do not test that outside code.
- **Changed from the earlier suggestion:** yes (was open, leaning EC1)

### R18 XAgen: Exclude, IC2 (medium)

- **Read:** main text and appendix A, read twice
- **What it does:** Shows a CrewAI workflow as a live flowchart, lets people give feedback, and uses an LLM judge to flag the failing step. Based on 12 interviews; tested with 8 users.
- **What is new (R5):** no. Flowchart of logs, feedback fields and an LLM judge are known parts put into one interface. The interviews show what users want from debugging tools, not something new about multi-agent systems. The only results are ratings by 8 users.
- **Why:** Fails rule R5: a useful tool, but no new method, evidence or measurement about multi-agent systems.
- **Weak point / counter-argument:** Counter-argument: the authors claim design guidelines from 12 interviews as a contribution, and support for non-experts is less common in existing tools.
- **Changed from the earlier suggestion:** yes (was Include RQ4-f), because of rule R5

### R19 MAStitch: Include, RQ4-c (medium)

- **Read:** abstract now; first pages on 2026-12-10 (site not responding now)
- **What it does:** A local and a global LLM analyser agent read execution logs and detect threats across agents, without training. Six applications on two platforms; F1 0.9, false positive rate 0.078.
- **What is new (R5):** yes (from the abstract). New detection method: local and global analyser agents, no training, measured detection quality.
- **Why:** Detects threats in the multi-agent system itself, including cross-agent failures, and is not tied to the graph.
- **Weak point / counter-argument:** Full text not re-read in this pass, so confidence is lowered from high.
- **Changed from the earlier suggestion:** confidence only

### R20 Adaptive Coopetition (AdCo): Include, RQ3-c (medium)

- **Read:** main text, read twice; appendix searched for specific points
- **What it does:** In each round every agent decides whether to merge a peer's reasoning or ask a peer for criticism, using a bandit rule fed by a rough verifier; a majority vote gives the answer. 54% against 37-44% for baselines on DeepMath.
- **What is new (R5):** yes. New coordination mechanism: agents choose between collaborating and competing in each round. Conclusion: better than always doing one of them.
- **Why:** The contribution is a policy that controls how agents interact. The bandit does not trigger EC3: IC3 allows such techniques inside LLM agents, and P043 (bandit routing) and P068 (RL-controlled debate) are in. Mathematics is the test bed, not the contribution. Workshop paper: rule R2.
- **Weak point / counter-argument:** Mathematics only; a simpler rule comes close in the ablation (54.1% against 55.7%).
- **Changed from the earlier suggestion:** cell set, confidence up

### R21 Cooperative Resilience: Exclude, IC2 (medium)

- **Read:** main text
- **What it does:** Defines a resilience score for any group of humans or machines and tries it in the Melting Pot apple-harvest game, once with PPO agents and once with GPT-4 agents.
- **What is new (R5):** not about LLM multi-agent systems. A new score, but for cooperative AI in general. The LLM result is a small demonstration of the score, not a conclusion about LLM multi-agent systems.
- **Why:** The contribution is a general metric for cooperative AI, not something about LLM multi-agent systems. The agents exchange no messages in the described setup. EC3 fits less well, because the GPT-4 agents do decide for themselves; it would match how Hypothetical Minds was excluded.
- **Weak point / counter-argument:** Counter-argument: RQ3-f already contains studies of LLM agents in social dilemmas, and the score itself is new.
- **Changed from the earlier suggestion:** criterion (was IC3/EC3)

### R22 Don't Trust Your Upstream (TOMA): Include, RQ4-b (high)

- **Read:** main text
- **What it does:** Attack that first infers the hidden agent topology, then plans a path from an exposed agent to a privileged one. 40-78% success on three frameworks and five topologies; a topology-trust defence blocks 94.8%.
- **What is new (R5):** yes. New attack and new evidence: hiding the topology does not protect a system, and agents without outside access can still be reached.
- **Why:** The communication graph is the security object, which is the RQ4-b definition. Same class as P051 and P057.
- **Weak point / counter-argument:** The defence is a prototype tested on one framework and one model.
- **Changed from the earlier suggestion:** confidence up

### R23 Mosaic: Open: read first, IC2? (low)

- **Read:** abstract only (ACM site blocks automated access)
- **What it does:** Evaluation taxonomy for multi-agent systems at component, integration and end-to-end level, from a study with industrial developers; shown on one example system.
- **What is new (R5):** unclear. The abstract describes an evaluation taxonomy shown on one example. If the full text reaches no conclusion beyond that, it fails this rule.
- **Why:** Leaning Exclude: the abstract describes a taxonomy shown on one example system, which would fail rule R5 if no further conclusion follows. IC2 names observability, so the topic itself fits; only the full text can settle whether there is a contribution.
- **Weak point / counter-argument:** EC5 cannot stay as the only reason either: rule R1 judges content, not format.
- **Changed from the earlier suggestion:** leaning Exclude (was open)

### R24 OpenEvoShield: Include, RQ4-b (medium)

- **Read:** main text, read twice; appendix searched for specific points
- **What it does:** Detector that keeps learning while attacks and normal behaviour both change. Scores nodes, subgraphs and the whole communication graph over 100 rounds; finds 61.8% of unseen attacks.
- **What is new (R5):** yes. New problem definition (attacks and normal behaviour both change) and a new detector. Conclusion: static defences lose most of their protection over time.
- **Why:** Protects the multi-agent system by finding anomalies on the communication graph. RQ4-b matches P119 (INFA-Guard, its main baseline) and P127.
- **Weak point / counter-argument:** The online update rule uses the true labels, which a deployed system would not have. Several baseline numbers are copied from the INFA-Guard paper.
- **Changed from the earlier suggestion:** cell (was RQ4-c)

### R25 Node Contribution Backpropagation (BPD): Include, RQ4-b (high)

- **Read:** main text; appendix searched for specific points
- **What it does:** Models agent messages as a signed graph, traces each agent's influence back from the final answer, and removes messages from agents that stand out. Over 90% average detection; about 10% extra time.
- **What is new (R5):** yes. New method: tracing each agent's influence backwards through the message graph.
- **Why:** Defence built on the interaction graph, in the same line as P036 (G-Safeguard), its main baseline. RQ4-a is possible because the goal is resilience to malicious agents.
- **Weak point / counter-argument:** Small systems (5-7 agents in the main tests); the threshold was tuned by hand.
- **Changed from the earlier suggestion:** cell (was RQ4-a)

### R26 When Agents Go Rogue (AcMAS): Include, RQ4-c (medium)

- **Read:** main text, read twice; appendix searched for specific points
- **What it does:** Reads each agent's internal activations to spot compromised agents and steers them back instead of removing them. F1 0.94 synchronous, 0.93 asynchronous; 8-80 agents.
- **What is new (R5):** yes. New method: detection from internal activations plus repair instead of removal. Conclusion: graph-based defences fail when agents run asynchronously.
- **Why:** Rule R5 is clearly met. The problem, attacks and tests are multi-agent: spread between agents, asynchronous execution, and keeping the team working. Not tied to the graph, so RQ4-c.
- **Weak point / counter-argument:** Closest call among the includes. Detection looks at one agent at a time and works on the model's activations, so IC2 ('not the underlying model') could be used against it.
- **Changed from the earlier suggestion:** confidence down

### R27 GraphTracer: Exclude, EC5 (high)

- **Read:** main text of v1; v2 is the withdrawal notice
- **What it does:** Traces failures through a graph of which output used which earlier output.
- **What is new (R5):** not assessed. Withdrawn, so its results cannot be used.
- **Why:** Withdrawn by its authors on 22 Dec 2025 for a fundamental error in the method; rule R4 makes that EC5. The recorded reason EC1 is wrong on content: it is tested on MetaGPT, AutoGen and AFlow with code, maths and general tasks.
- **Weak point / counter-argument:** Without the withdrawal it would have been RQ4-d.
- **Changed from the earlier suggestion:** no

### R28 DART: Exclude, EC4 (high)

- **Read:** main text; appendix searched for specific points
- **What it does:** Decides when a failed subtask of a tool-using agent can be rolled back without breaking later work.
- **What is new (R5):** yes, but single agent. New recovery criterion for one tool agent.
- **Why:** One tool agent under a state machine. The 'instances' are subtasks, not agents, and a search of the appendix found no multi-agent setup.
- **Changed from the earlier suggestion:** no

### FLOW FlowSteer: Include, RQ4-b (high)

- **Read:** main text
- **What it does:** A single user prompt biases how the planner splits the task, assigns roles and links agents. Raises malicious success by up to 55% over naive prompting; the input-side defence FlowGuard lowers it by up to 34%.
- **What is new (R5):** yes. New attack on workflow planning and new evidence: where a bad signal enters the workflow decides whether it spreads.
- **Why:** The target is how the multi-agent workflow is formed: roles, dependencies and routing. That meets the clarified IC2 directly, so the recorded reason no longer holds.
- **Weak point / counter-argument:** Finding the weak points uses internal traces; results differ between models.
- **Changed from the earlier suggestion:** new

### IPL IP Leakage Attacks (MASLEAK): Include, RQ4-c (medium)

- **Read:** main text
- **What it does:** A worm-like query passes from agent to agent and brings back prompts, tools, number of agents and topology. Tested on 810 synthetic systems plus CrewAI and Coze; about 87% for prompts and 92% for architecture.
- **What is new (R5):** yes. New attack and new evidence: a black-box system can be made to reveal its agents, prompts and topology.
- **Why:** The multi-agent system is the victim, and the attack works only by passing between agents. Nearest match is P134 (Prompt Infection, RQ4-c). Different from GAMA, where the threat was the cloud model.
- **Weak point / counter-argument:** Counter-argument: what is stolen is developers' property, so it can be read as confidentiality rather than governance.
- **Changed from the earlier suggestion:** new

### PRIV PrivAct: Exclude, IC2 (medium)

- **Read:** main text; appendix searched for specific points
- **What it does:** Fine-tunes a verifier and a refiner in a generator-verifier-refiner chain so that the final reply does not reveal private information.
- **What is new (R5):** yes, but in the models. New training method; the novelty is in the fine-tuned models.
- **Why:** The contribution is privacy behaviour trained into the models. The leak is in the final message to an outside person, not between agents, and the authors say they focus on fine-tuning rather than on workflow or agent design.
- **Weak point / counter-argument:** Counter-argument: rewards are passed back along the agent chain, and it is tested on several topologies.
- **Changed from the earlier suggestion:** new

### SHAD Shadows in the Code (IMBIA): Exclude, EC1 (medium)

- **Read:** main text
- **What it does:** Makes ChatDev, MetaGPT and AgentVerse produce software with hidden malware, and tests a prompt-based defence.
- **What is new (R5):** yes, but for software development. New attack and findings by development phase; tied to software development.
- **Why:** Attack, malware types, metrics and findings (design, coding or testing phase) all concern software development, so it fails the SE-origin rule. The recorded IC2 reason is weak now that IC2 names security.
- **Weak point / counter-argument:** Counter-argument: P033 is also about software engineering and is in; one finding (broadcasting the user task raises risk) is general.
- **Changed from the earlier suggestion:** new
