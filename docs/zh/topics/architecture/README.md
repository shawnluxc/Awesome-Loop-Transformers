<a id="topic-architecture"></a>

# 语言模型架构

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#topic-architecture) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-architecture)

沿深度共享哪些层，注意力、专家和循环状态分别放在哪里？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2612.03907"></a>[Recurloop Transformer: Superposition Across Depth and Tokens](https://arxiv.org/abs/2612.03907) | arXiv | [GitHub](https://github.com/zgcagi/Recurloop) |
| <a id="paper-2611.05234"></a>[ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234) | arXiv | [GitHub](https://github.com/OSU-NLP-Group/ARLoop) |
| <a id="paper-2611.06206"></a>[Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://arxiv.org/abs/2611.06206) | [BabyLM Workshop 2026](https://aclanthology.org/2026.babylm-main.43/) | — |
| <a id="paper-2611.07226"></a>[Loopback Transformer: Towards a Unified View of Residual Looped Transformers](https://arxiv.org/abs/2611.07226) | arXiv | [GitHub](https://github.com/yancyou/Loopback) |
| <a id="paper-2610.00673"></a>[Closing the Loop: Practical Training Recipes for Looped Language Models](https://arxiv.org/abs/2610.00673) | arXiv | [GitHub](https://github.com/ai-forever/OrbitLM) |
| <a id="paper-2609.09691"></a>[Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](https://arxiv.org/abs/2609.09691) | [BabyLM Workshop 2026](https://aclanthology.org/2026.babylm-main.70/) | [GitHub](https://github.com/Survivor613/BabyLM-2026) |
| <a id="paper-2609.18176"></a>[MoRE: Mixture of Reused Experts](https://arxiv.org/abs/2609.18176) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/52a599ccd90f6830ef316c65a60de0a7-Abstract-Conference.html) | [GitHub](https://github.com/EricQiu6/MoRE) |
| <a id="paper-2610.00541"></a>[Random Recursive Models](https://arxiv.org/abs/2610.00541) | arXiv | — |
| <a id="paper-2608.15062"></a>[Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](https://arxiv.org/abs/2608.15062) | arXiv | [GitHub](https://github.com/Amr-Hegazy1/gated-recurrent-transformer) |
| <a id="paper-2608.14290"></a>[Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://arxiv.org/abs/2608.14290) | arXiv | [Hugging Face](https://huggingface.co/internlm/Intern-S2-Mobius/blob/main/modeling_interns2_mobius.py) |
| <a id="paper-2608.03624"></a>[LoopMTP: A looped transformer guided by latent multi-token prediction](https://arxiv.org/abs/2608.03624) | arXiv | — |
| <a id="paper-2607.13491"></a>[DeepLoop: Depth Scaling for Looped Transformers](https://arxiv.org/abs/2607.13491) | arXiv | [GitHub](https://github.com/yifanzhang-pro/DeepLoop) |
| <a id="paper-2607.00341"></a>[DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning](https://arxiv.org/abs/2607.00341) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155886) | — |
| <a id="paper-2607.27656"></a>[Looped Transformers with Source-Centered State Evolution](https://arxiv.org/abs/2607.27656) | arXiv | — |
| <a id="paper-2607.17843"></a>[Mobius Learning: Cyclic Depth Folding in Transformers](https://arxiv.org/abs/2607.17843) | arXiv | — |
| <a id="paper-2607.22083"></a>[Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/abs/2607.22083) | arXiv | [Hugging Face](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) |
| <a id="paper-2606.04438"></a>[LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://arxiv.org/abs/2606.04438) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2160/) | — |
| <a id="paper-2606.01495"></a>[CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](https://arxiv.org/abs/2606.01495) | arXiv | [GitHub](https://github.com/ccapps42/CART) |
| <a id="paper-2605.20670"></a>[LT2: Linear-Time Looped Transformers](https://arxiv.org/abs/2605.20670) | arXiv | [GitHub](https://github.com/chili-lab/LT2) |
| <a id="paper-2604.14442"></a>[Hierarchical vs. Flat Iteration in Shared-Weight Transformers](https://arxiv.org/abs/2604.14442) | arXiv | — |
| <a id="paper-2604.21254"></a>[Hyperloop Transformers](https://arxiv.org/abs/2604.21254) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/ccab2a323224d874f920cc52bf528e2e-Abstract-Conference.html) | — |
| <a id="paper-2604.01220"></a>[Universal YOCO for Efficient Depth Scaling](https://arxiv.org/abs/2604.01220) | arXiv | — |
| <a id="paper-2603.04971"></a>[Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation](https://arxiv.org/abs/2603.04971) | arXiv | — |
| <a id="paper-2603.10544"></a>[SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](https://arxiv.org/abs/2603.10544) | arXiv | [GitHub](https://github.com/guillaume-osmo/autoresearch-mlx) |
| <a id="paper-2602.11698"></a>[SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](https://arxiv.org/abs/2602.11698) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.1602/) | — |
| <a id="paper-2601.21582"></a>[Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves](https://arxiv.org/abs/2601.21582) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150663) | — |

<details>
<summary>阅读笔记与资源 (26)</summary>

**Recurloop Transformer: Superposition Across Depth and Tokens**<br>
*Wenjun Feng，2026 年 12 月*

在前置层与输出层之间反复执行同一组 Transformer 核心层。单独的反馈流携带上一词元的状态，不替换当前词元流。可对照单遍解码与全前缀解码。

[权重](https://huggingface.co/zgcagi/Recurloop-113M) · [权重](https://huggingface.co/zgcagi/Recurloop-1.3B)

**ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals**<br>
*Yuekun Yao，2026 年 11 月*

在每次更新时对以往各层的表示做注意力。小模型实验先比较残差设计和循环次数，再扩展到更大规模。

[权重](https://huggingface.co/osunlp/ARLoop-1.2B)

**Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining**<br>
*Daichi Hotta，2026 年 11 月*

在 BabyLM 的一亿词预算下，循环堆栈改善了纯文本语法成绩。引入图像前缀时，训练语料的组成也随之变化。

**Loopback Transformer: Towards a Unified View of Residual Looped Transformers**<br>
*Xuan Ouyang，2026 年 11 月*

反复运行同一组 Transformer 层，分别保留每层的更新量，由读出模块重新分配权重，不改变共享层本身。

**Closing the Loop: Practical Training Recipes for Looped Language Models**<br>
*Andrei Marchenko，2026 年 9 月*

比较从头训练循环模型与改造 Qwen 两条路线。后者学习输入混合系数并平滑退出损失，两者都有稠密模型对照。

[权重](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking)

**Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling**<br>
*Tingshuo Fan，2026 年 9 月*

Looped GPT-BERT 在小规模英语语料上比较掩码与因果目标的配比和循环次数，所得效果随语言任务而变化。

[权重](https://huggingface.co/Survivor613/BabyLM2026-Strict-Small-looped_GPT-BERT)

**MoRE: Mixture of Reused Experts**<br>
*Eric S. Qiu，2026 年 9 月*

MoRE 让相邻层共用专家池，同时保留各自的路由器，并用深度嵌入标识当前是哪个层在访问专家。

**Random Recursive Models**<br>
*Jama Hussein Mohamud，2026 年 9 月*

Random Recursive Models 为每个样本的每一步有放回地抽取层，把层的执行顺序也纳入参数复用的比较。

**Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation**<br>
*Amr Hegazy，2026 年 8 月*

共享核心每轮接收前置堆栈输出和重新采样的噪声，再通过门控更新。对照实验区分了等 FLOPs 和等训练词元数。

**Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning**<br>
*Kai Chen，2026 年 8 月*

Mobius 以共享前馈网络存储知识，让注意力模块反复查询。论文同时给出从头预训练和在已有模型上继续训练的结果。

[权重](https://huggingface.co/internlm/Intern-S2-Mobius)

**LoopMTP: A looped transformer guided by latent multi-token prediction**<br>
*Behzad Shomali，2026 年 8 月*

LoopMTP 让不同循环深度的状态分别对齐不同距离的未来词元嵌入，将多词元预测变成逐轮训练信号。

**DeepLoop: Depth Scaling for Looped Transformers**<br>
*Shuzhen Li，2026 年 7 月*

DeepLoop 按模块被重复访问的次数调整残差缩放，并以 GPT 式模型的消融检验启用循环后的影响。

[项目](https://yifanzhang-pro.github.io/DeepLoop)

**DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning**<br>
*Hengyu Fu，2026 年 7 月*

在两跳检索中，DiscoLoop 把离散嵌入和连续状态一同传给下一轮，使第二跳能利用第一跳找到的中间实体。

**Looped Transformers with Source-Centered State Evolution**<br>
*Bum Jun Kim，2026 年 7 月*

模型围绕由输入决定的锚点更新偏移量。零偏移按构造就是不动点，其他隐状态仍可继续演化。

**Mobius Learning: Cyclic Depth Folding in Transformers**<br>
*Tongtian Zhu，2026 年 7 月*

Mobius Learning 为不同数据流循环平移层的执行顺序，使同一块承担不同深度的角色，并与固定顺序的循环对照。

**Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model**<br>
*Nanbeige Lab，2026 年 7 月*

Nanbeige 在 28T token 上预训练重复执行共享层堆栈的 3B 模型。比较不同权重时还要区分随后的智能体训练。

[后训练权重](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) · [基础权重](https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base)

**LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling**<br>
*Wenkai Chen，2026 年 6 月*

LoopMoE 按词元状态和循环编号调节归一化，并在参数量、每词元 FLOPs 及活跃子层比例匹配时比较稀疏模型。

**CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability**<br>
*Chad A. Capps，2026 年 5 月*

CART 在各轮复用前置堆栈产生的键和值。即使循环门控稳定，与参数量匹配的稠密对照仍有差距。

**LT2: Linear-Time Looped Transformers**<br>
*Chunyuan Deng，2026 年 5 月*

LT2 比较共享循环中的线性注意力与稀疏注意力。前者可反复细化记忆，后者能随轮次扩大感受野。

[权重](https://huggingface.co/chili-lab/Ouro-hybrid-1.4B)

**Hierarchical vs. Flat Iteration in Shared-Weight Transformers**<br>
*Sang-Il Han，2026 年 4 月*

一个模块每步执行，另一个模块隔几步执行。参数量匹配的 Universal Transformer 对照检验了这种快慢分工。

**Hyperloop Transformers**<br>
*Abbas Zeitoun，2026 年 4 月*

Hyperloop 在共享中间堆栈的相邻两次执行之间加入超连接，以较少的附加参数扩展跨轮传递的残差状态。

**Universal YOCO for Efficient Depth Scaling**<br>
*Yutao Sun，2026 年 4 月*

Universal YOCO 将循环放在自解码器的浅层注意力中，保留双解码器架构的全局缓存。

**Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation**<br>
*Yilong Chen，2026 年 3 月*

MOUE 在不同深度轮换共享专家的分配，并跟踪路由轨迹，使同一组物理专家能服务堆栈中的不同位置。

**SCORE: Replacing Layer Stacking with Contractive Recurrent Depth**<br>
*Guillaume Godin，2026 年 3 月*

SCORE 用显式步长混合旧状态与共享模块的输出，论文中的语言建模实验采用 nanoGPT。

**SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion**<br>
*Chengting Yu，2026 年 2 月*

SpiralFormer 在循环中改变词元分辨率，用探针检验同一套权重在不同尺度和轮次是否会形成不同分工。

**Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves**<br>
*Jonas Knupp，2026 年 1 月*

Dreamer 在序列注意力和稀疏专家注意力之外引入跨深度注意力，并用 FLOPs、参数量和内存均匹配的基线进行比较。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2512.12880"></a>[Improving Recursive Transformers with Mixture of LoRAs](https://arxiv.org/abs/2512.12880) | arXiv | [Hugging Face](https://huggingface.co/nlpie/modernalbert-large-v1.0/blob/main/modeling_modernalbert.py) |
| <a id="paper-2510.07739"></a>[MeSH: Memory-as-State-Highways for Recursive Transformers](https://arxiv.org/abs/2510.07739) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ef12378d988ef4dac37b200d1906056a-Abstract-Conference.html) | [GitHub](https://github.com/LivingFutureLab/MeSH) |
| <a id="paper-2510.25741"></a>[Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741) | arXiv | [Hugging Face](https://huggingface.co/ByteDance/Ouro-1.4B/blob/main/modeling_ouro.py) |
| <a id="paper-2505.01855"></a>[Intra-Layer Recurrence in Transformers for Language Modeling](https://arxiv.org/abs/2505.01855) | [Canadian AI 2025](https://caiac.pubpub.org/pub/reqqqozg/release/1) | [GitHub](https://github.com/ant-8/Layer-Recurrent-Transformers) |
| <a id="paper-2502.13181"></a>[RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/abs/2502.13181) | [Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1182/) | [GitHub](https://github.com/eldor-fozilov/ringformer) |
| <a id="paper-2502.05171"></a>[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html) | [GitHub](https://github.com/seal-rg/recurrent-pretraining) |

<details>
<summary>阅读笔记与资源 (6)</summary>

**Improving Recursive Transformers with Mixture of LoRAs**<br>
*Mohammadmahdi Nouriborji，2025 年 12 月*

ModernALBERT 在共享前馈层中按词元选择低秩适配器，并测试了推理时合并适配器的效果。

[权重](https://huggingface.co/collections/nlpie/modern-recursive-transformers)

**MeSH: Memory-as-State-Highways for Recursive Transformers**<br>
*Chengting Yu，2025 年 10 月*

MeSH 用显式缓冲区保存中间状态，并通过路由器选择状态。论文用探针检验不同循环是否形成分工。

**Scaling Latent Reasoning via Looped Language Models**<br>
*Rui-Jie Zhu，2025 年 10 月*

Ouro 在预训练时学习如何分配循环深度。Base 和 Thinking 两种发布版本可用于不同的对照实验。

[项目](https://ouro-llm.github.io/) · [基础权重](https://huggingface.co/ByteDance/Ouro-1.4B) · [推理权重](https://huggingface.co/ByteDance/Ouro-1.4B-Thinking)

**Intra-Layer Recurrence in Transformers for Language Modeling**<br>
*Anthony Nguyen，2025 年 5 月*

这项工作在单次前向中为各层分配独立的重复次数，实验所用模型受益于给较早的层分配更多轮次。

**RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals**<br>
*Jaemu Heo，2025 年 2 月*

RingFormer 用低秩矩阵生成随输入变化的深度信号，使同一个循环层在不同轮次执行不同的变换。

**Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach**<br>
*Jonas Geiping，2025 年 2 月*

Huginn 在输入与输出层之间反复运行共享核心。同一份公开权重即可用来测不同推理深度。

[权重](https://huggingface.co/tomg-group-umd/huginn-0125)

</details>

## 2024

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2405.16039"></a>[MoEUT: Mixture-of-Experts Universal Transformers](https://arxiv.org/abs/2405.16039) | [NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html) | [GitHub](https://github.com/robertcsordas/moeut) |
| <a id="paper-2402.14905"></a>[MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases](https://arxiv.org/abs/2402.14905) | [ICML 2024](https://proceedings.mlr.press/v235/liu24ce.html) | [GitHub](https://github.com/facebookresearch/MobileLLM) |

<details>
<summary>阅读笔记 (2)</summary>

**MoEUT: Mixture-of-Experts Universal Transformers**<br>
*Róbert Csordás，2024 年 5 月*

MoEUT 给跨层共享的 Transformer 加入稀疏激活的专家。与稠密模型比较时需要同时记录总参数和每次激活的参数。

**MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases**<br>
*Zechun Liu，2024 年 2 月*

MobileLLM 的块共享变体会紧接着再执行同一块。与原有深窄移动端基线对照，可单独判断这一策略的作用。

</details>
