# Day 6 - Jan 25


![PXL_20260125_043644564.jpg](PXL_20260125_043644564.jpg) - just a diffusion model for layout2image and back


![PXL_20260125_043904282.jpg](PXL_20260125_043904282.jpg) - they did a few custom models for human motion generation in 3d. the fact that it's possible is telling and that it's based on smth like https://github.com/OpenGVLab/Ask-Anything/blob/main/video_chat2/README.md (paper is 2y+ old but can look for better ones for the video understanding - maybe they'd be a bit better than gemini [not sure about it but can try])


![PXL_20260125_045744990.jpg](PXL_20260125_045744990.jpg) - the first highlighted paragraph ('by prompting the model to first analyse the image attributes and when generate you get better results even without training'). see example on poster - useful trick to try


![PXL_20260125_051039471.jpg](PXL_20260125_051039471.jpg) - diffusion adjustment for multiple loras plugged at same time for different objects (they restrict loras to their respective rare tokens which boosts the quality - during training of loras)


![PXL_20260125_051655311.jpg](PXL_20260125_051655311.jpg) - they designed multiagent system based on 'big 5 personality theory and socratic principles' basically giving agents different personalities and it boosted the collaboration / output quality. likely good idea


![PXL_20260125_052225081.jpg](PXL_20260125_052225081.jpg) - a bit fancy paper which solves finding MAS under budget constraint with some rl involved, I guess useful for looking for similar literature


![PXL_20260125_052705658.jpg](PXL_20260125_052705658.jpg) - git-like agentic system which combines planner/etc. likely vibe coded but benefits looks significant from benchmarks - so probably useful. a bit tricky to do on the engineering side but promising idea (allows rollbacks to the system w/o just only going forward always which seems like crucial component)


![PXL_20260125_052942384.jpg](PXL_20260125_052942384.jpg) - how to do better with Process Model Rewards (rewards for how llm is thinking not for completion) - they study different setups (on opensource model though only) and suggest training with best-of-n is better if you have not too much compute. also they notice the llm learns to generalize from 1 task to others since it seems to learn thinking patterns instead of specific things for domain (their math vs coding setup demonstrates that)


![PXL_20260125_053408680.jpg](PXL_20260125_053408680.jpg) - heuristic for reward weighting dynamically (reward for creative writing consists of 'adherence' and 'style' roughly - so they weight it on the fly depending on what's more important. results a bit better). might be reusable trick


![PXL_20260125_053631428.jpg](PXL_20260125_053631428.jpg) - just an example how to work with large tables (mainly annotate first and when reuse that properly instead of looking at everything). makes sense but on the level of obvious things


![PXL_20260125_061750461.jpg](PXL_20260125_061750461.jpg) - from one of the keynotes - just an important dimension of the data ('human desires and fears'). the talk was about educational stuff (how to motivate students work in his learning app during sessions), but should be generally important for anything which interacts with humans (or makes content/etc)


