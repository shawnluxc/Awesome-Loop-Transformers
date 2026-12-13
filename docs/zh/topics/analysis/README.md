<a id="topic-analysis"></a>

# 机制分析与评测

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#topic-analysis) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-analysis)

循环内部改变了什么，何时继续增加深度也没有收益？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2611.29171"></a>[What Makes Recurrence Generalize Across Lengths?](https://arxiv.org/abs/2611.29171) | [NeurIPS 2026 AXIOM Workshop](https://openreview.net/forum?id=r9gIjLoGX7) | — |
| <a id="paper-2611.28808"></a>[When do stored facts become available in looped transformers?](https://arxiv.org/abs/2611.28808) | arXiv | — |
| <a id="paper-2610.34639"></a>[Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/abs/2610.34639) | arXiv | [GitHub](https://github.com/Muuzzziiy/cql-handoff) |
| <a id="paper-2610.31421"></a>[How Depth Growth and Looping Shape In-Context Learning in Language Models](https://arxiv.org/abs/2610.31421) | arXiv | — |
| <a id="paper-2610.24135"></a>[Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/abs/2610.24135) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150577) | [GitHub](https://github.com/magnus-sesodia/insidetheloop) |
| <a id="paper-2610.19768"></a>[Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](https://arxiv.org/abs/2610.19768) | arXiv | — |
| <a id="paper-2610.18127"></a>[Monitoring latent reasoning in looped language models](https://arxiv.org/abs/2610.18127) | arXiv | — |
| <a id="paper-2610.02741"></a>[On the Chain-of-Thought Monitorability of Looped Language Models](https://arxiv.org/abs/2610.02741) | arXiv | — |
| <a id="paper-2609.33144"></a>[Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](https://arxiv.org/abs/2609.33144) | arXiv | — |
| <a id="paper-2609.01924"></a>[Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](https://arxiv.org/abs/2609.01924) | arXiv | — |
| <a id="paper-2609.21383"></a>[Prediction Dynamics in Depth-Recurrent Language Models](https://arxiv.org/abs/2609.21383) | arXiv | — |
| <a id="paper-2609.16665"></a>[Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](https://arxiv.org/abs/2609.16665) | arXiv | — |
| <a id="paper-2609.39892"></a>[Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://arxiv.org/abs/2609.39892) | arXiv | [GitHub](https://github.com/wjjpku/howloop) |
| <a id="paper-2608.26556"></a>[Dynamical phase selection controls compute scaling in looped transformers](https://arxiv.org/abs/2608.26556) | arXiv | — |
| <a id="paper-2607.10681"></a>[Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) | arXiv | [GitHub](https://github.com/clojure-finance/mythjure) |
| <a id="paper-2607.20594"></a>[When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](https://arxiv.org/abs/2607.20594) | arXiv | — |
| <a id="paper-2606.24898"></a>[Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://arxiv.org/abs/2606.24898) | arXiv | [GitHub](https://github.com/Rituraj003/readout-blind-spot) |
| <a id="paper-2605.17811"></a>[One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://arxiv.org/abs/2605.17811) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155435) | [GitHub](https://github.com/juchengshen/air) |
| <a id="paper-2604.11791"></a>[A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153805) | [GitHub](https://github.com/HughBlayney/looped-mechanistic-analysis) |
| <a id="paper-2604.07822"></a>[Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/37050ebbbd7096719ab96cec19a4c69f-Abstract-Conference.html) | [GitHub](https://github.com/OSU-NLP-Group/Loop-Think-Generalize) |
| <a id="paper-2602.10097"></a>[Step-resolved data attribution for looped transformers](https://arxiv.org/abs/2602.10097) | [ICML 2026](https://proceedings.mlr.press/v306/kaissis26a.html) | [GitHub](https://github.com/gkaissis/step-decomposed-influence-oss) |
| <a id="paper-2602.08864"></a>[Understanding Dynamic Compute Allocation in Recurrent Transformers](https://arxiv.org/abs/2602.08864) | [ICML 2026](https://proceedings.mlr.press/v306/moosa26a.html) | [GitHub](https://github.com/merlresearch/ANIRA) |
| <a id="paper-2601.10242"></a>[Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](https://arxiv.org/abs/2601.10242) | arXiv | — |

<details>
<summary>阅读笔记与资源 (23)</summary>

**What Makes Recurrence Generalize Across Lengths?**<br>
*Yoonsung Jung，2026 年 11 月*

在可控状态跟踪中，比较操作切词和位置编码如何改变共享块对更长序列的外推范围。

**When do stored facts become available in looped transformers?**<br>
*Fabio Valerio Massoli，2026 年 11 月*

用探针和干预测量记忆事实在何轮可读，并对照只监督最后一轮与逐轮监督两种训练方式。

**Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models**<br>
*Ziyu Mu，2026 年 10 月*

把 Ouro 后轮的查询向量移入早期轮次，可修复合成场景的部分两跳检索。在自然问题上效果较弱。

**How Depth Growth and Looping Shape In-Context Learning in Language Models**<br>
*Ferdinand Kapl，2026 年 10 月*

对照深度扩展模型和稠密模型，追踪层复用怎样影响上下文学习，以及归纳头对此能力的贡献。

**Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal**<br>
*Magnus Sesodia，2026 年 10 月*

置换遍历为每一步提供真值，借助干预追踪共享模型如何把中间节点分布在可用的循环轮次上。

**Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers**<br>
*Peilong Zhou，2026 年 10 月*

用状态机模拟器提供精确反事实，表明某个中间状态可能已正确显示答案，却仍不能供后续计算直接复用。

**Monitoring latent reasoning in looped language models**<br>
*Pawel Olszowiec，2026 年 10 月*

用五种观测方法比较八个循环语言模型，区分仅靠状态传递提示和每轮重新注入提示的架构。

**On the Chain-of-Thought Monitorability of Looped Language Models**<br>
*Han Wang，2026 年 10 月*

用八个监测任务比较不同循环深度和匹配基线的推理轨迹，观察压力测试下提示线索的可见性如何随任务变化。

**Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers**<br>
*Jia Liang，2026 年 9 月*

在算法任务中通过干预区分两种中间结果传递方式：更新固定读出位置，或让状态沿 token 位置推进。

[项目](https://github.com/jialiang19/looped-transformer-mechanism-lengthGen)

**Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?**<br>
*Wenlong Wang，2026 年 9 月*

对反复执行的 Transformer 块做因果探针，区分 Ouro 每轮重构的答案信息与 Huginn 中较短的可读窗口。第 2 版进一步检验改写过的答案能否在后续循环保留。

**Prediction Dynamics in Depth-Recurrent Language Models**<br>
*Xinyue Luo，2026 年 9 月*

复盘 Huginn 和 Ouro 的完整轨迹，区分所有候选共同移动的分数与候选间相对变化，解释为何排序能提前稳定。

**Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers**<br>
*Zhihao Guo，2026 年 9 月*

沿模型给出的更新方向缩短步长，区分方向错误和步子过大，发现部分有害的完整更新缩短后反而支持目标答案。

**Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does**<br>
*Jiaju Wu，2026 年 9 月*

在图游走任务上修改冻结循环块的输入状态，可选择不同的状态转移。替换注意力模式进一步检验其路由机制。

**Dynamical phase selection controls compute scaling in looped transformers**<br>
*Gunn Kim，2026 年 8 月*

不同初始化能以不同动力学达到相近准确率，文中把各解的分岔行为与推理步数联系起来。

**Spectral Margins and Memory Routing in Looped Transformers**<br>
*Matthias M. M. Buehlmaier，2026 年 7 月*

在小规模多跳复制实验中，比较固定与随机训练深度，发现二者对残差保留路径的依赖不同。

**When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers**<br>
*Tong Zhang，2026 年 7 月*

在群字问题上，追踪循环逐步推进的计算前沿，并测量其速度随训练长度与循环预算之比如何变化。

**Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models**<br>
*Rituraj Sharma，2026 年 6 月*

当读出头归一化时，每轮施加预测损失仍可能放任隐状态范数增长。文中比较范数惩罚、替代读出和轮间归一化。

**One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer**<br>
*Jucheng Shen，2026 年 5 月*

同一 Transformer 更新两个状态，只有其中一种更新能看到编码后的输入。分别冻结两种状态可以观察各自学到的作用。

**A Mechanistic Analysis of Looped Reasoning Language Models**<br>
*Hugh Blayney，2026 年 4 月*

沿不同循环追踪同一层，观察到一个共享块内各层趋向不同不动点，注意力头行为也逐渐稳定。

**Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers**<br>
*Harsh Kohli，2026 年 4 月*

用可控多跳任务分别检验未见组合与更长推理链，发现继续增加循环也会使部分正确预测退化。

**Step-resolved data attribution for looped transformers**<br>
*Georgios Kaissis，2026 年 2 月*

按循环轮次拆解单个训练样本的影响，通过梯度草图估计每轮贡献，避免显式保存逐样本梯度。

**Understanding Dynamic Compute Allocation in Recurrent Transformers**<br>
*Ibraheem Muhammad Moosa，2026 年 2 月*

用难度可控的合成任务检验逐 token 计算分配，发现困难位置获得更多计算时，模型仍可能无法外推到更长输入。

**Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?**<br>
*Guanxu Chen，2026 年 1 月*

同时测量逐轮探测出的知识和实际输出，发现两者差距缩小也可能来自内部表征退化。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2509.23314"></a>[Two-Scale Latent Dynamics for Recurrent-Depth Transformers](https://arxiv.org/abs/2509.23314) | [NeurIPS 2025 UniReps Workshop](https://gladia.di.uniroma1.it/publication/2025-pappone-twoscale/) | — |
| <a id="paper-2507.02199"></a>[Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://arxiv.org/abs/2507.02199) | [COLM 2025 XLLM-Reason-Plan Workshop](https://xllm-reasoning-planning-workshop.github.io/#accepted_papers) | [GitHub](https://github.com/wenquanlu/huginn-latent-cot) |

<details>
<summary>阅读笔记 (2)</summary>

**Two-Scale Latent Dynamics for Recurrent-Depth Transformers**<br>
*Francesco Pappone，2025 年 9 月*

区分块内的小幅修正与块间的整体漂移，再用步长变化构造提前退出判据。

**Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer**<br>
*Wenquan Lu，2025 年 7 月*

用 Logit Lens 和 Coda Lens 解读 Huginn 算术题的中间结果，比较层位置和读出方法如何改变可见信息。

</details>
