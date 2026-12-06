<a id="topic-adaptive"></a>

# 自适应深度与停止机制

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#topic-adaptive) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptive)

哪些 token 或样本值得多算一轮，谁来决定何时停止？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2611.40535"></a>[Closing the Loop with Fixed-Point Self-Attention](https://arxiv.org/abs/2611.40535) | NeurIPS 2026 | — |
| <a id="paper-2609.35748"></a>[Improving Test-Time Scaling with Adaptive Looped Transformers](https://arxiv.org/abs/2609.35748) | arXiv | [GitHub](https://github.com/thu-nics/TaH) |
| <a id="paper-2609.03379"></a>[RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://arxiv.org/abs/2609.03379) | arXiv | [GitHub](https://github.com/JensenYX/RecurTrace) |
| <a id="paper-2609.36653"></a>[Scheduling Recursive Reasoning in Looped Transformers](https://arxiv.org/abs/2609.36653) | arXiv | — |
| <a id="paper-2609.15160"></a>[T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://arxiv.org/abs/2609.15160) | arXiv | [GitHub](https://github.com/YuMingQian1234/T-LoopFormer) |
| <a id="paper-2607.14427"></a>[Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) | arXiv | [GitHub](https://github.com/jlognn/depth-recurrent-convergence) |
| <a id="paper-2606.18206"></a>[Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://arxiv.org/abs/2606.18206) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148540)<br>[ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=8HeM93bcCq) | [GitHub](https://github.com/nilskiKonjIzDunava/fprm) |
| <a id="paper-2606.29983"></a>[Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/abs/2606.29983) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152714) | [GitHub](https://github.com/Hsun-Yu/looped_stopping) |
| <a id="paper-2605.12466"></a>[Solve the Loop: Attractor Models for Language and Reasoning](https://arxiv.org/abs/2605.12466) | arXiv | [GitHub](https://github.com/jacobfa/Attractor) |
| <a id="paper-2604.21999"></a>[Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) | arXiv | [GitHub](https://github.com/che-shr-cat/utm-jax) |
| <a id="paper-2603.01914"></a>[AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](https://arxiv.org/abs/2603.01914) | arXiv | — |
| <a id="paper-2603.08391"></a>[Adaptive Loops and Memory in Transformers: Think Harder or Know More?](https://arxiv.org/abs/2603.08391) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=F87X9c107e) | — |
| <a id="paper-2602.11451"></a>[LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html) | [GitHub](https://github.com/armenjeddi/loopformer) |

<details>
<summary>阅读笔记与资源 (13)</summary>

**Closing the Loop with Fixed-Point Self-Attention**<br>
*Mrinal Mathur，2026 年 11 月*

在单层内反复执行注意力子层，从当前状态重算查询与键，而值保持固定。停止规则决定的是注意力轮数，不是整个 Transformer 块的执行次数。

**Improving Test-Time Scaling with Adaptive Looped Transformers**<br>
*Yichen You，2026 年 9 月*

TaH2 将额外循环分配给选定词元。等计算量对照显示，测试时曲线增长更快的模型，在给定预算下仍可能落后。

[权重](https://huggingface.co/nics-efc/TaH2-1.7B-max2)

**RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory**<br>
*Yuxiang Wang，2026 年 9 月*

RecurTrace 使共享层能沿循环维度关注自己的历史状态，细化词元时可以重新读取前几轮的结果。

**Scheduling Recursive Reasoning in Looped Transformers**<br>
*Boyuan Wang，2026 年 9 月*

TAPS 根据隐状态轨迹上的进展与波动在线调整更新步长，控制每次循环对状态的改变量。

**T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing**<br>
*Mingqian Yu，2026 年 9 月*

T-LoopFormer 根据隐状态决定各词元继续几轮，并按循环深度分别缓存，使活跃词元读取深度对应的状态。

**Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers**<br>
*Joe Logan，2026 年 7 月*

在一个约 135M 参数的模型上，论文比较了依据相邻预测稳定性直接停止，和训练路由器预测各词元何时收敛。

**Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers**<br>
*Sajad Movahedi，2026 年 6 月*

FPRM 以隐状态向不动点的收敛来终止循环。谜题实验检验了省去嵌套层级后这种停止方式的效果。

**Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping**<br>
*Hsun-Yu Kuo，2026 年 6 月*

在训练中随机化或学习停止时间，会改变算法任务上的外推表现。更稳定的计算也有可能稳定在次优解。

**Solve the Loop: Attractor Models for Language and Reasoning**<br>
*Jacob Fein-Ashley，2026 年 5 月*

吸引子模块将骨干提出的嵌入迭代到收敛，训练采用隐式微分。论文分别检验了语言建模与谜题推理。

[权重](https://huggingface.co/jacobfa1/attractor-140m)

**Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning**<br>
*Grigory Sapunov，2026 年 4 月*

在 Sudoku-Extreme 上，学习得到的草稿 token 可在相近准确率下减少迭代次数，停止门初始化也影响能否训成。

**AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth**<br>
*Shixiang Song，2026 年 3 月*

AdaPonderLM 在预训练中学习逐词元停止。一个词元退出后，后续迭代继续使用它缓存的键和值。

**Adaptive Loops and Memory in Transformers: Think Harder or Know More?**<br>
*Markus Frey，2026 年 3 月*

模型以学习到的门控决定每层执行次数，并单独引入记忆库。数学和常识任务的对照揭示了两者各自的作用。

**LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation**<br>
*Ahmadreza Jeddi，2026 年 2 月*

用时间和步长调制共享块，通过捷径一致性目标，让同一组权重可以按用户指定的计算预算运行。

[权重](https://huggingface.co/collections/armenjeddi/loopformer)

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2511.08577"></a>[Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577) | [ICML 2026](https://proceedings.mlr.press/v306/fu26t.html) | [GitHub](https://github.com/thu-nics/TaH) |
| <a id="paper-2507.10524"></a>[Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) | [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html) | [GitHub](https://github.com/raymin0223/mixture_of_recursions) |
| <a id="paper-2502.12214"></a>[Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](https://arxiv.org/abs/2502.12214) | arXiv | — |

<details>
<summary>阅读笔记与资源 (3)</summary>

**Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning**<br>
*Tianyu Fu，2025 年 11 月*

Think-at-Hard 学习哪些首轮预测值得重算，再对这些词元应用带深度信息的适配器。理想选择策略的对照给出了潜在收益。

[权重](https://huggingface.co/nics-efc/TaH-plus-1.7B)

**Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation**<br>
*Sangmin Bae，2025 年 7 月*

路由器逐 token 决定是否继续循环，每一轮仅缓存仍活跃 token 的键和值。训练计算量和训练 token 数各有对应对照。

**Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement**<br>
*Guanghao Li，2025 年 2 月*

ZTT 保留独立的首尾层，在共享中间层的注意力中加入零词元的可学习键，并从中提取提前退出信号。

</details>

## 2023

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2310.10845"></a>[CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://arxiv.org/abs/2310.10845) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1eaa5146756be028ad6fff1efcc8e6bd-Abstract-Conference.html) | [GitHub](https://github.com/epfml/CoTFormer) |

<details>
<summary>阅读笔记 (1)</summary>

**CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference**<br>
*Amirkeivan Mohtashami，2023 年 10 月*

CoTFormer 保留词元层面的中间计算，并为不同词元分配不同预算。实验给出了推理计算量变化时的质量曲线。

</details>
