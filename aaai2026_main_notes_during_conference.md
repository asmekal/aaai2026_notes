# aaai main notes


tue (workshops 2)

- “If only we can make models not hallucinate that would be very transformative” (rough quote, completely agree)
- MAS oral1
	- problem was how to decide on multi agent collaboration graph
	- The method was to have 1-1 chats between different models to see which ones are closely aligned - when use some threshold to do the edge when kind of cluster the graph. The clusters are teams.
	- I asked if it made sense to just keep 1 team member for simplicity - the guy probably didn't understand but his point was potentially (don't think really) the models have different specializations (eg med+math).
	- The hypothesis (unchecked as for me) is that if models have more disagreement it's not very productive/good (can be just the opposite from my intuition)
	- the idea of agent clustering & the hypothesis on agreement/disagreement influencing productivity are potentially useful
- posters
	- ViG-LLM (has photo) - they had some mix of classic cv & qwen for precise localization of text on the image (author said qwen itself is not deterministic and would miss some of the time). not sure if their approach is smart/optimal but can ask llm
	- LOOM (has photo) - just a rough idea of how llm tutor which is proactive may look like (phylosophising by master student - not anything deep)

mon (workshops 1)

AI for scientific research workshop (attended partially, probably most useful part of the conference for me)
- No answers but
	- 1)why models do stupid systematic mistakes on longer tasks (even with reflection/checking)
	- 2)how to minimize message buffer (what human should read to verify and write to specify) for overnight experiments
- 2nd speaker
	- survey gen with llms (agentic) is still below human level
	- there's aixiv with AI written and reviewed papers (some kind of auto analysis+even conference on that in 2025 already)
	- deep scientist managed to beat sota (but on some specific domain and it was kind of brainstorm with days of compute in attempts - Brute force search of sorts with low success chance)
	- He answered to just try implement ideas as a method of evaluation lol
	- For which parts of the process are bottleneck basically replied he doesn't know as it's difficult to analyze
- 4th (PhD guy)
	- for ideas (my though) maybe eval them not in a vacuum but with some supporting evidence - that would likely improve ranking (might still be not very good but likely better than random)
	- also for idea generation - maybe prompt llm for all specific parts of the system (to list them hierarchically and to suggest how to improve things in isolation - should make a lot more ideas)
	- also likely we want order of magnitude better results kind of ideas not half percent in 1 dataset improvements. Not sure we can do this kind of stuff Right now anywhere
	- his future work is good ideas (see photos)
- last keynote
	- “research too fast?” - definetely there’re issues of being in a constant race
	- regression to the mean - is what’s likely to happen if we give llms full autonomy (things which are often would be more often and long tails would disappear basically). I think there’s a way around it with the right prompting approach (conditional on fields/etc) but it is a risk if you do things blindly yes
	- literature
		- Steven Johnson (author of notebook lm) - where good ideas come from
		- Kuhn - the structure of scientific revolution
	- red light/green light for thinking what to do in research (green - let your mind wonder, branstorm mode. red - filter out things)
	- ‘centaurus collapse’ - don’t just degrade into slop you don’t understand, you should be a meaningful contributor in the system (for now at least)
posters
- ‘beyond brainstorming’ (has photo) - methodology in evaluation is not right since ai or human can’t eval but method of multi-agent coming with ideas is potentially useful yes
- ? enthropy as rag aux retrieval method (most surprising things). not working / checked with untrustworthy info (i.e. llm-generated / possibly hallucinated)

sun (last day of main conf)

sat

random during a day (probably from some orals)
- For long agents - it's necessary to have dynamic plans (i.e. initial and some of the tasks should be exploration/verification/investigation kind - try and check different things and the next tasks would arise from results but they can't be defined before initial tasks would finish)
- Out plane prompt (??? not sure what prev 3 words meant but the idea next is about building specialist subagents basically, very good at their thing and make them learn kind of just in-context) - potential practical designs for long term working coding/research agents. And more generally - how to do specialist agents (like what ilya mentioned in his talk). Maybe 'what' subtasks + allowing not rigid and more open ended tasks (with some time boxing)

fri

tg notes misc
- (random dl architecture thoughts) for visual video/image processing can do fast/slow processing similar to humans peripheral/focus vision - i.e. at each point have only rough idea what's on most of the image + good understanding if area in focus. Maybe it's attention for poor but looks easy and convenient. And with 'time' the model can decide what to put into focus. Yes looks really like attention (the last is more generic in a way that it can focus on many different regions at a time but also more wasteful since everything is processed). Maybe an alternative is smth like attn with fast/efficient pruning (like processing all not in focus things with very light level of depth/detail)
- (play around this one maybe - good toy task with actual application in our work) Reconstructing editable template from img/video (for free/easy editing and animation) looks like unsolved problem (esp exactly or near exactly). Can be html or whatever interface language flexible enough
- (specific method for vlm for iterative refinement/etc) Cropping/zoom for iterative editing (e.g. template creation - neat trick to be more precise), just show original+cropped (by crop tool) result to next refine step

thr (main conference)
- a* paper [oral] (making templates of thinking like [single thought]->[chain of thought]->… - the base steps are some general thinking techniques like CoT or decompose/etc. so the idea is they generate templates with MCTS to try to solve problems which the model isn’t oneshotting w/o that. and when they save the working templates [I guess prunning them as well]. when on inference they retrieve useful pattern to try on the current problem [though not sure how they retrieve]). it looks like a slight adjustment of some model which has skills and it loads them on demand (but now it’s not skills but problem-solving methods/algorithms to try) which can indeed (from common sense perspective) ground the model (unless it wasn’t explicitly trained to do it itself - or maybe even in that case make it a bit better) to do smth more useful
- (from ‘what’ keynote) Auto-curriculum learning (agent can specify subtasks for itself to learn if the main task is too hard now). Kind of way to make progress for any problem. I’ve taken just the idea itself as useful (their methods is some tricky rl but baseline should be just llm agent prompted for that thing specifically if task is hard or smth)
	- the ‘what’ things possible in the talk are mostly - proxies if the main task is too hard, learning to interact with other agents productively, learning from humans anyhow, situations when the future main task is unknown and agent should learn different things just in case
	- in practice the method seems to allow RL agents to train faster and in more meaningful way (he shared examples)
- (one of the posters - ‘mind the gap’) llms if promped free-form has their biases for task choice vs humans (in particular humans would choose social and physical things mostly while ai would barely do any of both and pick mostly just mental things)
- (X-Planner poster) sequential edits from user free-form instruction (they do llm decomposition for specifying individual instructions + mask [mask is generated via instance segmentation based on prompt as well, in case of global edit - mask is entire image]). his example was nano banana pro and it still fails in some cases. they also do verifications that each step didn’t break things while editing stuff (vlm based). I asked how many edits - said 3-5 edits max (they just didn’t try more). also he said on ‘performance degrades after many repetitions’ - his guess was that it’s length of chat with nano banana (prev imgs disturbing things), but need to check - not in our case there will be such thing anyway
- (‘beyond ReAct’ poster) so instead of action->feedback->action->… they generate plan first (kinda like generate rough algorithm) and this presumably helps somewhat
- (‘slidetailor’ - poster on personalized slides) they just took baseline which made slides via api and added extra conditions (prev pairs of (paper, slides) the user made earlier and/or company template). for the text they just ask llm to match lengths approximately to not produce any issues (I asked on apis/recognizing things on the image but got only very basic replies which were beyond obvious anyway)
- (random poster) said to check how likely solution is correct can be done via self-consistency (a few solutions are similar to each other). though he said around 1/3 of all cases in his tests are just consistently wrong. also it’s not so easy to do for open-ended coding. so doesn’t feel useless directly at least

wed (workshop of llm+bandits)
- TI-UCB (from paper) as a method to pick which LLM to use (the thing is LLM will improve over time if finetuning is happening  so in TI-UCB they just adjust for expected reward instead of actual current one)
- double TS (top2 Thompson sampling out of N to show to humans to annotate for LLM finetunes - can’t show everything because humans are high quality annotators. llm as judge somewhat stucks in a loop)
- the paper which compared 2arm selection (with llms vs traditional bandits) - llms converge but don’t outperform good bandits (though the right way to solve this with llm might be to prompt for specific code to do it - but bandits just work and while llm classifier is fine baseline for cost efficienty [and speed!] can use bandit beyond the PoC)


tue (first day of workshops)

- funny paper about decomposition of problems in a graph - they say that they spawn subagent per each node in a graph and when subagents exchange messages with neighbours. and this way (even though hilariously inefficient) the performance doesn’t degrade on standard tasks (unlike with stupid baselines) even on 1k+ nodes for smth like shortest path/etc toy problems with exact algorithm known

B5

first invited talk - (may) fung
- said she’s open to talk when she arrives finally
- proactiveness (agent not just reacts to the environment but takes initiative to achieve it’s goal - there’s tradeoff but useful property)
- random idea - maybe starting from adding new agent every time you see new issue/direction ignored. [and there’d be some kind of merge step later to combine similar criteria to less agents]
- I like one of her questions for future research (how to adapt communication strategy in multi-agent system dynamically depending on the task? i.e. the loop/scheme shouldn’t be rigid in theory and would be dynamically defined. I think there’s simple baseline, not sure about more advanced solution make sense before we have really really a lot of data to test this on. so in practice most would regress to baseline [which is vybe-decide ones from human / ai perspective - common sense definition basically])

3rd talk (industrial)
- Bary Huang (pixmojo cto) - told how they record human sessions with ai (for recruiting as one of the interviews) and rate efficiency with llm judges.
	- I feel like it’d be more useful to do this for the human performance optimization instead of interviews (like you can run it inside companies and share learnings from top performers. or do a few demo sessions with some top ai users of opensource libraries and just record their process)
