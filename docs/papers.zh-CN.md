# 论文目录

[返回首页](../README.zh-CN.md) · [English catalog](papers.md) · [有代码的论文](code.md) · [实验原表对照](comparisons.md) · [推荐论文](../CONTRIBUTING.md)

论文标题下方列出已核实的发表渠道或预印本来源。点击会议或期刊名称可查看收录依据。单列 arXiv 表示目前只核实到预印本。有 arXiv 版本时，日期采用首版月份。「代码」直达作者公开的实现。

<a id="topics"></a>

## 按主题浏览

| 方向 | 篇数 | 代码 | 阅读问题 |
| --- | ---: | ---: | --- |
| [基础与早期层共享](#topic-foundations) | 12 | [7](code.md#code-foundations) | 共享层、重复注意力和可学习的停止机制是怎样进入 Transformer 的？ |
| [表达能力与算法学习](#topic-theory) | 18 | [7](code.md#code-theory) | 在什么内存与长度假设下，共享块能表示或学会哪些计算？ |
| [语言模型架构](#topic-architecture) | 32 | [19](code.md#code-architecture) | 沿深度共享哪些层，注意力、专家和循环状态分别放在哪里？ |
| [预训练、稳定性与缩放律](#topic-scaling) | 19 | [14](code.md#code-scaling) | 改变训练数据量、计算量和循环次数后，多一轮计算还值多少？ |
| [模型改造与后训练](#topic-adaptation) | 18 | [10](code.md#code-adaptation) | 怎样给已有检查点加入循环核心，又怎样在后训练中改进它？ |
| [自适应深度与停止机制](#topic-adaptive) | 16 | [12](code.md#code-adaptive) | 哪些 token 或样本值得多算一轮，谁来决定何时停止？ |
| [解码、缓存与执行系统](#topic-systems) | 31 | [13](code.md#code-systems) | 共享缓存、投机解码、批处理和量化会怎样改变延迟与显存？ |
| [机制分析与评测](#topic-analysis) | 25 | [11](code.md#code-analysis) | 循环内部改变了什么，何时继续增加深度也没有收益？ |
| [递归推理与谜题求解](#topic-recursive) | 20 | [12](code.md#code-recursive) | 小型求解器怎样在谜题和算法任务上逐轮修正候选答案？ |
| [视觉与多模态](#topic-vision) | 27 | [14](code.md#code-vision) | 新一轮计算发生在图像编码器、语言解码器，还是多模态状态上？ |
| [扩散与流模型](#topic-diffusion) | 12 | [4](code.md#code-diffusion) | 一次调用去噪器会复用哪些计算，它与采样步数如何配合？ |
| [语音、翻译及其他应用](#topic-applications) | 13 | [3](code.md#code-applications) | 在哪些任务中，对同一表示多算几轮值得付出额外开销？ |
| [综述与相邻方法](#topic-context) | 3 | [1](code.md#code-context) | 深度循环与其他隐空间计算方法有哪些联系？ |

<a id="topic-foundations"></a>
<a id="foundations-and-theory"></a>

## 基础与早期层共享

共享层、重复注意力和可学习的停止机制是怎样进入 Transformer 的？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Sparse Universal Transformer](https://arxiv.org/abs/2310.07096)<br>[EMNLP 2023](https://aclanthology.org/2023.emnlp-main.12/) · [arXiv](https://arxiv.org/abs/2310.07096) · 2023-10 · Shawn Tan · [代码](https://github.com/shawntan/SUT) | 稀疏专家和基于折棍过程的停止规则分别控制每轮调用的参数与执行轮数，实验覆盖翻译和形式语言。 |
| [Recurrent multiple shared layers in Depth for Neural Machine Translation](https://arxiv.org/abs/2108.10417)<br>[arXiv](https://arxiv.org/abs/2108.10417) · 2021-08 · GuoLiang Li | 编码器和解码器均沿深度重复计算块，在英德与英法翻译上与独立参数的深层模型比较。 |
| [PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407)<br>[ICML 2021 AutoML Workshop](https://openreview.net/pdf?id=1EuxRTe0WN) · [arXiv](https://arxiv.org/abs/2107.05407) · 2021-07 · Andrea Banino | 这项自适应计算前作让模型权衡预测质量和计算量来学习停止时机，并用外推及问答任务检验。 |
| [Staircase Attention for Recurrent Processing of Sequences](https://arxiv.org/abs/2106.04279)<br>[NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/5565ab682d6c7f8d9da34ba0919974b0-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2106.04279) · 2021-06 · Da Ju · [代码](https://github.com/facebookresearch/ParlAI/tree/main/projects/params_vs_compute/hash_ladder) | 阶梯注意力沿序列移动处理窗口。令前进步长为零，就得到在同一位置反复运行共享 Transformer 的 Ladder 变体。 |
| [Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/abs/2104.06022)<br>[SustaiNLP Workshop 2023](https://aclanthology.org/2023.sustainlp-1.5/) · [arXiv](https://arxiv.org/abs/2104.06022) · 2021-04 · Sho Takase · [代码](https://github.com/takase/share_layer_params) | 比较将少数组参数分配到多个深度的三种方案，包括按顺序循环和折返循环。 |
| [Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://arxiv.org/abs/2101.00234)<br>[Findings of EMNLP 2021](https://aclanthology.org/2021.findings-emnlp.344/) · [arXiv](https://arxiv.org/abs/2101.00234) · 2021-01 · Machel Reid · [代码](https://github.com/machelreid/subformer) | Subformer 把夹心式中间层共享与嵌入分解结合，在翻译、摘要和语言建模上比较压缩生成模型的方法。 |
| [Balancing Cost and Benefit with Tied-Multi Transformers](https://arxiv.org/abs/2002.08614)<br>[NGT Workshop 2020](https://aclanthology.org/2020.ngt-1.3/) · [arXiv](https://arxiv.org/abs/2002.08614) · 2020-02 · Raj Dabre | 联合监督不同编码深度与解码深度的组合，使同一翻译模型可按预算运行，并评估循环堆叠和蒸馏。 |
| [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942)<br>[ICLR 2020](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html) · [arXiv](https://arxiv.org/abs/1909.11942) · 2019-09 · Zhenzhong Lan · [代码](https://github.com/google-research/ALBERT) | 编码器跨层共享参数，同时分解词嵌入矩阵。读压缩结果时，可以分开看这两种做法各省了多少参数。 |
| [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377)<br>[NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html) · [arXiv](https://arxiv.org/abs/1909.01377) · 2019-09 · Shaojie Bai · [代码](https://github.com/locuslab/deq) | 用求根求出共享变换的平衡点，再用隐式微分训练。文中给出了自注意力语言模型的实例。 |
| [Recurrent Stacking of Layers for Compact Neural Machine Translation Models](https://arxiv.org/abs/1807.05353)<br>[AAAI 2019](https://ojs.aaai.org/index.php/AAAI/article/view/4590) · [arXiv](https://arxiv.org/abs/1807.05353) · 2018-07 · Raj Dabre | 翻译模型的编码器和解码器各自把同一层运行六次，与六层独立参数模型直接对照。 |
| [Universal Transformers](https://arxiv.org/abs/1807.03819)<br>[ICLR 2019](https://research.google/pubs/universal-transformers/) · [arXiv](https://arxiv.org/abs/1807.03819) · 2018-07 · Mostafa Dehghani · [代码](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py) | 对同一组位置反复应用共享层。自适应版本允许每个位置单独决定何时停止。 |
| [Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983)<br>[arXiv](https://arxiv.org/abs/1603.08983) · 2016-03 · Alex Graves | ACT 让循环网络学习为困难输入多算几步，可对比它在算术任务和字符语言建模上的不同收益。 |

[返回主题目录](#topics)

<a id="topic-theory"></a>

## 表达能力与算法学习

在什么内存与长度假设下，共享块能表示或学会哪些计算？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [How to build and train your recurrent-depth model: A fixed-point perspective](https://arxiv.org/abs/2611.31513)<br>[arXiv](https://arxiv.org/abs/2611.31513) · 2026-11 · Thomas Pethick · [代码](https://github.com/tmpethick/sparrow) | 用不动点框架将输入注入联系到 Halpern 迭代，并给出较短的反向传播窗口何时足够的条件。 |
| [Learning to Extrapolate in Depth with Looped Transformers](https://arxiv.org/abs/2610.14456)<br>[arXiv](https://arxiv.org/abs/2610.14456) · 2026-10 · Huitao Yang | 在特定初始化假设下，推导全点对连通性判断的有效深度区间，并解释过多循环何时引入虚假连通。 |
| [Looped Transformers as Optimizers](https://arxiv.org/abs/2609.37379)<br>[arXiv](https://arxiv.org/abs/2609.37379) · 2026-09 · Yulong Huang | 把循环状态解释为快速权重，由优化器推导循环更新。OperLoop 将衰减、自适应步长与局部目标结合。 |
| [Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](https://arxiv.org/abs/2605.30757)<br>[arXiv](https://arxiv.org/abs/2605.30757) · 2026-05 · Haozhou Zhang | 比较固定大小的循环状态和可增长的 token 草稿空间，并说明两者的理论分离依赖状态压缩假设。 |
| [Looped Transformers with Layer Normalization Provably Learn the Power Method](https://arxiv.org/abs/2606.00605)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149678) · [arXiv](https://arxiv.org/abs/2606.00605) · 2026-05 · Lyumin Wu | 在主成分预测设定下，证明带层归一化的线性循环 Transformer 经梯度训练后，每轮注意力学到一次幂迭代。 |
| [Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](https://arxiv.org/abs/2605.06609)<br>[ICML 2026](https://proceedings.mlr.press/v306/zhang26i.html) · [arXiv](https://arxiv.org/abs/2605.06609) · 2026-05 · Chenyang Zhang | 用单步更新监督训练一层 softmax 注意力，再重复应用该层，便能为上下文逻辑回归执行归一化梯度下降。 |
| [Stability and Generalization in Looped Transformers](https://arxiv.org/abs/2604.15259)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154011) · [arXiv](https://arxiv.org/abs/2604.15259) · 2026-04 · Asher Labovich · [代码](https://github.com/ashlab11/generalization) | 从不动点分析输入再注入和归一化如何影响稳定性，并在国际象棋、数独和前缀和小模型上验证预测。 |
| [To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](https://arxiv.org/abs/2505.19245)<br>[arXiv](https://arxiv.org/abs/2505.19245) · 2025-05 · Kevin Xu | 形式化比较循环网络求值确定性计算图和随机思维链做近似推断的能力，两种做法的优势取决于问题类别。 |
| [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416)<br>[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2676109d49d1eb26d6bc584a8f556305-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2502.17416) · 2025-02 · Nikunj Saunshi | 在合成推理任务上比较浅层、循环和更深的不共享模型，区分有效深度与独立参数量。 |
| [Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](https://arxiv.org/abs/2501.10688)<br>[arXiv](https://arxiv.org/abs/2501.10688) · 2025-01 · Zekai Huang | 一套构造把超图转为普通图来模拟最短路，另一套直接编码超边来模拟 Helly 算法。 |
| [Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](https://arxiv.org/abs/2410.11268)<br>[AISTATS 2025](https://proceedings.mlr.press/v258/chen25i.html) · [arXiv](https://arxiv.org/abs/2410.11268) · 2024-10 · Bo Chen | 在线性向量生成问题中，若输入条件数有界，线性循环模型可执行多步梯度下降，而无需随轮数指数增加上下文样本。 |
| [Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](https://arxiv.org/abs/2410.08292)<br>[ICML 2024](https://proceedings.mlr.press/v235/gatmiry24b.html) · [arXiv](https://arxiv.org/abs/2410.08292) · 2024-10 · Khashayar Gatmiry | 在线性回归的上下文学习设定中，线性循环 Transformer 的总体损失最优解实现预条件梯度下降，预条件器依赖数据分布。 |
| [On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://arxiv.org/abs/2410.01405)<br>[ICML 2025](https://proceedings.mlr.press/v267/xu25x.html) · [arXiv](https://arxiv.org/abs/2410.01405) · 2024-10 · Kevin Xu · [代码](https://github.com/kevin671/tmlt) | 从函数逼近界出发，让每一轮的缩放系数依赖步数编码，并用实验检验这种深度信号。 |
| [On the Role of Depth and Looping for In-Context Learning with Task Diversity](https://arxiv.org/abs/2410.21698)<br>[arXiv](https://arxiv.org/abs/2410.21698) · 2024-10 · Khashayar Gatmiry | 通过改变回归任务的条件数推导线性注意力所需深度，并分析权重共享在分布变化下的稳健性保证。 |
| [Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647)<br>[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2409.15647) · 2024-09 · Ying Fan · [代码](https://github.com/UW-Madison-Lee-Lab/looped-tf) | 在具有已知迭代解的算法任务上训练共享操作，用自适应循环次数把解法推广到更长输入。 |
| [Simulation of Graph Algorithms with Looped Transformers](https://arxiv.org/abs/2402.01107)<br>[ICML 2024](https://proceedings.mlr.press/v235/back-de-luca24a.html) · [arXiv](https://arxiv.org/abs/2402.01107) · 2024-02 · Artur Back de Luca · [代码](https://github.com/watcl-lab/graphalgosimulation) | 通过构造可访问图的注意力头模拟遍历和最短路算法，并指出有限数值精度为模拟带来的边界。 |
| [Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424)<br>[ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2311.12424) · 2023-11 · Liu Yang · [代码](https://github.com/Leiay/looped_transformer) | 让循环网络从上下文学习回归问题的拟合过程，与不共享层的 Transformer 比较所需迭代次数。 |
| [Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196)<br>[ICML 2023](https://proceedings.mlr.press/v202/giannou23a.html) · [arXiv](https://arxiv.org/abs/2301.13196) · 2023-01 · Angeliki Giannou · [代码](https://github.com/jysohn1108/Looped-Transformer) | 作者直接构造权重，让循环 Transformer 执行程序指令。适合用来区分“存在这样的权重”和训练能否学到它。 |

[返回主题目录](#topics)

<a id="topic-architecture"></a>
<a id="language-models-and-pretraining"></a>

## 语言模型架构

沿深度共享哪些层，注意力、专家和循环状态分别放在哪里？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234)<br>[arXiv](https://arxiv.org/abs/2611.05234) · 2026-11 · Yuekun Yao · [代码](https://github.com/OSU-NLP-Group/ARLoop) · [权重](https://huggingface.co/osunlp/ARLoop-1.2B) | 在每次更新时对以往各层的表示做注意力。小模型实验先比较残差设计和循环次数，再扩展到更大规模。 |
| [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://arxiv.org/abs/2611.06206)<br>[BabyLM Workshop 2026](https://aclanthology.org/2026.babylm-main.43/) · [arXiv](https://arxiv.org/abs/2611.06206) · 2026-11 · Daichi Hotta | 在 BabyLM 的一亿词预算下，循环堆栈改善了纯文本语法成绩。引入图像前缀时，训练语料的组成也随之变化。 |
| [Closing the Loop: Practical Training Recipes for Looped Language Models](https://arxiv.org/abs/2610.00673)<br>[arXiv](https://arxiv.org/abs/2610.00673) · 2026-09 · Andrei Marchenko · [代码](https://github.com/ai-forever/OrbitLM) · [权重](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking) | 比较从头训练循环模型与改造 Qwen 两条路线。后者学习输入混合系数并平滑退出损失，两者都有稠密模型对照。 |
| [Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](https://arxiv.org/abs/2609.09691)<br>[BabyLM Workshop 2026](https://aclanthology.org/2026.babylm-main.70/) · [arXiv](https://arxiv.org/abs/2609.09691) · 2026-09 · Tingshuo Fan · [代码](https://github.com/Survivor613/BabyLM-2026) · [权重](https://huggingface.co/Survivor613/BabyLM2026-Strict-Small-looped_GPT-BERT) | Looped GPT-BERT 在小规模英语语料上比较掩码与因果目标的配比和循环次数，所得效果随语言任务而变化。 |
| [MoRE: Mixture of Reused Experts](https://arxiv.org/abs/2609.18176)<br>[COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/52a599ccd90f6830ef316c65a60de0a7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2609.18176) · 2026-09 · Eric S. Qiu · [代码](https://github.com/EricQiu6/MoRE) | MoRE 让相邻层共用专家池，同时保留各自的路由器，并用深度嵌入标识当前是哪个层在访问专家。 |
| [Random Recursive Models](https://arxiv.org/abs/2610.00541)<br>[arXiv](https://arxiv.org/abs/2610.00541) · 2026-09 · Jama Hussein Mohamud | Random Recursive Models 为每个样本的每一步有放回地抽取层，把层的执行顺序也纳入参数复用的比较。 |
| [Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](https://arxiv.org/abs/2608.15062)<br>[arXiv](https://arxiv.org/abs/2608.15062) · 2026-08 · Amr Hegazy · [代码](https://github.com/Amr-Hegazy1/gated-recurrent-transformer) | 共享核心每轮接收前置堆栈输出和重新采样的噪声，再通过门控更新。对照实验区分了等 FLOPs 和等训练词元数。 |
| [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://arxiv.org/abs/2608.14290)<br>[arXiv](https://arxiv.org/abs/2608.14290) · 2026-08 · Kai Chen · [代码](https://huggingface.co/internlm/Intern-S2-Mobius/blob/main/modeling_interns2_mobius.py) · [权重](https://huggingface.co/internlm/Intern-S2-Mobius) | Mobius 以共享前馈网络存储知识，让注意力模块反复查询。论文同时给出从头预训练和在已有模型上继续训练的结果。 |
| [LoopMTP: A looped transformer guided by latent multi-token prediction](https://arxiv.org/abs/2608.03624)<br>[arXiv](https://arxiv.org/abs/2608.03624) · 2026-08 · Behzad Shomali | LoopMTP 让不同循环深度的状态分别对齐不同距离的未来词元嵌入，将多词元预测变成逐轮训练信号。 |
| [DeepLoop: Depth Scaling for Looped Transformers](https://arxiv.org/abs/2607.13491)<br>[arXiv](https://arxiv.org/abs/2607.13491) · 2026-07 · Shuzhen Li · [代码](https://github.com/yifanzhang-pro/DeepLoop) · [项目](https://yifanzhang-pro.github.io/DeepLoop) | DeepLoop 按模块被重复访问的次数调整残差缩放，并以 GPT 式模型的消融检验启用循环后的影响。 |
| [DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning](https://arxiv.org/abs/2607.00341)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155886) · [arXiv](https://arxiv.org/abs/2607.00341) · 2026-07 · Hengyu Fu | 在两跳检索中，DiscoLoop 把离散嵌入和连续状态一同传给下一轮，使第二跳能利用第一跳找到的中间实体。 |
| [Looped Transformers with Source-Centered State Evolution](https://arxiv.org/abs/2607.27656)<br>[arXiv](https://arxiv.org/abs/2607.27656) · 2026-07 · Bum Jun Kim | 模型围绕由输入决定的锚点更新偏移量。零偏移按构造就是不动点，其他隐状态仍可继续演化。 |
| [Mobius Learning: Cyclic Depth Folding in Transformers](https://arxiv.org/abs/2607.17843)<br>[arXiv](https://arxiv.org/abs/2607.17843) · 2026-07 · Tongtian Zhu | Mobius Learning 为不同数据流循环平移层的执行顺序，使同一块承担不同深度的角色，并与固定顺序的循环对照。 |
| [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/abs/2607.22083)<br>[arXiv](https://arxiv.org/abs/2607.22083) · 2026-07 · Nanbeige Lab · [代码](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) · [后训练权重](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) · [基础权重](https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base) | Nanbeige 在 28T token 上预训练重复执行共享层堆栈的 3B 模型。比较不同权重时还要区分随后的智能体训练。 |
| [LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://arxiv.org/abs/2606.04438)<br>[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2160/) · [arXiv](https://arxiv.org/abs/2606.04438) · 2026-06 · Wenkai Chen | LoopMoE 按词元状态和循环编号调节归一化，并在参数量、每词元 FLOPs 及活跃子层比例匹配时比较稀疏模型。 |
| [CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](https://arxiv.org/abs/2606.01495)<br>[arXiv](https://arxiv.org/abs/2606.01495) · 2026-05 · Chad A. Capps · [代码](https://github.com/ccapps42/CART) | CART 在各轮复用前置堆栈产生的键和值。即使循环门控稳定，与参数量匹配的稠密对照仍有差距。 |
| [LT2: Linear-Time Looped Transformers](https://arxiv.org/abs/2605.20670)<br>[arXiv](https://arxiv.org/abs/2605.20670) · 2026-05 · Chunyuan Deng · [代码](https://github.com/chili-lab/LT2) · [权重](https://huggingface.co/chili-lab/Ouro-hybrid-1.4B) | LT2 比较共享循环中的线性注意力与稀疏注意力。前者可反复细化记忆，后者能随轮次扩大感受野。 |
| [Hierarchical vs. Flat Iteration in Shared-Weight Transformers](https://arxiv.org/abs/2604.14442)<br>[arXiv](https://arxiv.org/abs/2604.14442) · 2026-04 · Sang-Il Han | 一个模块每步执行，另一个模块隔几步执行。参数量匹配的 Universal Transformer 对照检验了这种快慢分工。 |
| [Hyperloop Transformers](https://arxiv.org/abs/2604.21254)<br>[COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/ccab2a323224d874f920cc52bf528e2e-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2604.21254) · 2026-04 · Abbas Zeitoun | Hyperloop 在共享中间堆栈的相邻两次执行之间加入超连接，以较少的附加参数扩展跨轮传递的残差状态。 |
| [Universal YOCO for Efficient Depth Scaling](https://arxiv.org/abs/2604.01220)<br>[arXiv](https://arxiv.org/abs/2604.01220) · 2026-04 · Yutao Sun | Universal YOCO 将循环放在自解码器的浅层注意力中，保留双解码器架构的全局缓存。 |
| [Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation](https://arxiv.org/abs/2603.04971)<br>[arXiv](https://arxiv.org/abs/2603.04971) · 2026-03 · Yilong Chen | MOUE 在不同深度轮换共享专家的分配，并跟踪路由轨迹，使同一组物理专家能服务堆栈中的不同位置。 |
| [SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](https://arxiv.org/abs/2603.10544)<br>[arXiv](https://arxiv.org/abs/2603.10544) · 2026-03 · Guillaume Godin · [代码](https://github.com/guillaume-osmo/autoresearch-mlx) | SCORE 用显式步长混合旧状态与共享模块的输出，论文中的语言建模实验采用 nanoGPT。 |
| [SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](https://arxiv.org/abs/2602.11698)<br>[EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1602/) · [arXiv](https://arxiv.org/abs/2602.11698) · 2026-02 · Chengting Yu | SpiralFormer 在循环中改变词元分辨率，用探针检验同一套权重在不同尺度和轮次是否会形成不同分工。 |
| [Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves](https://arxiv.org/abs/2601.21582)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150663) · [arXiv](https://arxiv.org/abs/2601.21582) · 2026-01 · Jonas Knupp | Dreamer 在序列注意力和稀疏专家注意力之外引入跨深度注意力，并用 FLOPs、参数量和内存均匹配的基线进行比较。 |
| [Improving Recursive Transformers with Mixture of LoRAs](https://arxiv.org/abs/2512.12880)<br>[arXiv](https://arxiv.org/abs/2512.12880) · 2025-12 · Mohammadmahdi Nouriborji · [代码](https://huggingface.co/nlpie/modernalbert-large-v1.0/blob/main/modeling_modernalbert.py) · [权重](https://huggingface.co/collections/nlpie/modern-recursive-transformers) | ModernALBERT 在共享前馈层中按词元选择低秩适配器，并测试了推理时合并适配器的效果。 |
| [MeSH: Memory-as-State-Highways for Recursive Transformers](https://arxiv.org/abs/2510.07739)<br>[ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ef12378d988ef4dac37b200d1906056a-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2510.07739) · 2025-10 · Chengting Yu · [代码](https://github.com/LivingFutureLab/MeSH) | MeSH 用显式缓冲区保存中间状态，并通过路由器选择状态。论文用探针检验不同循环是否形成分工。 |
| [Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741)<br>[arXiv](https://arxiv.org/abs/2510.25741) · 2025-10 · Rui-Jie Zhu · [代码](https://huggingface.co/ByteDance/Ouro-1.4B/blob/main/modeling_ouro.py) · [项目](https://ouro-llm.github.io/) · [基础权重](https://huggingface.co/ByteDance/Ouro-1.4B) · [推理权重](https://huggingface.co/ByteDance/Ouro-1.4B-Thinking) | Ouro 在预训练时学习如何分配循环深度。Base 和 Thinking 两种发布版本可用于不同的对照实验。 |
| [Intra-Layer Recurrence in Transformers for Language Modeling](https://arxiv.org/abs/2505.01855)<br>[Canadian AI 2025](https://caiac.pubpub.org/pub/reqqqozg/release/1) · [arXiv](https://arxiv.org/abs/2505.01855) · 2025-05 · Anthony Nguyen · [代码](https://github.com/ant-8/Layer-Recurrent-Transformers) | 这项工作在单次前向中为各层分配独立的重复次数，实验所用模型受益于给较早的层分配更多轮次。 |
| [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/abs/2502.13181)<br>[Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1182/) · [arXiv](https://arxiv.org/abs/2502.13181) · 2025-02 · Jaemu Heo · [代码](https://github.com/eldor-fozilov/ringformer) | RingFormer 用低秩矩阵生成随输入变化的深度信号，使同一个循环层在不同轮次执行不同的变换。 |
| [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171)<br>[NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2502.05171) · 2025-02 · Jonas Geiping · [代码](https://github.com/seal-rg/recurrent-pretraining) · [权重](https://huggingface.co/tomg-group-umd/huginn-0125) | Huginn 在输入与输出层之间反复运行共享核心。同一份公开权重即可用来测不同推理深度。 |
| [MoEUT: Mixture-of-Experts Universal Transformers](https://arxiv.org/abs/2405.16039)<br>[NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2405.16039) · 2024-05 · Róbert Csordás · [代码](https://github.com/robertcsordas/moeut) | MoEUT 给跨层共享的 Transformer 加入稀疏激活的专家。与稠密模型比较时需要同时记录总参数和每次激活的参数。 |
| [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases](https://arxiv.org/abs/2402.14905)<br>[ICML 2024](https://proceedings.mlr.press/v235/liu24ce.html) · [arXiv](https://arxiv.org/abs/2402.14905) · 2024-02 · Zechun Liu · [代码](https://github.com/facebookresearch/MobileLLM) | MobileLLM 的块共享变体会紧接着再执行同一块。与原有深窄移动端基线对照，可单独判断这一策略的作用。 |

[返回主题目录](#topics)

<a id="topic-scaling"></a>

## 预训练、稳定性与缩放律

改变训练数据量、计算量和循环次数后，多一轮计算还值多少？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325)<br>[arXiv](https://arxiv.org/abs/2610.40325) · 2026-10 · Chanakya Ekbote | 稠密解码器的循环位置会影响结果。第 3.2 节分别固定模型大小和训练 FLOPs，得到不同的设计偏好。 |
| [Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://arxiv.org/abs/2610.01153)<br>[arXiv](https://arxiv.org/abs/2610.01153) · 2026-10 · Di He · [代码](https://github.com/hed-ucas/LOOM) | LOOM 分别处理多轮 MoE 的两个问题：隐状态方差随循环增长，以及不同轮重复选择同一批专家。 |
| [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036)<br>[arXiv](https://arxiv.org/abs/2610.23036) · 2026-10 · Benhao Huang · [代码](https://github.com/ifm-ai/xllm-loop) | 预训练消融分别改变循环位置、输入注入和状态设计，再检验在稠密模型中得到的结论能否迁移到稀疏 MoE。 |
| [Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://arxiv.org/abs/2610.06833)<br>[arXiv](https://arxiv.org/abs/2610.06833) · 2026-10 · Benhao Huang · [代码](https://github.com/ifm-ai/xllm-loop) | 这篇续作研究不动点附近的行为，检验训练时采样的深度分布如何影响解码时复用末轮 KV 状态。 |
| [How to Loop MoE: Flatten the Experts, Untie the Attention](https://arxiv.org/abs/2609.35751)<br>[arXiv](https://arxiv.org/abs/2609.35751) · 2026-09 · Shouren Wang · [代码](https://github.com/SR-A-W/how-to-loop-moe) | Foil 减少专家层数、扩大单层专家池并增加循环次数。专家和路由器共享，每轮注意力保留独立参数。 |
| [Scaling Laws for Looped Mixture of Experts](https://arxiv.org/abs/2609.40316)<br>[arXiv](https://arxiv.org/abs/2609.40316) · 2026-09 · Yanbei Chen | 这项缩放律同时拟合循环、稀疏度、模型规模和训练数据，预测专家稀疏度如何影响重复执行带来的有效容量。 |
| [SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/abs/2609.01343)<br>[arXiv](https://arxiv.org/abs/2609.01343) · 2026-09 · Shaowen Wang | SMELT 将 MoE 中间一半的层执行两次，在四个规模上尽量匹配每词元 FLOPs、非嵌入参数和 KV 缓存。 |
| [What Makes Recurrence Effective in Looped Language Models?](https://arxiv.org/abs/2609.36636)<br>[arXiv](https://arxiv.org/abs/2609.36636) · 2026-09 · Xinlin Zhuang · [代码](https://github.com/Sphere-AI-Lab/looplm/tree/main/looplm_pipeline) | 改变输入和输出堆栈，并测试超过训练深度的循环。知识题和推理题对额外计算的反应可以不同。 |
| [Squeezing More from Limited Data with Recursive Transformers](https://arxiv.org/abs/2608.26973)<br>[arXiv](https://arxiv.org/abs/2608.26973) · 2026-08 · Serdar Gülbahar · [代码](https://github.com/serdardoesml/recursive-lm) | RecursiveGPT 在一千万词和一亿词的 BabyLM 设置下做预训练，检验语料受限时增加循环计算有何收益。 |
| [Loop the Loopies!](https://arxiv.org/abs/2607.16051)<br>[arXiv](https://arxiv.org/abs/2607.16051) · 2026-07 · Zitian Gao · [代码](https://github.com/zitian-gao/megatron-lm) · [20B-A2B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [6B-A0.6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview) | Loopie 提供两个规模的稀疏模型，以相同训练计算量比较循环与常规 MoE。读模型配置时要区分激活参数与总参数。 |
| [Reproducing Recurrent Transformers: The CoTFormer](https://arxiv.org/abs/2607.19405)<br>[arXiv](https://arxiv.org/abs/2607.19405) · 2026-07 · Aras Kavuncu · [代码](https://github.com/COMP6258-Reproducibility-Challenge/CoTFormer) | 这项 CoTFormer 复现比较不同循环结构的语言建模困惑度，并用可控算法任务检验分布外泛化。 |
| [Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](https://arxiv.org/abs/2606.18524)<br>[arXiv](https://arxiv.org/abs/2606.18524) · 2026-06 · Shaowen Wang | Loop-μP 推导适合权重共享深度的残差与学习率缩放规则，检验在小模型上调好的学习率能否跨循环次数复用。 |
| [Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://arxiv.org/abs/2606.16825)<br>[arXiv](https://arxiv.org/abs/2606.16825) · 2026-06 · Martin Jaggi · [代码](https://github.com/epfml/looped-moe) | 相邻 MoE 层仅共享前馈专家，注意力和路由器各自独立，可据此研究只共享部分模块的效果。 |
| [A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](https://arxiv.org/abs/2605.30202)<br>[arXiv](https://arxiv.org/abs/2605.30202) · 2026-05 · Markus Frey | 一条分支重复执行共享子层，另一条只执行一次宽前馈网络。逐词元门控混合两路，用来研究顺序计算量与参数容量。 |
| [Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797)<br>[arXiv](https://arxiv.org/abs/2605.18797) · 2026-05 · Rao Fu · [代码](https://github.com/FuRuF-11/FullyLoopedTransformer) | Fully Looped Transformer 让所有层都能接收循环状态，并由原有注意力模块注入该信息。稳定性消融逐步增加循环次数。 |
| [Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148156) · [arXiv](https://arxiv.org/abs/2605.09165) · 2026-05 · Ryan Lee · [代码](https://github.com/ml-ryanlee/looped-moe-scaling) | 这项工作比较稠密与稀疏循环模型随规模增长的表现，并将稀疏模型的优势与不同轮次选择不同专家联系起来。 |
| [Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733)<br>[ICML 2026](https://icml.cc/virtual/2026/poster/61109) · [arXiv](https://arxiv.org/abs/2605.26733) · 2026-05 · Xiao-Wen Yang · [代码](https://github.com/njuyxw/STARS) | STARS 在训练期间约束隐状态的循环动力学，检验超过原有准确率峰值后继续展开能否保持表现。 |
| [How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150418) · [arXiv](https://arxiv.org/abs/2604.21106) · 2026-04 · Kristian Schwethelm · [代码](https://github.com/kschwethelm/looped-lm-scaling) | 保持展开深度的实验估计一次循环相当于多少独立参数，并检验截断梯度或引入超连接怎样改变这一估计。 |
| [Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946)<br>[COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2604.12946) · 2026-04 · Hayden Prairie · [代码](https://github.com/sandyresearch/parcae) · [权重](https://huggingface.co/SandyResearch/parcae-140m) | Parcae 通过约束输入注入参数的谱范数稳定重复更新，再拟合测试时收益随深度增加而逐渐饱和的规律。 |

[返回主题目录](#topics)

<a id="topic-adaptation"></a>
<a id="adaptation-reasoning-and-depth-allocation"></a>

## 模型改造与后训练

怎样给已有检查点加入循环核心，又怎样在后训练中改进它？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](https://arxiv.org/abs/2611.04663)<br>[arXiv](https://arxiv.org/abs/2611.04663) · 2026-11 · Shota Takashiro | 训练不同深度的状态去覆盖不同可行解。代码实验会合并多个固定深度生成的候选，需要计入全部生成开销。 |
| [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://arxiv.org/abs/2611.33468)<br>[arXiv](https://arxiv.org/abs/2611.33468) · 2026-11 · Hui Chen | 用改造后的 OLMo 深循环产生续写，再用这些续写训练共享块的单次前向，检验深层偏好能否迁移到浅层。 |
| [Loop Dropout: Regularizing Shared Updates in Looped Language Models](https://arxiv.org/abs/2609.34218)<br>[arXiv](https://arxiv.org/abs/2609.34218) · 2026-09 · Zirui Zhu · [代码](https://github.com/NUS-HPC-AI-Lab/loop-dropout) | Loop Dropout 在不同轮次随机屏蔽适配器，并缩放保留下来的更新，检验共享适配器能否适应不同循环状态。 |
| [Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](https://arxiv.org/abs/2608.08113)<br>[ICLR 2026 LIT Workshop](https://openreview.net/forum?id=UiXmATYnrH) · [arXiv](https://arxiv.org/abs/2608.08113) · 2026-08 · Abhishek Panwar · [代码](https://github.com/mdgspace/Think-Deep-Speak-Once-ReLIT) | ReLIT 在冻结的 TinyLlama 上加一个可训练的递归模块，用逻辑题检验输出答案前迭代隐状态的作用。 |
| [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://arxiv.org/abs/2607.25915)<br>[arXiv](https://arxiv.org/abs/2607.25915) · 2026-07 · Yutong Chen | Penelope 将隐状态细化限制在选定的一段解码器内，只重复这部分计算，避免再次从头跑完整个解码器。 |
| [Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](https://arxiv.org/abs/2608.11233)<br>[arXiv](https://arxiv.org/abs/2608.11233) · 2026-07 · Mark Shapiro · [代码](https://github.com/mshapiro123/recurrent-qwen-svgd) | 这项 Qwen 改造保留原始单轮路径，先用中间监督学习一轮对应一个任务步骤，再检验仅保留结果监督后的效果。 |
| [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://arxiv.org/abs/2606.31779)<br>[arXiv](https://arxiv.org/abs/2606.31779) · 2026-06 · Ying Fan · [代码](https://github.com/yingfan-bot/lotus) · [权重](https://huggingface.co/yingfanbot/gsm-lotus-llama3b) | LOTUS 用真实推理 token 监督并行的隐位置块。读延迟结果时，注意作者单独测量了生成思路的阶段。 |
| [Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](https://arxiv.org/abs/2606.06574)<br>[ICML 2026](https://icml.cc/virtual/2026/poster/61483) · [arXiv](https://arxiv.org/abs/2606.06574) · 2026-06 · Ziyue Li · [代码](https://github.com/tianyi-lab/PoLar) | PoLar 学习为每个输入预测哪些预训练层可跳过或重用。本文扩展了作者早期的 CoLa 研究。 |
| [LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](https://arxiv.org/abs/2605.11011)<br>[arXiv](https://arxiv.org/abs/2605.11011) · 2026-05 · Taekhyun Park · [代码](https://github.com/Thrillcrazyer/LoopUS) · [项目](https://thrillcrazyer.github.io/LoopUS) | LoopUS 将预训练模型分为编码器、共享推理块和解码器，再以选择性门控及置信度头控制细化和提前退出。 |
| [Training-Free Looped Transformers](https://arxiv.org/abs/2605.23872)<br>[arXiv](https://arxiv.org/abs/2605.23872) · 2026-05 · Lizhang Chen | 冻结中间层并把一次更新拆成带阻尼的子步。与直接重复相同层的消融相比，可以看出更新规则的影响。 |
| [Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](https://arxiv.org/abs/2604.02051)<br>[arXiv](https://arxiv.org/abs/2604.02051) · 2026-04 · Jaber Jaber · [代码](https://github.com/RightNow-AI/ouroboros) | Ouroboros 根据当前状态逐轮调制低秩基底。论文区分了训练集上的提升与留出文本上的结果。 |
| [LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://arxiv.org/abs/2603.19714)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150580) · [arXiv](https://arxiv.org/abs/2603.19714) · 2026-03 · Guo Tang | LoopRPT 以指数滑动平均教师和带噪隐状态轨迹，在强化预训练阶段直接给 Ouro 的中间循环步骤分配学习信号。 |
| [Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](https://arxiv.org/abs/2602.14759)<br>[arXiv](https://arxiv.org/abs/2602.14759) · 2026-02 · Jonathan Lys · [代码](https://github.com/jonathanlys01/looped-transformer) | Inner Loop Inference 在测试时重复执行选定的冻结层区间，可用作无需训练的深度扩展基线。 |
| [Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://arxiv.org/abs/2602.10520)<br>[ICML 2026](https://proceedings.mlr.press/v306/williams26b.html) · [arXiv](https://arxiv.org/abs/2602.10520) · 2026-02 · Jonathan Williams · [代码](https://github.com/jonwill8/RLTT) | RLTT 沿循环模型的隐状态轨迹分配奖励，检验给中间迭代步骤分配信用如何影响推理。 |
| [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384)<br>[COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2511.07384) · 2025-11 · Sean McLeish · [代码](https://github.com/mcleish7/retrofitting-recurrence) · [权重](https://huggingface.co/collections/tomg-group-umd/retrofitting-recurrence) | 把前馈语言模型改为循环模型，在继续训练时逐步增加深度。数学实验还对原模型进行了等口径的后训练。 |
| [Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](https://arxiv.org/abs/2510.07358)<br>[ICLR 2026 LIT Workshop](https://openreview.net/forum?id=jY5Kh5Rjc7) · [arXiv](https://arxiv.org/abs/2510.07358) · 2025-10 · Yeskendir Koishekenov | Encode-Think-Decode 在中期训练阶段让部分推理相关层学会重复执行，并测试逐词元选择深度的自适应策略。 |
| [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://arxiv.org/abs/2501.18596)<br>[arXiv](https://arxiv.org/abs/2501.18596) · 2025-01 · Liana Mikaelyan | DeltaLLM 让相邻预训练块共享权重，用低秩矩阵保留差异，并逐步替换原模块以完成训练后压缩。 |
| [Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](https://arxiv.org/abs/2410.20672)<br>[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/54d6a55225cebbdc16fbb0e45c5bdf2b-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2410.20672) · 2024-10 · Sangmin Bae | 先将稠密模型转换成循环块，再以逐层 LoRA 恢复部分深度差异。论文给出了递归 Gemma 的转换实例。 |

[返回主题目录](#topics)

<a id="topic-adaptive"></a>

## 自适应深度与停止机制

哪些 token 或样本值得多算一轮，谁来决定何时停止？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Improving Test-Time Scaling with Adaptive Looped Transformers](https://arxiv.org/abs/2609.35748)<br>[arXiv](https://arxiv.org/abs/2609.35748) · 2026-09 · Yichen You · [代码](https://github.com/thu-nics/TaH) · [权重](https://huggingface.co/nics-efc/TaH2-1.7B-max2) | TaH2 将额外循环分配给选定词元。等计算量对照显示，测试时曲线增长更快的模型，在给定预算下仍可能落后。 |
| [RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://arxiv.org/abs/2609.03379)<br>[arXiv](https://arxiv.org/abs/2609.03379) · 2026-09 · Yuxiang Wang · [代码](https://github.com/JensenYX/RecurTrace) | RecurTrace 使共享层能沿循环维度关注自己的历史状态，细化词元时可以重新读取前几轮的结果。 |
| [Scheduling Recursive Reasoning in Looped Transformers](https://arxiv.org/abs/2609.36653)<br>[arXiv](https://arxiv.org/abs/2609.36653) · 2026-09 · Boyuan Wang | TAPS 根据隐状态轨迹上的进展与波动在线调整更新步长，控制每次循环对状态的改变量。 |
| [T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://arxiv.org/abs/2609.15160)<br>[arXiv](https://arxiv.org/abs/2609.15160) · 2026-09 · Mingqian Yu · [代码](https://github.com/YuMingQian1234/T-LoopFormer) | T-LoopFormer 根据隐状态决定各词元继续几轮，并按循环深度分别缓存，使活跃词元读取深度对应的状态。 |
| [Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427)<br>[arXiv](https://arxiv.org/abs/2607.14427) · 2026-07 · Joe Logan · [代码](https://github.com/jlognn/depth-recurrent-convergence) | 在一个约 135M 参数的模型上，论文比较了依据相邻预测稳定性直接停止，和训练路由器预测各词元何时收敛。 |
| [Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://arxiv.org/abs/2606.18206)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148540) · [ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=8HeM93bcCq) · [arXiv](https://arxiv.org/abs/2606.18206) · 2026-06 · Sajad Movahedi · [代码](https://github.com/nilskiKonjIzDunava/fprm) | FPRM 以隐状态向不动点的收敛来终止循环。谜题实验检验了省去嵌套层级后这种停止方式的效果。 |
| [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/abs/2606.29983)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152714) · [arXiv](https://arxiv.org/abs/2606.29983) · 2026-06 · Hsun-Yu Kuo · [代码](https://github.com/Hsun-Yu/looped_stopping) | 在训练中随机化或学习停止时间，会改变算法任务上的外推表现。更稳定的计算也有可能稳定在次优解。 |
| [Solve the Loop: Attractor Models for Language and Reasoning](https://arxiv.org/abs/2605.12466)<br>[arXiv](https://arxiv.org/abs/2605.12466) · 2026-05 · Jacob Fein-Ashley · [代码](https://github.com/jacobfa/Attractor) · [权重](https://huggingface.co/jacobfa1/attractor-140m) | 吸引子模块将骨干提出的嵌入迭代到收敛，训练采用隐式微分。论文分别检验了语言建模与谜题推理。 |
| [Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999)<br>[arXiv](https://arxiv.org/abs/2604.21999) · 2026-04 · Grigory Sapunov · [代码](https://github.com/che-shr-cat/utm-jax) | 在 Sudoku-Extreme 上，学习得到的草稿 token 可在相近准确率下减少迭代次数，停止门初始化也影响能否训成。 |
| [AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](https://arxiv.org/abs/2603.01914)<br>[arXiv](https://arxiv.org/abs/2603.01914) · 2026-03 · Shixiang Song | AdaPonderLM 在预训练中学习逐词元停止。一个词元退出后，后续迭代继续使用它缓存的键和值。 |
| [Adaptive Loops and Memory in Transformers: Think Harder or Know More?](https://arxiv.org/abs/2603.08391)<br>[ICLR 2026 LIT Workshop](https://openreview.net/forum?id=F87X9c107e) · [arXiv](https://arxiv.org/abs/2603.08391) · 2026-03 · Markus Frey | 模型以学习到的门控决定每层执行次数，并单独引入记忆库。数学和常识任务的对照揭示了两者各自的作用。 |
| [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451)<br>[ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2602.11451) · 2026-02 · Ahmadreza Jeddi · [代码](https://github.com/armenjeddi/loopformer) · [权重](https://huggingface.co/collections/armenjeddi/loopformer) | 用时间和步长调制共享块，通过捷径一致性目标，让同一组权重可以按用户指定的计算预算运行。 |
| [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577)<br>[ICML 2026](https://proceedings.mlr.press/v306/fu26t.html) · [arXiv](https://arxiv.org/abs/2511.08577) · 2025-11 · Tianyu Fu · [代码](https://github.com/thu-nics/TaH) · [权重](https://huggingface.co/nics-efc/TaH-plus-1.7B) | Think-at-Hard 学习哪些首轮预测值得重算，再对这些词元应用带深度信息的适配器。理想选择策略的对照给出了潜在收益。 |
| [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524)<br>[NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2507.10524) · 2025-07 · Sangmin Bae · [代码](https://github.com/raymin0223/mixture_of_recursions) | 路由器逐 token 决定是否继续循环，每一轮仅缓存仍活跃 token 的键和值。训练计算量和训练 token 数各有对应对照。 |
| [Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](https://arxiv.org/abs/2502.12214)<br>[arXiv](https://arxiv.org/abs/2502.12214) · 2025-02 · Guanghao Li | ZTT 保留独立的首尾层，在共享中间层的注意力中加入零词元的可学习键，并从中提取提前退出信号。 |
| [CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://arxiv.org/abs/2310.10845)<br>[ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1eaa5146756be028ad6fff1efcc8e6bd-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2310.10845) · 2023-10 · Amirkeivan Mohtashami · [代码](https://github.com/epfml/CoTFormer) | CoTFormer 保留词元层面的中间计算，并为不同词元分配不同预算。实验给出了推理计算量变化时的质量曲线。 |

[返回主题目录](#topics)

<a id="topic-systems"></a>
<a id="inference-and-serving"></a>

## 解码、缓存与执行系统

共享缓存、投机解码、批处理和量化会怎样改变延迟与显存？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [A Pipeline-Parallel System for Depth-Recurrent Models](https://arxiv.org/abs/2611.30581)<br>[arXiv](https://arxiv.org/abs/2611.30581) · 2026-11 · Yunjia Xi | 同一微批会反复经过相同流水线阶段。Loop-PP 为每次访问分配调度位置，并显式安排向前面阶段回传激活。 |
| [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://arxiv.org/abs/2611.34492)<br>[arXiv](https://arxiv.org/abs/2611.34492) · 2026-11 · Runguo Li | 把上一个 token 收敛后的状态线性变换成下一个 token 的初值，再用 Huginn 原有的停止规则决定要算几轮。 |
| [Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models](https://arxiv.org/abs/2611.25369)<br>[arXiv](https://arxiv.org/abs/2611.25369) · 2026-11 · Kun Zhou | 完整预填充之后，同组循环在解码时共用组内最后一轮的视觉 KV。问题与回答 token 仍保留各轮自己的缓存。 |
| [InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers](https://arxiv.org/abs/2611.22426)<br>[arXiv](https://arxiv.org/abs/2611.22426) · 2026-11 · Zhaofeng Sun | InfuseLoop 通过注意力残差读取其他预测轨迹中已经算出的状态，在遵守因果顺序的同时保持多轮并行。 |
| [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301)<br>[arXiv](https://arxiv.org/abs/2611.24301) · 2026-11 · Zizhuo Fu · [代码](https://github.com/zZzZ9zZ9/LoopCache) | 浅层草稿可以随中间轮次的置信度变化而修正。轮换读取各轮 KV，让长上下文解码每步少读缓存。 |
| [Looped Models are Fast Multi-Token Predictors](https://arxiv.org/abs/2611.33896)<br>[arXiv](https://arxiv.org/abs/2611.33896) · 2026-11 · Ayhan Suleymanzade · [代码](https://github.com/MisakiTaro0414/floodgates) | Floodgates 在序列末尾追加多个掩码位置，训练浅层循环联合起草，并读取验证阶段留下的深层前缀缓存。 |
| [LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.19649)<br>[arXiv](https://arxiv.org/abs/2611.19649) · 2026-11 · Siqi Zhu | 把浅层预测和上下文后缀匹配放进同一棵草稿树，再把不同深度的候选组成一批，由完整深度验证。 |
| [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://arxiv.org/abs/2611.13378)<br>[arXiv](https://arxiv.org/abs/2611.13378) · 2026-11 · Jiaqi Leng | 在因果编码器–解码器中分开写入与读取全局 KV 的层。对编码器循环细化，再让多轮共用最终缓存。 |
| [LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2611.19896)<br>[arXiv](https://arxiv.org/abs/2611.19896) · 2026-11 · Muhan Xiao | 用中间深度的读出筛选草稿 token，再由完整深度确认。速度比应和各自引擎的自回归基线对应起来。 |
| [One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](https://arxiv.org/abs/2611.29092)<br>[arXiv](https://arxiv.org/abs/2611.29092) · 2026-11 · Mohamed Amine Bergach · [代码](https://github.com/aminems/inkling-1m-mlx) | 针对 Apple Silicon 上的循环 MoE 推理，压缩全局注意力访问的远端前缀 KV，同时保留 BF16 的局部窗口。 |
| [PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](https://arxiv.org/abs/2611.30205)<br>[arXiv](https://arxiv.org/abs/2611.30205) · 2026-11 · Runguo Li | 在多请求服务中，让同一请求的几个候选位置在同一深度一起前进，以共用一次 KV 读取。 |
| [BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](https://arxiv.org/abs/2610.31633)<br>[arXiv](https://arxiv.org/abs/2610.31633) · 2026-10 · Hayden Prairie | 先用随机深度预训练让不同轮次的状态趋近，再在后训练中让第一轮学会使用最后一轮的 KV。 |
| [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://arxiv.org/abs/2610.21594)<br>[arXiv](https://arxiv.org/abs/2610.21594) · 2026-10 · Zixuan Liu | 浅层起草多个后续 token，较深的轮次筛选值得继续计算的分支，最后由完整深度验证。 |
| [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://arxiv.org/abs/2610.35556)<br>[arXiv](https://arxiv.org/abs/2610.35556) · 2026-10 · Feichen Song | 先预测再修正后续循环的状态，以便在同一前缀上并行计算多个深度。实验里要同时看串行阶段数和并行总工作量。 |
| [LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](https://arxiv.org/abs/2610.16368)<br>[arXiv](https://arxiv.org/abs/2610.16368) · 2026-10 · Zhixiong Zhao · [代码](https://github.com/Kishon-zzx/LoopQuant) | LoopQuant 先学习适合量化的共享表示，再依据各轮的相互影响分配精度，并沿低比特推理轨迹做校准。 |
| [RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models](https://arxiv.org/abs/2610.13041)<br>[arXiv](https://arxiv.org/abs/2610.13041) · 2026-10 · Ke Wan | 预填充时先以低精度执行早期循环，在接近终态时恢复高精度。论文在相同精度预算下比较精度放置的位置。 |
| [ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](https://arxiv.org/abs/2610.10381)<br>[arXiv](https://arxiv.org/abs/2610.10381) · 2026-10 · Heejun Kim · [代码](https://github.com/heejunkim00/ResidualQuant) | 保存最后一轮的 KV 作为参照，对较早轮次与参照之间的差值做低比特量化，并允许各轮采用不同精度。 |
| [ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers](https://arxiv.org/abs/2610.34427)<br>[arXiv](https://arxiv.org/abs/2610.34427) · 2026-10 · Dezhen Lu | 在强化学习采样时把多个位置的深层循环推迟到一起执行，再重放同一调度，恢复策略更新需要的采样对数概率。 |
| [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://arxiv.org/abs/2610.41825)<br>[arXiv](https://arxiv.org/abs/2610.41825) · 2026-10 · Dezhen Lu | 在 Ouro 和 Huginn 上分别测量模型对 KV 扰动的敏感度和量化造成的实际误差，也报告基于敏感度分配预算失效的情形。 |
| [Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](https://arxiv.org/abs/2609.27373)<br>[arXiv](https://arxiv.org/abs/2609.27373) · 2026-09 · Ke Wan · [代码](https://github.com/tbn5pj/WISE_code) | WISE 在早期循环用全局注意力找出重要上下文片段，后续循环只在这些片段上计算注意力并继续细化隐状态。 |
| [FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](https://arxiv.org/abs/2609.29812)<br>[arXiv](https://arxiv.org/abs/2609.29812) · 2026-09 · Wanqi Yang · [代码](https://github.com/Superone77/FlashLoop) · [项目](https://superone77.github.io/FlashLoop/) | FlashLoop 只更新部分 token，只让注意力访问选中的键，并量化相邻轮次的 KV 差值，以减少重复计算和存储。 |
| [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2609.17184)<br>[arXiv](https://arxiv.org/abs/2609.17184) · 2026-09 · SangLyul Cho · [代码](https://github.com/kaist-flexml-lab/loopspec) · [项目](https://langq1225.github.io/loopspec/) | LoopSpec 重叠执行浅层起草和完整深度验证，并按需请较深的一轮再提一个候选，省去单独训练草稿模型。 |
| [WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2609.23033)<br>[arXiv](https://arxiv.org/abs/2609.23033) · 2026-09 · Hyeongju Ha · [代码](https://github.com/summerbro-hhj/wavefront-decoding) | 把新位置的浅层起草与较早位置的深层验证合进同一次共享模块调用，形成沿位置和深度推进的对角线。 |
| [Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](https://arxiv.org/abs/2608.09444)<br>[arXiv](https://arxiv.org/abs/2608.09444) · 2026-08 · Kristian Schwethelm · [代码](https://github.com/kschwethelm/continuous-depth-batching) | 在相邻循环之间重新组批，使退出深度不同的 token 能共用同一个推理引擎。论文对比了 Ouro 和 Huginn。 |
| [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/abs/2608.13987)<br>[arXiv](https://arxiv.org/abs/2608.13987) · 2026-08 · John T. Halloran · [代码](https://github.com/johnhalloran321/Nanbeige4.2-3B-mps-fix) | 在 Apple Silicon 上定位 Nanbeige4.2-3B 的权重加载与缓存问题，并用分块预填充缓解第二次前向带来的峰值内存压力。 |
| [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://arxiv.org/abs/2607.15456)<br>[arXiv](https://arxiv.org/abs/2607.15456) · 2026-07 · James O' Neill | 沿循环方向压缩同一 token 的 KV 轨迹，等注意力实际读取时再重建对应轮次的键和值。 |
| [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023)<br>[arXiv](https://arxiv.org/abs/2606.18023) · 2026-06 · Jian Yang · [代码](https://github.com/yxing-bj/vllm/blob/main/vllm/model_executor/models/iquest_loopcoder.py) · [项目](https://github.com/CSJianYang/LoopCoder) · [权重](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) | 分别训练一至四轮的 7B 代码模型，两轮在作者的平均分上领先。表 2 可查看单项任务的差别。 |
| [LoopQ: Quantization for Looped Language Models](https://arxiv.org/abs/2605.16343)<br>[arXiv](https://arxiv.org/abs/2605.16343) · 2026-05 · Rui Fang | 对共享主干做量化，同时沿真实循环轨迹校准激活尺度、相邻状态的衔接和累积误差。 |
| [Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](https://arxiv.org/abs/2605.07721)<br>[arXiv](https://arxiv.org/abs/2605.07721) · 2026-05 · Victor Conchello Vendrell | MELT 让同一层的多轮循环共用一个门控更新的 KV 缓存，再把预训练 Ouro 蒸馏到这种缓存布局。 |
| [Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://arxiv.org/abs/2510.14961)<br>[arXiv](https://arxiv.org/abs/2510.14961) · 2025-10 · Jonas Geiping · [代码](https://github.com/seal-rg/recurrent-pretraining/blob/main/recpre/raven_modeling_minimal.py) | 受扩散采样启发，每次前向启动一个新 token，同时让先前 token 在后台并行细化隐状态。 |
| [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824)<br>[arXiv](https://arxiv.org/abs/2510.24824) · 2025-10 · Bohong Wu | PLT 让不同循环和不同 token 位置上的计算重叠，后续循环使用共享 KV 缓存和带门控的滑窗注意力。 |

[返回主题目录](#topics)

<a id="topic-analysis"></a>

## 机制分析与评测

循环内部改变了什么，何时继续增加深度也没有收益？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [What Makes Recurrence Generalize Across Lengths?](https://arxiv.org/abs/2611.29171)<br>[NeurIPS 2026 AXIOM Workshop](https://openreview.net/forum?id=r9gIjLoGX7) · [arXiv](https://arxiv.org/abs/2611.29171) · 2026-11 · Yoonsung Jung | 在可控状态跟踪中，比较操作切词和位置编码如何改变共享块对更长序列的外推范围。 |
| [When do stored facts become available in looped transformers?](https://arxiv.org/abs/2611.28808)<br>[arXiv](https://arxiv.org/abs/2611.28808) · 2026-11 · Fabio Valerio Massoli | 用探针和干预测量记忆事实在何轮可读，并对照只监督最后一轮与逐轮监督两种训练方式。 |
| [Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/abs/2610.34639)<br>[arXiv](https://arxiv.org/abs/2610.34639) · 2026-10 · Ziyu Mu · [代码](https://github.com/Muuzzziiy/cql-handoff) | 把 Ouro 后轮的查询向量移入早期轮次，可修复合成场景的部分两跳检索。在自然问题上效果较弱。 |
| [How Depth Growth and Looping Shape In-Context Learning in Language Models](https://arxiv.org/abs/2610.31421)<br>[arXiv](https://arxiv.org/abs/2610.31421) · 2026-10 · Ferdinand Kapl | 对照深度扩展模型和稠密模型，追踪层复用怎样影响上下文学习，以及归纳头对此能力的贡献。 |
| [Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/abs/2610.24135)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150577) · [arXiv](https://arxiv.org/abs/2610.24135) · 2026-10 · Magnus Sesodia · [代码](https://github.com/magnus-sesodia/insidetheloop) | 置换遍历为每一步提供真值，借助干预追踪共享模型如何把中间节点分布在可用的循环轮次上。 |
| [Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](https://arxiv.org/abs/2610.19768)<br>[arXiv](https://arxiv.org/abs/2610.19768) · 2026-10 · Peilong Zhou | 用状态机模拟器提供精确反事实，表明某个中间状态可能已正确显示答案，却仍不能供后续计算直接复用。 |
| [Monitoring latent reasoning in looped language models](https://arxiv.org/abs/2610.18127)<br>[arXiv](https://arxiv.org/abs/2610.18127) · 2026-10 · Pawel Olszowiec | 用五种观测方法比较八个循环语言模型，区分仅靠状态传递提示和每轮重新注入提示的架构。 |
| [On the Chain-of-Thought Monitorability of Looped Language Models](https://arxiv.org/abs/2610.02741)<br>[arXiv](https://arxiv.org/abs/2610.02741) · 2026-10 · Han Wang | 用八个监测任务比较不同循环深度和匹配基线的推理轨迹，观察压力测试下提示线索的可见性如何随任务变化。 |
| [Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](https://arxiv.org/abs/2609.33144)<br>[arXiv](https://arxiv.org/abs/2609.33144) · 2026-09 · Jia Liang · [项目](https://github.com/jialiang19/looped-transformer-mechanism-lengthGen) | 在算法任务中通过干预区分两种中间结果传递方式：更新固定读出位置，或让状态沿 token 位置推进。 |
| [Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](https://arxiv.org/abs/2609.01924)<br>[arXiv](https://arxiv.org/abs/2609.01924) · 2026-09 · Wenlong Wang | 在多个深度做因果读出，区分 Ouro 每轮重构的信息与 Huginn 跨多轮传递的信息。 |
| [Prediction Dynamics in Depth-Recurrent Language Models](https://arxiv.org/abs/2609.21383)<br>[arXiv](https://arxiv.org/abs/2609.21383) · 2026-09 · Xinyue Luo | 复盘 Huginn 和 Ouro 的完整轨迹，区分所有候选共同移动的分数与候选间相对变化，解释为何排序能提前稳定。 |
| [Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](https://arxiv.org/abs/2609.16665)<br>[arXiv](https://arxiv.org/abs/2609.16665) · 2026-09 · Zhihao Guo | 沿模型给出的更新方向缩短步长，区分方向错误和步子过大，发现部分有害的完整更新缩短后反而支持目标答案。 |
| [Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://arxiv.org/abs/2609.39892)<br>[arXiv](https://arxiv.org/abs/2609.39892) · 2026-09 · Jiaju Wu · [代码](https://github.com/wjjpku/howloop) | 在图游走任务上修改冻结循环块的输入状态，可选择不同的状态转移。替换注意力模式进一步检验其路由机制。 |
| [Dynamical phase selection controls compute scaling in looped transformers](https://arxiv.org/abs/2608.26556)<br>[arXiv](https://arxiv.org/abs/2608.26556) · 2026-08 · Gunn Kim | 不同初始化能以不同动力学达到相近准确率，文中把各解的分岔行为与推理步数联系起来。 |
| [Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681)<br>[arXiv](https://arxiv.org/abs/2607.10681) · 2026-07 · Matthias M. M. Buehlmaier · [代码](https://github.com/clojure-finance/mythjure) | 在小规模多跳复制实验中，比较固定与随机训练深度，发现二者对残差保留路径的依赖不同。 |
| [When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](https://arxiv.org/abs/2607.20594)<br>[arXiv](https://arxiv.org/abs/2607.20594) · 2026-07 · Tong Zhang | 在群字问题上，追踪循环逐步推进的计算前沿，并测量其速度随训练长度与循环预算之比如何变化。 |
| [Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://arxiv.org/abs/2606.24898)<br>[arXiv](https://arxiv.org/abs/2606.24898) · 2026-06 · Rituraj Sharma · [代码](https://github.com/Rituraj003/readout-blind-spot) | 当读出头归一化时，每轮施加预测损失仍可能放任隐状态范数增长。文中比较范数惩罚、替代读出和轮间归一化。 |
| [One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://arxiv.org/abs/2605.17811)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155435) · [arXiv](https://arxiv.org/abs/2605.17811) · 2026-05 · Jucheng Shen · [代码](https://github.com/juchengshen/air) | 同一 Transformer 更新两个状态，只有其中一种更新能看到编码后的输入。分别冻结两种状态可以观察各自学到的作用。 |
| [A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153805) · [arXiv](https://arxiv.org/abs/2604.11791) · 2026-04 · Hugh Blayney · [代码](https://github.com/HughBlayney/looped-mechanistic-analysis) | 沿不同循环追踪同一层，观察到一个共享块内各层趋向不同不动点，注意力头行为也逐渐稳定。 |
| [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822)<br>[COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/37050ebbbd7096719ab96cec19a4c69f-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2604.07822) · 2026-04 · Harsh Kohli · [代码](https://github.com/OSU-NLP-Group/Loop-Think-Generalize) | 用可控多跳任务分别检验未见组合与更长推理链，发现继续增加循环也会使部分正确预测退化。 |
| [Step-resolved data attribution for looped transformers](https://arxiv.org/abs/2602.10097)<br>[ICML 2026](https://proceedings.mlr.press/v306/kaissis26a.html) · [arXiv](https://arxiv.org/abs/2602.10097) · 2026-02 · Georgios Kaissis · [代码](https://github.com/gkaissis/step-decomposed-influence-oss) | 按循环轮次拆解单个训练样本的影响，通过梯度草图估计每轮贡献，避免显式保存逐样本梯度。 |
| [Understanding Dynamic Compute Allocation in Recurrent Transformers](https://arxiv.org/abs/2602.08864)<br>[ICML 2026](https://proceedings.mlr.press/v306/moosa26a.html) · [arXiv](https://arxiv.org/abs/2602.08864) · 2026-02 · Ibraheem Muhammad Moosa · [代码](https://github.com/merlresearch/ANIRA) | 用难度可控的合成任务检验逐 token 计算分配，发现困难位置获得更多计算时，模型仍可能无法外推到更长输入。 |
| [Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](https://arxiv.org/abs/2601.10242)<br>[arXiv](https://arxiv.org/abs/2601.10242) · 2026-01 · Guanxu Chen | 同时测量逐轮探测出的知识和实际输出，发现两者差距缩小也可能来自内部表征退化。 |
| [Two-Scale Latent Dynamics for Recurrent-Depth Transformers](https://arxiv.org/abs/2509.23314)<br>[NeurIPS 2025 UniReps Workshop](https://gladia.di.uniroma1.it/publication/2025-pappone-twoscale/) · [arXiv](https://arxiv.org/abs/2509.23314) · 2025-09 · Francesco Pappone | 区分块内的小幅修正与块间的整体漂移，再用步长变化构造提前退出判据。 |
| [Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://arxiv.org/abs/2507.02199)<br>[COLM 2025 XLLM-Reason-Plan Workshop](https://xllm-reasoning-planning-workshop.github.io/#accepted_papers) · [arXiv](https://arxiv.org/abs/2507.02199) · 2025-07 · Wenquan Lu · [代码](https://github.com/wenquanlu/huginn-latent-cot) | 用 Logit Lens 和 Coda Lens 解读 Huginn 算术题的中间结果，比较层位置和读出方法如何改变可见信息。 |

[返回主题目录](#topics)

<a id="topic-recursive"></a>

## 递归推理与谜题求解

小型求解器怎样在谜题和算法任务上逐轮修正候选答案？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Compute Time Scaling with Recursive Models for Combinatorial Optimization](https://arxiv.org/abs/2609.34585)<br>[arXiv](https://arxiv.org/abs/2609.34585) · 2026-09 · Zhengxi Zhang | 在同一图模型上分别增加循环深度和并行候选解数，用旅行商和最大独立集问题检验两种计算预算。 |
| [Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](https://arxiv.org/abs/2609.01449)<br>[NeurIPS 2026 BeNTo Workshop](https://arxiv.org/abs/2609.01449#:~:text=Accepted) · [arXiv](https://arxiv.org/abs/2609.01449) · 2026-09 · Mariia Drozdova | 去掉时间步条件，让去噪器在迭代间保留隐状态，再改变测试时的噪声安排，检验训练课程教会了模型什么。 |
| [What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](https://arxiv.org/abs/2609.39967)<br>[arXiv](https://arxiv.org/abs/2609.39967) · 2026-09 · Yuliana Shakhvalieva | 用同一训练流程比较 HRM、TRM 和 URM，再分别调整梯度回传跨度、批量大小和循环状态的更新方式。 |
| [When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487)<br>[arXiv](https://arxiv.org/abs/2609.26487) · 2026-09 · Hare Krishna | 对注意力版和 MLP 版 TRM 延长数独推理，分别记录首次出现正确解的时刻，以及此后隐状态是否继续变化。 |
| [Steering Recurrent Reasoners at Inference Time with Readout Feedback](https://arxiv.org/abs/2608.24136)<br>[arXiv](https://arxiv.org/abs/2608.24136) · 2026-08 · Shunsuke Kamiya | 让中间预测概率参与下一次隐状态更新，并和延长同一轨迹、采样更多轨迹两种方案比较。 |
| [G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](https://arxiv.org/abs/2607.02491)<br>[arXiv](https://arxiv.org/abs/2607.02491) · 2026-07 · Timo Bertram | 递归模型提出赋值，符号求解器负责搜索。比较回溯与 SAT 求解器，可以看到错误的神经提示如何被修正。 |
| [When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](https://arxiv.org/abs/2606.03741)<br>[ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=7n485sq1xH) · [arXiv](https://arxiv.org/abs/2606.03741) · 2026-06 · Ayushi Chadha | 慢模块为若干次快速更新指定一个方向，改变这个方向的有效步数，可以检验 ARC 任务上多频繁地重规划更合适。 |
| [Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://arxiv.org/abs/2605.21488)<br>[ICML 2026](https://icml.cc/virtual/2026/poster/61915) · [arXiv](https://arxiv.org/abs/2605.21488) · 2026-05 · Benhao Huang · [代码](https://github.com/locuslab/eqr) | 分别增加单条轨迹的迭代次数和初始状态数，以区分沿同一方向精修与从多个起点搜索的收益。 |
| [Probabilistic Tiny Recursive Model](https://arxiv.org/abs/2605.19943)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150974) · [arXiv](https://arxiv.org/abs/2605.19943) · 2026-05 · Amin Sghaier · [代码](https://github.com/amins01/ptrm) | 在 TRM 的递归步骤中加入高斯噪声，产生多条候选轨迹，再用原有停止头选解，无需重新训练。 |
| [One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://arxiv.org/abs/2604.18839)<br>[ICML 2026](https://proceedings.mlr.press/v306/cameron26a.html) · [arXiv](https://arxiv.org/abs/2604.18839) · 2026-04 · Chris Cameron · [代码](https://github.com/wwwwwwwwz/DenoisingRecursionModels) | 让共享 Transformer 用多次更新还原受扰动的谜题，并用中间训练状态连接噪声与解。 |
| [Symbol-Equivariant Recurrent Reasoning Models](https://arxiv.org/abs/2603.02193)<br>[ICML 2026](https://proceedings.mlr.press/v306/freinschlag26a.html) · [arXiv](https://arxiv.org/abs/2603.02193) · 2026-03 · Richard Freinschlag · [代码](https://github.com/ml-jku/SE-RRM) | 把符号置换等变性写进网络层，避免更换数字或颜色就改变解法。不同尺寸的数独用于检验这一归纳偏置。 |
| [Tiny Autoregressive Recursive Models](https://arxiv.org/abs/2603.08082)<br>[ICLR 2026 LIT Workshop](https://openreview.net/forum?id=ikNCYypbT9) · [ICLR 2026 RSI Workshop](https://openreview.net/forum?id=aY5kmaNrwB) · [arXiv](https://arxiv.org/abs/2603.08082) · 2026-03 · Paulius Rauba · [代码](https://github.com/pauliusrauba/autoregressive-TRM) | 固定模块、训练 token 和目标，逐步改造成自回归 TRM，完整结构在所测字符级任务上没有稳定优势。 |
| [Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://arxiv.org/abs/2512.11847)<br>[arXiv](https://arxiv.org/abs/2512.11847) · 2025-12 · Antonio Roye-Azar · [代码](https://github.com/AntonioRoye/TinyRecursiveModels) | 固定 ARC-AGI-1 检查点，分别改变循环次数、题目标识和增广投票，判断各自对成绩的影响。 |
| [Universal Reasoning Model](https://arxiv.org/abs/2512.14693)<br>[arXiv](https://arxiv.org/abs/2512.14693) · 2025-12 · Zitian Gao · [代码](https://github.com/UbiquantAI/URM) | URM 在谜题上拆解 Universal Transformer 的组件，再引入短卷积，并截断沿循环深度反传的梯度。 |
| [Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://arxiv.org/abs/2511.08653)<br>[Neural Networks 2026](https://doi.org/10.1016/j.neunet.2026.109720) · [arXiv](https://arxiv.org/abs/2511.08653) · 2025-11 · Kaleem Ullah Qasim · [代码](https://github.com/Kaleemullahqasim/CGAR) | 训练中逐步增加循环深度，并调整各步监督损失的权重。数独实验分别检验两项改动。 |
| [Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/abs/2511.02886)<br>[arXiv](https://arxiv.org/abs/2511.02886) · 2025-11 · Ronan Killian McGovern · [代码](https://github.com/TrelisResearch/TinyRecursiveModels) | 把预训练预算与比赛时的适配预算分开，在 ARC 上对比全量微调、LoRA 和只更新任务嵌入。 |
| [Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871)<br>[arXiv](https://arxiv.org/abs/2510.04871) · 2025-10 · Alexia Jolicoeur-Martineau · [代码](https://github.com/SamsungSAILMontreal/TinyRecursiveModels) | TRM 用一个小网络反复更新状态。与 HRM 对照，可以看清解谜时哪些分层结构可以省去。 |
| [Hierarchical Reasoning Models: Perspectives and Misconceptions](https://arxiv.org/abs/2510.00355)<br>[arXiv](https://arxiv.org/abs/2510.00355) · 2025-09 · Renee Ge | 作者在网格推理任务上逐项改动 HRM，给出了原始成绩的几种解释，适合与 HRM 原论文对读。 |
| [Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734)<br>[arXiv](https://arxiv.org/abs/2506.21734) · 2025-06 · Guan Wang · [代码](https://github.com/sapientinc/HRM) | 两个模块以不同频率更新。读数独和迷宫实验时，可以追踪慢速规划状态如何与快速状态交换信息。 |
| [Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://arxiv.org/abs/2502.15794)<br>[ICML 2025](https://proceedings.mlr.press/v267/xu25q.html) · [arXiv](https://arxiv.org/abs/2502.15794) · 2025-02 · Yudong W. Xu · [代码](https://github.com/khalil-research/ConsFormer) | ConsFormer 通过可微的约束违背程度学习一次赋值改进，测试时反复应用同一更新求解。 |

[返回主题目录](#topics)

<a id="topic-vision"></a>
<a id="vision-and-multimodal-models"></a>

## 视觉与多模态

新一轮计算发生在图像编码器、语言解码器，还是多模态状态上？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [LoopDVR: Looped Transformer for Efficient Dense Visual Recognition](https://arxiv.org/abs/2611.32067)<br>[arXiv](https://arxiv.org/abs/2611.32067) · 2026-11 · Sirui Liang · [代码](https://github.com/Intellindust-AI-Lab/LoopDVR) · [项目](https://siruuui.github.io/LoopDVR/) | LoopDVR 根据表示差异为预训练层分组，在稠密预测主干和解码器中按组共享权重，再用各层独立的适配器保留深度差异。 |
| [LoopSight: Looped Vision Transformers with Gated Prediction Memory](https://arxiv.org/abs/2611.28575)<br>[arXiv](https://arxiv.org/abs/2611.28575) · 2026-11 · Zhaozhi Wang · [代码](https://github.com/feufhd/LoopSight) | LoopSight 将预测记忆与持续演化的计算状态分开，通过门控决定每轮更新哪些图像块和通道的预测。 |
| [Solv3R: 3D Looped Transformer as a Multi-view Solver](https://arxiv.org/abs/2611.02857)<br>[arXiv](https://arxiv.org/abs/2611.02857) · 2026-11 · Jeong-gi Kwak · [代码](https://github.com/ubc-vision/solv3r) | Solv3R 用与轮数无关的更新规则细化多视图几何。加入新视图时，已求解的视图可用缓存继续提供上下文。 |
| [AdaLoop: Thinking with the Vision Encoder](https://arxiv.org/abs/2610.21323)<br>[arXiv](https://arxiv.org/abs/2610.21323) · 2026-10 · Xinran Nicole Han · [代码](https://github.com/xrhan/AdaLoop) | 冻结视觉编码器，让问题参与每一轮视觉处理。单轮、带问题条件的对照有助于判断再看一遍图像的收益。 |
| [Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models](https://arxiv.org/abs/2610.30824)<br>[arXiv](https://arxiv.org/abs/2610.30824) · 2026-10 · Wencheng Ye | LoopLook 在视觉编码器的中后段循环，每轮都引入问题信息，再用学得的停止规则确定视觉处理深度。 |
| [One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts](https://arxiv.org/abs/2610.12448)<br>[arXiv](https://arxiv.org/abs/2610.12448) · 2026-10 · Adrian Bulat | 同一个循环 ViT 模块依据连续深度坐标混合前馈专家权重。重新采样坐标就能改变同一模型的执行深度。 |
| [Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks](https://arxiv.org/abs/2610.34563)<br>[WACV 2027](https://wacv.thecvf.com/Conferences/2027/AcceptedPapers) · [arXiv](https://arxiv.org/abs/2610.34563) · 2026-10 · Szymon Mazurek | 在 CLIP 的图像和文本编码器中测试模块复用，通过蒸馏和迁移实验比较循环哪一侧对下游任务的影响。 |
| [Retrofitting Recurrent Vision-Language Models from Pretrained Backbones](https://arxiv.org/abs/2610.22075)<br>[arXiv](https://arxiv.org/abs/2610.22075) · 2026-10 · Madhav Iyengar · [项目](https://madhavesdios.github.io/recurrent-vlms) | 把预训练视觉语言模型改成循环主干后，依次恢复语言能力、对齐视觉投影层，再进行视觉指令微调。 |
| [LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking](https://arxiv.org/abs/2609.33306)<br>[arXiv](https://arxiv.org/abs/2609.33306) · 2026-09 · Liang Peng | LoopTrack 把当前目标估计反馈给下一轮共享跟踪模块，并用独立的门控记忆跨视频帧保留目标信息。 |
| [LoopVL: Recurrent Visual Intelligence](https://arxiv.org/abs/2609.38426)<br>[arXiv](https://arxiv.org/abs/2609.38426) · 2026-09 · Zhe Qian · [代码](https://github.com/Tier-Flow/LoopVL) · [权重](https://huggingface.co/TierFlow/LoopVL) | LoopVL 在模块和模型两个层次循环，迭代更新共同的图文状态，并跟踪各轮对图像的注意力如何转移。 |
| [MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models](https://arxiv.org/abs/2610.08830)<br>[arXiv](https://arxiv.org/abs/2610.08830) · 2026-09 · Pengcheng Zheng | MoR-MLLM 为各个 token 分配不同的递归深度，使图像与文本 token 的计算预算成为可学习的部分。 |
| [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](https://arxiv.org/abs/2608.13141)<br>[arXiv](https://arxiv.org/abs/2608.13141) · 2026-08 · Junseo Kim | 在已训练 SReT 的各阶段入口合并 token，后续递归维持较短序列。论文分别测量显存和吞吐。 |
| [Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision](https://arxiv.org/abs/2608.04879)<br>[arXiv](https://arxiv.org/abs/2608.04879) · 2026-08 · Grzegorz Gruszczynski | 在 CIFAR-100 对照中，固定 FLOPs 时常规 ViT 更合适，限制参数内存时循环 ViT 更占优。控制条件会改变结论。 |
| [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](https://arxiv.org/abs/2607.28751)<br>[arXiv](https://arxiv.org/abs/2607.28751) · 2026-07 · Shijie Wang | ReLoop-UME 重复执行区分检索正负样本的中段，用可学习的寄存 token 累积证据，最后读出多模态嵌入。 |
| [Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers](https://arxiv.org/abs/2607.00774)<br>[WACV 2027](https://wacv.thecvf.com/Conferences/2027/AcceptedPapers) · [arXiv](https://arxiv.org/abs/2607.00774) · 2026-07 · Sang In Lee | SoftMoR 为每个图像 token 学习跨轮权重，在读出前融合不同递归深度产生的特征。 |
| [TraceViT: Grounded Trace Supervision for Visual Abstract Reasoning](https://arxiv.org/abs/2607.29586)<br>[arXiv](https://arxiv.org/abs/2607.29586) · 2026-07 · Binnan Liu · [代码](https://github.com/LiuBinnan/TraceViT) | TraceViT 用有序的视觉变换监督中间循环，使读者能检查视觉推理器在各轮做了哪些修改。 |
| [Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html)<br>[CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html) · 2026-06 · YiZhou Li · [代码](https://github.com/RicardoLee510520/Edge-RecViT) | 通过边缘感知的 token 排序器，让结构信息丰富的图像块多经过几轮共享模块，并允许冗余图像块提前退出。 |
| [Déjà View: Looping Transformers for Multi-View 3D Reconstruction](https://arxiv.org/abs/2605.30215)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/oral/154304) · [arXiv](https://arxiv.org/abs/2605.30215) · 2026-05 · Alessandro Burzio · [代码](https://github.com/nv-tlabs/dvlt) | Déjà View 用同一模块反复细化各视角特征，并在相同训练数据和计算量下对比每轮使用独立权重的解码器。 |
| [Investigating Single-Block Recurrence in Vision Transformers for Image Recognition](https://arxiv.org/abs/2605.10661)<br>[arXiv](https://arxiv.org/abs/2605.10661) · 2026-05 · Michal Byra | 在 ImageNet 上反复展开同一个视觉块，并改变网络宽度，检验共享模型何时能在相同训练预算下接近原模型的准确率。 |
| [RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction](https://arxiv.org/abs/2605.03999)<br>[arXiv](https://arxiv.org/abs/2605.03999) · 2026-05 · Renjie He | RD-ViT 反复执行一个分割模块，允许不同空间位置分配不同计算量，并分别评估二维切片与三维心脏 MRI。 |
| [LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition](https://arxiv.org/abs/2603.29057)<br>[arXiv](https://arxiv.org/abs/2603.29057) · 2026-03 · Muxin Pu · [代码](https://github.com/mpuu00001/LA-Sign) | LA-Sign 在手语识别中比较多种循环位置，再用带几何约束的对比目标对齐骨架动作与文本。 |
| [Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models](https://arxiv.org/abs/2602.09080)<br>[arXiv](https://arxiv.org/abs/2602.09080) · 2026-02 · Ruihan Xu | RecursiveVLM 用模态专用的连接器融合中间状态，并监督中间循环。表 2 分别检验连接器和训练损失。 |
| [LoopViT: Scaling Visual ARC with Looped Transformers](https://arxiv.org/abs/2602.02156)<br>[Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1005/) · [arXiv](https://arxiv.org/abs/2602.02156) · 2026-02 · Wen-Jie Shu · [代码](https://github.com/WenjieShu/LoopViT) | 在视觉 ARC 上用共享模块结合局部卷积和全局注意力，通过预测熵决定何时停止修改网格答案。 |
| [Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning](https://arxiv.org/abs/2602.07845)<br>[arXiv](https://arxiv.org/abs/2602.07845) · 2026-02 · Yalcin Tur · [代码](https://github.com/rd-vla/rd-vla) · [项目](https://rd-vla.github.io/) | RD-VLA 在动作头中复用权重，推理时根据隐状态是否收敛，决定花多少轮细化机器人动作。 |
| [MiniViT: Compressing Vision Transformers with Weight Multiplexing](https://arxiv.org/abs/2204.07154)<br>[CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Zhang_MiniViT_Compressing_Vision_Transformers_With_Weight_Multiplexing_CVPR_2022_paper.html) · [arXiv](https://arxiv.org/abs/2204.07154) · 2022-04 · Jinnian Zhang · [代码](https://github.com/microsoft/Cream/tree/main/MiniViT) | MiniViT 在相邻视觉块间共享权重，各层再做变换以保留差异，并用蒸馏训练压缩后的模型。 |
| [Sliced Recursive Transformer](https://arxiv.org/abs/2111.05297)<br>[ECCV 2022](https://doi.org/10.1007/978-3-031-20053-3_42) · [arXiv](https://arxiv.org/abs/2111.05297) · 2021-11 · Zhiqiang Shen · [代码](https://github.com/szq0214/SReT) | SReT 沿深度复用视觉 Transformer 权重，并在各递归层用分组注意力降低多次执行带来的计算开销。 |
| [Perceiver: General Perception with Iterative Attention](https://arxiv.org/abs/2103.03206)<br>[ICML 2021](https://proceedings.mlr.press/v139/jaegle21a.html) · [arXiv](https://arxiv.org/abs/2103.03206) · 2021-03 · Andrew Jaegle · [代码](https://github.com/google-deepmind/deepmind-research/tree/master/perceiver) | ImageNet 模型在后续轮次共享交叉注意力和隐空间 Transformer 的权重。对照独立的第一轮及权重共享消融，可以看清循环发生在哪里。 |

[返回主题目录](#topics)

<a id="topic-diffusion"></a>

## 扩散与流模型

一次调用去噪器会复用哪些计算，它与采样步数如何配合？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://arxiv.org/abs/2611.31977)<br>[arXiv](https://arxiv.org/abs/2611.31977) · 2026-11 · Chenru Wang · [代码](https://github.com/WinterCCC/Distill-to-Loop) | Dooop 用预训练扩散教师初始化循环学生，让每一轮的输出都拟合教师，最终同一个学生可以按不同深度推理。 |
| [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275)<br>[arXiv](https://arxiv.org/abs/2611.26275) · 2026-11 · Handa Li | dLoop 将预训练扩散语言模型改造成循环去噪器，先对同一个部分掩码序列反复细化，再决定写回哪些 token。 |
| [DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://arxiv.org/abs/2611.30844)<br>[arXiv](https://arxiv.org/abs/2611.30844) · 2026-11 · Lernie Li · [代码](https://github.com/OneBoxCream/DyLoMo-DiT) · [项目](https://oneboxcream.github.io/DyLoMo-DiT/) | DyLoMo-DiT 复用中段层、用稀疏专家路由 token，并根据当前去噪的噪声水平分配内部执行轮数。 |
| [Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](https://arxiv.org/abs/2611.34199)<br>[arXiv](https://arxiv.org/abs/2611.34199) · 2026-11 · Gen Li | Loop4D 在分开的外观与几何流中复用扩散 Transformer 模块，并用跨模态连接联合预测图像和三维几何。 |
| [LiFT: Loop Flow Transformers](https://arxiv.org/abs/2610.05538)<br>[arXiv](https://arxiv.org/abs/2610.05538) · 2026-10 · Mohammad Mahdi Derakhshani | LiFT 给共享 DiT 核心的每一轮分配一个中间回归目标，再检验同一更新轨迹能否延伸到训练深度之外。 |
| [Looped Uniform Diffusion Language Models](https://arxiv.org/abs/2610.30066)<br>[arXiv](https://arxiv.org/abs/2610.30066) · 2026-10 · Saiteja Utpala · [代码](https://github.com/SaitejaUtpala/looped_udlm) | 在均匀扩散语言模型的每个去噪步内复用早期 Transformer 层，固定训练目标和采样器以检验循环本身。 |
| [LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](https://arxiv.org/abs/2610.17877)<br>[arXiv](https://arxiv.org/abs/2610.17877) · 2026-10 · Zipeng Wang | LoopREG 用预训练视觉编码器监督最后一次共享模块更新后的状态，再对同一权重追加推理轮次。 |
| [Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305)<br>[arXiv](https://arxiv.org/abs/2609.40305) · 2026-09 · Yong Xien Chng · [代码](https://github.com/OpenSenseNova/Looped-DiT) · [权重](https://huggingface.co/collections/sensenova/looped-dit) | 在单个去噪步内重复执行共享块。比较计算预算时，需要分别考虑块的循环次数和图像采样的去噪步数。 |
| [Training-Free Hidden-State Refinement for Flow-Matching Image Generators](https://arxiv.org/abs/2608.29160)<br>[arXiv](https://arxiv.org/abs/2608.29160) · 2026-08 · Yuanyi Yan | 在预训练流匹配生成器的每次去噪调用内重复部分层，使内部细化轮数与外层采样步数成为两个独立的计算选择。 |
| [Recursive Scaling in Masked Diffusion Models](https://arxiv.org/abs/2606.18022)<br>[arXiv](https://arxiv.org/abs/2606.18022) · 2026-06 · Alba Carballo-Castro | R-MDM 在写回掩码 token 前多次执行共享去噪 Transformer，解码策略同时决定运行几轮、放开哪些位置。 |
| [Looped Diffusion Language Models](https://arxiv.org/abs/2605.26106)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152196) · [arXiv](https://arxiv.org/abs/2605.26106) · 2026-05 · Sanghyun Lee | 在掩码扩散语言模型中选择性重复早中段 Transformer 层，并在相同训练 FLOP 预算下与常规基线比较。 |
| [ELT: Elastic Looped Transformers for Visual Generation](https://arxiv.org/abs/2604.09168)<br>[ECCV 2026](https://doi.org/10.1007/978-3-032-37324-3_17) · [arXiv](https://arxiv.org/abs/2604.09168) · 2026-04 · Sahil Goyal | ELT 在训练时用最后一轮指导中间各轮，使同一个图像或视频生成器可按不同深度运行。 |

[返回主题目录](#topics)

<a id="topic-applications"></a>

## 语音、翻译及其他应用

在哪些任务中，对同一表示多算几轮值得付出额外开销？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction](https://arxiv.org/abs/2610.28339)<br>[arXiv](https://arxiv.org/abs/2610.28339) · 2026-10 · Ziang Liu | HistoLoop 在由粗到细的空间尺度上复用 Transformer，使每个组织位置都能读取经过较粗尺度整合的上下文。 |
| [LAST: Looped Audio Spectrogram Transformer](https://arxiv.org/abs/2610.01926)<br>[arXiv](https://arxiv.org/abs/2610.01926) · 2026-10 · Haider Al-Tahan | LAST 先编码整幅音频频谱，再固定音频特征，只让分类 token 经过共享模块继续细化。 |
| [LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://arxiv.org/abs/2610.34157)<br>[arXiv](https://arxiv.org/abs/2610.34157) · 2026-10 · Huizhe Zhang | LoopGR 交替运行共享推荐解码器和轻量上下文更新器，再将较长的递归轨迹蒸馏给计算预算更低的模型。 |
| [Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](https://arxiv.org/abs/2610.30128)<br>[arXiv](https://arxiv.org/abs/2610.30128) · 2026-10 · Zhanshuo Cao · [代码](https://github.com/Elpmis117/LoopRec) | LoopRec 在推荐历史的每个物品位置学习退出决策，让共享模块把额外迭代留给需要更多计算的物品。 |
| [Depth through recurrence: Looped transformers for flow-matching TTS](https://arxiv.org/abs/2609.29768)<br>[arXiv](https://arxiv.org/abs/2609.29768) · 2026-09 · Jiabao Ai | 在流匹配语音合成中比较逐块连续重复与成组循环，并改变采样步数，观察权重复用顺序对可懂度的影响。 |
| [LoopICL: Looping a single transformer block to solve tabular tasks](https://arxiv.org/abs/2609.36108)<br>[arXiv](https://arxiv.org/abs/2609.36108) · 2026-09 · Amir Rezaei Balef · [代码](https://github.com/amirbalef/loopicl) | LoopICL 用单个共享模块同时细化表格单元与样本行的表示，并通过学习到的退出门控制推理预算。 |
| [Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG](https://arxiv.org/abs/2609.15498)<br>[arXiv](https://arxiv.org/abs/2609.15498) · 2026-09 · Pawel Olszowiec | 在相同训练流程下对比共享与非共享编码器，检验两者在十二导联心电图分类精度相近时，内部表示轨迹有何差异。 |
| [Looped Language Models Improve Compositional Tool Calling](https://arxiv.org/abs/2608.18171)<br>[arXiv](https://arxiv.org/abs/2608.18171) · 2026-08 · Andrei Cristian Popescu | 在相同微调配置下比较独立工具调用与存在依赖的调用序列，检验任务是否需要组合多个调用会怎样影响循环的收益。 |
| [LatentMT: Machine Translation with Latent Reasoning](https://arxiv.org/abs/2607.18618)<br>[arXiv](https://arxiv.org/abs/2607.18618) · 2026-07 · Wei-Rui Chen | LatentMT 将循环语言模型适配到 32 个翻译方向，并检验随着隐式推理步数增加，翻译质量何时趋于饱和。 |
| [LoopCoder: Scaling Code Intelligence via Looped Language Models](https://aclanthology.org/2026.findings-acl.796/)<br>[Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.796/) · 2026-07 · Jian Yang · [代码](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking/blob/main/modeling_iquestloopcoder.py) · [项目](https://ids-lab-asia.github.io/projects/loopcoder/) · [推理权重](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking) · [评测](https://github.com/IQuestLab/IQuest-Coder-V1) · [指令权重](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Instruct) | LoopCoder 把稠密检查点折叠成共享块，再用代码与文本继续预训练。指令版和推理版从这套方案出发。 |
| [Looped World Models](https://arxiv.org/abs/2606.18208)<br>[arXiv](https://arxiv.org/abs/2606.18208) · 2026-06 · Hongyuan Adam Lu | LoopWM 用一个共享 Transformer 模块反复细化环境隐状态，把推理轮数作为世界模型预测的计算预算。 |
| [Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition](https://arxiv.org/abs/2606.09357)<br>[arXiv](https://arxiv.org/abs/2606.09357) · 2026-06 · Thomas Rolland | 用语音识别编码器分别改变权重复用的位置与轮数，考察把循环放在不同编码阶段的影响。 |
| [Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers](https://arxiv.org/abs/2606.04678)<br>[arXiv](https://arxiv.org/abs/2606.04678) · 2026-06 · Yacouba Kaloga | LARM 在共享语音编码器中交替安排隐状态细化和 CTC 监督点，通过词错率观察增加推理深度的效果。 |

[返回主题目录](#topics)

<a id="topic-context"></a>

## 综述与相邻方法

深度循环与其他隐空间计算方法有哪些联系？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| [Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](https://arminazizi98.github.io/looped-lm-survey/looped-lm-survey.pdf)<br>[Preprints.org](https://doi.org/10.20944/preprints202610.1404.v1) · 2026-10 · Seyedarmin Azizi · [项目](https://arminazizi98.github.io/looped-lm-survey/) | 按训练计算量、模型大小、推理深度等控制变量整理已有结果。公开的文献库还能用来向前追溯早期论文。 |
| [A Survey on Latent Reasoning](https://arxiv.org/abs/2507.06203)<br>[arXiv](https://arxiv.org/abs/2507.06203) · 2025-07 · Rui-Jie Zhu · [项目](https://github.com/multimodal-art-projection/LatentCoT-Horizon/) | 这篇综述梳理了网络激活的递归更新、跨 token 位置的隐状态传递，以及推理轨迹压缩三类方法。 |
| [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769)<br>[COLM 2025](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2412.06769) · 2024-12 · Shibo Hao · [代码](https://github.com/facebookresearch/coconut) | Coconut 把最后的隐状态当作下一位置的输入嵌入。与在原位置反复经过共享层的模型对读，可以看清两种计算图。 |

[返回主题目录](#topics)

## 模型发布

**SenseNova-Loop-9B** 是一个拥有 32 层独立权重的图文解码器。默认配置把中间 24 层执行两次，总共执行 56 层。[模型卡与权重](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [代码](https://github.com/OpenSenseNova/SenseNova-Loop)

<a id="related-collections"></a>

[相关文献库](sources.md#related-collections)
