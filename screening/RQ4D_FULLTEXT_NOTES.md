# RQ4-d rescreen: full-text notes (proposals only)

Read on 2026-12-10 by Claude (AI assistant), as input for the author's decisions in
`rq4d_rescreen.csv`. **Nothing here is a screening decision**; only the `author_*` columns count.

**How the papers were read.** arXiv HTML or PDF, AAMAS proceedings PDF, conference pages, Crossref.
For long papers the fetch tool returned roughly the first 40k characters verbatim and a model
summary of the rest, so details from later sections (results, appendices) are marked *(summary)*
and are worth a glance before you rely on them. Four papers are paywalled (IEEE, Elsevier, ACM)
and one site blocks automated downloads; these need your TUM access.

## Changes against the first (abstract-based) proposals

| ID | Was | Now proposed | Why |
|---|---|---|---|
| **R27 GraphTracer** | Include RQ4-d | **Exclude: withdrawn** | arXiv v2 (22 Dec 2025) withdraws the paper: "a fundamental error in the methodology that affects the validity of the main results". |
| R04 Who&When Pro | Include RQ4-d | Include RQ4-d (medium) | Benchmark covers both single- and multi-agent traces; same contribution type as Aegis (P093). |
| R06 AgentChaos | Borderline | Include RQ4-a | ASE 2026; evaluated mostly on multi-agent systems (AutoGen, debate, MapCoder, EvoMAC). |
| R08 AgentFixer | Borderline | Include RQ4-d (medium) | IBM CUGA has eight interacting agents; root-cause modules output which agent/step failed. |
| R10 RAC | Borderline | Exclude EC4 (medium) | Evaluated on a single LangGraph ReAct agent. |
| R18 XAgen | Borderline | Exclude EC5 (medium) | CHI 2026 Extended Abstract; a user-facing tool (RQ4-f) if EC5 is waived. |
| R19 MAStitch | Include RQ4-c | Include RQ4-c (high) | Confirmed from the AAMAS 2026 full paper. |
| R20 Adaptive Coopetition | Borderline | Exclude EC5 (low) | The 2026 record is an AAAI student abstract; the arXiv version is a MATH-AI workshop paper, math-only. Not RQ4 in any case. |
| R23 Mosaic | Uncertain | Exclude EC5 (medium) | CHI 2026 Extended Abstracts (9 pp. per Crossref); body not reachable. |
| R28 DART | Borderline | Exclude EC4 (high) | One LLM tool agent under an FSM controller; no multi-agent coordination. |

## Effect on the RQ4-d count (proposals)

- **Proposed RQ4-d includes:** R01 StepFinder, R02 VerifyMAS, R04 Who&When Pro, R08 AgentFixer,
  R16 FAMAS. That is 5, all dated 2026, so 2 → 7 (was 2 → 7 before as well, but GraphTracer is out
  and AgentFixer is in).
- **Still open, need your access:** R03 (Expert Systems with Applications) and R17 (AAAI 2026, FLKR)
  are both likely RQ4-d; with them, up to 9.

## Per paper

**R01 StepFinder** · arXiv 2606.03467, KDD 2026 · partial full text.
Multi-agent trajectories (Who&When); the attributor itself is a BiLSTM/attention scorer with LLM
text encodings. Output: step-level root cause. → Include RQ4-d (medium).
Open: the attributor is not an LLM. IC3 concerns the system being analysed (an LLM MAS), so this
should still pass, but decide it once and apply it to R02/R16 too.

**R02 VerifyMAS** · arXiv 2605.17467 (v3, Oct 2026), no venue · partial full text.
Hypothesis verification over K-agent trajectories, then faulty-agent localisation; Aegis-Bench,
Who&When, TRAIL. → Include RQ4-d (medium-high).

**R03 Intention-behavior consistency failure attribution** · Expert Systems with Applications 331 (2026), Hua Wu et al. · **not reachable** (Elsevier, no abstract in Crossref).
Title and reference list point to RQ4-d. → Hold; open via TUM (doi 10.1016/j.eswa.2026.133044).

**R04 Who&When Pro** · NeurIPS 2026 poster (also listed at ICML 2026) · abstract + poster slides.
12,326 failed trajectories built by error injection; 3 modalities; single- and multi-agent traces;
10 frontier LLMs evaluated. → Include RQ4-d (medium).
Open: a benchmark rather than a mechanism; Aegis (also a dataset) is already coded RQ4-d, so
consistency argues for Include.

**R05 MAS-FIRE** · arXiv 2602.19843 (Feb 2026) · partial full text.
15 fault types injected into MetaGPT, Table-Critic and CAMEL; HumanEval, WikiTableQuestions,
WebShop *(summary)*. → Include RQ4-a (high).

**R06 AgentChaos** · arXiv 2608.06790 (Aug 2026), ASE 2026 · partial full text.
HTTP-layer LLM-API fault injection (65 configurations); AutoGen, debate, MapCoder, EvoMAC and one
single-agent baseline; code and reasoning benchmarks. Mechanism is generic, so not EC1.
→ Include RQ4-a (high). Note: first version is after the 7 July 2026 database search (snowball date).

**R07 RoMa** · IEEE CSCWD 2026, pp. 1526–1531, Kunyu Li, FengHe Wu · **not reachable** (IEEE, no abstract in Crossref).
→ Hold; open via TUM (doi 10.1109/CSCWD68734.2026.11582680). Likely RQ4-a (credibility-weighted fault tolerance).

**R08 AgentFixer** · arXiv 2603.29848, 1st Int. Workshop on Agentic Engineering 2026 · partial full text.
IBM CUGA, "eight different agents"; 15 failure detectors plus two root-cause modules; AppWorld and
WebArena. Fixes are offline prompt revisions. → Include RQ4-d (medium).
Open: workshop paper (full length, ~66k characters) — is it a primary record for you?

**R09 Failure paths → residual risk** · arXiv 2607.18243 · partial full text.
Failure-path grammar and risk formula, applied to a warehouse robot and a banking agent; no
multi-agent coordination. → Exclude IC1 not met (high).

**R10 RAC (Robust Agent Compensation)** · arXiv 2605.03409, ACM CAIS 2026 · partial full text.
Log-based rollback for tool side effects; evaluated on one LangGraph ReAct agent (τ²-bench,
REALM-Bench). → Exclude EC4 (medium). Open: framed as usable for "graphs of agents", not shown.

**R11 MTTR-A** · arXiv 2511.20663 · partial full text.
Recovery-latency metrics (MTTR-A, MTBF, NRR) on a three-node LangGraph graph, semi-simulated.
→ Include RQ4-f (medium). Open: how multi-agent the evaluated setting really is.

**R12 DRAMA** · arXiv 2508.04332 · partial full text.
3–5 embodied agents, Hungarian task reallocation with takeover on agent dropout; VirtualHome-Social
only. → Include RQ3, RQ4-a secondary (medium). Open: single simulator (EC1?) and whether LLMs coordinate (IC3) *(summary says yes)*.

**R13 DHR-LLM** · IEEE CRESS 2025, pp. 52–58 · **not reachable** (IEEE, no abstract).
Title suggests redundant model instances behind one inference call, not coordinating agents.
→ Exclude IC1 not met, provisional (low). Open via TUM if you want certainty.

**R14 MAPLE** (renamed "Agent-SAMA" in arXiv v3) · arXiv 2505.23596 · partial full text.
Planner, parser, state, actor, reflection and mentor agents for mobile GUI tasks; FSM-based
recovery; Mobile-Eval-E, SPA-Bench, AndroidWorld. → Exclude EC1 (medium): mechanism is bound to
app-screen states. Alternative: Include RQ4-d if you treat mobile GUI as general.

**R15 PEAR** · arXiv 2510.07505 · partial full text.
Planner-executor benchmark of utility and vulnerability; AgentDojo-derived scenarios. → Include
RQ4-a (medium). Open: injected messages could be read as RQ4-c.

**R16 FAMAS** (Spectrum-Based Failure Attribution) · arXiv 2509.13782 (Sep 2025), ACM 10.1145/3797113 (2026) · full text.
Spectrum-based ranking of agent-action-state triples over replayed runs; Who&When (184 failure
logs, 127 MAS); 29.35% action-level accuracy. → Include RQ4-d (high). The ACM journal name could
not be checked (ACM DL refused); confirm it.

**R17 FLKR** (Failure Localization in Multi-Agent Code Generation) · AAAI 2026 · **not reachable** (site blocks downloads).
From the abstract: self-supervised localisation of the responsible agent; COFL benchmark (code
generation only). → Hold. The key question is the SE-origin rule: is failure localisation separable
from code generation, or entangled with it? Open via TUM / AAAI OJS.

**R18 XAgen** · arXiv 2512.17896, CHI 2026 Extended Abstracts · full text.
Explainability interface for CrewAI workflows; LLM-as-judge flags; user study with 8 participants.
→ Exclude EC5 (medium); if EC5 is waived, Include RQ4-f.

**R19 MAStitch** · AAMAS 2026 research track, 9 pp. · full text (first pages).
Two LLM analyser agents (local, global) detect threats and anomalies in MAS execution logs; six MAS
applications on two platforms; F1 0.9. → Include RQ4-c (high).

**R20 Adaptive Coopetition** · arXiv 2510.18179 (MATH-AI workshop template); 2026 record is an AAAI student abstract · full text (arXiv).
UCB choice between collaborate and compete using a process reward model; math only.
→ Exclude EC5 (low) for the AAAI student-abstract record; alternative Include RQ3. Not RQ4.

**R21 Cooperative Resilience** · arXiv 2409.13187 · partial full text.
Resilience metric in Melting Pot; RL (PPO) agents and GPT-4-augmented agents interacting only
through the environment. → Exclude EC3 / IC3 not met (medium); the LLM is not the coordinator.

**R22 Don't Trust Your Upstream (TOMA)** · arXiv 2512.04129, NDSS 2026 · partial full text.
Topology-aware multi-hop attack on Magentic-One, LangManus, OWL; topology-trust defence prototype.
→ Include RQ4-b (high).

**R23 Mosaic** · CHI 2026 Extended Abstracts, 9 pp. (Crossref) · **not reachable** (ACM 403).
→ Exclude EC5 (medium). Check the PDF if 9 pages makes you doubt the extended-abstract label.

**R24 OpenEvoShield** · arXiv 2607.19351 · partial full text.
Continual GNN-based detection of injected malicious messages; prompt injection, tool exploitation,
memory poisoning. → Include RQ4-c (medium). Open: communication-graph detector could be read as RQ4-b.

**R25 Node Contribution Backpropagation (BPD)** · arXiv 2510.19420 · partial full text.
Signed-DAG backpropagation to find and prune malicious agents; MMLU subsets and others.
→ Include RQ4-a (high), RQ4-b as alternative.

**R26 When Agents Go Rogue (AcMAS)** · arXiv 2607.06807 (Jul 2026) · partial full text.
Activation-based detection of compromised agents, topology-agnostic; restores agents by steering.
→ Include RQ4-c (high). Needs open-weight backbones.

**R27 GraphTracer** · arXiv 2510.10581 · **withdrawn** by the authors on 22 Dec 2025 ("a fundamental
error in the methodology that affects the validity of the main results").
→ Exclude (high). No EC fits a withdrawn paper exactly; EC5 (not a valid primary record) is the
closest, or record "withdrawn by authors" as the reason.

**R28 DART** · arXiv 2605.23311 · partial full text.
Semantic recoverability and local rollback for one LLM tool agent under an FSM controller.
→ Exclude EC4 (high).

## What needs your TUM access

| ID | Where |
|---|---|
| R03 | https://doi.org/10.1016/j.eswa.2026.133044 |
| R07 | https://doi.org/10.1109/CSCWD68734.2026.11582680 |
| R13 | https://doi.org/10.1109/CRESS68073.2025.11452519 (optional; title points to Exclude) |
| R17 | https://ojs.aaai.org/index.php/AAAI/article/view/36993 |
| R23 | https://doi.org/10.1145/3772363.3798830 (optional; confirm extended abstract) |
