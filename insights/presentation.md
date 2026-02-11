# AAAI 2026 Insights

### Prompting

- **Visual instructions > text for labeling** - attach image/PDF of instruction. Source: B5 session (talks)
  - ![](../photos_raw/organized/day1_jan20/PXL_20260120_052133183.jpg)
- **Analyze-then-generate** - prompt to analyze image attributes first, then generate. Better without training. Source: MM-R1 (other.md)
  - ![](../photos_raw/organized/day6_jan25/PXL_20260125_045744990.jpg)
- **Sequential image editing degrades after 3-5 steps** (but in 1 chat, if fresh chat seems to work (c) X-Planner author)
  - Source: X-Planner author conversation (other.md)
  - ![](../photos_raw/organized/day3_jan22/PXL_20260122_053003824.MP.jpg)
- **Cropping/zoom for iterative refinement** - show original + cropped to next step. Source: tg notes (talks)
- **Quality sub-dimensions** - stability, composition, fidelity. For DPO/cherry-picking/prompting. Source: VisionReward (other.md)
  - ![](../photos_raw/organized/day5_jan24/PXL_20260124_044631585.jpg)
- **DragNeXt** - interesting UX for drag-based editing, requires custom modeling. Source: other.md
  - ![](../photos_raw/organized/day4_jan23/PXL_20260123_045926622.jpg)

### Models capabilities

- **"If only we can make models not hallucinate"** - would be transformative. Source: misc quote (talks)

- **LLM reasoning traces are not trustworthy**
  - Several consecutive flaws can lead to magically correct answer
  - Shown for small models but likely applies to large ones too
  - Source: "Small Models - Right for the Wrong Reasons" paper (agentic.md)
  - ![](../photos_raw/organized/day8_jan27/PXL_20260127_025556607.jpg)

- **LLMs can't reliably evaluate idea quality (in a vacuum)**
  - Neither AI nor humans can evaluate which ideas are promising
  - Evaluation methodology in ideation papers is fundamentally flawed
  - Source: "Beyond Brainstorming" paper (agentic.md)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_072522036.jpg)
  - Brute force search can work - deep scientist beat SOTA with days of compute. Source: AI4Research (talks)
    - ![](../photos_raw/organized/day7_jan26/PXL_20260126_020523357.jpg)
  - Implement ideas as evaluation - speaker's answer to "how to evaluate". Source: AI4Research (talks)
    - ![](../photos_raw/organized/day7_jan26/PXL_20260126_042831771.jpg)
  - Need 10x ideas, not 0.5% on one dataset. Source: AI4Research
  - Hierarchical prompt decomposition - list system parts hierarchically, suggest improvements in isolation → more ideas. Source: AI4Research

- **LLMs biased toward mental tasks** - humans pick social/physical, AI picks mental. Source: Mind the Gap (agentic.md)
  - ![](../photos_raw/organized/day3_jan22/PXL_20260122_070645866.jpg)

- **Regression to mean** - full autonomy → long tails disappear. Mitigate with conditional prompting. Source: Centaurus keynote (talks)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_080329248.jpg)

- **Agents are too obedient in decentralized systems**
  - In equal multi-agent setups, agents obey others even if it leads to defeat
  - Source: CoSMAC benchmark (agentic.md)
  - ![](../photos_raw/organized/day8_jan27/PXL_20260127_073903776.MP.jpg)

- **Self-consistency for solution correctness** - generate few solutions, check similarity for confidence (~1/3 cases consistently wrong though). Source: posters_and_orals.md

## Agentic AI

- **Learning "thinking skills"** - combine thinking approaches via MCTS, use surviving combinations. Like skills vs domain knowledge. Source: AStar (agentic.md)
  - ![](../photos_raw/organized/day3_jan22/PXL_20260122_045211798.MP.jpg)
  - Process rewards generalize math → code, learns thinking patterns. Best-of-n better with limited compute. Source: LongCat (agentic.md)
    - ![](../photos_raw/organized/day6_jan25/PXL_20260125_052942384.jpg)

- planning
  - **Plan-first > reactive** - generate rough algorithm before action loop. Source: Beyond ReAct (agentic.md)
    - ![](../photos_raw/organized/day3_jan22/PXL_20260122_050839212.jpg)
  - **Diagonal plans** - more detail near-term, loose later. Reusable beyond diffusion. Source: Temporal Diffusion (other.md)
    - ![](../photos_raw/organized/day5_jan24/PXL_20260124_053951751.jpg)
  - **Auto-curriculum learning** - agent specifies subtasks if main task too hard. Source: Peter Stone keynote (talks)
    - ![](../photos_raw/organized/day3_jan22/PXL_20260122_062544650.jpg)
  - **Dynamic plans for long agents** - initial tasks = exploration, rest emerges. Source: misc notes (talks)

- memory
  - **Save intent alongside raw data** - improves retrieval. Source: MemGuide (agentic.md)
    - ![](../photos_raw/organized/day5_jan24/PXL_20260124_040512608.jpg)

- loop/iteration
  - **Git-like rollbacks crucial** - don't just go forward always. Source: RCAFlow (agentic.md)
    - ![](../photos_raw/organized/day6_jan25/PXL_20260125_052705658.jpg)

## Multiagent

- why multiagent > agent
  - **Scalable Graph Reasoning** - divide & conquer with subagent per node, exchange messages with neighbors, doesn't degrade on 1k+ nodes. Source: agentic.md
    - ![](../photos_raw/organized/day1_jan20/PXL_20260120_035043385.jpg)
  - **Personality-based agents boost collaboration** - Big 5 + socratic principles. Source: MAPS (agentic.md)
    - ![](../photos_raw/organized/day6_jan25/PXL_20260125_051655311.jpg)
    - Multi-agent roles increase diversity → more diverse and higher quality ideas. Source: Beyond Brainstorming
    - Model specialization in teams - models may have different expertise (med vs math). Source: MAS oral
- topology
  - **Agreement/disagreement affects team productivity** - cluster by alignment via 1-1 chats. Source: MAS oral (talks)
  - **Identify weakest subagent and optimize** - LLM determines which to remove/improve. Source: HiveMind (agentic.md)
    - ![](../photos_raw/organized/day4_jan23/PXL_20260123_044917393.jpg)

### Tasks

- **Survey generation still below human level**
  - Agentic survey generation doesn't match human quality yet
  - Source: AI4Research workshop, talk 2 (talks_and_sessions.md)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_014911888.jpg)

- **Long agent tasks have systematic mistakes**
  - Models make stupid systematic mistakes on longer tasks even with reflection/checking
  - Open question with no clear answer yet
  - Source: AI4Research workshop open questions (talks_and_sessions.md)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_012821569.jpg)

### Open questions

- **Unified Theoretical Framework** - way to think about research agents (no experiments). Source: agentic.md
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_024020711.jpg)
- **From Agentic to Autonomous** - high-level thoughts on complex agents, important components. Source: agentic.md
  - ![](../photos_raw/organized/day8_jan27/PXL_20260127_075027474.jpg)

### Useful agentic capabilities

- **Dynamic communication strategies** - loops shouldn't be rigid. Source: May Fung talk (talks)
  - ![](../photos_raw/organized/day1_jan20/PXL_20260120_061750129.jpg)
- **Boredom/retention modeling** - 2-line model > 1-line. Useful for games, long interactions. Source: Learning User Boredom (agentic.md)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_031736863.MP.jpg)
- **Specialist subagents** - very good at their thing, learn in-context. Related to Ilya mention. Source: misc notes (talks)
- **Human desires and fears dimension** - important for education/motivation, any human-facing system. Source: Squirrel AI keynote
  - ![](../photos_raw/organized/day6_jan25/PXL_20260125_061750461.jpg)
- **New agent per new issue** - add agent when new direction identified, merge similar later. Source: May Fung talk

### Centaurus systems

- **Centaurus collapse** - don't degrade into slop you don't understand. Source: Centaurus keynote (talks)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_082824689.MP.jpg)
- **Minimize human review buffer** - for overnight experiments. Source: AI4Research (talks)
  - ![](../photos_raw/organized/day7_jan26/PXL_20260126_012904485.jpg)
- **Proactiveness tradeoffs** - agent takes initiative vs just reacts. Source: May Fung talk (talks)
