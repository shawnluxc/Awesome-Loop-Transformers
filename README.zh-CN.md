# Awesome Loop Transformers · 中文导读

> 📅 **每周更新** · [查看最近改动](https://github.com/shawnluxc/Awesome-Loop-Transformers/commits/main/)<br>
> 每周一，AI agent 查找新论文、作者公开的代码和新模型，跟进论文录用情况，核对原始来源后发布更新。

同一组 Transformer 层可以在一次前向传播中反复更新隐状态。这份目录收录采用循环架构的模型，也按三个问题整理论文。循环发生在哪里，模型怎样学会使用额外深度，以及推理时多算一轮要付出多少代价。

[English](README.md) · [完整中文论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [模型目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/models#models) · [实验原表](docs/comparisons.md) · [推荐论文](CONTRIBUTING.md)

<a id="如果只读三篇"></a>

**第一次读这个方向？** 先读 [Universal Transformers](https://research.google/pubs/universal-transformers/)（ICLR 2019），对照[共享层的实现](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py)。再用 [Huginn](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html)（NeurIPS 2025）的[代码](https://github.com/seal-rg/recurrent-pretraining)改变推理深度。最后看 [Mixture-of-Recursions](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html)（NeurIPS 2025）怎样用[路由器](https://github.com/raymin0223/mixture_of_recursions)给不同 token 分配不同的计算预算。

## 按主题找论文

<!-- catalog:start -->

**264 篇论文，13 个方向** · [全部论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [132 篇有作者代码](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-index) · 更新于 2026-12-14

| 方向 | 篇数 | 代码 | 阅读问题 |
| --- | ---: | ---: | --- |
| [基础与早期层共享](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/foundations#topic-foundations) | 12 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-foundations) | 共享层、重复注意力和可学习的停止机制是怎样进入 Transformer 的？ |
| [表达能力与算法学习](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/theory#topic-theory) | 18 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-theory) | 在什么内存与长度假设下，共享块能表示或学会哪些计算？ |
| [语言模型架构](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/architecture#topic-architecture) | 34 | [21](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-architecture) | 沿深度共享哪些层，注意力、专家和循环状态分别放在哪里？ |
| [预训练、稳定性与缩放律](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/scaling#topic-scaling) | 21 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-scaling) | 改变训练数据量、计算量和循环次数后，多一轮计算还值多少？ |
| [模型改造与后训练](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/adaptation#topic-adaptation) | 19 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptation) | 怎样给已有检查点加入循环核心，又怎样在后训练中改进它？ |
| [自适应深度与停止机制](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/adaptive#topic-adaptive) | 17 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptive) | 哪些 token 或样本值得多算一轮，谁来决定何时停止？ |
| [解码、缓存与执行系统](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/systems#topic-systems) | 38 | [15](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-systems) | 共享缓存、投机解码、批处理和量化会怎样改变延迟与显存？ |
| [机制分析与评测](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/analysis#topic-analysis) | 25 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-analysis) | 循环内部改变了什么，何时继续增加深度也没有收益？ |
| [递归推理与谜题求解](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/recursive#topic-recursive) | 20 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-recursive) | 小型求解器怎样在谜题和算法任务上逐轮修正候选答案？ |
| [视觉与多模态](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/vision#topic-vision) | 28 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-vision) | 新一轮计算发生在图像编码器、语言解码器，还是多模态状态上？ |
| [扩散与流模型](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/diffusion#topic-diffusion) | 16 | [4](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion) | 一次调用去噪器会复用哪些计算，它与采样步数如何配合？ |
| [语音、翻译及其他应用](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/applications#topic-applications) | 13 | [3](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-applications) | 在哪些任务中，对同一表示多算几轮值得付出额外开销？ |
| [综述与相邻方法](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/context#topic-context) | 3 | [1](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-context) | 深度循环与其他隐空间计算方法有哪些联系？ |

## 2026 年 11 月选读

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| **[Learning from Recurrence](https://arxiv.org/abs/2611.33468)**<br>浅层的一次前向能学到同一模型深层输出的偏好吗？作者在加入循环的 OLMo 上做了这个实验。 | arXiv | — |
| **[FlyingStart](https://arxiv.org/abs/2611.34492)**<br>一个 token 的隐状态已经收敛，能否用它给下一个 token 起步？作者在 Huginn 上测试了这种初始化。 | arXiv | — |
| **[LoopSight](https://arxiv.org/abs/2611.28575)**<br>即使重新处理了图像块，模型也可以保留上一轮的预测。可以重点看决定哪些预测需要更新的门控机制。 | arXiv | [GitHub](https://github.com/feufhd/LoopSight) |
| **[LoopFit](https://arxiv.org/abs/2611.32175)**<br>多一轮计算该花在哪里？LoopFit 在相近计算开销下，比较了在同一个去噪步内重复使用预训练 DiT 层和增加采样步数两种做法。 | arXiv | — |

<a id="开放权重"></a>

## 模型

| 模型 | 循环位置 | 获取方式 |
| :--- | :--- | :--- |
| [GLM-5.4](https://www.zhipuai.cn/zh/research/164) | 一次前向计算中，GLM-5 基座的同一组 28 层执行两遍。 | [Coding Plan](https://zcode.z.ai/en/docs/qa) · [开放状态](https://docs.z.ai/guides/overview/overview) |
| [NVIDIA Dory1.0-4B](https://arxiv.org/abs/2611.03998) | 归一化 Transformer 在每轮循环中复用中间块，并重新注入输入块的输出。BF16 版本默认运行两遍，同一份权重支持改变循环次数。 | [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) · [配置](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/blob/main/config.json) · [代码](https://github.com/huggingface/transformers/blob/main/src/transformers/models/dory/modeling_dory.py) |
| [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) | 多模态解码器共有 24 个物理层，中间 12 层各执行三遍，每个 token 共经过 48 层次。 | [权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [代码](https://github.com/huggingface/transformers/blob/main/src/transformers/models/inkling2_loop/modeling_inkling2_loop.py) |
| [Inkling 2 Mini Base](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) | 该公开检查点是后训练前的基座。一次前向中，24 个物理层里的中间 12 层共享权重并执行三遍，每个词元共经历 48 次层应用。 | [权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) · [Release](https://thinkingmachines.ai/news/inkling-2-mini-base/) |

[查看全部 19 个模型条目](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/models#models)

<!-- catalog:end -->

## 按实验问题选 baseline

| 你想回答什么？ | 从哪里入手 | 怎么比 |
| --- | --- | --- |
| 已经有一个模型，推理时多算几轮有帮助吗？ | Huginn · [权重](https://huggingface.co/tomg-group-umd/huginn-0125) | 固定权重、提示词和解码设置，只改循环次数。保留每个任务的曲线。 |
| 如果从头训练，应该选几轮？ | LoopCoder-v2 · [原文表 2](https://arxiv.org/html/2606.18023v1#S3.T2) | 1、2、3、4 轮对应四个分别训练的模型。两轮在这组实验里平均分最高，不能据此推断把已训练的四轮模型改成两轮会涨分。 |
| 层应该在什么位置循环？ | **How to Loop Your Transformer** · [第 3.2 节](https://arxiv.org/html/2610.40325v1#S3.SS2) | 分别固定参数量和训练 FLOPs，再比较循环整个堆栈与只循环中间层。 |
| 能不能只给部分 token 更多计算？ | Mixture-of-Recursions · [代码](https://github.com/raymin0223/mixture_of_recursions) | 对照固定循环深度。等训练 FLOPs 和等训练 token 数是两组实验，路由节约的计算可以换成更多训练数据。 |
| 手头只有普通预训练模型，能先试循环吗？ | Training-Free Looped Transformers · [论文](https://arxiv.org/abs/2605.23872) | 保留原始模型、直接重复中间层、带阻尼的重复更新三组结果，区分额外深度和更新规则的作用。 |
| 解码方案在我的机器上会更快吗？ | LoopSkim · [原始吞吐表](https://arxiv.org/html/2611.19896v1#A3.T7) | 找到各自引擎的自回归基线、GPU、请求数和计时范围，再比较绝对 tokens/s。 |
| 想让视觉语言模型多看一遍图，应该循环哪里？ | AdaLoop · [代码](https://github.com/xrhan/AdaLoop) / SenseNova-Loop · [权重](https://huggingface.co/sensenova/SenseNova-Loop-9B) | AdaLoop 让问题参与视觉编码器的迭代。SenseNova 重复执行语言解码器的中间 24 层。两种结构检验不同假设。 |

## 同一检查点的四档推理深度

![同一个 Huginn-0125 checkpoint 在 4、8、16、32 次循环下的八项零样本成绩。ARC-Easy 先快后慢，SciQ 在 16 次达到最高值。各子图纵轴均为 0 到 100。](assets/huginn-depth.png)

**推理时多跑一轮，能换来多少？** 用同一个 Huginn checkpoint，ARC-Easy 从 8 次循环的 65.11 分升到 16 次的 69.49 分。再把循环数翻倍，只到 69.91 分。同样是最后一次翻倍，SciQ 从 93.90 降到 93.50。选部署深度时，值得在目标任务上把这段收益和实际解码时间一起量。图中是论文报告的分数。[论文表 1](https://arxiv.org/html/2502.05171v2#S4.T1) · [作图数据](data/huginn-depth.csv)

## 收录与贡献

主要方向收录沿深度反复应用共享 Transformer 层的研究。递归求解器一栏也包含专门解谜的网络。综述和相邻方法单列。对扩散骨干，我们关注单个去噪步内部的层循环。

推荐论文时，给出一手链接，再用一句话说清哪个部分在循环。修正实验结果时，注明对应图表即可。[贡献说明](CONTRIBUTING.md) · [来源与选文](docs/sources.md) · [结构化目录](data/papers.json)
