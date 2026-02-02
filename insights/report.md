# AAAI 2026 Insights

## All (unsorted)

### From talks_and_sessions.md
1. **Double Thompson Sampling for annotation** - top-2 TS to select examples for human annotation, avoids stuck loops. Source: Bandits workshop
2. **Human desires and fears dimension** - important for education/motivation, any human-facing system. Source: Squirrel AI keynote
3. **New agent per new issue** - add agent when new direction identified, merge similar later. Source: May Fung talk
4. **Record human performance for optimization** - record sessions with AI judges to optimize performance, not just interviews. Source: Bary Huang talk
5. **Idea evaluation with supporting evidence** - evaluate ideas with evidence, not in vacuum, likely improves ranking. Source: AI4Research
6. **Hierarchical prompt decomposition** - list system parts hierarchically, suggest improvements in isolation → more ideas. Source: AI4Research
7. **Order of magnitude improvements** - need 10x ideas, not 0.5% on one dataset. Source: AI4Research
8. **AIxiv platform** - AI-written and peer-reviewed papers, had conference in 2025. Source: AI4Research
9. **Red light/green light thinking** - green = brainstorm, red = filter. Source: Centaurus keynote
10. **Model specialization in teams** - models may have different expertise (med vs math). Source: MAS oral
11. **Fast/slow visual processing** - rough understanding of whole + detailed focus area, like human vision. Source: tg notes

### From posters_and_orals.md
12. **Self-consistency for solution correctness** - generate few solutions, check similarity for confidence (~1/3 cases consistently wrong though). Source: posters_and_orals.md
13. **Verification between edits** - VLM verification that each step didn't break previous. Source: X-Planner
14. **Multi-agent roles increase diversity** - specific roles → more diverse and higher quality ideas. Source: Beyond Brainstorming

### From agentic.md (missing)
15. **Scalable Graph Reasoning** - divide & conquer with subagent per node, exchange messages with neighbors, doesn't degrade on 1k+ nodes. Source: agentic.md
16. **SAMKE** - self-optimizing system for meta-knowledge discovery. Source: agentic.md
17. **MARS** - multi-agent prompt optimization with Socratic guidance. Source: agentic.md
18. **AgentSwift** - finding MAS under budget constraints with RL. Source: agentic.md
19. **Auditing Benchmarks** - multi-agent slightly better for safety (not dramatic). Source: agentic.md
20. **Research Mentorship** - proactive teacher agent design (rough/basic). Source: agentic.md
21. **Polaris** - complex method for complex enterprise queries, vibe-coded with tuned prompts. Source: agentic.md
22. **Unified Theoretical Framework** - way to think about research agents (no experiments). Source: agentic.md
23. **LOOM** - personalized proactive LLM tutor design. Source: agentic.md
24. **From Agentic to Autonomous** - high-level thoughts on complex agents, important components. Source: agentic.md
25. **LLM Collaboration with RL** - training multiagent with RL. Source: agentic.md
26. **SAPO** - self-adaptive process optimization for small reasoners. Source: agentic.md
27. **Xtra-GPT** - context-aware academic paper revision. Source: agentic.md
28. **SciDataMAS** - MAS for messy scientific data management. Source: agentic.md

### From other.md (missing)
29. **StrokeFusion** - useless beyond toy 20 ugly strokes. Source: other.md
30. **Sketch-HARP** - another sketch gen working with few strokes only. Source: other.md
31. **EchoGen** - layout2image and back (autoregressive, not diffusion). Source: other.md
32. **ImagerySearch** - steering video diffusion with VLM feedback. Source: other.md
33. **DragNeXt** - interesting UX for drag-based editing, requires custom modeling. Source: other.md
34. **MCIE** - LLM decomposition into bbox + sequential edits. Source: other.md
35. **RetouchAgent** - MLLM agent for retouching, vibe-coded. Source: other.md
36. **PerTouch** - VLM-driven retouch agent, vibe-coded. Source: other.md
37. **InterCoser** - diffusion for 3D character wearable objects. Source: other.md
38. **CoMA** - multi-modal agents for 3D human motion generation. Source: other.md
39. **StoryBox** - multi-agent simulation in virtual env for long-form stories. Source: other.md
40. **FilmSceneDesigner** - procedural film scene generation. Source: other.md
41. **SlideTailor** - slide personalization via prev examples + templates. Source: other.md
42. **HuiduRep** - random poster, just funny. Source: other.md
43. **DeepResearcher** - vibe approach for reports/infographics. Source: other.md
44. **E-commerce Generation** - synthetic data for digital products. Source: other.md

### Reading List (missing)
45. "Multi-Agent Reinforcement Learning: Foundations and Modern Approaches" - Albrecht, Christianos, Schafer
46. "ACAI for SBOs" - Google DeepMind + Oxford (full ads creation paper)
47. AiraXiv - AI-generated research platform

---

## Sorted

### Multiagent

- **Personality-based agents boost collaboration** - Big 5 + socratic principles. Source: MAPS (agentic.md)
- **Agreement/disagreement affects team productivity** - cluster by alignment via 1-1 chats. Source: MAS oral (talks)
- **Identify weakest subagent and optimize** - LLM determines which to remove/improve. Source: HiveMind (agentic.md)
- **Git-like rollbacks crucial** - don't just go forward always. Source: RCAFlow (agentic.md)
- **Plan-first > reactive** - generate rough algorithm before action loop. Source: Beyond ReAct (agentic.md)
- **Diagonal plans** - more detail near-term, loose later. Reusable beyond diffusion. Source: Temporal Diffusion (other.md)
- **Auto-curriculum learning** - agent specifies subtasks if main task too hard. Source: Peter Stone keynote (talks)
- **Dynamic plans for long agents** - initial tasks = exploration, rest emerges. Source: misc notes (talks)
- **Save intent alongside raw data** - improves retrieval. Source: MemGuide (agentic.md)
- **Learning "thinking skills"** - combine thinking approaches via MCTS, use surviving combinations. Like skills vs domain knowledge. Source: AStar (agentic.md)
  - Process rewards generalize math → code, learns thinking patterns. Best-of-n better with limited compute. Source: LongCat (agentic.md)

### Models capabilities

- **LLM reasoning traces are not trustworthy**
  - Several consecutive flaws can lead to magically correct answer
  - Shown for small models but likely applies to large ones too
  - Source: "Small Models - Right for the Wrong Reasons" paper (agentic.md)

- **LLMs can't reliably evaluate idea quality (in a vacuum)**
  - Neither AI nor humans can evaluate which ideas are promising
  - Evaluation methodology in ideation papers is fundamentally flawed
  - Source: "Beyond Brainstorming" paper (agentic.md)
  - Brute force search can work - deep scientist beat SOTA with days of compute. Source: AI4Research (talks)
  - Implement ideas as evaluation - speaker's answer to "how to evaluate". Source: AI4Research (talks)

- **Regression to mean** - full autonomy → long tails disappear. Mitigate with conditional prompting. Source: Centaurus keynote (talks)

- **Agents are too obedient in decentralized systems**
  - In equal multi-agent setups, agents obey others even if it leads to defeat
  - Source: CoSMAC benchmark (agentic.md)

- **LLMs biased toward mental tasks** - humans pick social/physical, AI picks mental. Source: Mind the Gap (agentic.md)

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
- **Visual instructions > text for labeling** - attach image/PDF of instruction. Source: B5 session (talks)
- **Cropping/zoom for iterative refinement** - show original + cropped to next step. Source: tg notes (talks)
- **Analyze-then-generate** - prompt to analyze image attributes first, then generate. Better without training. Source: MM-R1 (other.md)
- **Quality sub-dimensions** - stability, composition, fidelity. For DPO/cherry-picking/prompting. Source: VisionReward (other.md)

### Open questions

- **"If only we can make models not hallucinate"** - would be transformative. Source: misc quote (talks)

### Useful agentic capabilities

- **Dynamic communication strategies** - loops shouldn't be rigid. Source: May Fung talk (talks)
- **Boredom/retention modeling** - 2-line model > 1-line. Useful for games, long interactions. Source: Learning User Boredom (agentic.md)
- **Specialist subagents** - very good at their thing, learn in-context. Related to Ilya mention. Source: misc notes (talks)

### Centaurus systems

- **Centaurus collapse** - don't degrade into slop you don't understand. Source: Centaurus keynote (talks)
- **Minimize human review buffer** - for overnight experiments. Source: AI4Research (talks)
- **Proactiveness tradeoffs** - agent takes initiative vs just reacts. Source: May Fung talk (talks)

---

# misc (unimportant)

### Multi-Agent Design
- **Topology design matters but heavy compute** - autoregressive graph generation. Source: ARG-Designer (agentic.md)

### Prompting & Tooling
- **Auto-tune docs for tool calls** - reduce syntax failures. Source: Verification-Guided (agentic.md)

### Evaluation & Quality
- **Group papers by relevance type** - bio refs, diffusion refs separately. Source: Verification Burden (agentic.md)
- **Entropy-based retrieval** - high-entropy may be more important than just similarity. Source: Scalable Strategies (agentic.md)

### Training Tricks
- **T-LoRA: SVD initialization** - single-image LoRA without overfitting. A - SVD(frozen) + SVD(trainable). Source: T-LoRA (other.md)
- **TARA: token-aware LoRA** - restrict to respective rare tokens for composition. Source: TARA (other.md)
- **TI-UCB** - bandit for LLM arms that improve over time. Source: Bandits workshop (talks)
- **Dynamic reward weighting** - adherence vs style on the fly. Source: RLMR (agentic.md)

### Misc Ideas
- **Template reconstruction from images** - unsolved problem, good toy task. Source: tg notes (talks)
- **Annotate tables first, then reuse** - for large spreadsheets. Source: SheetBrain (agentic.md)
- **Classic OCR + LLM for precise localization** - qwen alone not deterministic. Source: VIG-LLM (agentic.md)

### Reading List
- "Where Good Ideas Come From" - Steven Johnson
- "The Structure of Scientific Revolutions" - Kuhn
- DeepMind AI Co-Scientist paper
- Google ads creation paper
