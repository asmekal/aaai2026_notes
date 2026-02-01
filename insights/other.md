# Other Papers (Non-Agent)

## Sketch Generation

### StrokeFusion: Vector Sketch Generation via Joint Stroke-UDF Encoding and Latent Sequence Diffusion
- talked with author a bit, method is completely useless beyond toy 20 ugly strokes. so put into other

![](../photos_raw/organized/day5_jan24/PXL_20260124_051038045.jpg)

### Generating Sketches in a Hierarchical Auto-Regressive Process... (Sketch-HARP)
- another sketch generation paper working with a few strokes only

![](../photos_raw/organized/day5_jan24/PXL_20260124_053542361.jpg)

---

## LoRA & Diffusion Customization

### T-LoRA: Single Image Diffusion Model Customization Without Overfitting
- (guys from fusionbrain) - learned to do object lora w/o overfitting on 1 image (well, it will happen if you'd train very long anyway), said on faces works even better. the idea is to train as A - SVD (frozen proj) + SVD (trainable lora here, initialized not from 0 but from svd of right dimension to add to A)

![](../photos_raw/organized/day5_jan24/PXL_20260124_042631637.jpg)

### TARA: Token-Aware LoRA for Composable Personalization in Diffusion Models
- diffusion adjustment for multiple loras plugged at same time for different objects (they restrict loras to their respective rare tokens which boosts the quality - during training of loras)

![](../photos_raw/organized/day6_jan25/PXL_20260125_051039471.jpg)

---

## Image/Video Generation & Quality

### EchoGen: Cycle-Consistent Learning for Unified Layout-Image Generation and Understanding
- just a diffusion model for layout2image and back

![](../photos_raw/organized/day6_jan25/PXL_20260125_043644564.jpg)

### MM-R1: Unleashing the Power of Unified Multimodal Large Models for Personalized Image Generation
- the first highlighted paragraph ('by prompting the model to first analyse the image attributes and when generate you get better results even without training'). see example on poster - useful trick to try

![](../photos_raw/organized/day6_jan25/PXL_20260125_045744990.jpg)

### VisionReward: Fine-Grained Multi-Dimensional Human Preference Learning for Image and Video Generation
- more refined reward on quality/etc for multiple subdimensions for video. can be used for DPO (only pairs where all dimensions are better - which is likely rare but anyway) or cherry-picking (though multimodal llms should likely be better that that already but need to check). I guess useful to just look into what aspects of quality they looked at to prompt vlms right

![](../photos_raw/organized/day5_jan24/PXL_20260124_044631585.jpg)

### ImagerySearch: Adaptive Test-Time Search for Video Generation...
- steering video diffusion with feedback (need to have access to the model) from vlm by adjusting embeddings somewhat to improve instruction following. quality improves. theoretically interesting but not applicable to me right now. put to other.

![](../photos_raw/organized/day5_jan24/PXL_20260124_051716497.jpg)

---

## Image Editing

### DragNeXt: Rethinking Drag-Based Image Editing
- interesting ux for image editing (also leads you to broader thinking). requires custom modeling though and realtime is hard via some service/etc

![](../photos_raw/organized/day4_jan23/PXL_20260123_045926622.jpg)

### X-Planner: ...for Complex Instruction-Based Image Editing
- just decomposing prompt into subprompts + masks, nothing new
- (from main notes) sequential edits from user free-form instruction (they do llm decomposition for specifying individual instructions + mask [mask is generated via instance segmentation based on prompt as well, in case of global edit - mask is entire image]). his example was nano banana pro and it still fails in some cases. they also do verifications that each step didn't break things while editing stuff (vlm based). I asked how many edits - said 3-5 edits max (they just didn't try more). also he said on 'performance degrades after many repetitions' - his guess was that it's length of chat with nano banana (prev imgs disturbing things), but need to check - not in our case there will be such thing anyway

![](../photos_raw/organized/day3_jan22/PXL_20260122_053003824.MP.jpg)

### MCIE: Multimodal LLM-Driven Complex Instruction Image Editing...
- just decomposition of instruction into multiple edits, fully by vllm (gives bbox coordinates of areas to edit and edits afterwards sequentially). put next to other papers like that

![](../photos_raw/organized/day5_jan24/PXL_20260124_051842317.jpg)

---

## Retouch Agents

### RetouchAgent: Towards Interactive and Explainable Image Retouching with MLLM Agents
- (chinese author who collapsed in front of questions) - vibe-coded research (tools are some basic adjustments in brightness/etc. I didn't figure out on the spot how do they get training data but can look in the paper)

![](../photos_raw/organized/day4_jan23/PXL_20260123_050948393.jpg)

### PerTouch: VLM-Driven Agent for Personalized and Semantic Image Retouching
- another retouch agent, similar vibecoded solution, keep next to the other one (prev day I guess)

![](../photos_raw/organized/day5_jan24/PXL_20260124_045824228.jpg)

---

## 3D & Character/Motion Generation

### InterCoser: Interactive 3D Character Creation with Disentangled Fine-Grained Features
- they generate proper objects the character can wear (diffusion generative). not useful by itself but maybe save for ref

![](../photos_raw/organized/day4_jan23/PXL_20260123_045555336.jpg)

### CoMA: Compositional Human Motion Generation with Multi-modal Agents
- they did a few custom models for human motion generation in 3d. the fact that it's possible is telling and that it's based on smth like https://github.com/OpenGVLab/Ask-Anything/blob/main/video_chat2/README.md (paper is 2y+ old but can look for better ones for the video understanding - maybe they'd be a bit better than gemini [not sure about it but can try])

![](../photos_raw/organized/day6_jan25/PXL_20260125_043904282.jpg)

---

## Story & Film Generation

### StoryBox: Collaborative Multi-Agent Simulation for Hybrid Bottom-Up Long-Form Story Generation...
- save for reference for story generation (they do it in virtual environment for agents and when generating story out of it), ~vibecoded

![](../photos_raw/organized/day3_jan22/PXL_20260122_051856811.MP.jpg)

### FilmSceneDesigner: Chaining Set Design for Procedural Film Scene Generation
- also for ref for story generation (less useful though), ~vibecoded

![](../photos_raw/organized/day3_jan22/PXL_20260122_052727081.jpg)

---

## Slides & Documents

### SlideTailor: Personalized Presentation Slide Generation for Scientific Papers
- just example paper which works with visual data (they added extra input and didn't innovate anything. I asked how they handled badly stylized text but looks like just slight prompting to give similar length + likely cherrypicking), might be useful for literature sources
- (from main notes) they just took baseline which made slides via api and added extra conditions (prev pairs of (paper, slides) the user made earlier and/or company template). for the text they just ask llm to match lengths approximately to not produce any issues (I asked on apis/recognizing things on the image but got only very basic replies which were beyond obvious anyway)

![](../photos_raw/organized/day3_jan22/PXL_20260122_050442018.jpg)

---

## Diffusion Planning

### Efficient Diffusion Planning with Temporal Diffusion (Temporal Diffusion Planner)
- they suggest 'diagonal plans' (more refined for the start and mostly loose at the end - somewhat similar how humans would plan if they do it). I believe this is generally reusable beyond diffision context so looks like a good reusable trick

![](../photos_raw/organized/day5_jan24/PXL_20260124_053951751.jpg)

---

## Other / Misc

### HuiduRep: A Robust Self-Supervised Framework for Learning Neural Representations from Extracellular Recordings
- random conference poster. don't mention anywhere just funny

![](../photos_raw/organized/day3_jan22/PXL_20260122_065934035.MP.jpg)

### Multimodal DeepResearcher: Generating Text-Chart Interleaved Reports...
- vibe approach on how to add reports/infographics

![](../photos_raw/organized/day4_jan23/PXL_20260123_040005752.jpg)

---

## E-commerce

### Attribute-Aware Controlled Product Generation with LLMs for E-commerce
- synthetic data generation method for digital products (like title/description/etc) but positioned as useful and cheap. not sure if it's very useful or vibe suggested scheme, didn't look too much into the paper

![](../photos_raw/organized/day8_jan27/PXL_20260127_075509300.jpg)
