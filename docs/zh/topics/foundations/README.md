<a id="topic-foundations"></a>

# 基础与早期层共享

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#topic-foundations) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-foundations)

共享层、重复注意力和可学习的停止机制是怎样进入 Transformer 的？

## 2023

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2310.07096"></a>[Sparse Universal Transformer](https://arxiv.org/abs/2310.07096) | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.12/) | [GitHub](https://github.com/shawntan/SUT) |

<details>
<summary>阅读笔记 (1)</summary>

**Sparse Universal Transformer**<br>
*Shawn Tan，2023 年 10 月*

稀疏专家和基于折棍过程的停止规则分别控制每轮调用的参数与执行轮数，实验覆盖翻译和形式语言。

</details>

## 2021

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2108.10417"></a>[Recurrent multiple shared layers in Depth for Neural Machine Translation](https://arxiv.org/abs/2108.10417) | arXiv | — |
| <a id="paper-2107.05407"></a>[PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407) | [ICML 2021 AutoML Workshop](https://openreview.net/pdf?id=1EuxRTe0WN) | — |
| <a id="paper-2106.04279"></a>[Staircase Attention for Recurrent Processing of Sequences](https://arxiv.org/abs/2106.04279) | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/5565ab682d6c7f8d9da34ba0919974b0-Abstract-Conference.html) | [GitHub](https://github.com/facebookresearch/ParlAI/tree/main/projects/params_vs_compute/hash_ladder) |
| <a id="paper-2104.06022"></a>[Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/abs/2104.06022) | [SustaiNLP Workshop 2023](https://aclanthology.org/2023.sustainlp-1.5/) | [GitHub](https://github.com/takase/share_layer_params) |
| <a id="paper-2101.00234"></a>[Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://arxiv.org/abs/2101.00234) | [Findings of EMNLP 2021](https://aclanthology.org/2021.findings-emnlp.344/) | [GitHub](https://github.com/machelreid/subformer) |

<details>
<summary>阅读笔记 (5)</summary>

**Recurrent multiple shared layers in Depth for Neural Machine Translation**<br>
*GuoLiang Li，2021 年 8 月*

编码器和解码器均沿深度重复计算块，在英德与英法翻译上与独立参数的深层模型比较。

**PonderNet: Learning to Ponder**<br>
*Andrea Banino，2021 年 7 月*

这项自适应计算前作让模型权衡预测质量和计算量来学习停止时机，并用外推及问答任务检验。

**Staircase Attention for Recurrent Processing of Sequences**<br>
*Da Ju，2021 年 6 月*

阶梯注意力沿序列移动处理窗口。令前进步长为零，就得到在同一位置反复运行共享 Transformer 的 Ladder 变体。

**Lessons on Parameter Sharing across Layers in Transformers**<br>
*Sho Takase，2021 年 4 月*

比较将少数组参数分配到多个深度的三种方案，包括按顺序循环和折返循环。

**Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers**<br>
*Machel Reid，2021 年 1 月*

Subformer 把夹心式中间层共享与嵌入分解结合，在翻译、摘要和语言建模上比较压缩生成模型的方法。

</details>

## 2020

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2002.08614"></a>[Balancing Cost and Benefit with Tied-Multi Transformers](https://arxiv.org/abs/2002.08614) | [NGT Workshop 2020](https://aclanthology.org/2020.ngt-1.3/) | — |

<details>
<summary>阅读笔记 (1)</summary>

**Balancing Cost and Benefit with Tied-Multi Transformers**<br>
*Raj Dabre，2020 年 2 月*

联合监督不同编码深度与解码深度的组合，使同一翻译模型可按预算运行，并评估循环堆叠和蒸馏。

</details>

## 2019

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-1909.11942"></a>[ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942) | [ICLR 2020](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html) | [GitHub](https://github.com/google-research/ALBERT) |
| <a id="paper-1909.01377"></a>[Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html) | [GitHub](https://github.com/locuslab/deq) |

<details>
<summary>阅读笔记 (2)</summary>

**ALBERT: A Lite BERT for Self-supervised Learning of Language Representations**<br>
*Zhenzhong Lan，2019 年 9 月*

编码器跨层共享参数，同时分解词嵌入矩阵。读压缩结果时，可以分开看这两种做法各省了多少参数。

**Deep Equilibrium Models**<br>
*Shaojie Bai，2019 年 9 月*

用求根求出共享变换的平衡点，再用隐式微分训练。文中给出了自注意力语言模型的实例。

</details>

## 2018

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-1807.05353"></a>[Recurrent Stacking of Layers for Compact Neural Machine Translation Models](https://arxiv.org/abs/1807.05353) | [AAAI 2019](https://ojs.aaai.org/index.php/AAAI/article/view/4590) | — |
| <a id="paper-1807.03819"></a>[Universal Transformers](https://arxiv.org/abs/1807.03819) | [ICLR 2019](https://research.google/pubs/universal-transformers/) | [GitHub](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py) |

<details>
<summary>阅读笔记 (2)</summary>

**Recurrent Stacking of Layers for Compact Neural Machine Translation Models**<br>
*Raj Dabre，2018 年 7 月*

翻译模型的编码器和解码器各自把同一层运行六次，与六层独立参数模型直接对照。

**Universal Transformers**<br>
*Mostafa Dehghani，2018 年 7 月*

对同一组位置反复应用共享层。自适应版本允许每个位置单独决定何时停止。

</details>

## 2016

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-1603.08983"></a>[Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983) | arXiv | — |

<details>
<summary>阅读笔记 (1)</summary>

**Adaptive Computation Time for Recurrent Neural Networks**<br>
*Alex Graves，2016 年 3 月*

ACT 让循环网络学习为困难输入多算几步，可对比它在算术任务和字符语言建模上的不同收益。

</details>
