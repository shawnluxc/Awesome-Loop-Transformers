# 论文目录

[返回首页](../README.zh-CN.md) · [English catalog](papers.md) · [有代码的论文](code.md) · [实验原表对照](comparisons.md) · [推荐论文](../CONTRIBUTING.md)

选择主题可阅读该方向的论文。也可以在本页搜索论文标题，点击标题查看出处、代码和导读。

<a id="topics"></a>

## 按主题浏览

| 方向 | 篇数 | 代码 | 阅读问题 |
| --- | ---: | ---: | --- |
| [基础与早期层共享](topics/foundations.zh-CN.md) | 12 | [7](code.md#code-foundations) | 共享层、重复注意力和可学习的停止机制是怎样进入 Transformer 的？ |
| [表达能力与算法学习](topics/theory.zh-CN.md) | 18 | [7](code.md#code-theory) | 在什么内存与长度假设下，共享块能表示或学会哪些计算？ |
| [语言模型架构](topics/architecture.zh-CN.md) | 32 | [19](code.md#code-architecture) | 沿深度共享哪些层，注意力、专家和循环状态分别放在哪里？ |
| [预训练、稳定性与缩放律](topics/scaling.zh-CN.md) | 19 | [14](code.md#code-scaling) | 改变训练数据量、计算量和循环次数后，多一轮计算还值多少？ |
| [模型改造与后训练](topics/adaptation.zh-CN.md) | 18 | [10](code.md#code-adaptation) | 怎样给已有检查点加入循环核心，又怎样在后训练中改进它？ |
| [自适应深度与停止机制](topics/adaptive.zh-CN.md) | 16 | [12](code.md#code-adaptive) | 哪些 token 或样本值得多算一轮，谁来决定何时停止？ |
| [解码、缓存与执行系统](topics/systems.zh-CN.md) | 31 | [13](code.md#code-systems) | 共享缓存、投机解码、批处理和量化会怎样改变延迟与显存？ |
| [机制分析与评测](topics/analysis.zh-CN.md) | 25 | [11](code.md#code-analysis) | 循环内部改变了什么，何时继续增加深度也没有收益？ |
| [递归推理与谜题求解](topics/recursive.zh-CN.md) | 20 | [12](code.md#code-recursive) | 小型求解器怎样在谜题和算法任务上逐轮修正候选答案？ |
| [视觉与多模态](topics/vision.zh-CN.md) | 27 | [14](code.md#code-vision) | 新一轮计算发生在图像编码器、语言解码器，还是多模态状态上？ |
| [扩散与流模型](topics/diffusion.zh-CN.md) | 12 | [4](code.md#code-diffusion) | 一次调用去噪器会复用哪些计算，它与采样步数如何配合？ |
| [语音、翻译及其他应用](topics/applications.zh-CN.md) | 13 | [3](code.md#code-applications) | 在哪些任务中，对同一表示多算几轮值得付出额外开销？ |
| [综述与相邻方法](topics/context.zh-CN.md) | 3 | [1](code.md#code-context) | 深度循环与其他隐空间计算方法有哪些联系？ |

<a id="topic-foundations"></a>
<a id="foundations-and-theory"></a>

## 基础与早期层共享

[阅读本主题](topics/foundations.zh-CN.md)

- [Sparse Universal Transformer](topics/foundations.zh-CN.md#paper-2310.07096)
- [Recurrent multiple shared layers in Depth for Neural Machine Translation](topics/foundations.zh-CN.md#paper-2108.10417)
- [PonderNet: Learning to Ponder](topics/foundations.zh-CN.md#paper-2107.05407)
- [Staircase Attention for Recurrent Processing of Sequences](topics/foundations.zh-CN.md#paper-2106.04279)
- [Lessons on Parameter Sharing across Layers in Transformers](topics/foundations.zh-CN.md#paper-2104.06022)
- [Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](topics/foundations.zh-CN.md#paper-2101.00234)
- [Balancing Cost and Benefit with Tied-Multi Transformers](topics/foundations.zh-CN.md#paper-2002.08614)
- [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](topics/foundations.zh-CN.md#paper-1909.11942)
- [Deep Equilibrium Models](topics/foundations.zh-CN.md#paper-1909.01377)
- [Recurrent Stacking of Layers for Compact Neural Machine Translation Models](topics/foundations.zh-CN.md#paper-1807.05353)
- [Universal Transformers](topics/foundations.zh-CN.md#paper-1807.03819)
- [Adaptive Computation Time for Recurrent Neural Networks](topics/foundations.zh-CN.md#paper-1603.08983)

[返回主题目录](#topics)

<a id="topic-theory"></a>

## 表达能力与算法学习

[阅读本主题](topics/theory.zh-CN.md)

- [How to build and train your recurrent-depth model: A fixed-point perspective](topics/theory.zh-CN.md#paper-2611.31513)
- [Learning to Extrapolate in Depth with Looped Transformers](topics/theory.zh-CN.md#paper-2610.14456)
- [Looped Transformers as Optimizers](topics/theory.zh-CN.md#paper-2609.37379)
- [Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](topics/theory.zh-CN.md#paper-2605.30757)
- [Looped Transformers with Layer Normalization Provably Learn the Power Method](topics/theory.zh-CN.md#paper-2606.00605)
- [Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](topics/theory.zh-CN.md#paper-2605.06609)
- [Stability and Generalization in Looped Transformers](topics/theory.zh-CN.md#paper-2604.15259)
- [To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](topics/theory.zh-CN.md#paper-2505.19245)
- [Reasoning with Latent Thoughts: On the Power of Looped Transformers](topics/theory.zh-CN.md#paper-2502.17416)
- [Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](topics/theory.zh-CN.md#paper-2501.10688)
- [Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](topics/theory.zh-CN.md#paper-2410.11268)
- [Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](topics/theory.zh-CN.md#paper-2410.08292)
- [On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](topics/theory.zh-CN.md#paper-2410.01405)
- [On the Role of Depth and Looping for In-Context Learning with Task Diversity](topics/theory.zh-CN.md#paper-2410.21698)
- [Looped Transformers for Length Generalization](topics/theory.zh-CN.md#paper-2409.15647)
- [Simulation of Graph Algorithms with Looped Transformers](topics/theory.zh-CN.md#paper-2402.01107)
- [Looped Transformers are Better at Learning Learning Algorithms](topics/theory.zh-CN.md#paper-2311.12424)
- [Looped Transformers as Programmable Computers](topics/theory.zh-CN.md#paper-2301.13196)

[返回主题目录](#topics)

<a id="topic-architecture"></a>
<a id="language-models-and-pretraining"></a>

## 语言模型架构

[阅读本主题](topics/architecture.zh-CN.md)

- [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](topics/architecture.zh-CN.md#paper-2611.05234)
- [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](topics/architecture.zh-CN.md#paper-2611.06206)
- [Closing the Loop: Practical Training Recipes for Looped Language Models](topics/architecture.zh-CN.md#paper-2610.00673)
- [Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](topics/architecture.zh-CN.md#paper-2609.09691)
- [MoRE: Mixture of Reused Experts](topics/architecture.zh-CN.md#paper-2609.18176)
- [Random Recursive Models](topics/architecture.zh-CN.md#paper-2610.00541)
- [Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](topics/architecture.zh-CN.md#paper-2608.15062)
- [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](topics/architecture.zh-CN.md#paper-2608.14290)
- [LoopMTP: A looped transformer guided by latent multi-token prediction](topics/architecture.zh-CN.md#paper-2608.03624)
- [DeepLoop: Depth Scaling for Looped Transformers](topics/architecture.zh-CN.md#paper-2607.13491)
- [DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning](topics/architecture.zh-CN.md#paper-2607.00341)
- [Looped Transformers with Source-Centered State Evolution](topics/architecture.zh-CN.md#paper-2607.27656)
- [Mobius Learning: Cyclic Depth Folding in Transformers](topics/architecture.zh-CN.md#paper-2607.17843)
- [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](topics/architecture.zh-CN.md#paper-2607.22083)
- [LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](topics/architecture.zh-CN.md#paper-2606.04438)
- [CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](topics/architecture.zh-CN.md#paper-2606.01495)
- [LT2: Linear-Time Looped Transformers](topics/architecture.zh-CN.md#paper-2605.20670)
- [Hierarchical vs. Flat Iteration in Shared-Weight Transformers](topics/architecture.zh-CN.md#paper-2604.14442)
- [Hyperloop Transformers](topics/architecture.zh-CN.md#paper-2604.21254)
- [Universal YOCO for Efficient Depth Scaling](topics/architecture.zh-CN.md#paper-2604.01220)
- [Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation](topics/architecture.zh-CN.md#paper-2603.04971)
- [SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](topics/architecture.zh-CN.md#paper-2603.10544)
- [SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](topics/architecture.zh-CN.md#paper-2602.11698)
- [Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves](topics/architecture.zh-CN.md#paper-2601.21582)
- [Improving Recursive Transformers with Mixture of LoRAs](topics/architecture.zh-CN.md#paper-2512.12880)
- [MeSH: Memory-as-State-Highways for Recursive Transformers](topics/architecture.zh-CN.md#paper-2510.07739)
- [Scaling Latent Reasoning via Looped Language Models](topics/architecture.zh-CN.md#paper-2510.25741)
- [Intra-Layer Recurrence in Transformers for Language Modeling](topics/architecture.zh-CN.md#paper-2505.01855)
- [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](topics/architecture.zh-CN.md#paper-2502.13181)
- [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](topics/architecture.zh-CN.md#paper-2502.05171)
- [MoEUT: Mixture-of-Experts Universal Transformers](topics/architecture.zh-CN.md#paper-2405.16039)
- [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases](topics/architecture.zh-CN.md#paper-2402.14905)

[返回主题目录](#topics)

<a id="topic-scaling"></a>

## 预训练、稳定性与缩放律

[阅读本主题](topics/scaling.zh-CN.md)

- [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](topics/scaling.zh-CN.md#paper-2610.40325)
- [Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](topics/scaling.zh-CN.md#paper-2610.01153)
- [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](topics/scaling.zh-CN.md#paper-2610.23036)
- [Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](topics/scaling.zh-CN.md#paper-2610.06833)
- [How to Loop MoE: Flatten the Experts, Untie the Attention](topics/scaling.zh-CN.md#paper-2609.35751)
- [Scaling Laws for Looped Mixture of Experts](topics/scaling.zh-CN.md#paper-2609.40316)
- [SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](topics/scaling.zh-CN.md#paper-2609.01343)
- [What Makes Recurrence Effective in Looped Language Models?](topics/scaling.zh-CN.md#paper-2609.36636)
- [Squeezing More from Limited Data with Recursive Transformers](topics/scaling.zh-CN.md#paper-2608.26973)
- [Loop the Loopies!](topics/scaling.zh-CN.md#paper-2607.16051)
- [Reproducing Recurrent Transformers: The CoTFormer](topics/scaling.zh-CN.md#paper-2607.19405)
- [Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](topics/scaling.zh-CN.md#paper-2606.18524)
- [Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](topics/scaling.zh-CN.md#paper-2606.16825)
- [A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](topics/scaling.zh-CN.md#paper-2605.30202)
- [Simply Stabilizing the Loop via Fully Looped Transformer](topics/scaling.zh-CN.md#paper-2605.18797)
- [Sparse Layers are Critical to Scaling Looped Language Models](topics/scaling.zh-CN.md#paper-2605.09165)
- [Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](topics/scaling.zh-CN.md#paper-2605.26733)
- [How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](topics/scaling.zh-CN.md#paper-2604.21106)
- [Parcae: Scaling Laws For Stable Looped Language Models](topics/scaling.zh-CN.md#paper-2604.12946)

[返回主题目录](#topics)

<a id="topic-adaptation"></a>
<a id="adaptation-reasoning-and-depth-allocation"></a>

## 模型改造与后训练

[阅读本主题](topics/adaptation.zh-CN.md)

- [Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](topics/adaptation.zh-CN.md#paper-2611.04663)
- [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](topics/adaptation.zh-CN.md#paper-2611.33468)
- [Loop Dropout: Regularizing Shared Updates in Looped Language Models](topics/adaptation.zh-CN.md#paper-2609.34218)
- [Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](topics/adaptation.zh-CN.md#paper-2608.08113)
- [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](topics/adaptation.zh-CN.md#paper-2607.25915)
- [Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](topics/adaptation.zh-CN.md#paper-2608.11233)
- [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](topics/adaptation.zh-CN.md#paper-2606.31779)
- [Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](topics/adaptation.zh-CN.md#paper-2606.06574)
- [LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](topics/adaptation.zh-CN.md#paper-2605.11011)
- [Training-Free Looped Transformers](topics/adaptation.zh-CN.md#paper-2605.23872)
- [Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](topics/adaptation.zh-CN.md#paper-2604.02051)
- [LoopRPT: Reinforcement Pre-Training for Looped Language Models](topics/adaptation.zh-CN.md#paper-2603.19714)
- [Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](topics/adaptation.zh-CN.md#paper-2602.14759)
- [Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](topics/adaptation.zh-CN.md#paper-2602.10520)
- [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](topics/adaptation.zh-CN.md#paper-2511.07384)
- [Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](topics/adaptation.zh-CN.md#paper-2510.07358)
- [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](topics/adaptation.zh-CN.md#paper-2501.18596)
- [Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](topics/adaptation.zh-CN.md#paper-2410.20672)

[返回主题目录](#topics)

<a id="topic-adaptive"></a>

## 自适应深度与停止机制

[阅读本主题](topics/adaptive.zh-CN.md)

- [Improving Test-Time Scaling with Adaptive Looped Transformers](topics/adaptive.zh-CN.md#paper-2609.35748)
- [RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](topics/adaptive.zh-CN.md#paper-2609.03379)
- [Scheduling Recursive Reasoning in Looped Transformers](topics/adaptive.zh-CN.md#paper-2609.36653)
- [T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](topics/adaptive.zh-CN.md#paper-2609.15160)
- [Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](topics/adaptive.zh-CN.md#paper-2607.14427)
- [Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](topics/adaptive.zh-CN.md#paper-2606.18206)
- [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](topics/adaptive.zh-CN.md#paper-2606.29983)
- [Solve the Loop: Attractor Models for Language and Reasoning](topics/adaptive.zh-CN.md#paper-2605.12466)
- [Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](topics/adaptive.zh-CN.md#paper-2604.21999)
- [AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](topics/adaptive.zh-CN.md#paper-2603.01914)
- [Adaptive Loops and Memory in Transformers: Think Harder or Know More?](topics/adaptive.zh-CN.md#paper-2603.08391)
- [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](topics/adaptive.zh-CN.md#paper-2602.11451)
- [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](topics/adaptive.zh-CN.md#paper-2511.08577)
- [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](topics/adaptive.zh-CN.md#paper-2507.10524)
- [Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](topics/adaptive.zh-CN.md#paper-2502.12214)
- [CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](topics/adaptive.zh-CN.md#paper-2310.10845)

[返回主题目录](#topics)

<a id="topic-systems"></a>
<a id="inference-and-serving"></a>

## 解码、缓存与执行系统

[阅读本主题](topics/systems.zh-CN.md)

- [A Pipeline-Parallel System for Depth-Recurrent Models](topics/systems.zh-CN.md#paper-2611.30581)
- [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](topics/systems.zh-CN.md#paper-2611.34492)
- [Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models](topics/systems.zh-CN.md#paper-2611.25369)
- [InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers](topics/systems.zh-CN.md#paper-2611.22426)
- [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](topics/systems.zh-CN.md#paper-2611.24301)
- [Looped Models are Fast Multi-Token Predictors](topics/systems.zh-CN.md#paper-2611.33896)
- [LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers](topics/systems.zh-CN.md#paper-2611.19649)
- [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](topics/systems.zh-CN.md#paper-2611.13378)
- [LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](topics/systems.zh-CN.md#paper-2611.19896)
- [One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](topics/systems.zh-CN.md#paper-2611.29092)
- [PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](topics/systems.zh-CN.md#paper-2611.30205)
- [BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](topics/systems.zh-CN.md#paper-2610.31633)
- [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](topics/systems.zh-CN.md#paper-2610.21594)
- [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](topics/systems.zh-CN.md#paper-2610.35556)
- [LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](topics/systems.zh-CN.md#paper-2610.16368)
- [RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models](topics/systems.zh-CN.md#paper-2610.13041)
- [ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](topics/systems.zh-CN.md#paper-2610.10381)
- [ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers](topics/systems.zh-CN.md#paper-2610.34427)
- [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](topics/systems.zh-CN.md#paper-2610.41825)
- [Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](topics/systems.zh-CN.md#paper-2609.27373)
- [FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](topics/systems.zh-CN.md#paper-2609.29812)
- [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](topics/systems.zh-CN.md#paper-2609.17184)
- [WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](topics/systems.zh-CN.md#paper-2609.23033)
- [Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](topics/systems.zh-CN.md#paper-2608.09444)
- [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](topics/systems.zh-CN.md#paper-2608.13987)
- [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](topics/systems.zh-CN.md#paper-2607.15456)
- [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](topics/systems.zh-CN.md#paper-2606.18023)
- [LoopQ: Quantization for Looped Language Models](topics/systems.zh-CN.md#paper-2605.16343)
- [Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](topics/systems.zh-CN.md#paper-2605.07721)
- [Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](topics/systems.zh-CN.md#paper-2510.14961)
- [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](topics/systems.zh-CN.md#paper-2510.24824)

[返回主题目录](#topics)

<a id="topic-analysis"></a>

## 机制分析与评测

[阅读本主题](topics/analysis.zh-CN.md)

- [What Makes Recurrence Generalize Across Lengths?](topics/analysis.zh-CN.md#paper-2611.29171)
- [When do stored facts become available in looped transformers?](topics/analysis.zh-CN.md#paper-2611.28808)
- [Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](topics/analysis.zh-CN.md#paper-2610.34639)
- [How Depth Growth and Looping Shape In-Context Learning in Language Models](topics/analysis.zh-CN.md#paper-2610.31421)
- [Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](topics/analysis.zh-CN.md#paper-2610.24135)
- [Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](topics/analysis.zh-CN.md#paper-2610.19768)
- [Monitoring latent reasoning in looped language models](topics/analysis.zh-CN.md#paper-2610.18127)
- [On the Chain-of-Thought Monitorability of Looped Language Models](topics/analysis.zh-CN.md#paper-2610.02741)
- [Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](topics/analysis.zh-CN.md#paper-2609.33144)
- [Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](topics/analysis.zh-CN.md#paper-2609.01924)
- [Prediction Dynamics in Depth-Recurrent Language Models](topics/analysis.zh-CN.md#paper-2609.21383)
- [Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](topics/analysis.zh-CN.md#paper-2609.16665)
- [Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](topics/analysis.zh-CN.md#paper-2609.39892)
- [Dynamical phase selection controls compute scaling in looped transformers](topics/analysis.zh-CN.md#paper-2608.26556)
- [Spectral Margins and Memory Routing in Looped Transformers](topics/analysis.zh-CN.md#paper-2607.10681)
- [When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](topics/analysis.zh-CN.md#paper-2607.20594)
- [Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](topics/analysis.zh-CN.md#paper-2606.24898)
- [One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](topics/analysis.zh-CN.md#paper-2605.17811)
- [A Mechanistic Analysis of Looped Reasoning Language Models](topics/analysis.zh-CN.md#paper-2604.11791)
- [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](topics/analysis.zh-CN.md#paper-2604.07822)
- [Step-resolved data attribution for looped transformers](topics/analysis.zh-CN.md#paper-2602.10097)
- [Understanding Dynamic Compute Allocation in Recurrent Transformers](topics/analysis.zh-CN.md#paper-2602.08864)
- [Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](topics/analysis.zh-CN.md#paper-2601.10242)
- [Two-Scale Latent Dynamics for Recurrent-Depth Transformers](topics/analysis.zh-CN.md#paper-2509.23314)
- [Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](topics/analysis.zh-CN.md#paper-2507.02199)

[返回主题目录](#topics)

<a id="topic-recursive"></a>

## 递归推理与谜题求解

[阅读本主题](topics/recursive.zh-CN.md)

- [Compute Time Scaling with Recursive Models for Combinatorial Optimization](topics/recursive.zh-CN.md#paper-2609.34585)
- [Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](topics/recursive.zh-CN.md#paper-2609.01449)
- [What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](topics/recursive.zh-CN.md#paper-2609.39967)
- [When Recursive Models Finish Computing](topics/recursive.zh-CN.md#paper-2609.26487)
- [Steering Recurrent Reasoners at Inference Time with Readout Feedback](topics/recursive.zh-CN.md#paper-2608.24136)
- [G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](topics/recursive.zh-CN.md#paper-2607.02491)
- [When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](topics/recursive.zh-CN.md#paper-2606.03741)
- [Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](topics/recursive.zh-CN.md#paper-2605.21488)
- [Probabilistic Tiny Recursive Model](topics/recursive.zh-CN.md#paper-2605.19943)
- [One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](topics/recursive.zh-CN.md#paper-2604.18839)
- [Symbol-Equivariant Recurrent Reasoning Models](topics/recursive.zh-CN.md#paper-2603.02193)
- [Tiny Autoregressive Recursive Models](topics/recursive.zh-CN.md#paper-2603.08082)
- [Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](topics/recursive.zh-CN.md#paper-2512.11847)
- [Universal Reasoning Model](topics/recursive.zh-CN.md#paper-2512.14693)
- [Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](topics/recursive.zh-CN.md#paper-2511.08653)
- [Test-time Adaptation of Tiny Recursive Models](topics/recursive.zh-CN.md#paper-2511.02886)
- [Less is More: Recursive Reasoning with Tiny Networks](topics/recursive.zh-CN.md#paper-2510.04871)
- [Hierarchical Reasoning Models: Perspectives and Misconceptions](topics/recursive.zh-CN.md#paper-2510.00355)
- [Hierarchical Reasoning Model](topics/recursive.zh-CN.md#paper-2506.21734)
- [Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](topics/recursive.zh-CN.md#paper-2502.15794)

[返回主题目录](#topics)

<a id="topic-vision"></a>
<a id="vision-and-multimodal-models"></a>

## 视觉与多模态

[阅读本主题](topics/vision.zh-CN.md)

- [LoopDVR: Looped Transformer for Efficient Dense Visual Recognition](topics/vision.zh-CN.md#paper-2611.32067)
- [LoopSight: Looped Vision Transformers with Gated Prediction Memory](topics/vision.zh-CN.md#paper-2611.28575)
- [Solv3R: 3D Looped Transformer as a Multi-view Solver](topics/vision.zh-CN.md#paper-2611.02857)
- [AdaLoop: Thinking with the Vision Encoder](topics/vision.zh-CN.md#paper-2610.21323)
- [Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models](topics/vision.zh-CN.md#paper-2610.30824)
- [One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts](topics/vision.zh-CN.md#paper-2610.12448)
- [Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks](topics/vision.zh-CN.md#paper-2610.34563)
- [Retrofitting Recurrent Vision-Language Models from Pretrained Backbones](topics/vision.zh-CN.md#paper-2610.22075)
- [LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking](topics/vision.zh-CN.md#paper-2609.33306)
- [LoopVL: Recurrent Visual Intelligence](topics/vision.zh-CN.md#paper-2609.38426)
- [MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models](topics/vision.zh-CN.md#paper-2610.08830)
- [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](topics/vision.zh-CN.md#paper-2608.13141)
- [Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision](topics/vision.zh-CN.md#paper-2608.04879)
- [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](topics/vision.zh-CN.md#paper-2607.28751)
- [Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers](topics/vision.zh-CN.md#paper-2607.00774)
- [TraceViT: Grounded Trace Supervision for Visual Abstract Reasoning](topics/vision.zh-CN.md#paper-2607.29586)
- [Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion](topics/vision.zh-CN.md#paper-CVPR2026-Li-Edge-RecViT)
- [Déjà View: Looping Transformers for Multi-View 3D Reconstruction](topics/vision.zh-CN.md#paper-2605.30215)
- [Investigating Single-Block Recurrence in Vision Transformers for Image Recognition](topics/vision.zh-CN.md#paper-2605.10661)
- [RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction](topics/vision.zh-CN.md#paper-2605.03999)
- [LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition](topics/vision.zh-CN.md#paper-2603.29057)
- [Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models](topics/vision.zh-CN.md#paper-2602.09080)
- [LoopViT: Scaling Visual ARC with Looped Transformers](topics/vision.zh-CN.md#paper-2602.02156)
- [Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning](topics/vision.zh-CN.md#paper-2602.07845)
- [MiniViT: Compressing Vision Transformers with Weight Multiplexing](topics/vision.zh-CN.md#paper-2204.07154)
- [Sliced Recursive Transformer](topics/vision.zh-CN.md#paper-2111.05297)
- [Perceiver: General Perception with Iterative Attention](topics/vision.zh-CN.md#paper-2103.03206)

[返回主题目录](#topics)

<a id="topic-diffusion"></a>

## 扩散与流模型

[阅读本主题](topics/diffusion.zh-CN.md)

- [Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](topics/diffusion.zh-CN.md#paper-2611.31977)
- [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](topics/diffusion.zh-CN.md#paper-2611.26275)
- [DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](topics/diffusion.zh-CN.md#paper-2611.30844)
- [Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](topics/diffusion.zh-CN.md#paper-2611.34199)
- [LiFT: Loop Flow Transformers](topics/diffusion.zh-CN.md#paper-2610.05538)
- [Looped Uniform Diffusion Language Models](topics/diffusion.zh-CN.md#paper-2610.30066)
- [LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](topics/diffusion.zh-CN.md#paper-2610.17877)
- [Looped Diffusion Transformer](topics/diffusion.zh-CN.md#paper-2609.40305)
- [Training-Free Hidden-State Refinement for Flow-Matching Image Generators](topics/diffusion.zh-CN.md#paper-2608.29160)
- [Recursive Scaling in Masked Diffusion Models](topics/diffusion.zh-CN.md#paper-2606.18022)
- [Looped Diffusion Language Models](topics/diffusion.zh-CN.md#paper-2605.26106)
- [ELT: Elastic Looped Transformers for Visual Generation](topics/diffusion.zh-CN.md#paper-2604.09168)

[返回主题目录](#topics)

<a id="topic-applications"></a>

## 语音、翻译及其他应用

[阅读本主题](topics/applications.zh-CN.md)

- [HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction](topics/applications.zh-CN.md#paper-2610.28339)
- [LAST: Looped Audio Spectrogram Transformer](topics/applications.zh-CN.md#paper-2610.01926)
- [LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](topics/applications.zh-CN.md#paper-2610.34157)
- [Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](topics/applications.zh-CN.md#paper-2610.30128)
- [Depth through recurrence: Looped transformers for flow-matching TTS](topics/applications.zh-CN.md#paper-2609.29768)
- [LoopICL: Looping a single transformer block to solve tabular tasks](topics/applications.zh-CN.md#paper-2609.36108)
- [Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG](topics/applications.zh-CN.md#paper-2609.15498)
- [Looped Language Models Improve Compositional Tool Calling](topics/applications.zh-CN.md#paper-2608.18171)
- [LatentMT: Machine Translation with Latent Reasoning](topics/applications.zh-CN.md#paper-2607.18618)
- [LoopCoder: Scaling Code Intelligence via Looped Language Models](topics/applications.zh-CN.md#paper-2026.findings-acl.796)
- [Looped World Models](topics/applications.zh-CN.md#paper-2606.18208)
- [Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition](topics/applications.zh-CN.md#paper-2606.09357)
- [Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers](topics/applications.zh-CN.md#paper-2606.04678)

[返回主题目录](#topics)

<a id="topic-context"></a>

## 综述与相邻方法

[阅读本主题](topics/context.zh-CN.md)

- [Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](topics/context.zh-CN.md#paper-10.20944-preprints202610.1404.v1)
- [A Survey on Latent Reasoning](topics/context.zh-CN.md#paper-2507.06203)
- [Training Large Language Models to Reason in a Continuous Latent Space](topics/context.zh-CN.md#paper-2412.06769)

[返回主题目录](#topics)

## 模型发布

**SenseNova-Loop-9B** 是一个拥有 32 层独立权重的图文解码器。默认配置把中间 24 层执行两次，总共执行 56 层。[模型卡与权重](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [代码](https://github.com/OpenSenseNova/SenseNova-Loop)

<a id="related-collections"></a>

[相关文献库](sources.md#related-collections)
