<a id="topic-recursive"></a>

# 递归推理与谜题求解

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#topic-recursive) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-recursive)

小型求解器怎样在谜题和算法任务上逐轮修正候选答案？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2609.34585"></a>[Compute Time Scaling with Recursive Models for Combinatorial Optimization](https://arxiv.org/abs/2609.34585) | arXiv | — |
| <a id="paper-2609.01449"></a>[Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](https://arxiv.org/abs/2609.01449) | [NeurIPS 2026 BeNTo Workshop](https://arxiv.org/abs/2609.01449#:~:text=Accepted) | — |
| <a id="paper-2609.39967"></a>[What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](https://arxiv.org/abs/2609.39967) | arXiv | — |
| <a id="paper-2609.26487"></a>[When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487) | arXiv | — |
| <a id="paper-2608.24136"></a>[Steering Recurrent Reasoners at Inference Time with Readout Feedback](https://arxiv.org/abs/2608.24136) | arXiv | — |
| <a id="paper-2607.02491"></a>[G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](https://arxiv.org/abs/2607.02491) | arXiv | — |
| <a id="paper-2606.03741"></a>[When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](https://arxiv.org/abs/2606.03741) | [ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=7n485sq1xH) | — |
| <a id="paper-2605.21488"></a>[Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://arxiv.org/abs/2605.21488) | [ICML 2026](https://icml.cc/virtual/2026/poster/61915) | [GitHub](https://github.com/locuslab/eqr) |
| <a id="paper-2605.19943"></a>[Probabilistic Tiny Recursive Model](https://arxiv.org/abs/2605.19943) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150974) | [GitHub](https://github.com/amins01/ptrm) |
| <a id="paper-2604.18839"></a>[One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://arxiv.org/abs/2604.18839) | [ICML 2026](https://proceedings.mlr.press/v306/cameron26a.html) | [GitHub](https://github.com/wwwwwwwwz/DenoisingRecursionModels) |
| <a id="paper-2603.02193"></a>[Symbol-Equivariant Recurrent Reasoning Models](https://arxiv.org/abs/2603.02193) | [ICML 2026](https://proceedings.mlr.press/v306/freinschlag26a.html) | [GitHub](https://github.com/ml-jku/SE-RRM) |
| <a id="paper-2603.08082"></a>[Tiny Autoregressive Recursive Models](https://arxiv.org/abs/2603.08082) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=ikNCYypbT9)<br>[ICLR 2026 RSI Workshop](https://openreview.net/forum?id=aY5kmaNrwB) | [GitHub](https://github.com/pauliusrauba/autoregressive-TRM) |

<details>
<summary>阅读笔记 (12)</summary>

**Compute Time Scaling with Recursive Models for Combinatorial Optimization**<br>
*Zhengxi Zhang，2026 年 9 月*

在同一图模型上分别增加循环深度和并行候选解数，用旅行商和最大独立集问题检验两种计算预算。

**Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning**<br>
*Mariia Drozdova，2026 年 9 月*

去掉时间步条件，让去噪器在迭代间保留隐状态，再改变测试时的噪声安排，检验训练课程教会了模型什么。

**What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling**<br>
*Yuliana Shakhvalieva，2026 年 9 月*

用同一训练流程比较 HRM、TRM 和 URM，再分别调整梯度回传跨度、批量大小和循环状态的更新方式。

**When Recursive Models Finish Computing**<br>
*Hare Krishna，2026 年 9 月*

对注意力版和 MLP 版 TRM 延长数独推理，分别记录首次出现正确解的时刻，以及此后隐状态是否继续变化。

**Steering Recurrent Reasoners at Inference Time with Readout Feedback**<br>
*Shunsuke Kamiya，2026 年 8 月*

让中间预测概率参与下一次隐状态更新，并和延长同一轨迹、采样更多轨迹两种方案比较。

**G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models**<br>
*Timo Bertram，2026 年 7 月*

递归模型提出赋值，符号求解器负责搜索。比较回溯与 SAT 求解器，可以看到错误的神经提示如何被修正。

**When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning**<br>
*Ayushi Chadha，2026 年 6 月*

慢模块为若干次快速更新指定一个方向，改变这个方向的有效步数，可以检验 ARC 任务上多频繁地重规划更合适。

**Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning**<br>
*Benhao Huang，2026 年 5 月*

分别增加单条轨迹的迭代次数和初始状态数，以区分沿同一方向精修与从多个起点搜索的收益。

**Probabilistic Tiny Recursive Model**<br>
*Amin Sghaier，2026 年 5 月*

在 TRM 的递归步骤中加入高斯噪声，产生多条候选轨迹，再用原有停止头选解，无需重新训练。

**One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models**<br>
*Chris Cameron，2026 年 4 月*

让共享 Transformer 用多次更新还原受扰动的谜题，并用中间训练状态连接噪声与解。

**Symbol-Equivariant Recurrent Reasoning Models**<br>
*Richard Freinschlag，2026 年 3 月*

把符号置换等变性写进网络层，避免更换数字或颜色就改变解法。不同尺寸的数独用于检验这一归纳偏置。

**Tiny Autoregressive Recursive Models**<br>
*Paulius Rauba，2026 年 3 月*

固定模块、训练 token 和目标，逐步改造成自回归 TRM，完整结构在所测字符级任务上没有稳定优势。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2512.11847"></a>[Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://arxiv.org/abs/2512.11847) | arXiv | [GitHub](https://github.com/AntonioRoye/TinyRecursiveModels) |
| <a id="paper-2512.14693"></a>[Universal Reasoning Model](https://arxiv.org/abs/2512.14693) | arXiv | [GitHub](https://github.com/UbiquantAI/URM) |
| <a id="paper-2511.08653"></a>[Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://arxiv.org/abs/2511.08653) | [Neural Networks 2026](https://doi.org/10.1016/j.neunet.2026.109720) | [GitHub](https://github.com/Kaleemullahqasim/CGAR) |
| <a id="paper-2511.02886"></a>[Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/abs/2511.02886) | arXiv | [GitHub](https://github.com/TrelisResearch/TinyRecursiveModels) |
| <a id="paper-2510.04871"></a>[Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) | arXiv | [GitHub](https://github.com/SamsungSAILMontreal/TinyRecursiveModels) |
| <a id="paper-2510.00355"></a>[Hierarchical Reasoning Models: Perspectives and Misconceptions](https://arxiv.org/abs/2510.00355) | arXiv | — |
| <a id="paper-2506.21734"></a>[Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) | arXiv | [GitHub](https://github.com/sapientinc/HRM) |
| <a id="paper-2502.15794"></a>[Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://arxiv.org/abs/2502.15794) | [ICML 2025](https://proceedings.mlr.press/v267/xu25q.html) | [GitHub](https://github.com/khalil-research/ConsFormer) |

<details>
<summary>阅读笔记 (8)</summary>

**Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute**<br>
*Antonio Roye-Azar，2025 年 12 月*

固定 ARC-AGI-1 检查点，分别改变循环次数、题目标识和增广投票，判断各自对成绩的影响。

**Universal Reasoning Model**<br>
*Zitian Gao，2025 年 12 月*

URM 在谜题上拆解 Universal Transformer 的组件，再引入短卷积，并截断沿循环深度反传的梯度。

**Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion**<br>
*Kaleem Ullah Qasim，2025 年 11 月*

训练中逐步增加循环深度，并调整各步监督损失的权重。数独实验分别检验两项改动。

**Test-time Adaptation of Tiny Recursive Models**<br>
*Ronan Killian McGovern，2025 年 11 月*

把预训练预算与比赛时的适配预算分开，在 ARC 上对比全量微调、LoRA 和只更新任务嵌入。

**Less is More: Recursive Reasoning with Tiny Networks**<br>
*Alexia Jolicoeur-Martineau，2025 年 10 月*

TRM 用一个小网络反复更新状态。与 HRM 对照，可以看清解谜时哪些分层结构可以省去。

**Hierarchical Reasoning Models: Perspectives and Misconceptions**<br>
*Renee Ge，2025 年 9 月*

作者在网格推理任务上逐项改动 HRM，给出了原始成绩的几种解释，适合与 HRM 原论文对读。

**Hierarchical Reasoning Model**<br>
*Guan Wang，2025 年 6 月*

两个模块以不同频率更新。读数独和迷宫实验时，可以追踪慢速规划状态如何与快速状态交换信息。

**Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction**<br>
*Yudong W. Xu，2025 年 2 月*

ConsFormer 通过可微的约束违背程度学习一次赋值改进，测试时反复应用同一更新求解。

</details>
