<a id="topic-adaptation"></a>

# Retrofitting and post-training

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/adaptation#topic-adaptation) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptation)

How can a pretrained checkpoint gain or improve a recurrent core?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2612.03067"></a>[Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://arxiv.org/abs/2612.03067) | arXiv | [GitHub](https://github.com/DocZbs/ShallowTraining) |
| <a id="paper-2611.04663"></a>[Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](https://arxiv.org/abs/2611.04663) | arXiv | — |
| <a id="paper-2611.33468"></a>[Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://arxiv.org/abs/2611.33468) | arXiv | — |
| <a id="paper-2609.34218"></a>[Loop Dropout: Regularizing Shared Updates in Looped Language Models](https://arxiv.org/abs/2609.34218) | arXiv | [GitHub](https://github.com/NUS-HPC-AI-Lab/loop-dropout) |
| <a id="paper-2608.08113"></a>[Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](https://arxiv.org/abs/2608.08113) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=UiXmATYnrH) | [GitHub](https://github.com/mdgspace/Think-Deep-Speak-Once-ReLIT) |
| <a id="paper-2607.25915"></a>[Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://arxiv.org/abs/2607.25915) | arXiv | — |
| <a id="paper-2608.11233"></a>[Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](https://arxiv.org/abs/2608.11233) | arXiv | [GitHub](https://github.com/mshapiro123/recurrent-qwen-svgd) |
| <a id="paper-2606.31779"></a>[Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://arxiv.org/abs/2606.31779) | arXiv | [GitHub](https://github.com/yingfan-bot/lotus) |
| <a id="paper-2606.06574"></a>[Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](https://arxiv.org/abs/2606.06574) | [ICML 2026](https://icml.cc/virtual/2026/poster/61483) | [GitHub](https://github.com/tianyi-lab/PoLar) |
| <a id="paper-2605.11011"></a>[LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](https://arxiv.org/abs/2605.11011) | arXiv | [GitHub](https://github.com/Thrillcrazyer/LoopUS) |
| <a id="paper-2605.23872"></a>[Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872) | arXiv | — |
| <a id="paper-2604.02051"></a>[Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](https://arxiv.org/abs/2604.02051) | arXiv | [GitHub](https://github.com/RightNow-AI/ouroboros) |
| <a id="paper-2603.19714"></a>[LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://arxiv.org/abs/2603.19714) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150580) | — |
| <a id="paper-2602.14759"></a>[Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](https://arxiv.org/abs/2602.14759) | arXiv | [GitHub](https://github.com/jonathanlys01/looped-transformer) |
| <a id="paper-2602.10520"></a>[Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://arxiv.org/abs/2602.10520) | [ICML 2026](https://proceedings.mlr.press/v306/williams26b.html) | [GitHub](https://github.com/jonwill8/RLTT) |

<details>
<summary>Reading notes and resources (15)</summary>

**Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models**<br>
*Boshi Zhang, December 2026*

Fine-tunes shared recurrent weights using rewards from fewer passes, then deploys the same learned core at multiple passes. The image experiments also test replacing the core at only selected positions in the loop.

**Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers**<br>
*Shota Takashiro, November 2026*

Best-of-Depth trains intermediate loop states to cover different valid outputs. The code experiment pools candidates generated at multiple fixed depths, so account for all candidate generations.

**Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models**<br>
*Hui Chen, November 2026*

An OLMo retrofit learns from continuations produced at greater depth. Training the shared block for a single pass tests which preferences transfer across passes.

**Loop Dropout: Regularizing Shared Updates in Looped Language Models**<br>
*Zirui Zhu, September 2026*

Loop Dropout randomly masks adapter applications across passes and rescales surviving updates, testing whether one adapter generalizes across recurrent states.

**Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework**<br>
*Abhishek Panwar, August 2026*

ReLIT attaches a trainable recursive block to frozen TinyLlama. Logic tasks test whether the block can refine an internal state before producing the answer.

**Penelope: Localized Latent Recurrence for Efficient Structured Reasoning**<br>
*Yutong Chen, July 2026*

Penelope localizes latent refinement to a selected decoder interval, allowing repeated computation without paying for another full pass through the decoder.

**Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets**<br>
*Mark Shapiro, July 2026*

A Qwen retrofit preserves the original one-pass path. Intermediate supervision tests whether one loop can represent one task step and survive outcome-only training.

**Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers**<br>
*Ying Fan, June 2026*

LOTUS supervises parallel blocks of latent positions with gold reasoning tokens. Its latency comparison isolates the thought phase. Include the supervision and timing boundary when selecting it as a baseline.

[Weights](https://huggingface.co/yingfanbot/gsm-lotus-llama3b)

**Skip a Layer or Loop It? Learning Program-of-Layers in LLMs**<br>
*Ziyue Li, June 2026*

PoLar learns to predict which pretrained layers to skip or repeat for each input. This paper extends the authors’ earlier CoLa study.

**LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models**<br>
*Taekhyun Park, May 2026*

LoopUS splits a pretrained model into encoder, shared reasoning block and decoder. A selective gate and confidence head control refinement and early exit.

[Project](https://thrillcrazyer.github.io/LoopUS)

**Training-Free Looped Transformers**<br>
*Lizhang Chen, May 2026*

Wrap a frozen middle stack in damped substeps at inference. The plain block-repetition ablation shows why the update rule matters even with identical weights.

**Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation**<br>
*Jaber Jaber, April 2026*

Ouroboros modulates low-rank bases at each pass using the current state. Check the gap between its training-set improvements and held-out results.

**LoopRPT: Reinforcement Pre-Training for Looped Language Models**<br>
*Guo Tang, March 2026*

LoopRPT uses an exponential-moving-average teacher and noisy latent rollouts to give Ouro's intermediate recurrent steps a reinforcement signal during pretraining.

**Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training**<br>
*Jonathan Lys, February 2026*

Inner Loop Inference replays a selected range of frozen Transformer blocks at test time, offering a simple baseline for training-free depth expansion.

**Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models**<br>
*Jonathan Williams, February 2026*

RLTT distributes reward along a looped model's latent trajectory, testing how credit assignment to intermediate passes affects reasoning.

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2511.07384"></a>[Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html) | [GitHub](https://github.com/mcleish7/retrofitting-recurrence) |
| <a id="paper-2510.07358"></a>[Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](https://arxiv.org/abs/2510.07358) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=jY5Kh5Rjc7) | — |
| <a id="paper-2501.18596"></a>[DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/abs/2501.18596) | arXiv | — |

<details>
<summary>Reading notes and resources (3)</summary>

**Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence**<br>
*Sean McLeish, November 2025*

Convert pretrained feed-forward language models into recurrent models. A curriculum increases recurrence during additional training. The math comparison uses a post-trained version of the original model as a control.

[Weights](https://huggingface.co/collections/tomg-group-umd/retrofitting-recurrence)

**Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts**<br>
*Yeskendir Koishekenov, October 2025*

Encode-Think-Decode trains a subset of reasoning-relevant layers to repeat during mid-training and evaluates an adaptive policy for choosing per-token depth.

**DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights**<br>
*Liana Mikaelyan, January 2025*

DeltaLLM shares weights between successive pretrained blocks and fits low-rank differences through progressive module replacement. The target is post-training compression.

</details>

## 2024

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2410.20672"></a>[Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](https://arxiv.org/abs/2410.20672) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/54d6a55225cebbdc16fbb0e45c5bdf2b-Abstract-Conference.html) | — |

<details>
<summary>Reading notes (1)</summary>

**Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA**<br>
*Sangmin Bae, October 2024*

Convert a dense checkpoint into repeated blocks, then restore some depth-specific variation with layer-wise LoRA. Recursive Gemma is a concrete conversion example.

</details>
