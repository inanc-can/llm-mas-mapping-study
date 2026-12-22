# Full-text screening of 17 earlier exclusions: suggestions

Written by Claude (AI assistant) on 2026-12-22 for the author's decisions. **Nothing here is a screening
decision.** Record decisions in the `author_*` columns of `fulltext_screening_17.csv`; they are empty.
This replaces the suggestions for R16-R28 in `rq4d_rescreen.csv`, which is left unchanged.

**Criteria used:** IC1-IC4 with IC2 as clarified on 2026-12-22, EC1-EC7, author rules R1-R4, and earlier
decisions on similar papers.

**What was read.** Main text of 14 papers, from text extracted from the PDFs. Figures were not viewed and some table
cells were lost in extraction. Appendices were only searched for specific points, or not used. R17, R19 and R23 could not
be downloaded; they rest on their abstracts, and for R19 also on its first pages read on 2026-12-10.

**Result:** 10 Include, 5 Exclude, 2 open until the full text is read.

| ID | Paper | Suggestion | Cell or criterion | Alternative | Confidence |
|---|---|---|---|---|---|
| R16 | [Spectrum-Based Failure Attribution (FAMAS)](https://arxiv.org/abs/2509.13782) | Include | RQ4-d | - | high |
| R17 | [Failure Localization in Multi-Agent Code Generation (FLKR)](https://doi.org/10.1609/aaai.v40i1.36993) | Open: read first | EC1? | - | low |
| R18 | [XAgen](https://arxiv.org/abs/2512.17896) | Include | RQ4-f | - | medium |
| R19 | [MAStitch](https://doi.org/10.65109/bmjz4532) | Include | RQ4-c | - | medium |
| R20 | [Adaptive Coopetition (AdCo)](https://arxiv.org/abs/2510.18179) | Include | RQ3-c | RQ3-d | medium |
| R21 | [Cooperative Resilience](https://arxiv.org/abs/2409.13187) | Exclude | IC2 | EC3 | medium |
| R22 | [Don't Trust Your Upstream (TOMA)](https://arxiv.org/abs/2512.04129) | Include | RQ4-b | - | high |
| R23 | [Mosaic](https://doi.org/10.1145/3772363.3798830) | Open: read first | IC2? | - | low |
| R24 | [OpenEvoShield](https://arxiv.org/abs/2607.19351) | Include | RQ4-b | RQ4-c | medium |
| R25 | [Node Contribution Backpropagation (BPD)](https://arxiv.org/abs/2510.19420) | Include | RQ4-b | RQ4-a | high |
| R26 | [When Agents Go Rogue (AcMAS)](https://arxiv.org/abs/2607.06807) | Include | RQ4-c | - | medium |
| R27 | [GraphTracer](https://arxiv.org/abs/2510.10581) | Exclude | EC5 | - | high |
| R28 | [DART](https://arxiv.org/abs/2605.23311) | Exclude | EC4 | - | high |
| FLOW | [FlowSteer](https://arxiv.org/abs/2605.11514) | Include | RQ4-b | RQ4-c | high |
| IPL | [IP Leakage Attacks (MASLEAK)](https://arxiv.org/abs/2505.12442) | Include | RQ4-c | RQ4-b | medium |
| PRIV | [PrivAct](https://arxiv.org/abs/2602.13840) | Exclude | IC2 | - | medium |
| SHAD | [Shadows in the Code (IMBIA)](https://arxiv.org/abs/2511.18467) | Exclude | EC1 | IC2 | medium |

## If all ten includes were accepted

134 -> 144 papers: RQ1 25, RQ2 26, RQ3 52, RQ4 41. RQ4 stays second. RQ4 cells: a 7, b 11, c 7, d 6, e 5, f 5.

**Bias to report.** Nine of the ten would go to RQ4. These 17 were re-checked because they relate to RQ4 or to the
IC2 clarification; earlier exclusions on RQ1-RQ3 topics did not get the same second look. The RQ4 share would
therefore grow partly because of where we looked, and the paper has to say so.

## Per paper

### R16 Spectrum-Based Failure Attribution (FAMAS): Include, RQ4-d (high)

- **Read:** main text (arXiv v1, not the 2026 ACM version)
- **What it does:** Replays a failed task 20 times, turns the logs into agent-action-state triples, and ranks which action most likely caused the failure. Tested on Who&When (184 failure logs, 127 systems): 57.6% agent-level and 29.4% action-level accuracy.
- **Why:** The whole paper is about finding the agent and action behind a multi-agent failure. Same type as P121, P123 and P124. The attribution tool is not an LLM coordinator, but rule R3 applies IC3 to the analysed system.
- **Weak point / counter-argument:** One benchmark; about 105 minutes per failure; needs the system to be re-run.
- **Changed from the earlier suggestion:** no

### R17 Failure Localization in Multi-Agent Code Generation (FLKR): Open: read first, EC1? (low)

- **Read:** abstract only (AAAI site has a bot check)
- **What it does:** Self-supervised localisation of the failing agent in multi-agent code generation, with a code-only benchmark (COFL).
- **Why:** Leaning Exclude EC1: method, benchmark and claimed generalisation all seem to be about code generation. Under the SE-origin rule it stays in only if the localisation method can be separated from code.
- **Weak point / counter-argument:** Cannot be settled from the abstract.
- **Changed from the earlier suggestion:** no

### R18 XAgen: Include, RQ4-f (medium)

- **Read:** main text
- **What it does:** Shows a CrewAI workflow as a live flowchart, lets people give feedback, and uses an LLM judge to flag the failing step. Based on 12 interviews; tested with 8 users.
- **Why:** A tool for people to observe and correct a multi-agent workflow, which is the RQ4-f definition. Extended abstract, but rule R1 judges content, not format.
- **Weak point / counter-argument:** Eight users from one organisation, self-reported ratings, linear workflows only, one framework.
- **Changed from the earlier suggestion:** no

### R19 MAStitch: Include, RQ4-c (medium)

- **Read:** abstract now; first pages on 2026-12-10 (site not responding now)
- **What it does:** A local and a global LLM analyser agent read execution logs and detect threats across agents, without training. Six applications on two platforms; F1 0.9, false positive rate 0.078.
- **Why:** Detects threats in the multi-agent system itself, including cross-agent failures, and is not tied to the graph.
- **Weak point / counter-argument:** Full text not re-read in this pass, so confidence is lowered from high.
- **Changed from the earlier suggestion:** confidence only

### R20 Adaptive Coopetition (AdCo): Include, RQ3-c (medium)

- **Read:** main text; appendix searched for specific points
- **What it does:** In each round every agent decides whether to merge a peer's reasoning or ask a peer for criticism, using a bandit rule fed by a rough verifier; a majority vote gives the answer. 54% against 37-44% for baselines on DeepMath.
- **Why:** The contribution is a policy that controls how agents interact. The bandit does not trigger EC3: IC3 allows such techniques inside LLM agents, and P043 (bandit routing) and P068 (RL-controlled debate) are in. Mathematics is the test bed, not the contribution. Workshop paper: rule R2.
- **Weak point / counter-argument:** Mathematics only; a simpler rule comes close in the ablation (54.1% against 55.7%).
- **Changed from the earlier suggestion:** cell set, confidence up

### R21 Cooperative Resilience: Exclude, IC2 (medium)

- **Read:** main text
- **What it does:** Defines a resilience score for any group of humans or machines and tries it in the Melting Pot apple-harvest game, once with PPO agents and once with GPT-4 agents.
- **Why:** The contribution is a general metric for cooperative AI, not something about LLM multi-agent systems. The agents exchange no messages in the described setup. EC3 fits less well, because the GPT-4 agents do decide for themselves; it would match how Hypothetical Minds was excluded.
- **Weak point / counter-argument:** Counter-argument: RQ3-f already contains studies of LLM agents in social dilemmas.
- **Changed from the earlier suggestion:** criterion (was IC3/EC3)

### R22 Don't Trust Your Upstream (TOMA): Include, RQ4-b (high)

- **Read:** main text
- **What it does:** Attack that first infers the hidden agent topology, then plans a path from an exposed agent to a privileged one. 40-78% success on three frameworks and five topologies; a topology-trust defence blocks 94.8%.
- **Why:** The communication graph is the security object, which is the RQ4-b definition. Same class as P051 and P057.
- **Weak point / counter-argument:** The defence is a prototype tested on one framework and one model.
- **Changed from the earlier suggestion:** confidence up

### R23 Mosaic: Open: read first, IC2? (low)

- **Read:** abstract only (ACM site blocks automated access)
- **What it does:** Evaluation taxonomy for multi-agent systems at component, integration and end-to-end level, from a study with industrial developers; shown on one example system.
- **Why:** I previously said to move this to IC2. The clarified IC2 now names observability, and the abstract says the process metrics make failures easier to observe, so that is no longer safe. P061 (an observability platform) is in. It depends on whether the paper gives a usable method or only a taxonomy.
- **Weak point / counter-argument:** EC5 cannot stay as the only reason either: rule R1 judges content, not format.
- **Changed from the earlier suggestion:** yes (was Exclude IC2)

### R24 OpenEvoShield: Include, RQ4-b (medium)

- **Read:** main text; appendix searched for specific points
- **What it does:** Detector that keeps learning while attacks and normal behaviour both change. Scores nodes, subgraphs and the whole communication graph over 100 rounds; finds 61.8% of unseen attacks.
- **Why:** Protects the multi-agent system by finding anomalies on the communication graph. RQ4-b matches P119 (INFA-Guard, its main baseline) and P127.
- **Weak point / counter-argument:** The online update rule uses the true labels, which a deployed system would not have. Several baseline numbers are copied from the INFA-Guard paper.
- **Changed from the earlier suggestion:** cell (was RQ4-c)

### R25 Node Contribution Backpropagation (BPD): Include, RQ4-b (high)

- **Read:** main text; appendix searched for specific points
- **What it does:** Models agent messages as a signed graph, traces each agent's influence back from the final answer, and removes messages from agents that stand out. Over 90% average detection; about 10% extra time.
- **Why:** Defence built on the interaction graph, in the same line as P036 (G-Safeguard), its main baseline. RQ4-a is possible because the goal is resilience to malicious agents.
- **Weak point / counter-argument:** Small systems (5-7 agents in the main tests); the threshold was tuned by hand.
- **Changed from the earlier suggestion:** cell (was RQ4-a)

### R26 When Agents Go Rogue (AcMAS): Include, RQ4-c (medium)

- **Read:** main text; appendix searched for specific points
- **What it does:** Reads each agent's internal activations to spot compromised agents and steers them back instead of removing them. F1 0.94 synchronous, 0.93 asynchronous; 8-80 agents.
- **Why:** The problem, attacks and tests are multi-agent: spread between agents, asynchronous execution, and keeping the team working. Not tied to the graph, so RQ4-c.
- **Weak point / counter-argument:** Closest call among the includes. Detection looks at one agent at a time and works on the model's activations, so IC2 ('not the underlying model') could be used against it.
- **Changed from the earlier suggestion:** confidence down

### R27 GraphTracer: Exclude, EC5 (high)

- **Read:** main text of v1; v2 is the withdrawal notice
- **What it does:** Traces failures through a graph of which output used which earlier output.
- **Why:** Withdrawn by its authors on 22 Dec 2025 for a fundamental error in the method; rule R4 makes that EC5. The recorded reason EC1 is wrong on content: it is tested on MetaGPT, AutoGen and AFlow with code, maths and general tasks.
- **Weak point / counter-argument:** Without the withdrawal it would have been RQ4-d.
- **Changed from the earlier suggestion:** no

### R28 DART: Exclude, EC4 (high)

- **Read:** main text; appendix searched for specific points
- **What it does:** Decides when a failed subtask of a tool-using agent can be rolled back without breaking later work.
- **Why:** One tool agent under a state machine. The 'instances' are subtasks, not agents, and a search of the appendix found no multi-agent setup.
- **Changed from the earlier suggestion:** no

### FLOW FlowSteer: Include, RQ4-b (high)

- **Read:** main text
- **What it does:** A single user prompt biases how the planner splits the task, assigns roles and links agents. Raises malicious success by up to 55% over naive prompting; the input-side defence FlowGuard lowers it by up to 34%.
- **Why:** The target is how the multi-agent workflow is formed: roles, dependencies and routing. That meets the clarified IC2 directly, so the recorded reason no longer holds.
- **Weak point / counter-argument:** Finding the weak points uses internal traces; results differ between models.
- **Changed from the earlier suggestion:** new

### IPL IP Leakage Attacks (MASLEAK): Include, RQ4-c (medium)

- **Read:** main text
- **What it does:** A worm-like query passes from agent to agent and brings back prompts, tools, number of agents and topology. Tested on 810 synthetic systems plus CrewAI and Coze; about 87% for prompts and 92% for architecture.
- **Why:** The multi-agent system is the victim, and the attack works only by passing between agents. Nearest match is P134 (Prompt Infection, RQ4-c). Different from GAMA, where the threat was the cloud model.
- **Weak point / counter-argument:** Counter-argument: what is stolen is developers' property, so it can be read as confidentiality rather than governance.
- **Changed from the earlier suggestion:** new

### PRIV PrivAct: Exclude, IC2 (medium)

- **Read:** main text; appendix searched for specific points
- **What it does:** Fine-tunes a verifier and a refiner in a generator-verifier-refiner chain so that the final reply does not reveal private information.
- **Why:** The contribution is privacy behaviour trained into the models. The leak is in the final message to an outside person, not between agents, and the authors say they focus on fine-tuning rather than on workflow or agent design.
- **Weak point / counter-argument:** Counter-argument: rewards are passed back along the agent chain, and it is tested on several topologies.
- **Changed from the earlier suggestion:** new

### SHAD Shadows in the Code (IMBIA): Exclude, EC1 (medium)

- **Read:** main text
- **What it does:** Makes ChatDev, MetaGPT and AgentVerse produce software with hidden malware, and tests a prompt-based defence.
- **Why:** Attack, malware types, metrics and findings (design, coding or testing phase) all concern software development, so it fails the SE-origin rule. The recorded IC2 reason is weak now that IC2 names security.
- **Weak point / counter-argument:** Counter-argument: P033 is also about software engineering and is in; one finding (broadcasting the user task raises risk) is general.
- **Changed from the earlier suggestion:** new
