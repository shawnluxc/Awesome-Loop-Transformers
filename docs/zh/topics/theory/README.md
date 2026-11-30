<a id="topic-theory"></a>

# 表达能力与算法学习

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#topic-theory) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-theory)

在什么内存与长度假设下，共享块能表示或学会哪些计算？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2611.31513"></a>[How to build and train your recurrent-depth model: A fixed-point perspective](https://arxiv.org/abs/2611.31513) | arXiv | [GitHub](https://github.com/tmpethick/sparrow) |
| <a id="paper-2610.14456"></a>[Learning to Extrapolate in Depth with Looped Transformers](https://arxiv.org/abs/2610.14456) | arXiv | — |
| <a id="paper-2609.37379"></a>[Looped Transformers as Optimizers](https://arxiv.org/abs/2609.37379) | arXiv | — |
| <a id="paper-2605.30757"></a>[Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](https://arxiv.org/abs/2605.30757) | arXiv | — |
| <a id="paper-2606.00605"></a>[Looped Transformers with Layer Normalization Provably Learn the Power Method](https://arxiv.org/abs/2606.00605) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149678) | — |
| <a id="paper-2605.06609"></a>[Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](https://arxiv.org/abs/2605.06609) | [ICML 2026](https://proceedings.mlr.press/v306/zhang26i.html) | — |
| <a id="paper-2604.15259"></a>[Stability and Generalization in Looped Transformers](https://arxiv.org/abs/2604.15259) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154011) | [GitHub](https://github.com/ashlab11/generalization) |

<details>
<summary>阅读笔记 (7)</summary>

**How to build and train your recurrent-depth model: A fixed-point perspective**<br>
*Thomas Pethick，2026 年 11 月*

用不动点框架将输入注入联系到 Halpern 迭代，并给出较短的反向传播窗口何时足够的条件。

**Learning to Extrapolate in Depth with Looped Transformers**<br>
*Huitao Yang，2026 年 10 月*

在特定初始化假设下，推导全点对连通性判断的有效深度区间，并解释过多循环何时引入虚假连通。

**Looped Transformers as Optimizers**<br>
*Yulong Huang，2026 年 9 月*

把循环状态解释为快速权重，由优化器推导循环更新。OperLoop 将衰减、自适应步长与局部目标结合。

**Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation**<br>
*Haozhou Zhang，2026 年 5 月*

比较固定大小的循环状态和可增长的 token 草稿空间，并说明两者的理论分离依赖状态压缩假设。

**Looped Transformers with Layer Normalization Provably Learn the Power Method**<br>
*Lyumin Wu，2026 年 5 月*

在主成分预测设定下，证明带层归一化的线性循环 Transformer 经梯度训练后，每轮注意力学到一次幂迭代。

**Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent**<br>
*Chenyang Zhang，2026 年 5 月*

用单步更新监督训练一层 softmax 注意力，再重复应用该层，便能为上下文逻辑回归执行归一化梯度下降。

**Stability and Generalization in Looped Transformers**<br>
*Asher Labovich，2026 年 4 月*

从不动点分析输入再注入和归一化如何影响稳定性，并在国际象棋、数独和前缀和小模型上验证预测。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2505.19245"></a>[To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](https://arxiv.org/abs/2505.19245) | arXiv | — |
| <a id="paper-2502.17416"></a>[Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2676109d49d1eb26d6bc584a8f556305-Abstract-Conference.html) | — |
| <a id="paper-2501.10688"></a>[Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](https://arxiv.org/abs/2501.10688) | arXiv | — |

<details>
<summary>阅读笔记 (3)</summary>

**To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers**<br>
*Kevin Xu，2025 年 5 月*

形式化比较循环网络求值确定性计算图和随机思维链做近似推断的能力，两种做法的优势取决于问题类别。

**Reasoning with Latent Thoughts: On the Power of Looped Transformers**<br>
*Nikunj Saunshi，2025 年 2 月*

在合成推理任务上比较浅层、循环和更深的不共享模型，区分有效深度与独立参数量。

**Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers**<br>
*Zekai Huang，2025 年 1 月*

一套构造把超图转为普通图来模拟最短路，另一套直接编码超边来模拟 Helly 算法。

</details>

## 2024

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2410.11268"></a>[Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](https://arxiv.org/abs/2410.11268) | [AISTATS 2025](https://proceedings.mlr.press/v258/chen25i.html) | — |
| <a id="paper-2410.08292"></a>[Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](https://arxiv.org/abs/2410.08292) | [ICML 2024](https://proceedings.mlr.press/v235/gatmiry24b.html) | — |
| <a id="paper-2410.01405"></a>[On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://arxiv.org/abs/2410.01405) | [ICML 2025](https://proceedings.mlr.press/v267/xu25x.html) | [GitHub](https://github.com/kevin671/tmlt) |
| <a id="paper-2410.21698"></a>[On the Role of Depth and Looping for In-Context Learning with Task Diversity](https://arxiv.org/abs/2410.21698) | arXiv | — |
| <a id="paper-2409.15647"></a>[Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html) | [GitHub](https://github.com/UW-Madison-Lee-Lab/looped-tf) |
| <a id="paper-2402.01107"></a>[Simulation of Graph Algorithms with Looped Transformers](https://arxiv.org/abs/2402.01107) | [ICML 2024](https://proceedings.mlr.press/v235/back-de-luca24a.html) | [GitHub](https://github.com/watcl-lab/graphalgosimulation) |

<details>
<summary>阅读笔记 (6)</summary>

**Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent**<br>
*Bo Chen，2024 年 10 月*

在线性向量生成问题中，若输入条件数有界，线性循环模型可执行多步梯度下降，而无需随轮数指数增加上下文样本。

**Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?**<br>
*Khashayar Gatmiry，2024 年 10 月*

在线性回归的上下文学习设定中，线性循环 Transformer 的总体损失最优解实现预条件梯度下降，预条件器依赖数据分布。

**On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding**<br>
*Kevin Xu，2024 年 10 月*

从函数逼近界出发，让每一轮的缩放系数依赖步数编码，并用实验检验这种深度信号。

**On the Role of Depth and Looping for In-Context Learning with Task Diversity**<br>
*Khashayar Gatmiry，2024 年 10 月*

通过改变回归任务的条件数推导线性注意力所需深度，并分析权重共享在分布变化下的稳健性保证。

**Looped Transformers for Length Generalization**<br>
*Ying Fan，2024 年 9 月*

在具有已知迭代解的算法任务上训练共享操作，用自适应循环次数把解法推广到更长输入。

**Simulation of Graph Algorithms with Looped Transformers**<br>
*Artur Back de Luca，2024 年 2 月*

通过构造可访问图的注意力头模拟遍历和最短路算法，并指出有限数值精度为模拟带来的边界。

</details>

## 2023

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2311.12424"></a>[Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html) | [GitHub](https://github.com/Leiay/looped_transformer) |
| <a id="paper-2301.13196"></a>[Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196) | [ICML 2023](https://proceedings.mlr.press/v202/giannou23a.html) | [GitHub](https://github.com/jysohn1108/Looped-Transformer) |

<details>
<summary>阅读笔记 (2)</summary>

**Looped Transformers are Better at Learning Learning Algorithms**<br>
*Liu Yang，2023 年 11 月*

让循环网络从上下文学习回归问题的拟合过程，与不共享层的 Transformer 比较所需迭代次数。

**Looped Transformers as Programmable Computers**<br>
*Angeliki Giannou，2023 年 1 月*

作者直接构造权重，让循环 Transformer 执行程序指令。适合用来区分“存在这样的权重”和训练能否学到它。

</details>
