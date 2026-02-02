# AAAI 2026 Insights

## Facts

### Models capabilities

- **LLM reasoning traces are not trustworthy**
  - Several consecutive flaws can lead to magically correct answer
  - Shown for small models but likely applies to large ones too
  - Source: "Small Models - Right for the Wrong Reasons" paper (agentic.md)

- **LLMs can't reliably evaluate idea quality (in a vacuum)**
  - Neither AI nor humans can evaluate which ideas are promising
  - Evaluation methodology in ideation papers is fundamentally flawed
  - Source: "Beyond Brainstorming" paper (agentic.md)

- **Agents are too obedient in decentralized systems**
  - In equal multi-agent setups, agents obey others even if it leads to defeat
  - Source: CoSMAC benchmark (agentic.md)

### Tasks

- **Survey generation still below human level**
  - Agentic survey generation doesn't match human quality yet
  - Source: AI4Research workshop, talk 2 (talks_and_sessions.md)

- **Long agent tasks have systematic mistakes**
  - Models make stupid systematic mistakes on longer tasks even with reflection/checking
  - Open question with no clear answer yet
  - Source: AI4Research workshop open questions (talks_and_sessions.md)

### Prompting

- **Sequential image editing degrades after 3-5 steps** (but in 1 chat, if fresh chat seems to work (c) X-Planner author)
  - Source: X-Planner author conversation (other.md)
