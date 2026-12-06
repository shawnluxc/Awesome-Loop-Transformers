<a id="topic-adaptation"></a>

# 模型改造与后训练

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#topic-adaptation) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptation)

怎样给已有检查点加入循环核心，又怎样在后训练中改进它？

## 2026

| 论文 | 发表渠道 | 代码 |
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
<summary>阅读笔记与资源 (15)</summary>

**Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models**<br>
*Boshi Zhang，2026 年 12 月*

在较少循环轮次下用奖励微调共享权重，推理时则多次执行同一个已训练核心。图像实验还测试了只在循环中的个别位置替换核心。

**Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers**<br>
*Shota Takashiro，2026 年 11 月*

训练不同深度的状态去覆盖不同可行解。代码实验会合并多个固定深度生成的候选，需要计入全部生成开销。

**Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models**<br>
*Hui Chen，2026 年 11 月*

用改造后的 OLMo 深循环产生续写，再用这些续写训练共享块的单次前向，检验深层偏好能否迁移到浅层。

**Loop Dropout: Regularizing Shared Updates in Looped Language Models**<br>
*Zirui Zhu，2026 年 9 月*

Loop Dropout 在不同轮次随机屏蔽适配器，并缩放保留下来的更新，检验共享适配器能否适应不同循环状态。

**Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework**<br>
*Abhishek Panwar，2026 年 8 月*

ReLIT 在冻结的 TinyLlama 上加一个可训练的递归模块，用逻辑题检验输出答案前迭代隐状态的作用。

**Penelope: Localized Latent Recurrence for Efficient Structured Reasoning**<br>
*Yutong Chen，2026 年 7 月*

Penelope 将隐状态细化限制在选定的一段解码器内，只重复这部分计算，避免再次从头跑完整个解码器。

**Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets**<br>
*Mark Shapiro，2026 年 7 月*

这项 Qwen 改造保留原始单轮路径，先用中间监督学习一轮对应一个任务步骤，再检验仅保留结果监督后的效果。

**Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers**<br>
*Ying Fan，2026 年 6 月*

LOTUS 用真实推理 token 监督并行的隐位置块。读延迟结果时，注意作者单独测量了生成思路的阶段。

[权重](https://huggingface.co/yingfanbot/gsm-lotus-llama3b)

**Skip a Layer or Loop It? Learning Program-of-Layers in LLMs**<br>
*Ziyue Li，2026 年 6 月*

PoLar 学习为每个输入预测哪些预训练层可跳过或重用。本文扩展了作者早期的 CoLa 研究。

**LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models**<br>
*Taekhyun Park，2026 年 5 月*

LoopUS 将预训练模型分为编码器、共享推理块和解码器，再以选择性门控及置信度头控制细化和提前退出。

[项目](https://thrillcrazyer.github.io/LoopUS)

**Training-Free Looped Transformers**<br>
*Lizhang Chen，2026 年 5 月*

冻结中间层并把一次更新拆成带阻尼的子步。与直接重复相同层的消融相比，可以看出更新规则的影响。

**Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation**<br>
*Jaber Jaber，2026 年 4 月*

Ouroboros 根据当前状态逐轮调制低秩基底。论文区分了训练集上的提升与留出文本上的结果。

**LoopRPT: Reinforcement Pre-Training for Looped Language Models**<br>
*Guo Tang，2026 年 3 月*

LoopRPT 以指数滑动平均教师和带噪隐状态轨迹，在强化预训练阶段直接给 Ouro 的中间循环步骤分配学习信号。

**Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training**<br>
*Jonathan Lys，2026 年 2 月*

Inner Loop Inference 在测试时重复执行选定的冻结层区间，可用作无需训练的深度扩展基线。

**Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models**<br>
*Jonathan Williams，2026 年 2 月*

RLTT 沿循环模型的隐状态轨迹分配奖励，检验给中间迭代步骤分配信用如何影响推理。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2511.07384"></a>[Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html) | [GitHub](https://github.com/mcleish7/retrofitting-recurrence) |
| <a id="paper-2510.07358"></a>[Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](https://arxiv.org/abs/2510.07358) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=jY5Kh5Rjc7) | — |
| <a id="paper-2501.18596"></a>[DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/abs/2501.18596) | arXiv | — |

<details>
<summary>阅读笔记与资源 (3)</summary>

**Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence**<br>
*Sean McLeish，2025 年 11 月*

把前馈语言模型改为循环模型，在继续训练时逐步增加深度。数学实验还对原模型进行了等口径的后训练。

[权重](https://huggingface.co/collections/tomg-group-umd/retrofitting-recurrence)

**Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts**<br>
*Yeskendir Koishekenov，2025 年 10 月*

Encode-Think-Decode 在中期训练阶段让部分推理相关层学会重复执行，并测试逐词元选择深度的自适应策略。

**DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights**<br>
*Liana Mikaelyan，2025 年 1 月*

DeltaLLM 让相邻预训练块共享权重，用低秩矩阵保留差异，并逐步替换原模块以完成训练后压缩。

</details>

## 2024

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2410.20672"></a>[Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](https://arxiv.org/abs/2410.20672) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/54d6a55225cebbdc16fbb0e45c5bdf2b-Abstract-Conference.html) | — |

<details>
<summary>阅读笔记 (1)</summary>

**Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA**<br>
*Sangmin Bae，2024 年 10 月*

先将稠密模型转换成循环块，再以逐层 LoRA 恢复部分深度差异。论文给出了递归 Gemma 的转换实例。

</details>
