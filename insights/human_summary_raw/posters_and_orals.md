# Posters & Orals Notes

## Day 2

![PXL_20260121_040734627.jpg](../../photos_raw/organized/day2_jan21/PXL_20260121_040734627.jpg) - one of the approaches to self-optimizing system (didn't look deep into it, can be not that intelligent as it's workshop paper)

---

## Day 3

![PXL_20260122_045211798.MP.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_045211798.MP.jpg) - astar paper (the idea is to make a few 'thinking approaches' - i.e. useful tricks/techniques, when on some dataset combine them in some ways with MCTS to try to beat problems to correct answer - and use some of the most useful/surviving combinations later. the method is useful I guess in some shape or form. it's like 'thinking skills' basically instead of 'hard skills' on how to work with something. I guess large models should learn that implicitly but some prompting may help extract more out of them)

![PXL_20260122_050442018.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_050442018.jpg) - just example paper which works with visual data (they added extra input and didn't innovate anything. I asked how they handled badly stylized text but looks like just slight prompting to give similar length + likely cherrypicking), might be useful for literature sources

![PXL_20260122_050839212.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_050839212.jpg) - move to other. paper on finetuning mostly

![PXL_20260122_051856811.MP.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_051856811.MP.jpg) - save for reference for story generation (they do it in virtual environment for agents and when generating story out of it), ~vibecoded

![PXL_20260122_052727081.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_052727081.jpg) - also for ref for story generation (less useful though), ~vibecoded

![PXL_20260122_053003824.MP.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_053003824.MP.jpg) - just decomposing prompt into subprompts + masks, nothing new

![PXL_20260122_065934035.MP.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_065934035.MP.jpg) - random conference poster. don't mention anywhere just funny

![PXL_20260122_070645866.jpg](../../photos_raw/organized/day3_jan22/PXL_20260122_070645866.jpg) - poster on ai vs human generated tasks (I have notes on it I guess)

### From main notes (day 3 posters)

- a* paper [oral] (making templates of thinking like [single thought]->[chain of thought]->… - the base steps are some general thinking techniques like CoT or decompose/etc. so the idea is they generate templates with MCTS to try to solve problems which the model isn't oneshotting w/o that. and when they save the working templates [I guess prunning them as well]. when on inference they retrieve useful pattern to try on the current problem [though not sure how they retrieve]). it looks like a slight adjustment of some model which has skills and it loads them on demand (but now it's not skills but problem-solving methods/algorithms to try) which can indeed (from common sense perspective) ground the model (unless it wasn't explicitly trained to do it itself - or maybe even in that case make it a bit better) to do smth more useful
- (one of the posters - 'mind the gap') llms if promped free-form has their biases for task choice vs humans (in particular humans would choose social and physical things mostly while ai would barely do any of both and pick mostly just mental things)
- (X-Planner poster) sequential edits from user free-form instruction (they do llm decomposition for specifying individual instructions + mask [mask is generated via instance segmentation based on prompt as well, in case of global edit - mask is entire image]). his example was nano banana pro and it still fails in some cases. they also do verifications that each step didn't break things while editing stuff (vlm based). I asked how many edits - said 3-5 edits max (they just didn't try more). also he said on 'performance degrades after many repetitions' - his guess was that it's length of chat with nano banana (prev imgs disturbing things), but need to check - not in our case there will be such thing anyway
- ('beyond ReAct' poster) so instead of action->feedback->action->… they generate plan first (kinda like generate rough algorithm) and this presumably helps somewhat
- ('slidetailor' - poster on personalized slides) they just took baseline which made slides via api and added extra conditions (prev pairs of (paper, slides) the user made earlier and/or company template). for the text they just ask llm to match lengths approximately to not produce any issues (I asked on apis/recognizing things on the image but got only very basic replies which were beyond obvious anyway)
- (random poster) said to check how likely solution is correct can be done via self-consistency (a few solutions are similar to each other). though he said around 1/3 of all cases in his tests are just consistently wrong. also it's not so easy to do for open-ended coding. so doesn't feel useless directly at least

---

## Day 4

![PXL_20260123_040005752.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_040005752.jpg) - vibe approach on how to add reports/infographics

![PXL_20260123_044917393.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_044917393.jpg) - (the chinese guy who couldn't answer questions and asked to write him on emain) - llm to determine which of the subagent is the weakest and when remove/optimize these parts (the overall idea is valid though don't trust the implementation being reliable in reality. would work better once llms improve further though)

![PXL_20260123_045555336.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_045555336.jpg) - they generate proper objects the character can wear (diffusion generative). not useful by itself but maybe save for ref

![PXL_20260123_045926622.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_045926622.jpg) - interesting ux for image editing (also leads you to broader thinking). requires custom modeling though and realtime is hard via some service/etc

![PXL_20260123_050948393.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_050948393.jpg) - (chinese author who collapsed in front of questions) - vibe-coded research (tools are some basic adjustments in brightness/etc. I didn't figure out on the spot how do they get training data but can look in the paper)

![PXL_20260123_053709068.jpg](../../photos_raw/organized/day4_jan23/PXL_20260123_053709068.jpg) - retrieval system from db (biggest challenge was to structure it properly because data is messy in that lab). just for reference in other, not very insightful

---

## Day 5

![PXL_20260124_040309949.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_040309949.jpg) - training multiagent with rl. move to other

![PXL_20260124_040512608.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_040512608.jpg) - a bit different way to structure agent's memory (saving intent as well not just raw info). might be useful in some cases to think like this or adjust the memory storage for retrieval in some other way

![PXL_20260124_040802596.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_040802596.jpg) - authors failed to comment how it compares to DSPy/etc prompt optimization sota. maybe keep for ref but unlikely very useful

![PXL_20260124_042631637.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_042631637.jpg) - (guys from fusionbrain) - learned to do object lora w/o overfitting on 1 image (well, it will happen if you'd train very long anyway), said on faces works even better. the idea is to train as A - SVD (frozen proj) + SVD (trainable lora here, initialized not from 0 but from svd of right dimension to add to A)

![PXL_20260124_044631585.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_044631585.jpg) - more refined reward on quality/etc for multiple subdimensions for video. can be used for DPO (only pairs where all dimensions are better - which is likely rare but anyway) or cherry-picking (though multimodal llms should likely be better that that already but need to check). I guess useful to just look into what aspects of quality they looked at to prompt vlms right

![PXL_20260124_045824228.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_045824228.jpg) - another retouch agent, similar vibecoded solution, keep next to the other one (prev day I guess)

![PXL_20260124_051038045.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_051038045.jpg) - talked with author a bit, method is completely useless beyond toy 20 ugly strokes. so put into other

![PXL_20260124_051716497.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_051716497.jpg) - steering video diffusion with feedback (need to have access to the model) from vlm by adjusting embeddings somewhat to improve instruction following. quality improves. theoretically interesting but not applicable to me right now. put to other.

![PXL_20260124_051842317.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_051842317.jpg) - just decomposition of instruction into multiple edits, fully by vllm (gives bbox coordinates of areas to edit and edits afterwards sequentially). put next to other papers like that

![PXL_20260124_053542361.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_053542361.jpg) - another sketch generation paper working with a few strokes only

![PXL_20260124_053748152.MP.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_053748152.MP.jpg) - how to figure out topology for multi agent system. looks vibe coded and method is somewhat heavy compute so not really practical. but maybe ok to look for references

![PXL_20260124_053951751.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_053951751.jpg) - they suggest 'diagonal plans' (more refined for the start and mostly loose at the end - somewhat similar how humans would plan if they do it). I believe this is generally reusable beyond diffision context so looks like a good reusable trick

![PXL_20260124_054216550.jpg](../../photos_raw/organized/day5_jan24/PXL_20260124_054216550.jpg)

---

## Day 6

![PXL_20260125_043644564.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_043644564.jpg) - just a diffusion model for layout2image and back

![PXL_20260125_043904282.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_043904282.jpg) - they did a few custom models for human motion generation in 3d. the fact that it's possible is telling and that it's based on smth like https://github.com/OpenGVLab/Ask-Anything/blob/main/video_chat2/README.md (paper is 2y+ old but can look for better ones for the video understanding - maybe they'd be a bit better than gemini [not sure about it but can try])

![PXL_20260125_045744990.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_045744990.jpg) - the first highlighted paragraph ('by prompting the model to first analyse the image attributes and when generate you get better results even without training'). see example on poster - useful trick to try

![PXL_20260125_051039471.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_051039471.jpg) - diffusion adjustment for multiple loras plugged at same time for different objects (they restrict loras to their respective rare tokens which boosts the quality - during training of loras)

![PXL_20260125_051655311.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_051655311.jpg) - they designed multiagent system based on 'big 5 personality theory and socratic principles' basically giving agents different personalities and it boosted the collaboration / output quality. likely good idea

![PXL_20260125_052225081.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_052225081.jpg) - a bit fancy paper which solves finding MAS under budget constraint with some rl involved, I guess useful for looking for similar literature

![PXL_20260125_052705658.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_052705658.jpg) - git-like agentic system which combines planner/etc. likely vibe coded but benefits looks significant from benchmarks - so probably useful. a bit tricky to do on the engineering side but promising idea (allows rollbacks to the system w/o just only going forward always which seems like crucial component)

![PXL_20260125_052942384.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_052942384.jpg) - how to do better with Process Model Rewards (rewards for how llm is thinking not for completion) - they study different setups (on opensource model though only) and suggest training with best-of-n is better if you have not too much compute. also they notice the llm learns to generalize from 1 task to others since it seems to learn thinking patterns instead of specific things for domain (their math vs coding setup demonstrates that)

![PXL_20260125_053408680.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_053408680.jpg) - heuristic for reward weighting dynamically (reward for creative writing consists of 'adherence' and 'style' roughly - so they weight it on the fly depending on what's more important. results a bit better). might be reusable trick

![PXL_20260125_053631428.jpg](../../photos_raw/organized/day6_jan25/PXL_20260125_053631428.jpg) - just an example how to work with large tables (mainly annotate first and when reuse that properly instead of looking at everything). makes sense but on the level of obvious things

---

## Day 7 (posters between talks)

![PXL_20260126_024020711.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_024020711.jpg) - just one of the way to think about agents for research (no experiments but not bad, potentially leads you to some designs)

![PXL_20260126_024824894.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_024824894.jpg) - the author's idea was to incorporate some kind of usage feedback from researchers (system provide them references & they comment) but I was skeptical about the exact setup (people just wouldn't use such a system if quality is below threshold). among useful ideas - group papers by type of relevance (e.g. for bio-diffusion papers would be bio refs & diffusion refs & maybe smth else etc) which is generally applicable trick (though obvious)

![PXL_20260126_031736863.MP.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_031736863.MP.jpg) - first of all the title is good on it's own. on the actual paper modeling with 2 lines instead of 1 also makes sense. I guess very useful (problem at least, don't know about the method) e.g. in games, etc systems which require long interactions. interesting how to model long-term retention (now this is a huge problem for every business) - not in the paper though but may look for pointers for it

![PXL_20260126_043948135.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_043948135.jpg) - did some improvement vs single-agent on safety with multi-agent though not dramatic and likely other simple systems should perform similarly (my guess, completly groundless)

![PXL_20260126_044946464.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_044946464.jpg) - (more) complex method which performs better on (more) complex queries to enterprice data. on simple queries everything works w/o much thought. ~vibe-coded with tuned prompts

![PXL_20260126_050351187.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_050351187.jpg) - how to auto-tune system (upd docs/etc) to make tool calls fail (because of incorrect llm syntax) less - though claude is good at figuring things out so likely not very important

![PXL_20260126_071920972.MP.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_071920972.MP.jpg) - rag which extracts by entropy (not just similarity). idea is high-entropy entries can be more important from information perspective. in practice you'd balance entropy/similarity. the setup doesn't consider that ref text maybe from llm. I guess idea is valid in principle but unlikely very useful in practice

![PXL_20260126_072342983.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_072342983.jpg) - some idea how to do a bit more proactive teacher agent (though quite rough and basic so not very informative)

![PXL_20260126_072522036.jpg](../../photos_raw/organized/day7_jan26/PXL_20260126_072522036.jpg) - paper suggests multi-agent system with specific roles to increase diversity & quality of ideas. evaluation is flawed though (neigther ais or humans can't evaluate which ideas are promising reliabley - there's data on that). the idea for diversity via multi-agent still makes sense from common sense of course

### From main notes (day 7 posters)

- 'beyond brainstorming' (has photo) - methodology in evaluation is not right since ai or human can't eval but method of multi-agent coming with ideas is potentially useful yes
- ? enthropy as rag aux retrieval method (most surprising things). not working / checked with untrustworthy info (i.e. llm-generated / possibly hallucinated)

---

## Day 8

![PXL_20260127_025556607.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_025556607.jpg) - just an illustration that reasoning is bullshit and not really followed (several consequitive flaws lead to magically correct answer). shown for small models but for large should be similar. known result though

![PXL_20260127_031454252.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_031454252.jpg) - one of the ways on personalized education (learning/tutor), kind of not very different from the app. early work but maybe interesting ideas/thoughts

![PXL_20260127_073903776.MP.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_073903776.MP.jpg) - in a game with chat multi-agent setup (each agent controls it's entity, no centralized controller) the agents tend to obey what other agents ask them to do even if that leads to defeat. generally applicable for 'equal' systems I guess

![PXL_20260127_074750297.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_074750297.jpg) - combined some classic ocr tricks to detect segments of text in documents with llm for more precise localization (they say llm can detect e.g. qwen but it'd not be super precise and with that system it kind of works better. I guess model is available but didn't check)

![PXL_20260127_075027474.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_075027474.jpg) - some structured thoughts on proper complex agents, listing some issues and potential important components on high level

![PXL_20260127_075509300.jpg](../../photos_raw/organized/day8_jan27/PXL_20260127_075509300.jpg) - synthetic data generation method for digital products (like title/description/etc) but positioned as useful and cheap. not sure if it's very useful or vibe suggested scheme, didn't look too much into the paper

### From main notes (day 8 posters)

- ViG-LLM (has photo) - they had some mix of classic cv & qwen for precise localization of text on the image (author said qwen itself is not deterministic and would miss some of the time). not sure if their approach is smart/optimal but can ask llm
- LOOM (has photo) - just a rough idea of how llm tutor which is proactive may look like (phylosophising by master student - not anything deep)
