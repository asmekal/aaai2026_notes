# Talks & Sessions Notes

## Bandits + LLM Workshop (day 2)

### Slides

![PXL_20260121_020316034.jpg](../photos_raw/organized/day2_jan21/PXL_20260121_020316034.jpg) - TI-UCB (bandit which works better if llms-arms improve their performance over time via finetuning/in-context learning/etc whatever)

![PXL_20260121_021222605.jpg](../photos_raw/organized/day2_jan21/PXL_20260121_021222605.jpg) - how to pick data for llm training (so humans don't annotate just everything)

![PXL_20260121_030507752.jpg](../photos_raw/organized/day2_jan21/PXL_20260121_030507752.jpg) - just a modern take on decomposition (one of many)

![PXL_20260121_032649426.jpg](../photos_raw/organized/day2_jan21/PXL_20260121_032649426.jpg) - example setup with multiagent system where bandit picks agents/skills etc combinations like that (just idea)

![PXL_20260121_033822999.jpg](../photos_raw/organized/day2_jan21/PXL_20260121_033822999.jpg) - overview & takeaways

### Main notes

- TI-UCB (from paper) as a method to pick which LLM to use (the thing is LLM will improve over time if finetuning is happening  so in TI-UCB they just adjust for expected reward instead of actual current one)
- double TS (top2 Thompson sampling out of N to show to humans to annotate for LLM finetunes - can't show everything because humans are high quality annotators. llm as judge somewhat stucks in a loop)
- the paper which compared 2arm selection (with llms vs traditional bandits) - llms converge but don't outperform good bandits (though the right way to solve this with llm might be to prompt for specific code to do it - but bandits just work and while llm classifier is fine baseline for cost efficienty [and speed!] can use bandit beyond the PoC)

---

## "What to Learn" Keynote - Peter Stone (day 3)

### Slides

![PXL_20260122_062102367.MP.jpg](../photos_raw/organized/day3_jan22/PXL_20260122_062102367.MP.jpg)

![PXL_20260122_062544650.jpg](../photos_raw/organized/day3_jan22/PXL_20260122_062544650.jpg) - talk which was useful on 'what to learn', just some pointers from it

### Main notes

- (from 'what' keynote) Auto-curriculum learning (agent can specify subtasks for itself to learn if the main task is too hard now). Kind of way to make progress for any problem. I've taken just the idea itself as useful (their methods is some tricky rl but baseline should be just llm agent prompted for that thing specifically if task is hard or smth)
	- the 'what' things possible in the talk are mostly - proxies if the main task is too hard, learning to interact with other agents productively, learning from humans anyhow, situations when the future main task is unknown and agent should learn different things just in case
	- in practice the method seems to allow RL agents to train faster and in more meaningful way (he shared examples)

---

## Education/Motivation Keynote - Squirrel AI (day 6)

### Slides

![PXL_20260125_061750461.jpg](../photos_raw/organized/day6_jan25/PXL_20260125_061750461.jpg) - from one of the keynotes - just an important dimension of the data ('human desires and fears'). the talk was about educational stuff (how to motivate students work in his learning app during sessions), but should be generally important for anything which interacts with humans (or makes content/etc)

---

## B5 Bridge Session (day 1)

### First invited talk - (May) Fung

From main notes:
- said she's open to talk when she arrives finally
- proactiveness (agent not just reacts to the environment but takes initiative to achieve it's goal - there's tradeoff but useful property)
- random idea - maybe starting from adding new agent every time you see new issue/direction ignored. [and there'd be some kind of merge step later to combine similar criteria to less agents]
- I like one of her questions for future research (how to adapt communication strategy in multi-agent system dynamically depending on the task? i.e. the loop/scheme shouldn't be rigid in theory and would be dynamically defined. I think there's simple baseline, not sure about more advanced solution make sense before we have really really a lot of data to test this on. so in practice most would regress to baseline [which is vybe-decide ones from human / ai perspective - common sense definition basically])

### 3rd talk (industrial) - Bary Huang (pixmojo cto)

From main notes:
- told how they record human sessions with ai (for recruiting as one of the interviews) and rate efficiency with llm judges.
	- I feel like it'd be more useful to do this for the human performance optimization instead of interviews (like you can run it inside companies and share learnings from top performers. or do a few demo sessions with some top ai users of opensource libraries and just record their process)

### Slides

![PXL_20260120_031711767.jpg](../photos_raw/organized/day1_jan20/PXL_20260120_031711767.jpg) - just high level things to consider

![PXL_20260120_035043385.jpg](../photos_raw/organized/day1_jan20/PXL_20260120_035043385.jpg) - somewhat naive divide & conquer (subagent per each node in graph and they exchange messages with all neighbouring nodes) but works in principle (shortest path / etc tasks like that don't degrade in performance with larger graphs unlike vanilla llm). maybe as idea in principle (not efficient of course)

![PXL_20260120_052133183.jpg](../photos_raw/organized/day1_jan20/PXL_20260120_052133183.jpg) - that's from random presented who claimed visual instructions for labelling (attach an image of an instruction, or pdf I guess would also work since claude reads them as images) instead of raw text - works better than just text (or easier to setup). good to try in some cases I guess (few shot examples for each of the classes or each type of issues possible, etc - should be easier to explain this way)

![PXL_20260120_061750129.jpg](../photos_raw/organized/day1_jan20/PXL_20260120_061750129.jpg) - just a possible decomposition of interactions, can be useful to think like that in some cases in designing agentic applications

![PXL_20260120_070135296.jpg](../photos_raw/organized/day1_jan20/PXL_20260120_070135296.jpg) - book recommendation (this guy had a good presentation so maybe book is decent)

### Related from main notes

- funny paper about decomposition of problems in a graph - they say that they spawn subagent per each node in a graph and when subagents exchange messages with neighbours. and this way (even though hilariously inefficient) the performance doesn't degrade on standard tasks (unlike with stupid baselines) even on 1k+ nodes for smth like shortest path/etc toy problems with exact algorithm known

---

## AI for Scientific Research Workshop (day 7)

*attended partially, probably most useful part of the conference for me*

### Open questions (no answers)
- 1)why models do stupid systematic mistakes on longer tasks (even with reflection/checking)
- 2)how to minimize message buffer (what human should read to verify and write to specify) for overnight experiments

### 1st talk - Open-ended long research tasks (AI2)

(slides are self-explanatory)

![PXL_20260126_012821569.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_012821569.jpg)

![PXL_20260126_012904485.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_012904485.jpg)

![PXL_20260126_013218780.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_013218780.jpg)

![PXL_20260126_013340838.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_013340838.jpg)

### 2nd talk - Research automation stages

(all stages & individual stage automation attempts, I have more notes in other place I guess)

![PXL_20260126_014911888.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_014911888.jpg)

![PXL_20260126_015813143.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_015813143.jpg)

![PXL_20260126_015826971.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_015826971.jpg)

![PXL_20260126_020334053.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_020334053.jpg)

![PXL_20260126_020523357.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_020523357.jpg)

![PXL_20260126_020848069.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_020848069.jpg)

#### From main notes (2nd speaker)
- survey gen with llms (agentic) is still below human level
- there's aixiv with AI written and reviewed papers (some kind of auto analysis+even conference on that in 2025 already)
- deep scientist managed to beat sota (but on some specific domain and it was kind of brainstorm with days of compute in attempts - Brute force search of sorts with low success chance)
- He answered to just try implement ideas as a method of evaluation lol
- For which parts of the process are bottleneck basically replied he doesn't know as it's difficult to analyze

### 3rd talk - Research via ideation -> execution

![PXL_20260126_040047032.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_040047032.jpg)

![PXL_20260126_040151103.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_040151103.jpg)

![PXL_20260126_041831574.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_041831574.jpg)

![PXL_20260126_042831771.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_042831771.jpg)

![PXL_20260126_042957451.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_042957451.jpg)

![PXL_20260126_043050329.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_043050329.jpg)

#### From main notes (4th - PhD guy)
- for ideas (my though) maybe eval them not in a vacuum but with some supporting evidence - that would likely improve ranking (might still be not very good but likely better than random)
- also for idea generation - maybe prompt llm for all specific parts of the system (to list them hierarchically and to suggest how to improve things in isolation - should make a lot more ideas)
- also likely we want order of magnitude better results kind of ideas not half percent in 1 dataset improvements. Not sure we can do this kind of stuff Right now anywhere
- his future work is good ideas (see photos)

### 4th talk - Centaurus keynote

![PXL_20260126_075845493.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_075845493.jpg)

![PXL_20260126_080329248.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_080329248.jpg)

![PXL_20260126_080428873.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_080428873.jpg) - likely good book (to save)

![PXL_20260126_080513104.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_080513104.jpg) - likely good book (to save)

![PXL_20260126_081411401.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_081411401.jpg)

![PXL_20260126_081508608.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_081508608.jpg)

![PXL_20260126_081620033.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_081620033.jpg)

![PXL_20260126_081738824.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_081738824.jpg)

![PXL_20260126_081927411.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_081927411.jpg)

![PXL_20260126_082410478.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_082410478.jpg)

![PXL_20260126_082824689.MP.jpg](../photos_raw/organized/day7_jan26/PXL_20260126_082824689.MP.jpg)

#### From main notes (last keynote)
- "research too fast?" - definetely there're issues of being in a constant race
- regression to the mean - is what's likely to happen if we give llms full autonomy (things which are often would be more often and long tails would disappear basically). I think there's a way around it with the right prompting approach (conditional on fields/etc) but it is a risk if you do things blindly yes
- literature
	- Steven Johnson (author of notebook lm) - where good ideas come from
	- Kuhn - the structure of scientific revolution
- red light/green light for thinking what to do in research (green - let your mind wonder, branstorm mode. red - filter out things)
- 'centaurus collapse' - don't just degrade into slop you don't understand, you should be a meaningful contributor in the system (for now at least)

---

## MAS Oral + Misc Talks (day 8)

### MAS oral1 (from main notes)
- problem was how to decide on multi agent collaboration graph
- The method was to have 1-1 chats between different models to see which ones are closely aligned - when use some threshold to do the edge when kind of cluster the graph. The clusters are teams.
- I asked if it made sense to just keep 1 team member for simplicity - the guy probably didn't understand but his point was potentially (don't think really) the models have different specializations (eg med+math).
- The hypothesis (unchecked as for me) is that if models have more disagreement it's not very productive/good (can be just the opposite from my intuition)
- the idea of agent clustering & the hypothesis on agreement/disagreement influencing productivity are potentially useful

### Slides

![PXL_20260127_034446140.jpg](../photos_raw/organized/day8_jan27/PXL_20260127_034446140.jpg) - deepmind ai co-scientist (another paper recommendation)

![PXL_20260127_040446361.jpg](../photos_raw/organized/day8_jan27/PXL_20260127_040446361.jpg) - google paper on ads creation (another paper recommendation)

---

## Misc from main notes

### General quotes
- "If only we can make models not hallucinate that would be very transformative" (rough quote, completely agree)

### Random during a day (probably from some orals)
- For long agents - it's necessary to have dynamic plans (i.e. initial and some of the tasks should be exploration/verification/investigation kind - try and check different things and the next tasks would arise from results but they can't be defined before initial tasks would finish)
- Out plane prompt (??? not sure what prev 3 words meant but the idea next is about building specialist subagents basically, very good at their thing and make them learn kind of just in-context) - potential practical designs for long term working coding/research agents. And more generally - how to do specialist agents (like what ilya mentioned in his talk). Maybe 'what' subtasks + allowing not rigid and more open ended tasks (with some time boxing)

### tg notes misc
- (random dl architecture thoughts) for visual video/image processing can do fast/slow processing similar to humans peripheral/focus vision - i.e. at each point have only rough idea what's on most of the image + good understanding if area in focus. Maybe it's attention for poor but looks easy and convenient. And with 'time' the model can decide what to put into focus. Yes looks really like attention (the last is more generic in a way that it can focus on many different regions at a time but also more wasteful since everything is processed). Maybe an alternative is smth like attn with fast/efficient pruning (like processing all not in focus things with very light level of depth/detail)
- (play around this one maybe - good toy task with actual application in our work) Reconstructing editable template from img/video (for free/easy editing and animation) looks like unsolved problem (esp exactly or near exactly). Can be html or whatever interface language flexible enough
- (specific method for vlm for iterative refinement/etc) Cropping/zoom for iterative editing (e.g. template creation - neat trick to be more precise), just show original+cropped (by crop tool) result to next refine step
