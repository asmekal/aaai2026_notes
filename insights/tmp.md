# Agentic Papers

## Multi-Agent Systems & Topology

### [a demonstration that divide & conquer can bring quality even though inefficient] Scalable and Accurate Graph Reasoning with LLM-Based Multi-Agents
- somewhat naive divide & conquer (subagent per each node in graph and they exchange messages with all neighbouring nodes) but works in principle (shortest path / etc tasks like that don't degrade in performance with larger graphs unlike vanilla llm). maybe as idea in principle (not efficient of course)

![](../photos_raw/organized/day1_jan20/PXL_20260120_035043385.jpg)

### [how to optimize multi agent system - check which subagents perform worse by random subsampling and prune/adjust] HiveMind: Contribution-Guided Online Prompt Optimization of LLM Multi-Agent Systems
- (the chinese guy who couldn't answer questions and asked to write him on emain) - llm to determine which of the subagent is the weakest and when remove/optimize these parts (the overall idea is valid though don't trust the implementation being reliable in reality. would work better once llms improve further though)

![](../photos_raw/organized/day4_jan23/PXL_20260123_044917393.jpg)

### [training based for agentic topology - only as ref] ARG-Designer: ...Automatic Multi-agent Communication Topology Design via Autoregressive Graph Generation
- how to figure out topology for multi agent system. looks vibe coded and method is somewhat heavy compute so not really practical. but maybe ok to look for references

![](../photos_raw/organized/day5_jan24/PXL_20260124_053748152.MP.jpg)

### [evidence that incorporating some psychology and personalities for subagents can boost performance] MAPS: Multi-Agent Personality Shaping for Collaborative Reasoning
- they designed multiagent system based on 'big 5 personality theory and socratic principles' basically giving agents different personalities and it boosted the collaboration / output quality. likely good idea

![](../photos_raw/organized/day6_jan25/PXL_20260125_051655311.jpg)

### [another role setup for subagents which boosts diversity/etc subjectively] Beyond Brainstorming: What Drives High-Quality Scientific Ideas? Lessons from Multi-Agent Collaboration
- paper suggests multi-agent system with specific roles to increase diversity & quality of ideas. evaluation is flawed though (neigther ais or humans can't evaluate which ideas are promising reliabley - there's data on that). the idea for diversity via multi-agent still makes sense from common sense of course
- (from main notes) methodology in evaluation is not right since ai or human can't eval but method of multi-agent coming with ideas is potentially useful yes

![](../photos_raw/organized/day7_jan26/PXL_20260126_072522036.jpg)

### CoSMAC: A Benchmark for Evaluating Communication and Coordination in LLM-Based Agents
- in a game with chat multi-agent setup (each agent controls it's entity, no centralized controller) the agents tend to obey what other agents ask them to do even if that leads to defeat. generally applicable for 'equal' systems I guess

![](../photos_raw/organized/day8_jan27/PXL_20260127_073903776.MP.jpg)

### Auditing Generative AI Benchmarks with a Multi-Agent Compliance System
- did some improvement vs single-agent on safety with multi-agent though not dramatic and likely other simple systems should perform similarly (my guess, completly groundless)

![](../photos_raw/organized/day7_jan26/PXL_20260126_043948135.jpg)

---

## Agent Memory & Planning

### MemGuide: Intent-Driven Memory Selection for Goal-Oriented Multi-Session LLM Agents
- a bit different way to structure agent's memory (saving intent as well not just raw info). might be useful in some cases to think like this or adjust the memory storage for retrieval in some other way

![](../photos_raw/organized/day5_jan24/PXL_20260124_040512608.jpg)

### RCAFlow: A Workflow-Informed Hierarchical Planning Multi-Agent System for Root Cause Analysis
- git-like agentic system which combines planner/etc. likely vibe coded but benefits looks significant from benchmarks - so probably useful. a bit tricky to do on the engineering side but promising idea (allows rollbacks to the system w/o just only going forward always which seems like crucial component)

![](../photos_raw/organized/day6_jan25/PXL_20260125_052705658.jpg)

### Beyond ReAct: A Planner-Centric Framework for Complex Tool-Augmented LLM Reasoning
- move to other. paper on finetuning mostly
- (from main notes) so instead of action->feedback->action->… they generate plan first (kinda like generate rough algorithm) and this presumably helps somewhat

![](../photos_raw/organized/day3_jan22/PXL_20260122_050839212.jpg)

---

## Agent Optimization & Self-Improvement

### SAMKE: An Open-Ended Autonomous Foundation-Model-Based Agent for Meta-Knowledge Discovery and Learning
- one of the approaches to self-optimizing system (didn't look deep into it, can be not that intelligent as it's workshop paper)

![](../photos_raw/organized/day2_jan21/PXL_20260121_040734627.jpg)

### MARS: Multi-Agent Adaptive Reasoning with Socratic Guidance for Automated Prompt Optimization
- authors failed to comment how it compares to DSPy/etc prompt optimization sota. maybe keep for ref but unlikely very useful

![](../photos_raw/organized/day5_jan24/PXL_20260124_040802596.jpg)

### AgentSwift: Efficient LLM Agent Design via Value-Guided Hierarchical Search
- a bit fancy paper which solves finding MAS under budget constraint with some rl involved, I guess useful for looking for similar literature

![](../photos_raw/organized/day6_jan25/PXL_20260125_052225081.jpg)

### Verification-Guided Context Optimization for Tool Calling via Hierarchical LLMs-as-Editors
- how to auto-tune system (upd docs/etc) to make tool calls fail (because of incorrect llm syntax) less - though claude is good at figuring things out so likely not very important

![](../photos_raw/organized/day7_jan26/PXL_20260126_050351187.jpg)

---

## Reasoning & Thinking

### AStar: Boosting Multimodal Reasoning with Automated Structured Thinking
- astar paper (the idea is to make a few 'thinking approaches' - i.e. useful tricks/techniques, when on some dataset combine them in some ways with MCTS to try to beat problems to correct answer - and use some of the most useful/surviving combinations later. the method is useful I guess in some shape or form. it's like 'thinking skills' basically instead of 'hard skills' on how to work with something. I guess large models should learn that implicitly but some prompting may help extract more out of them)

![](../photos_raw/organized/day3_jan22/PXL_20260122_045211798.MP.jpg)

### Small Models - Right for the Wrong Reasons: Process Verification for Trustworthy Agents
- just an illustration that reasoning is bullshit and not really followed (several consequitive flaws lead to magically correct answer). shown for small models but for large should be similar. known result though

![](../photos_raw/organized/day8_jan27/PXL_20260127_025556607.jpg)

### Mind the Gap: The Divergence Between Human and LLM-Generated Tasks
- poster on ai vs human generated tasks
- (from main notes) llms if promped free-form has their biases for task choice vs humans (in particular humans would choose social and physical things mostly while ai would barely do any of both and pick mostly just mental things)

![](../photos_raw/organized/day3_jan22/PXL_20260122_070645866.jpg)

---

## Research & Scientific Agents

### A Unified Theoretical Framework for AI-Empowered Research: Unifying Processes, Collaborations, and Thinking Paradigms
- just one of the way to think about agents for research (no experiments but not bad, potentially leads you to some designs)

![](../photos_raw/organized/day7_jan26/PXL_20260126_024020711.jpg)

### From Verification Burden to Trusted Collaboration: Design Goals for LLM-Assisted Literature Reviews
- the author's idea was to incorporate some kind of usage feedback from researchers (system provide them references & they comment) but I was skeptical about the exact setup (people just wouldn't use such a system if quality is below threshold). among useful ideas - group papers by type of relevance (e.g. for bio-diffusion papers would be bio refs & diffusion refs & maybe smth else etc) which is generally applicable trick (though obvious)

![](../photos_raw/organized/day7_jan26/PXL_20260126_024824894.jpg)

### Evaluation of LLM Agents for Research Mentorship
- some idea how to do a bit more proactive teacher agent (though quite rough and basic so not very informative)

![](../photos_raw/organized/day7_jan26/PXL_20260126_072342983.jpg)

---

## Enterprise & Data Agents

### Polaris: Multi Agentic System for Conversational Enterprise Analytics
- (more) complex method which performs better on (more) complex queries to enterprice data. on simple queries everything works w/o much thought. ~vibe-coded with tuned prompts

![](../photos_raw/organized/day7_jan26/PXL_20260126_044946464.jpg)

### Scalable Strategies for Agentic AI to Handle Long-Tail Enterprise Use Cases
- rag which extracts by entropy (not just similarity). idea is high-entropy entries can be more important from information perspective. in practice you'd balance entropy/similarity. the setup doesn't consider that ref text maybe from llm. I guess idea is valid in principle but unlikely very useful in practice

![](../photos_raw/organized/day7_jan26/PXL_20260126_071920972.MP.jpg)

### SheetBrain: A Neuro-Symbolic Agent for Accurate Reasoning over Complex and Large Spreadsheets
- just an example how to work with large tables (mainly annotate first and when reuse that properly instead of looking at everything). makes sense but on the level of obvious things

![](../photos_raw/organized/day6_jan25/PXL_20260125_053631428.jpg)

---

## Education & Personalization

### LOOM: Personalized Learning Informed by Daily LLM Conversations Toward Long-Term Mastery...
- one of the ways on personalized education (learning/tutor), kind of not very different from the app. early work but maybe interesting ideas/thoughts
- (from main notes) just a rough idea of how llm tutor which is proactive may look like (phylosophising by master student - not anything deep)

![](../photos_raw/organized/day8_jan27/PXL_20260127_031454252.jpg)

### Learning User Boredom Thresholds for a Conversational Robot
- first of all the title is good on it's own. on the actual paper modeling with 2 lines instead of 1 also makes sense. I guess very useful (problem at least, don't know about the method) e.g. in games, etc systems which require long interactions. interesting how to model long-term retention (now this is a huge problem for every business) - not in the paper though but may look for pointers for it

![](../photos_raw/organized/day7_jan26/PXL_20260126_031736863.MP.jpg)

---

## Creative Writing

---

## Document Understanding

### VIG-LLM: Enhancing Visual Grounding Capabilities in Closed-Box LLMs for Document Information Extraction...
- combined some classic ocr tricks to detect segments of text in documents with llm for more precise localization (they say llm can detect e.g. qwen but it'd not be super precise and with that system it kind of works better. I guess model is available but didn't check)
- (from main notes) they had some mix of classic cv & qwen for precise localization of text on the image (author said qwen itself is not deterministic and would miss some of the time). not sure if their approach is smart/optimal but can ask llm

![](../photos_raw/organized/day8_jan27/PXL_20260127_074750297.jpg)

---

## Agent Design & Theory

### From Agentic AI to Autonomous Agents
- some structured thoughts on proper complex agents, listing some issues and potential important components on high level

![](../photos_raw/organized/day8_jan27/PXL_20260127_075027474.jpg)

---

## Other

### LLM Collaboration with Multi-Agent Reinforcement Learning
- training multiagent with rl. move to other

![](../photos_raw/organized/day5_jan24/PXL_20260124_040309949.jpg)

### SAPO: Self-Adaptive Process Optimization Makes Small Reasoners Stronger

![](../photos_raw/organized/day5_jan24/PXL_20260124_054216550.jpg)

### LongCat: From Mathematical Reasoning to Code: Generalization of Process Reward Models in Test-Time Scaling
- how to do better with Process Model Rewards (rewards for how llm is thinking not for completion) - they study different setups (on opensource model though only) and suggest training with best-of-n is better if you have not too much compute. also they notice the llm learns to generalize from 1 task to others since it seems to learn thinking patterns instead of specific things for domain (their math vs coding setup demonstrates that)

![](../photos_raw/organized/day6_jan25/PXL_20260125_052942384.jpg)

### RLMR: Reinforcement Learning with Mixed Rewards for Creative Writing
- heuristic for reward weighting dynamically (reward for creative writing consists of 'adherence' and 'style' roughly - so they weight it on the fly depending on what's more important. results a bit better). might be reusable trick

![](../photos_raw/organized/day6_jan25/PXL_20260125_053408680.jpg)

### Xtra-GPT: LLMs for Context-Aware and Controllable Academic Paper Revision...

![](../photos_raw/organized/day7_jan26/PXL_20260126_072656689.jpg)

### SciDataMAS: LLM-Driven MAS for Scientific Data Management
- retrieval system from db (biggest challenge was to structure it properly because data is messy in that lab). just for reference in other, not very insightful

![](../photos_raw/organized/day4_jan23/PXL_20260123_053709068.jpg)
