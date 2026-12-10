# Decisions: what you need for each

Companion to `AUTHOR_REVIEW.md`: for each open decision, the links, file locations and current values
you need to make it. File references are `path:line` from the repository root.

---

## 1. P001 research type (S6): DONE 2026-12-10 (Validation Research)

- **Paper:** "Tipping the Balance": Human Intervention in Large Language Model Multi-Agent Debate,
  Triem H.; Ding Y., *Proceedings of the Association for Information Science and Technology*, 2024.
- **Link:** https://doi.org/10.1002/pra2.1034
- **Current coding** (workbook → Included Studies, row P001): Research Type **Evaluation Research**,
  Research Method **Simulation**, RQ3-d Debate dynamics & failure modes.
- **The question:** Evaluation Research (Wieringa) = a technique evaluated *in practice* (real use, real
  setting). Validation Research = a novel technique studied in the lab/simulation. A simulation study is
  normally Validation Research.
- **If you recode to Validation Research:** Table 2 becomes 98 / 10 / 4 / 0, and the "single paper"
  sentences in Sec. 5.1 and the Discussion go. Tell me and I make the edits.

## 2. CompeteAI exclusion reason (S1): DONE 2026-12-10 (EC1)

- **Paper:** CompeteAI: Understanding the Competition Behaviors in Large Language Model-based Agents
  (arXiv 2023; also appears to have a peer-reviewed version at ICML 2024: check).
- **Link:** https://arxiv.org/abs/2310.17512
- **Where:** workbook → Excluded Studies, row 115, group B (Tier-1 snowball exclusion).
- **Current:** criterion IC2 (assigned by the recoding script), reason "Title-only call; user excluded on
  reconsideration."
- **What to write:** the real reason, naming a criterion. Typical candidates: EC1 (a social-science
  simulation of competition between restaurant/customer agents, not an orchestration mechanism) or IC2
  (no primary orchestration contribution). If on reading you think it should be included, say so: it would
  be a correction like the List 2/3 papers.

## 3. "Widely used" frameworks (S5): DONE 2026-12-10 (stars footnote)

- **Text:** `report/sections/introduction.tex:7` (AutoGen, CrewAI, LangGraph, MetaGPT "are widely used").
- **Repositories** (stars give a citable, dated adoption figure):
  - AutoGen: https://github.com/microsoft/autogen
  - CrewAI: https://github.com/crewAIInc/crewAI
  - LangGraph: https://github.com/langchain-ai/langgraph
  - MetaGPT: https://github.com/geekan/MetaGPT
- **Download statistics:** https://pypistats.org/packages/autogen-agentchat ,
  https://pypistats.org/packages/crewai , https://pypistats.org/packages/langgraph ,
  https://pypistats.org/packages/metagpt
- **Options:** keep "widely used" (fine as is), or add "(e.g., N GitHub stars as of <date>)" with a footnote.

## 4. Tran et al. "cite no studies" (S5): DONE 2026-12-10

- **Paper:** Tran et al., *Multi-Agent Collaboration Mechanisms: A Survey of LLMs*, arXiv 2501.06322.
- **Link:** https://arxiv.org/abs/2501.06322 (read the section "Unified Governance").
- **Our sentence:** `report/sections/discussion.tex:10-14`: they "stress the need for robust methods to
  identify and recover from failures … but they cite no studies that address this".
- **Check:** whether that section cites any paper on failure detection, attribution or recovery. If it
  does, I soften it to "cite few" or name what they cite.

## 5. Real LaTeX source (P5)

- **Where to look:** https://www.overleaf.com/project → your seminar project → Menu → Download → Source (.zip).
- **Known differences** between this repo's source and the submitted PDF: abstract, keywords, AI
  declaration, one validity sentence. Send me the zip and I compare everything else.
- `~/Desktop/Research/Seminar MAS Systematic Mapping/CAN_Submission/İnanç_CAN_Report_Latex` is empty.

## 6. Declaration of AI Use

- **File:** `report/sections/ai_declaration.tex` (line 30: "I asked AI never to write text itself").
- **What actually happened** (to describe honestly):
  - Seminar phase (from `data/iteration_log.md`): AI-proposed keywords for seq 59–120, author-verified
    (lines 223–231); RQ3/RQ4 scheme built by reviewing an AI-derived scheme (line 325); AI-subagent blind
    re-classification, 98% agreement (lines 387–422); AI consulted on screening boundary cases
    (`report/sections/method.tex:329`).
  - Publication revision (Claude): drafted the paragraphs in item 8; proposed rescreen decisions and
    read full texts (`screening/RQ4D_FULLTEXT_NOTES.md`); version-of-record lookups; exclusion recoding
    script; independent re-coding check; scripts, README, licences.
- **Ask Habtom** what the venue/seminar AI policy allows. EASE follows the ACM policy on generative AI:
  https://www.acm.org/publications/policy-on-authorship (section on generative AI tools).

## 7. Sec. 4.5 AI claim vs. iteration log

- **Paper:** `report/sections/method.tex:453-456`: the AI was "a brainstorming tool … rather than
  conducting an independent coding pass".
- **Log:** `data/iteration_log.md:223-231` (AI-proposed keywords), `:387` (Audit 2: independent blind
  re-classification by a subagent), `:422` (the 98% agreement is used as reliability evidence).
- **Decide:** rewrite Sec. 4.5 to describe the AI-proposed keywords (author-verified) and the AI blind
  re-classification as a reliability check. It is a stronger, more honest description, and the 98% figure
  can then be reported.

## 8. Paragraphs Claude drafted (put in your own words)

| Text | Location |
|---|---|
| Related Work on da Silva & Avelino / Qi et al. | `report/sections/related_work.tex:62` |
| RQ4-d lower bound: Abstract | `report/main.tex:65-68` |
| Contribution 3 | `report/sections/introduction.tex:49-55` |
| Results RQ4 paragraph | `report/sections/results.tex:245-256` |
| Discussion lower bound | `report/sections/discussion.tex:38-55` |
| Conclusion | `report/sections/conclusion.tex:8-16` |
| RQ2-e / RQ4-d boundary rule | `report/sections/method.tex:466` |
| Four limitations (S3) | `report/sections/method.tex:585-598` |
| Rescreen paragraph | `report/sections/method.tex:606-620` |
| Version-of-record sentence (P4) | `report/sections/method.tex`, after the criteria table |

Line numbers move as you edit; search for the first words if they do not match.

## 9. Before the repo goes public

- **Iteration log:** `data/iteration_log.md`. Remove open TODOs, empty step-3/4 templates, stale counts;
  map seq numbers to final P-IDs; fix "ChatDev, MetaGPT and AgileCoder remain in" (they do not) and
  "~11 full-text" (the paper's 10 is right).
- **Licences:** `LICENSE` (MIT, scripts), `LICENSE-DATA.md` (CC BY 4.0: https://creativecommons.org/licenses/by/4.0/).
- **Repo:** https://github.com/inanc-can/llm-mas-mapping-study (private). Settings → Danger Zone →
  Change visibility.
- **Zenodo:** https://zenodo.org/account/settings/github/ (sign in with GitHub or ORCID, switch the
  repository on, then create a GitHub release). Guide:
  https://docs.github.com/en/repositories/archiving-a-github-repository/referencing-and-citing-content
- **Then:** send me the DOI; it goes into `report/sections/conclusion.tex`, `README.md`, `CITATION.cff`.

## 10. For Habtom: RQ3 at the 93-paper stage: DONE 2026-12-10 (32, recounted from the earliest workbooks; STATUS.md had a typo)

- **Paper (Sec. 4.6) says 31**, from `~/Desktop/Research/Seminar MAS Systematic Mapping/STATUS.md:623`
  ("RQ3 … | 31 | 33%"). The checklist says 32. Ask which file he counted from.

## 11. For Habtom: P7

- The checklist lists "☐ P7. ?" with no text. Ask whether something was meant there.
