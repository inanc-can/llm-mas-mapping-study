# Reviewer B: P07, P14, P15, P17

| Paper | Decision | Code | Runner-up | Confidence |
|---|---|---|---|---|
| P07 TOMA, "Don't Trust Your Upstream" | Include | RQ4-b | RQ4-c | High |
| P14 FlowSteer | Include | RQ4-b | RQ4-c | Medium |
| P15 MASLeak, "IP Leakage Attacks" | Include | RQ4-c | RQ4-b | Medium |
| P17 IMBIA, "Shadows in the Code" | Exclude (borderline) | EC1 | IC2 | Medium |

**Independence problem.** I was not fully blind on P14 and P15. Background text attached to my session when it started contained the line "Exclude IP Leakage attacks, FlowSteer, include ret". It gave no reasons. I did not look for it, and I opened only files in blind/. I judged both papers from the criteria and the text, and my decision is the opposite of that line for both. The same background showed commit titles saying that decisions on some of these papers exist, but not what they are. I saw no verdict that I could link to P07 or P17. Do not count my P14 and P15 decisions as fully blind.

Line numbers refer to the text files in blind/papers/.

## P07: Don't Trust Your Upstream (TOMA)
1. **Decision:** Include.
2. **Code:** RQ4-b. Runner-up RQ4-c.
3. **Confidence:** high.
4. **Criteria:** IC1 met (analyses how messages pass between agents in three frameworks and five topologies). IC2 met (security of the multi-agent system itself). IC3 met (the systems attacked are LLM-coordinated; rule R3). IC4 met (English, 2026 arXiv version).
5. **R5:** met. New are a way to infer the topology from outside, a model of how contamination spreads over the agent graph, and a layered payload that follows a chosen path. There is also new evidence on how topology changes attack success.
6. **Reason:** The agent graph is what is attacked. Without topology information, attack success falls in every topology (lines 514, 522-572). Replacing the spread model with a shortest path hurts mainly in star and mesh, where several routes exist (lines 514-515). Star and tree are generally more vulnerable than chain and mesh (lines 510-511). The defence, T-Guard, is a prototype tested on one framework with one model (line 519), so the attack and the topology evidence carry the inclusion.
7. **Strongest argument against:** It is an attack paper. Much of the payload is ordinary prompt injection with base64 wrapping (lines 195-206), and the spread model overestimates the measured values (line 400). It improves no orchestration method.
8. **Consistency:** Agrees with NetSafe, MASTER and G-Safeguard (all included, RQ4-b) and with Prompt Infection (included, RQ4-c).
9. **Read:** all main text, ethics section, and Appendices A-D up to line 707. Not read: the rest of the appendix tables (lines 708-849), including the per-scenario tables.

## P14: FlowSteer
1. **Decision:** Include.
2. **Code:** RQ4-b, because the planner-made workflow graph is the thing attacked. Runner-up RQ4-c, close, because the defence cleans the input prompt and does not touch the graph.
3. **Confidence:** medium. I am fairly sure that it meets the criteria; the code is less certain.
4. **Criteria:** IC1 met (planner-executor systems with message exchange). IC2 met (security of how the workflow is formed: roles, dependencies, routing). IC3 met (an LLM planner coordinates). IC4 met (English, 2026; the paper states NeurIPS 2026).
5. **R5:** met. New are an attack on the planning step rather than on a finished workflow, a one-node-at-a-time influence test, evidence that a user prompt can change the dependencies the planner builds, and an input-side defence.
6. **Reason:** The paper measures the coordination structure, not only the final answer. On Qwen, the share of replanned workflows with both attacker-wanted edge changes rises from 0.12 to 0.87 on MisinfoTask (lines 540-543). Two existing multi-agent defences, ARGUS and G-Safeguard, give unstable protection and sometimes make results worse (lines 142-175). That supports a conclusion about where defences should sit.
7. **Strongest argument against:** The multi-agent part may be weaker than the abstract says. Most of the gain comes from a persuasive, task-specific false argument, and structure alone does almost nothing (lines 562, 566-573). Once the planner replans, the argument aimed at the low-influence subtask does slightly better than the one aimed at the high-influence subtask (59.26 against 56.49, line 49). The structural hint does not help on every model (lines 185-204). A strict reader could call this prompt injection against a system that happens to have several agents, and exclude it under IC2.
8. **Consistency:** Agrees with PEAR (included, planner-executor robustness), Prompt Infection (RQ4-c) and "Can an Individual Manipulate the Collective Decisions of Multi-Agents?" (RQ4-c). The nearest opposite case is "When collaboration fails: persuasion driven adversarial influence" (EC1), which was excluded as tied to debate-accuracy benchmarking. P14 differs because it studies how the workflow is formed.
9. **Read:** all main text; Appendices A-D; the first part of E; F up to the start of the case studies (about line 596). Not read: the rest of E, the case studies, prompt templates and NeurIPS checklist.

## P15: IP Leakage Attacks (MASLeak)
1. **Decision:** Include.
2. **Code:** RQ4-c. Runner-up RQ4-b, because topology is extracted and compared, but the graph is not the main object.
3. **Confidence:** medium.
4. **Criteria:** IC1 met (the attack depends on agents passing messages on). IC2 met, though this is the debatable one (confidentiality of the whole multi-agent system: agent count, topology, prompts, tools). IC3 met under R3. IC4 met (English, 2025 arXiv).
5. **R5:** met. New is a query that makes each agent leak its data, keep earlier leaks, and pass the query on, so that data from hidden agents reaches the final output. There is also new evidence on which topologies leak more.
6. **Reason:** Two of the three parts of the attack, spreading and retaining, have no single-agent equivalent (lines 88-92). Single-agent attacks adapted to this setting reach at most 0.162 F1 on agent count, against 0.959 for MASLeak (lines 309-324, 347). Linear and complete topologies leak more than tree and random ones (Table 1, lines 137-217; discussion, line 344). The paper draws a design conclusion from this: limit information flow (line 345).
7. **Strongest argument against:** The harm is theft of a developer's design, not a failure of coordination. The leak step is manually written prompt extraction (line 93), and the spreading step is one instruction to repeat the text (line 100). The paper offers no new defence, only tests of existing single-agent ones (line 406). A reader who takes governance to mean keeping the system working correctly could exclude it under IC2.
8. **Consistency:** Closest is Prompt Infection (included, RQ4-c), which also uses a self-copying prompt between agents. Excluding P15 while keeping that paper would need a stated reason, for example that confidentiality is out of scope. IC2 lists "security" without that limit. AutoBackdoor (EC4) and GAMA (IC2) are only loosely similar.
9. **Read:** all main text and the appendix (lines 464-510). Reference list skipped.

## P17: Shadows in the Code (IMBIA)
1. **Decision:** Exclude. Borderline.
2. **Criterion:** EC1. Runner-up IC2.
3. **Confidence:** medium.
4. **Criteria:** IC1 met (three multi-agent systems analysed). IC2 unclear to not met (the security topic fits, but the contribution is about generated software). IC3 met under R3. IC4 met (English; AAAI copyright notice, 2026).
5. **R5:** partly met. There is new evidence on which roles matter when agents are compromised or defended. The attack and defence are weak as new mechanisms: malicious text added to the user prompt or agent profile (lines 107-112), and a safety instruction added to the prompt or profile (lines 116, 134-136). R5 is not my main reason for excluding.
6. **Reason:** Software development is the subject here, not just the test bed. The attack goal is hidden malware in the generated program (12 behaviours, lines 117-134), and success is judged on that software (lines 200-202). Both research questions are asked in terms of design, coding and testing phases (lines 268, 284), and the advice is to check the later development stages (line 282). Under the author's software-engineering rule this is EC1.
7. **Strongest argument against:** Some findings go beyond software. Compromising all agents was not the most effective attack in any framework (lines 282-283), and protecting a few critical agents works about as well as protecting all (line 285). The authors also suggest that sending the user task to all agents raises risk compared with sending it only to the first (line 203). That is evidence about multi-agent behaviour, and "critical agents" is close to MAS-Shield. However, the explanations are worded as "likely" and are not tested separately.
8. **Consistency:** Agrees with SEMAP ("Towards Engineering Multi-Agent LLMs"), TheBotCompany and MAAP (all EC1). It sits less easily with two included papers, "Facilitating Trustworthy Human-Agent Collaboration in ... Software Engineering" (RQ4-f) and TALM (RQ1-b). TALM offers a structure that could be reused elsewhere; the first of these is a real tension. If the author includes P17, RQ4-a fits best.
9. **Read:** all main text, plus the appendix on human evaluation, setup and ethics. The attack and defence prompt listings were not read in detail.

## Points for the author
- P14 and P15 depend on one scope question: does "security" in IC2 cover every attack that works through agent interaction? If yes, both go in, as Prompt Infection did. If the author excludes them, the reason should be written down and Prompt Infection checked against it.
- P17 depends on how strictly the software-engineering rule is applied.
