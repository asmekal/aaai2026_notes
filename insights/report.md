# AAAI 2026 Insights Report

## Suggested Sections (edit this shortlist)

### 1. Multi-Agent Design Patterns
- personality-based agents boost collaboration (MAPS, big 5 theory)
- agents too obedient in equal systems (CoSMAC finding)
- agreement/disagreement hypothesis for team productivity
- dynamic communication strategies (not rigid loops)
- [where is it coming from?] topology design matters but methods are heavy/impractical

### 2. Agent Memory & Planning
- save intent alongside raw data for better retrieval (MemGuide)
- git-like rollbacks crucial for long tasks (RCAFlow)
- plan-first > reactive (Beyond ReAct)
- diagonal plans: more detail near-term, loose later (Temporal Diffusion)
- [where is it coming from?] dynamic plans for long agents (initial tasks = exploration, rest emerges)

### 3. Practical Tricks to Try
- analyze-then-generate: prompt model to analyze image attributes first, then generate (MM-R1)
- visual instructions > text for labeling tasks
- group papers by relevance type (bio refs, diffusion refs, etc)
- cropping/zoom for iterative refinement with VLMs (that's what agentic gemini does not by default but a useful pattern sometimes)

### 4. Reasoning & Trust
- reasoning traces aren't trustworthy (right answer, wrong reasoning)
- neither AI nor humans can evaluate idea quality reliably (at least in the vacuum)
- [it's more of a useful model to try for some evals/human review - can you check the poster and see which dimentions they decompose to (or if not in poster - run via subagent to find actual paper and learn from it)] quality has multiple sub-dimensions worth decomposing (VisionReward)
- [where is it coming from?] "thinking skills" vs domain knowledge distinction

### 5. Long-Running Agents & Retention
- [where is it coming from?] image editing degrades after 3-5 sequential steps
- [that's more of what agents can/should model during their work] boredom/retention modeling (2-line model > 1-line)
- [what do you mean here?] specialist subagents for long-term agents
- [it's on what talk I guess, maybe we need to reformulate it. not a task for you just note for me] auto-curriculum: agent specifies subtasks if main task too hard

### 6. Research Automation (AI4Research workshop)
- survey generation still below human level
- brute force search can work (deep scientist, days of compute)
- open questions: why systematic mistakes on long tasks? how to minimize human review buffer?
- implement ideas as evaluation method (speaker's answer)

### 7. Human-AI Collaboration Risks
- centaurus collapse: don't degrade into slop you don't understand
- regression to mean with full LLM autonomy (long tails disappear)
- "good cognitive debt" concept - when is it acceptable?
- proactiveness tradeoffs in agent design

### 8. Training & Optimization Tricks
- T-LoRA: SVD initialization for single-image LoRA without overfitting
- TARA: restrict LoRAs to respective rare tokens for composition
- TI-UCB: bandit for improving LLM arms over time
- process reward models generalize across domains (math → code)
- dynamic reward weighting (adherence vs style)

### 9. Books & Papers to Explore
- "Where Good Ideas Come From" - Steven Johnson (NotebookLM author)
- "The Structure of Scientific Revolutions" - Kuhn
- DeepMind AI Co-Scientist paper
- Google ads creation paper

---

## Notes

(content to be filled after shortlist is finalized)
