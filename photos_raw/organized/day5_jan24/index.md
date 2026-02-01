# Day 5 - Jan 24


![PXL_20260124_040309949.jpg](PXL_20260124_040309949.jpg) - training multiagent with rl. move to other


![PXL_20260124_040512608.jpg](PXL_20260124_040512608.jpg) - a bit different way to structure agent's memory (saving intent as well not just raw info). might be useful in some cases to think like this or adjust the memory storage for retrieval in some other way


![PXL_20260124_040802596.jpg](PXL_20260124_040802596.jpg) - authors failed to comment how it compares to DSPy/etc prompt optimization sota. maybe keep for ref but unlikely very useful


![PXL_20260124_042631637.jpg](PXL_20260124_042631637.jpg) - (guys from fusionbrain) - learned to do object lora w/o overfitting on 1 image (well, it will happen if you'd train very long anyway), said on faces works even better. the idea is to train as A - SVD (frozen proj) + SVD (trainable lora here, initialized not from 0 but from svd of right dimension to add to A)


![PXL_20260124_044631585.jpg](PXL_20260124_044631585.jpg) - more refined reward on quality/etc for multiple subdimensions for video. can be used for DPO (only pairs where all dimensions are better - which is likely rare but anyway) or cherry-picking (though multimodal llms should likely be better that that already but need to check). I guess useful to just look into what aspects of quality they looked at to prompt vlms right


![PXL_20260124_045824228.jpg](PXL_20260124_045824228.jpg) - another retouch agent, similar vibecoded solution, keep next to the other one (prev day I guess)


![PXL_20260124_051038045.jpg](PXL_20260124_051038045.jpg) - talked with author a bit, method is completely useless beyond toy 20 ugly strokes. so put into other


![PXL_20260124_051716497.jpg](PXL_20260124_051716497.jpg) - steering video diffusion with feedback (need to have access to the model) from vlm by adjusting embeddings somewhat to improve instruction following. quality improves. theoretically interesting but not applicable to me right now. put to other.


![PXL_20260124_051842317.jpg](PXL_20260124_051842317.jpg) - just decomposition of instruction into multiple edits, fully by vllm (gives bbox coordinates of areas to edit and edits afterwards sequentially). put next to other papers like that


![PXL_20260124_053542361.jpg](PXL_20260124_053542361.jpg) - another sketch generation paper working with a few strokes only


![PXL_20260124_053748152.MP.jpg](PXL_20260124_053748152.MP.jpg) - how to figure out topology for multi agent system. looks vibe coded and method is somewhat heavy compute so not really practical. but maybe ok to look for references


![PXL_20260124_053951751.jpg](PXL_20260124_053951751.jpg) - they suggest 'diagonal plans' (more refined for the start and mostly loose at the end - somewhat similar how humans would plan if they do it). I believe this is generally reusable beyond diffision context so looks like a good reusable trick


