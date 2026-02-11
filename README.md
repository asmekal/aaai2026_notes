# AAAI 2026 Conference Notes

Personal notes and insights from AAAI 2026 (Singapore, Jan 20-27).

## Where to look

Everything useful is in **[`insights/`](insights/)**:

- **[`insights/presentation.md`](insights/presentation.md)** - key takeaways structured for presentation, with poster/slide photos
- **[`insights/report.md`](insights/report.md)** - same insights as a compact text report (no images) - prompt/agentic-related
- **[`insights/report_not.md`](insights/report_not.md)** - unsorted items, misc papers/topics (non agentic or less useful), and reading list
- `insights/agentic.md` - source notes on agentic papers (posters/orals)
- `insights/other.md` - source notes on non-agent papers
- `insights/human_summary_raw/` - raw handwritten notes from talks and sessions

Everything else in the repo is intermediate data used to prepare for/parse the conference program (schedules, CSVs, parsed session descriptions, etc.) and can be ignored.

---

## Presentation (key insights with photos)

### Prompting

- **Visual instructions > text for labeling** - attach image/PDF of instruction. Source: B5 session (talks)
- **Analyze-then-generate** - prompt to analyze image attributes first, then generate. Better without training. Source: MM-R1
- **Sequential image editing degrades after 3-5 steps** (but in 1 chat, if fresh chat seems to work (c) X-Planner author)
- **Cropping/zoom for iterative refinement** - show original + cropped to next step
- **Quality sub-dimensions** - stability, composition, fidelity. For DPO/cherry-picking/prompting. Source: VisionReward
- **DragNeXt** - interesting UX for drag-based editing, requires custom modeling

### Models capabilities

- **"If only we can make models not hallucinate"** - would be transformative
- **LLM reasoning traces are not trustworthy** - several consecutive flaws can lead to magically correct answer. Shown for small models but likely applies to large ones too
- **LLMs can't reliably evaluate idea quality (in a vacuum)** - neither AI nor humans can evaluate which ideas are promising. Evaluation methodology in ideation papers is fundamentally flawed
  - Brute force search can work - deep scientist beat SOTA with days of compute
  - Implement ideas as evaluation - speaker's answer to "how to evaluate"
  - Need 10x ideas, not 0.5% on one dataset
  - Hierarchical prompt decomposition - list system parts hierarchically, suggest improvements in isolation
- **LLMs biased toward mental tasks** - humans pick social/physical, AI picks mental
- **Regression to mean** - full autonomy means long tails disappear. Mitigate with conditional prompting
- **Agents are too obedient in decentralized systems** - in equal multi-agent setups, agents obey others even if it leads to defeat
- **Self-consistency for solution correctness** - generate few solutions, check similarity for confidence (~1/3 cases consistently wrong though)

### Agentic AI

- **Learning "thinking skills"** - combine thinking approaches via MCTS, use surviving combinations. Like skills vs domain knowledge
  - Process rewards generalize math to code, learns thinking patterns. Best-of-n better with limited compute
- Planning
  - **Plan-first > reactive** - generate rough algorithm before action loop
  - **Diagonal plans** - more detail near-term, loose later. Reusable beyond diffusion
  - **Auto-curriculum learning** - agent specifies subtasks if main task too hard
  - **Dynamic plans for long agents** - initial tasks = exploration, rest emerges
- Memory
  - **Save intent alongside raw data** - improves retrieval
- Loop/iteration
  - **Git-like rollbacks crucial** - don't just go forward always

### Multiagent

- Why multiagent > agent
  - **Scalable Graph Reasoning** - divide & conquer with subagent per node, exchange messages with neighbors, doesn't degrade on 1k+ nodes
  - **Personality-based agents boost collaboration** - Big 5 + socratic principles
    - Multi-agent roles increase diversity and quality of ideas
    - Model specialization in teams - models may have different expertise (med vs math)
- Topology
  - **Agreement/disagreement affects team productivity** - cluster by alignment via 1-1 chats
  - **Identify weakest subagent and optimize** - LLM determines which to remove/improve

### Tasks

- **Survey generation still below human level** - agentic survey generation doesn't match human quality yet
- **Long agent tasks have systematic mistakes** - models make stupid systematic mistakes on longer tasks even with reflection/checking. Open question with no clear answer yet

### Open questions

- **"If only we can make models not hallucinate"** - would be transformative
- **Unified Theoretical Framework** - way to think about research agents (no experiments)
- **From Agentic to Autonomous** - high-level thoughts on complex agents, important components

### Useful agentic capabilities

- **Dynamic communication strategies** - loops shouldn't be rigid
- **Boredom/retention modeling** - 2-line model > 1-line. Useful for games, long interactions
- **Specialist subagents** - very good at their thing, learn in-context
- **Human desires and fears dimension** - important for education/motivation, any human-facing system
- **New agent per new issue** - add agent when new direction identified, merge similar later

### Centaurus systems

- **Centaurus collapse** - don't degrade into slop you don't understand
- **Minimize human review buffer** - for overnight experiments
- **Proactiveness tradeoffs** - agent takes initiative vs just reacts

---

## Report (compact, no images)

### Multiagent

- **Personality-based agents boost collaboration** - Big 5 + socratic principles
  - Multi-agent roles increase diversity and higher quality ideas
  - Model specialization in teams - models may have different expertise (med vs math)
- **Scalable Graph Reasoning** - divide & conquer with subagent per node, exchange messages with neighbors, doesn't degrade on 1k+ nodes
- **Agreement/disagreement affects team productivity** - cluster by alignment via 1-1 chats
- **Identify weakest subagent and optimize** - LLM determines which to remove/improve
- **Git-like rollbacks crucial** - don't just go forward always
- **Plan-first > reactive** - generate rough algorithm before action loop
- **Diagonal plans** - more detail near-term, loose later. Reusable beyond diffusion
- **Auto-curriculum learning** - agent specifies subtasks if main task too hard
- **Dynamic plans for long agents** - initial tasks = exploration, rest emerges
- **Save intent alongside raw data** - improves retrieval
- **Learning "thinking skills"** - combine thinking approaches via MCTS, use surviving combinations
  - Process rewards generalize math to code, learns thinking patterns. Best-of-n better with limited compute

### Models capabilities

- **LLM reasoning traces are not trustworthy** - several consecutive flaws can lead to magically correct answer
- **LLMs can't reliably evaluate idea quality (in a vacuum)** - neither AI nor humans can evaluate which ideas are promising
  - Brute force search can work - deep scientist beat SOTA with days of compute
  - Implement ideas as evaluation
  - Need 10x ideas, not 0.5% on one dataset
  - Hierarchical prompt decomposition - list system parts hierarchically, suggest improvements in isolation
- **Regression to mean** - full autonomy means long tails disappear
- **Agents are too obedient in decentralized systems**
- **LLMs biased toward mental tasks** - humans pick social/physical, AI picks mental
- **Self-consistency for solution correctness** - generate few solutions, check similarity for confidence

### Tasks

- **Survey generation still below human level**
- **Long agent tasks have systematic mistakes** - open question with no clear answer yet

### Prompting

- **Sequential image editing degrades after 3-5 steps**
- **Visual instructions > text for labeling** - attach image/PDF of instruction
- **Cropping/zoom for iterative refinement** - show original + cropped to next step
- **Analyze-then-generate** - prompt to analyze image attributes first, then generate
- **Quality sub-dimensions** - stability, composition, fidelity
- **DragNeXt** - interesting UX for drag-based editing

### Open questions

- **"If only we can make models not hallucinate"** - would be transformative
- **Unified Theoretical Framework** - way to think about research agents
- **From Agentic to Autonomous** - high-level thoughts on complex agents

### Useful agentic capabilities

- **Dynamic communication strategies** - loops shouldn't be rigid
- **Boredom/retention modeling** - 2-line model > 1-line. Useful for games, long interactions
- **Specialist subagents** - very good at their thing, learn in-context
- **Human desires and fears dimension** - important for education/motivation
- **New agent per new issue** - add agent when new direction identified, merge similar later

### Centaurus systems

- **Centaurus collapse** - don't degrade into slop you don't understand
- **Minimize human review buffer** - for overnight experiments
- **Proactiveness tradeoffs** - agent takes initiative vs just reacts

---

## Unsorted & Misc

### From talks & sessions
- **Double Thompson Sampling for annotation** - top-2 TS to select examples for human annotation, avoids stuck loops
- **Record human performance for optimization** - record sessions with AI judges to optimize performance, not just interviews
- **Idea evaluation with supporting evidence** - evaluate ideas with evidence, not in vacuum, likely improves ranking
- **AIxiv platform** - AI-written and peer-reviewed papers, had conference in 2025
- **Red light/green light thinking** - green = brainstorm, red = filter
- **Fast/slow visual processing** - rough understanding of whole + detailed focus area, like human vision

### From posters & orals
- **Verification between edits** - VLM verification that each step didn't break previous

### Misc papers (agentic)
- SAMKE - self-optimizing system for meta-knowledge discovery
- MARS - multi-agent prompt optimization with Socratic guidance
- AgentSwift - finding MAS under budget constraints with RL
- Auditing Benchmarks - multi-agent slightly better for safety (not dramatic)
- Research Mentorship - proactive teacher agent design (rough/basic)
- Polaris - complex method for complex enterprise queries, vibe-coded with tuned prompts
- LOOM - personalized proactive LLM tutor design
- LLM Collaboration with RL - training multiagent with RL
- SAPO - self-adaptive process optimization for small reasoners
- Xtra-GPT - context-aware academic paper revision
- SciDataMAS - MAS for messy scientific data management

### Misc papers (other)
- StrokeFusion, Sketch-HARP - sketch generation (toy scale only)
- EchoGen - layout2image and back
- ImagerySearch - steering video diffusion with VLM feedback
- MCIE - LLM decomposition into bbox + sequential edits
- RetouchAgent, PerTouch - retouch agents (vibe-coded)
- InterCoser - diffusion for 3D character wearable objects
- CoMA - multi-modal agents for 3D human motion generation
- StoryBox - multi-agent simulation for long-form stories
- FilmSceneDesigner - procedural film scene generation
- SlideTailor - slide personalization via prev examples + templates
- DeepResearcher - vibe approach for reports/infographics
- E-commerce Generation - synthetic data for digital products

### Misc ideas
- **Topology design matters but heavy compute** - autoregressive graph generation
- **Auto-tune docs for tool calls** - reduce syntax failures
- **Group papers by relevance type** - bio refs, diffusion refs separately
- **Entropy-based retrieval** - high-entropy may be more important than just similarity
- **T-LoRA: SVD initialization** - single-image LoRA without overfitting
- **TARA: token-aware LoRA** - restrict to respective rare tokens for composition
- **TI-UCB** - bandit for LLM arms that improve over time
- **Dynamic reward weighting** - adherence vs style on the fly
- **Template reconstruction from images** - unsolved problem, good toy task
- **Annotate tables first, then reuse** - for large spreadsheets
- **Classic OCR + LLM for precise localization** - qwen alone not deterministic

### Reading list
- "Where Good Ideas Come From" - Steven Johnson
- "The Structure of Scientific Revolutions" - Kuhn
- "Multi-Agent Reinforcement Learning: Foundations and Modern Approaches" - Albrecht, Christianos, Schafer
- DeepMind AI Co-Scientist paper
- Google ads creation paper ("ACAI for SBOs")
- AiraXiv - AI-generated research platform

---

## Repo structure

```
insights/                  # <-- all useful output
  presentation.md          # key takeaways with poster/slide photos
  report.md                # compact text report (no images)
  report_not.md            # unsorted items, misc papers, reading list
  agentic.md               # source notes on agentic papers
  other.md                 # source notes on non-agent papers
  human_summary_raw/       # raw handwritten notes from talks/sessions
photos_raw/                # conference photos organized by day
  organized/day1_jan20/    # photos + .txt annotations per day
  ...
  original/                # original unprocessed photos

# Everything below is intermediate parsing / conference prep:
bridges/                   # parsed bridge session descriptions
tutorials/                 # parsed tutorial descriptions
workshops/                 # parsed workshop descriptions
labs/                      # parsed lab descriptions
main_track/                # main track data
schedule/                  # schedule data
*.csv, *.pdf, *.py         # raw program data and parsing scripts
```
