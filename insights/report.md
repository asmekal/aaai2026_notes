# AAAI 2026 Insights

## All Observations (unsorted)

### Multi-Agent Design
3. **Dynamic communication strategies** - loops shouldn't be rigid. Source: May Fung talk (talks)
4. **Topology design matters but heavy compute** - autoregressive graph generation. Source: ARG-Designer (agentic.md)

### Memory & Planning
6. **Save intent alongside raw data** - improves retrieval. Source: MemGuide (agentic.md)
10. **Dynamic plans for long agents** - initial tasks = exploration, rest emerges. Source: misc notes (talks)

### Long-Running Agents
11. **Boredom/retention modeling** - 2-line model > 1-line. Useful for games, long interactions. Source: Learning User Boredom (agentic.md)
12. **Specialist subagents** - very good at their thing, learn in-context. Related to Ilya mention. Source: misc notes (talks)

### Prompting & Tooling
14. **Visual instructions > text for labeling** - attach image/PDF of instruction. Source: B5 session (talks)
15. **Cropping/zoom for iterative refinement** - show original + cropped to next step. Source: tg notes (talks)
16. **Analyze-then-generate** - prompt to analyze image attributes first, then generate. Better without training. Source: MM-R1 (other.md)
17. **Auto-tune docs for tool calls** - reduce syntax failures. Source: Verification-Guided (agentic.md)

### Evaluation & Quality
18. **Quality sub-dimensions** - stability, composition, fidelity. For DPO/cherry-picking/prompting. Source: VisionReward (other.md)
19. **Group papers by relevance type** - bio refs, diffusion refs separately. Source: Verification Burden (agentic.md)
20. **Entropy-based retrieval** - high-entropy may be more important than just similarity. Source: Scalable Strategies (agentic.md)

### Training Tricks
21. **T-LoRA: SVD initialization** - single-image LoRA without overfitting. A - SVD(frozen) + SVD(trainable). Source: T-LoRA (other.md)
22. **TARA: token-aware LoRA** - restrict to respective rare tokens for composition. Source: TARA (other.md)
23. **TI-UCB** - bandit for LLM arms that improve over time. Source: Bandits workshop (talks)
24. **Process rewards generalize** - math → code, learns thinking patterns. Best-of-n better with limited compute. Source: LongCat (agentic.md)
25. **Dynamic reward weighting** - adherence vs style on the fly. Source: RLMR (agentic.md)

### Research Automation
26. **Brute force search can work** - deep scientist beat SOTA with days of compute. Source: AI4Research (talks)
27. **Implement ideas as evaluation** - speaker's answer to "how to evaluate". Source: AI4Research (talks)
28. **Open question: minimize human review buffer** - for overnight experiments. Source: AI4Research (talks)

### Human-AI Collaboration
29. **Centaurus collapse** - don't degrade into slop you don't understand. Source: Centaurus keynote (talks)
30. **Regression to mean** - full autonomy → long tails disappear. Mitigate with conditional prompting. Source: Centaurus keynote (talks)
31. **Proactiveness tradeoffs** - agent takes initiative vs just reacts. Source: May Fung talk (talks)

### Misc Ideas
32. **LLMs biased toward mental tasks** - humans pick social/physical, AI picks mental. Source: Mind the Gap (agentic.md)
33. **Template reconstruction from images** - unsolved problem, good toy task. Source: tg notes (talks)
34. **Annotate tables first, then reuse** - for large spreadsheets. Source: SheetBrain (agentic.md)
35. **Classic OCR + LLM for precise localization** - qwen alone not deterministic. Source: VIG-LLM (agentic.md)
36. **"If only we can make models not hallucinate"** - would be transformative. Source: misc quote (talks)

### Reading List
37. "Where Good Ideas Come From" - Steven Johnson
38. "The Structure of Scientific Revolutions" - Kuhn
39. DeepMind AI Co-Scientist paper
40. Google ads creation paper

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
