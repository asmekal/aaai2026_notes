# AAAI 2026 Insights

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
