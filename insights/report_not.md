# AAAI 2026 Insights - Unsorted & Misc

## All (unsorted)

### From talks_and_sessions.md
1. **Double Thompson Sampling for annotation** - top-2 TS to select examples for human annotation, avoids stuck loops. Source: Bandits workshop
4. **Record human performance for optimization** - record sessions with AI judges to optimize performance, not just interviews. Source: Bary Huang talk
5. **Idea evaluation with supporting evidence** - evaluate ideas with evidence, not in vacuum, likely improves ranking. Source: AI4Research
8. **AIxiv platform** - AI-written and peer-reviewed papers, had conference in 2025. Source: AI4Research
9. **Red light/green light thinking** - green = brainstorm, red = filter. Source: Centaurus keynote
11. **Fast/slow visual processing** - rough understanding of whole + detailed focus area, like human vision. Source: tg notes

### From posters_and_orals.md
13. **Verification between edits** - VLM verification that each step didn't break previous. Source: X-Planner

### From agentic.md (missing)
16. **SAMKE** - self-optimizing system for meta-knowledge discovery. Source: agentic.md
17. **MARS** - multi-agent prompt optimization with Socratic guidance. Source: agentic.md
18. **AgentSwift** - finding MAS under budget constraints with RL. Source: agentic.md
19. **Auditing Benchmarks** - multi-agent slightly better for safety (not dramatic). Source: agentic.md
20. **Research Mentorship** - proactive teacher agent design (rough/basic). Source: agentic.md
21. **Polaris** - complex method for complex enterprise queries, vibe-coded with tuned prompts. Source: agentic.md
23. **LOOM** - personalized proactive LLM tutor design. Source: agentic.md
25. **LLM Collaboration with RL** - training multiagent with RL. Source: agentic.md
26. **SAPO** - self-adaptive process optimization for small reasoners. Source: agentic.md
27. **Xtra-GPT** - context-aware academic paper revision. Source: agentic.md
28. **SciDataMAS** - MAS for messy scientific data management. Source: agentic.md

### From other.md (missing)
29. **StrokeFusion** - useless beyond toy 20 ugly strokes. Source: other.md
30. **Sketch-HARP** - another sketch gen working with few strokes only. Source: other.md
31. **EchoGen** - layout2image and back (autoregressive, not diffusion). Source: other.md
32. **ImagerySearch** - steering video diffusion with VLM feedback. Source: other.md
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
