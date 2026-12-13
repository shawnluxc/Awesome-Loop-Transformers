<a id="models"></a>

# Models with recurrent depth

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/models#models)

Model names link to architecture evidence from the developers. Open-weight entries link to specific checkpoints. Access checked 2026-12-14.

## Hosted models

| Model | What repeats | Access |
| :--- | :--- | :--- |
| [GLM-5.4](https://z.ai/blog/glm-5.4?lang=en) | The same 28 layers of the GLM-5 base run twice per forward pass. | [Coding Plan](https://zcode.z.ai/en/docs/qa) · [Availability](https://docs.z.ai/guides/overview/overview) |

GLM-5.4 is available through the GLM Coding Plan. Z.ai plans to release the weights and to open its general Model API after a safety assessment.

## Open weights · language and code

| Model | What repeats | Access |
| :--- | :--- | :--- |
| [NVIDIA Dory1.0-4B](https://arxiv.org/abs/2611.03998) | A normalized Transformer reuses its middle block, injecting the input-block output at each pass. The BF16 checkpoint defaults to two passes; the same weights support other loop counts. | [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) · [Config](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/blob/main/config.json) · [Code](https://github.com/huggingface/transformers/blob/main/src/transformers/models/dory/modeling_dory.py) |
| [Nanbeige4.2-3B](https://arxiv.org/abs/2607.22083) | The hidden state passes through the same 22 decoder layers twice. The base and post-trained releases share this layout. | [Base](https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base) · [Post-trained](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) · [Code](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) |
| [Ouro 1.4B / 2.6B](https://ouro-llm.github.io/) | Both released configurations use four passes over a shared decoder stack. An exit head estimates whether to stop after a pass. | [1.4B](https://huggingface.co/ByteDance/Ouro-1.4B) · [2.6B](https://huggingface.co/ByteDance/Ouro-2.6B) · [Thinking](https://huggingface.co/ByteDance/Ouro-1.4B-Thinking) · [Code](https://huggingface.co/ByteDance/Ouro-1.4B/blob/main/modeling_ouro.py) |
| [IQuest-Coder-V1-40B-Loop](https://aclanthology.org/2026.findings-acl.796/) | The Loop variants reuse their decoder weights for two passes. The second pass combines current and earlier attention context. | [Instruct](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Instruct) · [Thinking](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking) · [Code](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking/blob/main/modeling_iquestloopcoder.py) |
| [LoopCoder-v2](https://arxiv.org/abs/2606.18023) | The released 7B coding checkpoint uses the two-loop Parallel Loop Transformer configuration. The paper also evaluates separately trained pass counts. | [Weights](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [Code](https://github.com/yxing-bj/vllm/blob/main/vllm/model_executor/models/iquest_loopcoder.py) |
| [Loopie preview](https://arxiv.org/abs/2607.16051) | These sparse MoE checkpoints use layer-level repetition. Both release configs set two layer passes and one whole-model pass. | [6B-A0.6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview) · [20B-A2B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [Code](https://github.com/zitian-gao/megatron-lm) |
| [OrbitLM-1.8B-Thinking](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking) | This decoder was pretrained from scratch with 24 shared layers and four passes. An exit gate reads the state after each pass. | [Weights](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking/tree/main) · [Code](https://github.com/ai-forever/OrbitLM) |
| [MobileLLM-LS 125M / 350M](https://arxiv.org/abs/2402.14905) | Meta’s layer-sharing variants run each block twice consecutively before moving to the next block. Download requires accepting Meta’s research license. | [125M](https://huggingface.co/facebook/MobileLLM-125M-layer-share) · [350M](https://huggingface.co/facebook/MobileLLM-350M-layer-share) · [Code](https://github.com/facebookresearch/MobileLLM) |
| [Recurloop (113M, 400M, 766M, 1.3B)](https://arxiv.org/abs/2612.03907) | Each base checkpoint repeats the shared Transformer core between its prelude and coda. The release includes reference single-pass and parallel-KV decoding implementations. | [113M](https://huggingface.co/zgcagi/Recurloop-113M) · [400M](https://huggingface.co/zgcagi/Recurloop-400M) · [766M](https://huggingface.co/zgcagi/Recurloop-766M) · [1.3B](https://huggingface.co/zgcagi/Recurloop-1.3B) · [Code](https://github.com/zgcagi/Recurloop) |

## Open weights · multimodal

| Model | What repeats | Access |
| :--- | :--- | :--- |
| [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) | The multimodal decoder has 24 physical layers. Its middle 12 run three times, giving 48 layer applications per token. | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Code](https://github.com/huggingface/transformers/blob/main/src/transformers/models/inkling2_loop/modeling_inkling2_loop.py) |
| [Inkling 2 Mini Base](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) | The released base checkpoint uses the same multimodal decoder layout: the middle 12 of 24 physical layers are shared and run three times per token, for 48 layer applications. | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) · [Release](https://thinkingmachines.ai/news/inkling-2-mini-base/) |
| [SenseNova-Loop-9B](https://github.com/OpenSenseNova/SenseNova-Loop) | The image–text decoder runs its middle 24 layers twice. Its 32 physical layers give 56 layer applications. | [Weights](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [Code](https://huggingface.co/sensenova/SenseNova-Loop-9B/blob/main/modeling_sensenova_loop.py) |
| [LoopVL](https://arxiv.org/abs/2609.38426) | Nested update cycles revisit a joint image–text state. The released configuration sets two outer cycles and three inner cycles. | [Weights](https://huggingface.co/TierFlow/LoopVL) · [Config](https://huggingface.co/TierFlow/LoopVL/blob/main/config.json) · [Code](https://github.com/Tier-Flow/LoopVL) |

## Open weights · research checkpoints

| Model | What repeats | Access |
| :--- | :--- | :--- |
| [Huginn-0125](https://arxiv.org/abs/2502.05171) | Four shared core layers sit between a two-layer input stack and a two-layer output stack. Vary the number of core iterations at inference. | [Weights](https://huggingface.co/tomg-group-umd/huginn-0125) · [Code](https://github.com/seal-rg/recurrent-pretraining) |
| [ARLoop-1.2B](https://arxiv.org/abs/2611.05234) | The checkpoint runs 24 physical decoder layers for three passes. Attention residuals retrieve intermediate states from earlier layers. | [Weights](https://huggingface.co/osunlp/ARLoop-1.2B) · [Code](https://github.com/OSU-NLP-Group/ARLoop) |
| [Parcae-140M](https://arxiv.org/abs/2604.12946) | A shared recurrent block repeatedly receives the input representation. The authors constrain the input injection to stabilize deeper inference. | [Weights](https://huggingface.co/SandyResearch/parcae-140m) · [Code](https://github.com/sandyresearch/parcae) |
| [ALBERT-base-v2](https://arxiv.org/abs/1909.11942) | This encoder uses one parameter-sharing group across 12 layers of depth. Its depth is fixed in the released configuration. | [Weights](https://huggingface.co/albert/albert-base-v2) · [Config](https://huggingface.co/albert/albert-base-v2/blob/main/config.json) · [Code](https://github.com/google-research/albert) |
| [HRM · ARC-AGI-2](https://arxiv.org/abs/2506.21734) | Two recurrent Transformer modules update at different rates. The low-level module takes several steps between high-level state updates on the puzzle grid. | [Weights](https://huggingface.co/sapientinc/HRM-checkpoint-ARC-2) · [Code](https://github.com/sapientinc/HRM) |
