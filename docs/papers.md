# Paper guide

Choose a question below. Each row links to the paper and describes the comparison or mechanism worth looking up. Dates are the first arXiv posting (YYYY-MM). Resource cells list selected links confirmed against author materials. A dash means this guide currently links only the paper.

[Choose a baseline](comparisons.md) · [Home](../README.md) · [Suggest a paper](../CONTRIBUTING.md)

## Foundations and theory

| Paper | What to look for | Author resources |
| --- | --- | --- |
| [Universal Transformers](https://arxiv.org/abs/1807.03819)<br>Mostafa Dehghani et al. · 2018-07 | All token positions repeatedly apply a shared transition. The adaptive variant lets individual positions halt. Start here for the original depth recurrence. | [Code](https://raw.githubusercontent.com/tensorflow/tensor2tensor/master/tensor2tensor/models/research/universal_transformer.py) |
| [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942)<br>Zhenzhong Lan et al. · 2019-09 | ALBERT ties parameters across encoder layers and factorizes the embedding matrix. It is a fixed-depth reference for parameter savings, with two distinct sources of compression. | [Code](https://github.com/google-research/ALBERT) |
| [Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196)<br>Angeliki Giannou et al. · 2023-01 | An explicit weight construction lets a shared Transformer execute instructions in a loop. The result concerns representational capacity under the construction. | [Code](https://github.com/jysohn1108/Looped-Transformer) |
| [Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424)<br>Liu Yang et al. · 2023-11 | A looped network learns in-context fitting procedures on regression problems. Compare it with an untied Transformer on the same function class and count how many iterations it needs. | [Code](https://github.com/Leiay/looped_transformer) |
| [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416)<br>Nikunj Saunshi et al. · 2025-02 | Compare a shallow stack, the same stack run repeatedly, and a deeper untied model. Their synthetic reasoning tasks separate effective depth from unique parameter count. | — |

## Language models and pretraining

| Paper | What to look for | Author resources |
| --- | --- | --- |
| [MoEUT: Mixture-of-Experts Universal Transformers](https://arxiv.org/abs/2405.16039)<br>Róbert Csordás et al. · 2024-05 | MoEUT adds sparsely activated experts to a shared-depth Transformer. Track both stored and active parameters when comparing it with dense baselines. | [Code](https://github.com/robertcsordas/moeut) |
| [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)<br>Jonas Geiping et al. · 2025-02 | Huginn puts a recurrent core between an input stack and an output stack. One released checkpoint can run at several inference depths. | [Code](https://github.com/seal-rg/recurrent-pretraining) · [Weights](https://huggingface.co/tomg-group-umd/huginn-0125) |
| [Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741)<br>Rui-Jie Zhu et al. · 2025-10 | Ouro learns how to allocate recurrent depth during pretraining. Its base and Thinking releases provide distinct starting points for experiments. | [Project](https://ouro-llm.github.io/) · [Base](https://huggingface.co/ByteDance/Ouro-1.4B) · [Thinking](https://huggingface.co/ByteDance/Ouro-1.4B-Thinking) |
| [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)<br>Chanakya Ekbote et al. · 2026-10 | Ekbote and colleagues vary where to loop in a dense decoder. The preferred location changes when they fix model size or training FLOPs. See §3.2 for the two comparisons. | — |
| [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234)<br>Yuekun Yao et al. · 2026-11 | ARLoop attends over earlier layer representations at each update. The small-model experiments vary the residual design and recurrence count before scaling up. | [Code](https://github.com/OSU-NLP-Group/ARLoop) · [Weights](https://huggingface.co/osunlp/ARLoop-1.2B) |

## Adaptation, reasoning and depth allocation

| Paper | What to look for | Author resources |
| --- | --- | --- |
| [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524)<br>Sangmin Bae et al. · 2025-07 | Mixture-of-Recursions learns which tokens continue through a shared stack. Recursion-wise caching stores keys and values only for tokens active at that depth. | [Code](https://github.com/raymin0223/mixture_of_recursions) |
| [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384)<br>Sean McLeish et al. · 2025-11 | Convert pretrained feed-forward language models into recurrent models. A curriculum increases recurrence during additional training. The math comparison uses a post-trained version of the original model as a control. | [Code](https://github.com/mcleish7/retrofitting-recurrence) · [Weights](https://huggingface.co/collections/tomg-group-umd/retrofitting-recurrence) |
| [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451)<br>Ahmadreza Jeddi et al. · 2026-02 | LoopFormer conditions the shared block on time and step size. A shortcut-consistency objective trains the same model to operate under several user-specified compute budgets. | [Code](https://github.com/armenjeddi/loopformer) · [Weights](https://huggingface.co/collections/armenjeddi/loopformer) |
| [Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872)<br>Lizhang Chen et al. · 2026-05 | Wrap a frozen middle stack in damped substeps at inference. The plain block-repetition ablation shows why the update rule matters even with identical weights. | — |
| [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://arxiv.org/abs/2606.31779)<br>Ying Fan et al. · 2026-06 | LOTUS supervises parallel blocks of latent positions with gold reasoning tokens. Its latency comparison isolates the thought phase. Include the supervision and timing boundary when selecting it as a baseline. | [Code](https://github.com/yingfan-bot/lotus) · [Weights](https://huggingface.co/yingfanbot/gsm-lotus-llama3b) |
| [Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](https://arxiv.org/abs/2611.04663)<br>Shota Takashiro et al. · 2026-11 | Best-of-Depth trains intermediate loop states to cover different valid outputs. The code experiment pools candidates generated at multiple fixed depths, so account for all candidate generations. | — |

## Inference and serving

| Paper | What to look for | Author resources |
| --- | --- | --- |
| [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824)<br>Bohong Wu et al. · 2025-10 | PLT overlaps work across loop depths and token positions. Later loops read a shared KV cache and use gated sliding-window attention. This changes which token states can reach a later loop. | — |
| [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023)<br>Jian Yang et al. · 2026-06 | LoopCoder-v2 trains separate 7B coding models at one to four passes. The two-pass model leads the four variants on the authors’ mean score. Table 2 shows where individual tasks differ. | [Project](https://github.com/CSJianYang/LoopCoder) · [Weights](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) |
| [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://arxiv.org/abs/2610.35556)<br>Feichen Song et al. · 2026-10 | LoopFold predicts and then corrects later-loop states so multiple depths can run together on the same prefix. Compare serial stages and total parallel work at the chosen batch size. | — |
| [LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2611.19896)<br>Muhan Xiao et al. · 2026-11 | LoopSkim checks draft tokens against intermediate-depth readouts and commits them at full depth. Its timed comparisons report each decoder’s own autoregressive reference speed. | — |

## Vision and multimodal models

| Paper | What to look for | Author resources |
| --- | --- | --- |
| [Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models](https://arxiv.org/abs/2602.09080)<br>Ruihan Xu et al. · 2026-02 | RecursiveVLM fuses intermediate hidden states through a modality-specific connector and supervises intermediate recursions. Table 2 isolates the connector and the training loss. | — |
| [Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305)<br>Yong Xien Chng et al. · 2026-09 | Looped-DiT repeats shared blocks inside a denoising step. Varying the number of denoising steps is a different way to spend the same image-generation budget. | [Code](https://github.com/OpenSenseNova/Looped-DiT) · [Weights](https://huggingface.co/collections/sensenova/looped-dit) |
| [AdaLoop: Thinking with the Vision Encoder](https://arxiv.org/abs/2610.21323)<br>Xinran Nicole Han et al. · 2026-10 | AdaLoop freezes pretrained vision weights and conditions repeated visual processing on the question. Its single-pass, question-conditioned control helps isolate the effect of another visual pass. | [Code](https://github.com/xrhan/AdaLoop) |

## Model release

**SenseNova-Loop-9B** accepts images and text. Its decoder has 32 distinct layers. Running the shared 24-layer middle twice gives 56 layer executions per forward pass. The configuration and weights make this a concrete reference for middle-stack recurrence in a VLM. [Model card and weights](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [Code](https://github.com/OpenSenseNova/SenseNova-Loop)

## Related collections

For a survey organized by architecture, learning algorithms and systems, see [Awesome Loop Models](https://github.com/huskydoge/Awesome-Loop-Models). For a larger searchable bibliography with topic filters, see [Awesome Loop Transformer](https://github.com/asimfish/awesome_loop_transformer).
