# Reviewer A: P01, P02, P03, P08, P12, P13

Line numbers refer to the file in papers/, for example P01.txt.

| Paper | Decision | Code | Confidence |
|---|---|---|---|
| P01 Famas (spectrum-based failure attribution) | Include | RQ4-d | high |
| P02 FLKR (failure localization in multi-agent code generation) | Exclude | EC1 | medium |
| P03 XAgen (explainability tool) | Exclude | IC2 (through R5) | medium, borderline |
| P08 MOSAic (abstract only) | Provisional include; do not count without the full text | RQ4-f | low |
| P12 GraphTracer (withdrawn) | Exclude | EC5 (R4) | high |
| P13 DART (recovery for tool agents) | Exclude | EC4 | high |

## P01: Famas, "Who is Introducing the Failure?"
1. **Decision:** Include.
2. **Code:** RQ4-d. No close runner-up.
3. **Confidence:** high.
4. **Criteria:** IC1 met (analyses failed runs of LLM multi-agent systems). IC2 met (failure attribution). IC3 met (under R3 it applies to the systems analysed). IC4 met (arXiv, September 2025).
5. **R5:** Meets it. New is a method that re-runs a failed task, turns the logs into agent-action-state triples, and ranks them with a new suspiciousness formula. Two of its factors compare an action with what the same agent usually does, so the formula is fitted to multi-agent systems.
6. **Reason:** The output is a direct failure diagnosis: which agent and which action caused the failure (lines 47, 216-223, 233). On 184 failure logs from 127 systems it finds the right agent in 57.61% and the right action in 29.35% of cases (lines 248, 288). The best LLM baselines reach 54.59% and 19.68% (lines 274-275, 295). The ablation shows that the added factors matter: correct actions rise from 39 to 54 against the plain formula (line 331).
7. **Strongest argument against:** It transfers a known debugging technique from software engineering. The gain at agent level is small (3 points), and one attribution takes about 105 minutes and 20 re-runs (lines 285, 290). R5 asks whether there is a contribution, not how large it is, so this does not change the decision.
8. **Consistency:** Agrees with StepFinder, VerifyMAS, AgenTracer and Aegis, all included as RQ4-d.
9. **Read:** All main text (lines 1-350). References skipped.

Note: this is an arXiv v1. I could not check whether a peer-reviewed version exists (EC7).

## P02: FLKR, "Failure Localization in Multi-Agent Code Generation"
1. **Decision:** Exclude.
2. **Code:** EC1, through the software-engineering rule. Runner-up: none. If the author overrules this, the sub-category is RQ4-d.
3. **Confidence:** medium.
4. **Criteria:** IC1 met (analyses MetaGPT runs). IC2 topic met (failure attribution), but tied to one domain. IC3 met (R3). IC4 met (AAAI-26).
5. **R5:** Meets it. New are a self-supervised method that assigns responsibility to agents and a benchmark with 142 expert-annotated cases (line 13). The exclusion is not about novelty.
6. **Reason:** The method itself is made for code, not only tested on code. It compares each agent's output with a library of code skeletons and algorithm strategies built from Codeforces tags and hand-labelled templates (lines 20-25, 58), and it uses CodeBERT as encoder (lines 34, 71). The authors define the problem as failure localization "in code generation" (line 17) and say it arises from programming tasks having several valid solutions (lines 6, 12). Even the "out-of-domain" test is software development (line 146).
7. **Strongest argument against:** Failure attribution is a core governance topic, and parts of the method are general: the context score compares an agent with its neighbours (lines 33-39). Without the knowledge module the method still reaches 58% top-1 accuracy, against 35% for the best baseline (lines 95-102). One could therefore call code only the test bed.
8. **Consistency:** Agrees with the EC1 exclusions of the SEMAP protocol paper, MAAP and TheBotCompany, all bound to software development. It differs from StepFinder, VerifyMAS and AgenTracer, whose titles frame the problem for multi-agent or agentic systems in general. One precedent pulls the other way: "Facilitating Trustworthy Human-Agent Collaboration in LLM-based Multi-Agent System oriented Software Engineering" was included.
9. **Read:** All main text (lines 1-153). References skipped.

## P03: XAgen, "An Explainability Tool for ... Multi-Agent Workflows"
1. **Decision:** Exclude. Borderline.
2. **Code:** IC2 not met, through R5. If overruled: RQ4-f, runner-up RQ4-d.
3. **Confidence:** medium.
4. **Criteria:** IC1 met, weakly (it observes CrewAI workflows). IC2 topic fits (observability), but the contribution test fails. IC3 met (R3). IC4 met (CHI Extended Abstracts 2026; R1 means the short format is no reason to exclude).
5. **R5:** Not met in my reading. The tool joins three known parts: a flowchart of the log, a field for human feedback, and an LLM judge (line 51). The interviews and user study are new evidence, but about what users want from a debugging tool, not about how multi-agent systems behave.
6. **Reason:** The log view is built by pattern matching on CrewAI output, and the judge scores each task yes, no or unsure (Appendix B). The evaluation had 8 participants from the authors' own organization and used ratings only (lines 58-59). The authors say that technical evaluation, ablation and objective measures such as time to find an error are still to come (lines 64-65). So the paper does not show that the tool finds failures more accurately.
7. **Strongest argument against:** RQ4-f explicitly covers "a mechanism or tool for a human to supervise a multi-agent system". The paper also offers design guidelines from interviews with 12 practitioners (lines 27, 37-45) and reports that users found the judge helpful for seeing which agent was responsible (line 61). If user-need findings count as new evidence, it goes in.
8. **Consistency:** Agrees with FlowForge, excluded under IC2 as an interactive visualization tool for people designing workflows. It is in tension with two RQ4-f inclusions: MAESTRO ("Peeking Under the Hood") and "How to Steer Your Multi-Agent System". From their titles and labels these offer a standard evaluation platform and a planning-supervision approach, but PRECEDENTS.md gives no reasons for inclusions, so I cannot confirm the difference.
9. **Read:** All main text (lines 1-71), Appendix A and B. I did not read the judge prompt in Appendix C. References skipped.

## P08: MOSAic (abstract only)
1. **Decision:** Provisional include, borderline. It should not enter the final set on the abstract alone. If the full text stays unavailable, exclude it as "no full text".
2. **Code:** RQ4-f. Runner-up RQ1-c, because the main product is called a taxonomy.
3. **Confidence:** low.
4. **Criteria:** IC1 probably met (agent interactions are one of its test levels). IC2 probably met (observability of multi-agent systems). IC3 unclear (the example system is not described). IC4 met (CHI Extended Abstracts 2026; R1 applies).
5. **R5:** Unclear, leaning yes. New would be a three-level evaluation scheme (single agent, interaction between agents, whole system) with process-based metrics. The abstract also states a conclusion: these metrics made failures more visible than outcome-only evaluation.
6. **Reason:** The abstract (line 5) names a formative study with industrial developers, new metrics for "inter-agent dynamics", and a demonstration on one example system. That fits "a new measurement that leads to a conclusion". Nothing in it can be checked.
   **The full text would have to show:** (a) at least one defined metric for interaction between agents, not only scores for single agents; (b) a concrete failure in the example that end-to-end scores miss and the new metrics reveal; (c) that the example system has several interacting LLM agents.
7. **Strongest argument against:** Component, integration and end-to-end testing is the standard software-testing ladder. With one example and no comparison, this may be known parts relabelled, which fails R5 in the same way as P03.
8. **Consistency:** On content, closest to MAESTRO (included, RQ4-f). On procedure, closest to "Intention-behavior consistency-based automated failure attribution", excluded because the full text could not be obtained. The second precedent decides the final status if nothing changes.
9. **Read:** The whole file, which is the abstract.

## P12: GraphTracer
1. **Decision:** Exclude.
2. **Code:** EC5, through R4 (withdrawn by its authors). No runner-up.
3. **Confidence:** high.
4. **Criteria:** IC1, IC2 and IC3 met on content (failure attribution in LLM multi-agent systems; R3 for IC3). IC4 met formally.
5. **R5:** On paper it would meet the rule: it traces failures through a graph of which information depends on which, instead of through time order (lines 34-36). Because the authors withdrew the main results, this cannot be relied on.
6. **Reason:** The study team's note says the authors withdrew the paper on 22 December 2025 because of a fundamental error in the methodology that affects the main results (line 1). R4 settles the case. The claimed gains, such as 18.18% higher accuracy (lines 22, 36), are the results in doubt.
7. **Strongest argument against:** The idea is relevant, and without the withdrawal I would include it as RQ4-d. A mapping study records topics more than results, so one could argue for keeping it. R4 leaves no room for that.
8. **Consistency:** PRECEDENTS.md has no earlier withdrawn paper, so I rely on R4 directly. On topic it resembles AgenTracer (included, RQ4-d); only the withdrawal separates them.
9. **Read:** All main text (lines 1-229). References skipped. I took the withdrawal note as given and did not verify it.

## P13: DART, "Semantic Recoverability for Structured Tool Agents"
1. **Decision:** Exclude.
2. **Code:** EC4 (single-agent architecture). Runner-up: IC1 not met, which is the same point seen from the inclusion side.
3. **Confidence:** high.
4. **Criteria:** IC1 not met (no interacting agents). IC2 not met (concerns tool agents in general). IC3 unclear (an LLM plans within an explicit state machine). IC4 met (arXiv, May 2026).
5. **R5:** Not met. There is a real new idea: a test for whether rolling back one failed step is still valid when later steps have already used its output. But it is new about tool-agent runtimes, not about multi-agent systems.
6. **Reason:** The model is one agent with states, actions and a step history (lines 54-60). The units that depend on each other are subtasks of that agent, not other agents (lines 72-75), and the recovery part is attached to "the normal agent loop" (line 613). "Multi-agent" appears in the main text only in related work (line 47); its other appearances are in the reference list (line 248).
7. **Strongest argument against:** The problem of a producer being rolled back after a consumer has committed also occurs between agents, and the paper validates on LangGraph, a common orchestration runtime (lines 183-184). It cites SagaLLM, which is included. But the authors neither test nor claim the multi-agent case.
8. **Consistency:** Agrees with Atomic Task Graph (EC4), CoAgent (IC1) and MTTR-A (IC1, no interacting LLM agents). It differs from SagaLLM (included, RQ2-e), which is explicitly about multi-agent planning.
9. **Read:** All main text (lines 1-242) and the appendices (lines 249-640). References skipped.

## Points for the author to settle
- **P02:** Is a failure-attribution method built on programming knowledge "bound to software development"? I say yes.
- **P03:** Do findings about what users need count as new evidence about multi-agent systems? I say no. A yes makes it RQ4-f.
- **P08:** Try once more to get the full text. Otherwise treat it like the earlier paper without full text.

## Independence
- I opened files only inside blind/. I did not see another reviewer's opinion on these six papers.
- My start-up context did include some of the author's earlier chat messages: the general view that a mere governance tool should be excluded (the same idea as R5), and decisions on other papers. It also listed recent commit titles. None named these six papers, but the first message may have made me stricter on P03.
- blind/s2.txt holds metadata for a different paper (MAStitch). I saw only its start, and it contains no opinion.
