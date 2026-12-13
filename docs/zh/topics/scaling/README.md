<a id="topic-scaling"></a>

# 预训练、稳定性与缩放律

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#topic-scaling) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-scaling)

改变训练数据量、计算量和循环次数后，多一轮计算还值多少？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2612.13385"></a>[Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/abs/2612.13385) | arXiv | — |
| <a id="paper-2611.29704"></a>[Loop-Count Schedules in Looped Transformers: An Empirical Study](https://arxiv.org/abs/2611.29704) | arXiv | — |
| <a id="paper-2610.40325"></a>[How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325) | arXiv | — |
| <a id="paper-2610.01153"></a>[Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://arxiv.org/abs/2610.01153) | arXiv | [GitHub](https://github.com/hed-ucas/LOOM) |
| <a id="paper-2610.23036"></a>[Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036) | arXiv | [GitHub](https://github.com/ifm-ai/xllm-loop) |
| <a id="paper-2610.06833"></a>[Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://arxiv.org/abs/2610.06833) | arXiv | [GitHub](https://github.com/ifm-ai/xllm-loop) |
| <a id="paper-2609.35751"></a>[How to Loop MoE: Flatten the Experts, Untie the Attention](https://arxiv.org/abs/2609.35751) | arXiv | [GitHub](https://github.com/SR-A-W/how-to-loop-moe) |
| <a id="paper-2609.40316"></a>[Scaling Laws for Looped Mixture of Experts](https://arxiv.org/abs/2609.40316) | arXiv | — |
| <a id="paper-2609.01343"></a>[SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/abs/2609.01343) | arXiv | — |
| <a id="paper-2609.36636"></a>[What Makes Recurrence Effective in Looped Language Models?](https://arxiv.org/abs/2609.36636) | arXiv | [GitHub](https://github.com/Sphere-AI-Lab/looplm/tree/main/looplm_pipeline) |
| <a id="paper-2608.26973"></a>[Squeezing More from Limited Data with Recursive Transformers](https://arxiv.org/abs/2608.26973) | arXiv | [GitHub](https://github.com/serdardoesml/recursive-lm) |
| <a id="paper-2607.16051"></a>[Loop the Loopies!](https://arxiv.org/abs/2607.16051) | arXiv | [GitHub](https://github.com/zitian-gao/megatron-lm) |
| <a id="paper-2607.19405"></a>[Reproducing Recurrent Transformers: The CoTFormer](https://arxiv.org/abs/2607.19405) | arXiv | [GitHub](https://github.com/COMP6258-Reproducibility-Challenge/CoTFormer) |
| <a id="paper-2606.18524"></a>[Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](https://arxiv.org/abs/2606.18524) | arXiv | — |
| <a id="paper-2606.16825"></a>[Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://arxiv.org/abs/2606.16825) | arXiv | [GitHub](https://github.com/epfml/looped-moe) |
| <a id="paper-2605.30202"></a>[A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](https://arxiv.org/abs/2605.30202) | arXiv | — |
| <a id="paper-2605.18797"></a>[Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797) | arXiv | [GitHub](https://github.com/FuRuF-11/FullyLoopedTransformer) |
| <a id="paper-2605.09165"></a>[Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148156) | [GitHub](https://github.com/ml-ryanlee/looped-moe-scaling) |
| <a id="paper-2605.26733"></a>[Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733) | [ICML 2026](https://icml.cc/virtual/2026/poster/61109) | [GitHub](https://github.com/njuyxw/STARS) |
| <a id="paper-2604.21106"></a>[How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150418) | [GitHub](https://github.com/kschwethelm/looped-lm-scaling) |
| <a id="paper-2604.12946"></a>[Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html) | [GitHub](https://github.com/sandyresearch/parcae) |

<details>
<summary>阅读笔记与资源 (21)</summary>

**Scaling Looped Language Models: Regularization and Efficiency in Depth**<br>
*Boyi Zeng，2026 年 12 月*

MiMiMo 在一次前向中将 HySparse2 自解码器第 2–23 层运行两遍，两遍之间只共享专家；文中把它与全共享和不共享的加深方案在匹配计算量的智能体微调下比较。

**Loop-Count Schedules in Looped Transformers: An Empirical Study**<br>
*Konstantin Kolokolov，2026 年 11 月*

比较固定与随机的循环轮数调度，用同一组 Transformer 层反复计算，并为不同轮次学习残差门控。超过训练深度后，分别追踪残差收敛与语言模型损失。

**How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference**<br>
*Chanakya Ekbote，2026 年 10 月*

稠密解码器的循环位置会影响结果。第 3.2 节分别固定模型大小和训练 FLOPs，得到不同的设计偏好。

**Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts**<br>
*Di He，2026 年 10 月*

LOOM 分别处理多轮 MoE 的两个问题：隐状态方差随循环增长，以及不同轮重复选择同一批专家。

**Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design**<br>
*Benhao Huang，2026 年 10 月*

预训练消融分别改变循环位置、输入注入和状态设计，再检验在稠密模型中得到的结论能否迁移到稀疏 MoE。

**Towards Looped Models Done Right, Part II: Rethinking at Fixed Points**<br>
*Benhao Huang，2026 年 10 月*

这篇续作研究不动点附近的行为，检验训练时采样的深度分布如何影响解码时复用末轮 KV 状态。

**How to Loop MoE: Flatten the Experts, Untie the Attention**<br>
*Shouren Wang，2026 年 9 月*

Foil 减少专家层数、扩大单层专家池并增加循环次数。专家和路由器共享，每轮注意力保留独立参数。

**Scaling Laws for Looped Mixture of Experts**<br>
*Yanbei Chen，2026 年 9 月*

这项缩放律同时拟合循环、稀疏度、模型规模和训练数据，预测专家稀疏度如何影响重复执行带来的有效容量。

**SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers**<br>
*Shaowen Wang，2026 年 9 月*

SMELT 将 MoE 中间一半的层执行两次，在四个规模上尽量匹配每词元 FLOPs、非嵌入参数和 KV 缓存。

**What Makes Recurrence Effective in Looped Language Models?**<br>
*Xinlin Zhuang，2026 年 9 月*

改变输入和输出堆栈，并测试超过训练深度的循环。知识题和推理题对额外计算的反应可以不同。

**Squeezing More from Limited Data with Recursive Transformers**<br>
*Serdar Gülbahar，2026 年 8 月*

RecursiveGPT 在一千万词和一亿词的 BabyLM 设置下做预训练，检验语料受限时增加循环计算有何收益。

**Loop the Loopies!**<br>
*Zitian Gao，2026 年 7 月*

Loopie 提供两个规模的稀疏模型，以相同训练计算量比较循环与常规 MoE。读模型配置时要区分激活参数与总参数。

[20B-A2B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [6B-A0.6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview)

**Reproducing Recurrent Transformers: The CoTFormer**<br>
*Aras Kavuncu，2026 年 7 月*

这项 CoTFormer 复现比较不同循环结构的语言建模困惑度，并用可控算法任务检验分布外泛化。

**Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers**<br>
*Shaowen Wang，2026 年 6 月*

Loop-μP 推导适合权重共享深度的残差与学习率缩放规则，检验在小模型上调好的学习率能否跨循环次数复用。

**Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models**<br>
*Martin Jaggi，2026 年 6 月*

相邻 MoE 层仅共享前馈专家，注意力和路由器各自独立，可据此研究只共享部分模块的效果。

**A Dual-Path Architecture for Scaling Compute and Capacity in LLMs**<br>
*Markus Frey，2026 年 5 月*

一条分支重复执行共享子层，另一条只执行一次宽前馈网络。逐词元门控混合两路，用来研究顺序计算量与参数容量。

**Simply Stabilizing the Loop via Fully Looped Transformer**<br>
*Rao Fu，2026 年 5 月*

Fully Looped Transformer 让所有层都能接收循环状态，并由原有注意力模块注入该信息。稳定性消融逐步增加循环次数。

**Sparse Layers are Critical to Scaling Looped Language Models**<br>
*Ryan Lee，2026 年 5 月*

这项工作比较稠密与稀疏循环模型随规模增长的表现，并将稀疏模型的优势与不同轮次选择不同专家联系起来。

**Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models**<br>
*Xiao-Wen Yang，2026 年 5 月*

STARS 在训练期间约束隐状态的循环动力学，检验超过原有准确率峰值后继续展开能否保持表现。

**How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models**<br>
*Kristian Schwethelm，2026 年 4 月*

保持展开深度的实验估计一次循环相当于多少独立参数，并检验截断梯度或引入超连接怎样改变这一估计。

**Parcae: Scaling Laws For Stable Looped Language Models**<br>
*Hayden Prairie，2026 年 4 月*

Parcae 通过约束输入注入参数的谱范数稳定重复更新，再拟合测试时收益随深度增加而逐渐饱和的规律。

[权重](https://huggingface.co/SandyResearch/parcae-140m)

</details>
