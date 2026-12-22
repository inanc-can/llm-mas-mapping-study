# Independent review C: P04, P05, P06, P09, P10, P11, P16

| Paper | Decision | Code (runner-up) | Confidence |
|---|---|---|---|
| P04 MAStitch | Provisional include, abstract only | RQ4-c (RQ4-d) | low |
| P05 Adaptive Coopetition | Include | RQ3-c (RQ3-d) | high |
| P06 Cooperative Resilience | Exclude, borderline | IC1 (IC2); RQ4-a if included | low |
| P09 OpenEvoShield | Include | RQ4-b (RQ4-c) | high on scope, medium on reliability |
| P10 BPD | Include | RQ4-b (RQ4-c) | high |
| P11 AcMAS | Include | RQ4-c (RQ4-a) | medium-high |
| P16 PrivAct | Exclude, borderline | IC2 (no close second); RQ2-e if included | low |

P06 and P16 are the two the author should look at personally. P04 needs its full text.

Line numbers refer to the papers/PXX.txt files.

## P04 - MAStitch: anomaly detection in multi-agent systems

1. **Decision:** provisional Include. The full text would have to show (a) that the Global Analyzer finds failures that only appear across agents, ideally by comparing local-only, global-only and both; (b) that the six test applications are really interacting LLM agents; (c) that the method is more than two LLM-judge prompts applied to a log.
2. **Code:** RQ4-c. Runner-up RQ4-d, because it classifies a whole execution log and explains the result, which could turn out to be after-the-fact diagnosis.
3. **Confidence:** low (abstract only).
4. **IC1** met, apparently (six multi-agent applications). **IC2** met, apparently (threat detection across agents). **IC3** probably met, details unclear. **IC4** met (2026, English).
5. **R5:** new is the pairing of a per-agent analyzer with a cross-agent analyzer, needing no training. That is a method, so it probably meets R5, but the abstract cannot rule out "a tool that only combines known parts".
6. **Reason:** The abstract describes a Local Analyzer that checks each agent's execution and a Global Analyzer that combines evidence "to detect cross-agent failures". It reports an average F1 of 0.9 and a false positive rate of 0.078 on six applications from two platforms. The target is the multi-agent system, not a single prompt. (All on the abstract line of P04.txt.)
7. **Strongest argument against:** two LLM judges reading a log may be a plain monitoring tool, and there is no evidence here that the global view adds anything.
8. **Consistency:** by topic it matches included SentinelNet, Adaptive Semantic Gates and the failure-attribution papers. By procedure it matches the excluded "Intention-behavior consistency-based automated failure attribution" paper, which was dropped as NO FULL TEXT. If the full text stays unavailable, the same treatment should apply here: exclude as "no full text", not on content.
9. **Read:** the whole file (abstract only).

## P05 - Adaptive Coopetition (AdCo)

1. **Decision:** Include.
2. **Code:** RQ3-c. Runner-up RQ3-d (it aims to stop debate from collapsing).
3. **Confidence:** high.
4. **IC1** met (three LLM agents exchange partial solutions and critiques). **IC2** met (the contribution is the rule for how agents interact). **IC3** met (LLM agents reason, criticise and refine; a bandit rule picks the mode, which IC3 allows). **IC4** met (2025 NeurIPS workshop paper; R2 covers workshops).
5. **R5:** met. New is a per-agent, per-round choice between collaborating (merge the best peer solution) and competing (ask the best peer for criticism), made by a modified UCB rule using a weak verifier's scores.
6. **Reason:** The mechanism is specified in full (lines 34-35, 144-147). On DeepMath-103K accuracy rises from 37-44% for the baselines to 54% (line 41). The rule itself is tested against a simple threshold rule: 55.70% vs 54.08% at 1,000 problems (lines 67, 160-164), a small gain, but R5 asks whether there is a contribution, not how large.
7. **Strongest argument against:** it is only tested on maths, the prompts are maths-specific, and on GSM8K-Symbolic it does not beat GPT-4o alone (91.84% vs 91.94% at 5,000 problems, line 100). One could call it a debate-tuning trick for maths (EC1).
8. **Consistency:** agrees with included KABB (bandit), RUMAD, Maestro and The Moderator Mechanism. It is in tension with the excluded "Key Decision-Makers in Multi-Agent Debates" (EC1, "debate-tuning heuristic"). The difference is that AdCo adds a run-time control rule, not a role assignment.
9. **Read:** all of the main text and the appendix; references skipped over.

## P06 - Cooperative Resilience in AI Multiagent Systems

1. **Decision:** Exclude, borderline.
2. **Criterion:** IC1. Runner-up IC2. If the author includes it, the code is RQ4-a.
3. **Confidence:** low.
4. **IC1** not clearly met: the LLM agents share an apple-harvesting world, but the paper describes no messages, delegation or joint planning between them. **IC2** partly met: resilience of a collective is a governance topic, but the definition covers any group, "whether humans, machines, or both". **IC3** met for only half of the study; the other half uses PPO reinforcement-learning agents. **IC4** met (arXiv 2024).
5. **R5:** weakly met. New are a definition of "cooperative resilience" and a four-stage score. The per-event formula is taken from earlier work (line 60). There are conclusions: resilience generally falls with more or stronger disruptions; RL does better when apples disappear, LLM agents do better when bots intrude.
6. **Reason:** This is a general cooperative-AI concept paper in which LLM agents are one of two test conditions. Definition 1 is not about LLM systems (line 29). Each LLM agent "makes and executes a plan before other agent to move" (line 83), and I found no inter-agent communication anywhere in the main text. What is measured is the state of apples, trees, equality and hunger, not how LLM agents coordinate. The results rest on one scenario and five episodes per curve (line 196), and the authors call them preliminary (line 294).
7. **Strongest argument against:** the finding that LLM agents recover after the bots leave while RL agents do not change (line 266) is new evidence about how a group of LLM agents behaves under disruption, and R5 says size does not matter. The study already includes commons and cooperation papers where the interaction is mainly strategic.
8. **Consistency:** closest excluded papers are MTTR-A (IC1, a recovery measure without interacting LLM agents), Who&When Pro (IC2, agents in general) and Hypothetical Minds (EC3, Melting Pot). MTTR-A is not a perfect match, because here LLM agents do affect each other through the environment. Closest included papers are "Reputation as a Solution to Cooperation Collapse" and "On the Resilience of LLM-Based Multi-Agent Collaboration with Faulty Agents"; unlike P06, both titles are specifically about LLM multi-agent systems. My decision agrees with the first group and is arguable against the second.
9. **Read:** all of the main text. The supplementary file it refers to is not in the text file.

## P09 - OpenEvoShield

1. **Decision:** Include.
2. **Code:** RQ4-b, because the object it classifies is the communication graph. Runner-up RQ4-c, because it is also a run-time detector and its main novelty is continual adaptation, not topology.
3. **Confidence:** high that it is in scope; medium on how far its results can be trusted.
4. **IC1** met (LLM agents under four communication structures). **IC2** met (security of the multi-agent system). **IC3** met under R3 (the systems defended are LLM-based; the detector is a neural network). **IC4** met (arXiv 2026; R2).
5. **R5:** met. New is a defense that keeps learning at two speeds, fast for changing attacks and slow for changing normal behaviour, plus a detector that can answer "unknown attack". Several parts are borrowed (EWC, energy-based detection, graph networks), but the two-speed control is new and is tested by ablation.
6. **Reason:** It works on each round's communication graph at node, subgraph and graph level (lines 53-55, 91-94). It reports 61.8% detection of unseen attacks against 19.3% for the simple continual baseline (line 238). Using equal speeds instead of two raises Phase II attack success by 5.1 points (line 287).
7. **Strongest argument against:** reliability. The attached NeurIPS checklist describes a different system, "PropGuard", with an "Inspector" trained by "GE-GRPO" (lines 630-638). The method also needs true labels for its updates (lines 78-79), which a live system would not normally have. The checklist admits single-run results without error bars (line 639). None of this is an exclusion criterion, but the author should know it.
8. **Consistency:** agrees with included G-Safeguard, INFA-Guard and the bi-level graph anomaly detection paper, all RQ4-b. The first two are its baselines and the third is cited.
9. **Read:** all of the main text and appendix, and the checklist up to item 7, where my reading stopped (the remaining checklist items were not read).

## P10 - Node Contribution Backpropagation (BPD)

1. **Decision:** Include.
2. **Code:** RQ4-b. Runner-up RQ4-c.
3. **Confidence:** high.
4. **IC1** met (5 agents, or 5 plus 2 advisors, over three rounds). **IC2** met (attacks spreading between agents). **IC3** met (LLM agents answer, review and revise). **IC4** met (ICML 2026).
5. **R5:** met. New is to turn the conversation into a graph with agree/ignore/disagree edges and pass a score backwards from the final answer, so that each agent gets a contribution score. Outliers are flagged and their messages removed.
6. **Reason:** The method uses the whole communication graph and needs no training (lines 80-124). On MMLU it reaches 85.4% and 87.5% average accuracy, against 83.7% and 85.5% for the best baseline (line 128). Removing the backward pass lowers detection by 6-8 points (line 319), so the new part does real work.
7. **Strongest argument against:** the gain over G-Safeguard is about 2 points in the main test, and the tests cover two simple structures with a tuned threshold: raising it from 1.5 to 1.7 drops detection to 47% (line 409). That concerns strength, not eligibility.
8. **Consistency:** agrees with included G-Safeguard, INFA-Guard, MAS-Shield and Topology Linearization (all RQ4-b). It differs from RQ2-e credit assignment because the score is used to find attackers.
9. **Read:** all of the main text and appendix.

## P11 - When Agents Go Rogue (AcMAS)

1. **Decision:** Include.
2. **Code:** RQ4-c. RQ4-b does not fit, because the paper deliberately avoids the graph. Runner-up RQ4-a.
3. **Confidence:** medium-high.
4. **IC1** met (interacting agents, synchronous and asynchronous). **IC2** met, with a reservation: detection looks at one agent at a time. **IC3** met. **IC4** met (ICML 2026).
5. **R5:** met. New for multi-agent systems is detecting compromised agents from their internal activations and steering them back to normal instead of removing them. Activation detection and steering are known from single models; the new part is the use at system level and the evidence that repair keeps the team working.
6. **Reason:** The problem is a multi-agent one: malicious content spreading between agents, no shared rounds, and tasks that break when an agent is removed. Replacing repair with isolation drops task completion from 0.98 to 0.68 (lines 322, 328-338). The best graph-based baseline, G-Safeguard, falls from an average F1 of about 0.71 to about 0.43 in asynchronous runs while AcMAS stays above 0.9 (lines 55, 197-255).
7. **Strongest argument against:** the detector "operates independently on each agent's internal state" (line 147), so it could be read as single-model anomaly detection repeated per agent, which IC2 rules out. The claimed clustering of compromised agents (lines 137-144) is stated without its own measurement. Under domain shift it starts at F1 0.49 with every normal agent flagged (lines 521, 531).
8. **Consistency:** agrees with included SentinelNet and Adaptive Semantic Gates (RQ4-c). It differs from excluded AgentFixer, which mostly checks single prompts and outputs, because here attacks spread between agents and the effect on the whole team is measured.
9. **Read:** all of the main text and appendix; references skipped over.

## P16 - PrivAct

1. **Decision:** Exclude, borderline.
2. **Criterion:** IC2. If the author includes it, the code is RQ2-e (runner-up RQ3-c).
3. **Confidence:** low.
4. **IC1** met (generator, verifier, refiner chain). **IC2** not met in my reading: the main contribution is privacy behaviour trained into the models. **IC3** met. **IC4** met (ICML 2026).
5. **R5:** partly met. Clearly new is the reward that only pays for helpfulness when nothing leaks. That is model alignment, not a multi-agent mechanism. Passing the final reward back to earlier agents is multi-agent, but it is a plain average over descendants (lines 44-49) in a structure the authors say is similar to MALT (line 32). There is some new multi-agent evidence: training both verifier and refiner works better than training one.
6. **Reason:** The authors say their focus is "fine-tuning the multi-agent system, rather than designing specific workflows or agent architectures" (line 32), so no new coordination structure is claimed. Leakage is measured only in the final response (lines 59-62, 68), not in what agents tell each other. The trained verifier and refiner are then tested separately on ConfAIde (lines 70, 128), which shows that the result is a more privacy-aware model.
7. **Strongest argument against:** the title, the per-agent training signal, the ablation (line 135) and the test on six agent structures without retraining (lines 136-168) all concern the team. Under a lenient reading of R5 this is enough for RQ2-e.
8. **Consistency:** agrees with excluded GAMA (IC2, privacy through several agents). It is close in aim to AdvEvo-MARL and Evo-MARL (safety trained into agents), though those were excluded under EC3, which does not apply here. It is in tension with included Maestro, "How to Train a Leader" and "Who Gets the Reward & Who Gets the Blame?", which also train agents in a team; there the coordination or credit rule is the main contribution. It differs from included MIN-Trust, which controls what is shared between agents.
9. **Read:** all of the main text and appendix; references skipped over.

## Notes on independence and method

- I read only files in the blind/ folder and saw no earlier opinion on these seven papers. PRECEDENTS.md does not list any of them.
- The folder also holds a file s2.txt, which I did not open because it was not in the brief.
- One command output was automatically saved by the tool outside the blind/ folder. It held only PRECEDENTS.md and P04 text, and I did not open that copy.
- The background passed to me with this task quoted a few of the author's remarks (the "tool like Paint" principle and decisions on other papers). None concerned these seven papers.
- Some papers contain example attack prompts (P09, P11); I treated them as data.
