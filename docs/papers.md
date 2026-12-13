# Paper catalog

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [中文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-index) · [Benchmark comparisons](https://github.com/shawnluxc/Awesome-Loop-Transformers/blob/main/docs/comparisons.md) · [Suggest a paper](https://github.com/shawnluxc/Awesome-Loop-Transformers/blob/main/CONTRIBUTING.md)

Choose a topic to browse its papers, or find a title on this page and open its publication and code links.

<a id="topics"></a>

## Browse by topic

| Topic | Papers | Code | Reading question |
| --- | ---: | ---: | --- |
| [Foundations and early weight sharing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#topic-foundations) | 12 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-foundations) | How did tied layers, repeated attention and learned halting enter the Transformer architecture? |
| [Expressivity and algorithm learning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#topic-theory) | 18 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-theory) | Which computations can a repeated block represent or learn, and under what memory and length assumptions? |
| [Language model architectures](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#topic-architecture) | 34 | [21](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-architecture) | What is shared across depth, and where do attention, experts and recurrent state sit? |
| [Pretraining, stability and scaling laws](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#topic-scaling) | 21 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-scaling) | How do training tokens, FLOPs and recurrence change the value of another pass? |
| [Retrofitting and post-training](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#topic-adaptation) | 19 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptation) | How can a pretrained checkpoint gain or improve a recurrent core? |
| [Adaptive depth and halting](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#topic-adaptive) | 17 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptive) | Who gets an extra pass, and how does the model decide when to stop? |
| [Decoding, caching and execution](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#topic-systems) | 38 | [15](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-systems) | How do shared caches, speculation, batching and quantization affect latency and memory? |
| [Mechanistic analysis and evaluation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#topic-analysis) | 25 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-analysis) | What changes inside the loop, and when does extra depth stop helping? |
| [Recursive reasoning and puzzle solvers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#topic-recursive) | 20 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-recursive) | How do compact solvers update a proposed answer on puzzles and algorithmic tasks? |
| [Vision and multimodal models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#topic-vision) | 28 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-vision) | Does the image encoder, the language decoder or a multimodal state get another pass? |
| [Diffusion and flow models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#topic-diffusion) | 16 | [4](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion) | What is reused inside a denoiser call, and how does that interact with sampler steps? |
| [Speech, translation and other applications](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#topic-applications) | 13 | [3](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-applications) | Which task settings benefit from spending more computation on the same representation? |
| [Surveys and neighboring approaches](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#topic-context) | 3 | [1](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-context) | How does recurrent depth fit among other ways to compute in latent space? |

<a id="topic-foundations"></a>
<a id="foundations-and-theory"></a>

## Foundations and early weight sharing

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#topic-foundations)

- [Sparse Universal Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2310.07096)
- [Recurrent multiple shared layers in Depth for Neural Machine Translation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2108.10417)
- [PonderNet: Learning to Ponder](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2107.05407)
- [Staircase Attention for Recurrent Processing of Sequences](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2106.04279)
- [Lessons on Parameter Sharing across Layers in Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2104.06022)
- [Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2101.00234)
- [Balancing Cost and Benefit with Tied-Multi Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-2002.08614)
- [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-1909.11942)
- [Deep Equilibrium Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-1909.01377)
- [Recurrent Stacking of Layers for Compact Neural Machine Translation Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-1807.05353)
- [Universal Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-1807.03819)
- [Adaptive Computation Time for Recurrent Neural Networks](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#paper-1603.08983)

[Back to topics](#topics)

<a id="topic-theory"></a>

## Expressivity and algorithm learning

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#topic-theory)

- [How to build and train your recurrent-depth model: A fixed-point perspective](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2611.31513)
- [Learning to Extrapolate in Depth with Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2610.14456)
- [Looped Transformers as Optimizers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2609.37379)
- [Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2605.30757)
- [Looped Transformers with Layer Normalization Provably Learn the Power Method](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2606.00605)
- [Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2605.06609)
- [Stability and Generalization in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2604.15259)
- [To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2505.19245)
- [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2502.17416)
- [Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2501.10688)
- [Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2410.11268)
- [Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2410.08292)
- [On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2410.01405)
- [On the Role of Depth and Looping for In-Context Learning with Task Diversity](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2410.21698)
- [Looped Transformers for Length Generalization](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2409.15647)
- [Simulation of Graph Algorithms with Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2402.01107)
- [Looped Transformers are Better at Learning Learning Algorithms](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2311.12424)
- [Looped Transformers as Programmable Computers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#paper-2301.13196)

[Back to topics](#topics)

<a id="topic-architecture"></a>
<a id="language-models-and-pretraining"></a>

## Language model architectures

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#topic-architecture)

- [Recurloop Transformer: Superposition Across Depth and Tokens](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2612.03907)
- [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2611.05234)
- [Loop Before You Leap: What Recurrent Depth Can and Cannot Buy in Data-Limited Pretraining](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2611.06206)
- [Loopback Transformer: Towards a Unified View of Residual Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2611.07226)
- [Closing the Loop: Practical Training Recipes for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2610.00673)
- [Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2609.09691)
- [MoRE: Mixture of Reused Experts](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2609.18176)
- [Random Recursive Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2610.00541)
- [Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2608.15062)
- [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2608.14290)
- [LoopMTP: A looped transformer guided by latent multi-token prediction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2608.03624)
- [DeepLoop: Depth Scaling for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2607.13491)
- [DiscoLoop: Looping Discrete Embeddings and Continuous Hidden States for Multi-hop Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2607.00341)
- [Looped Transformers with Source-Centered State Evolution](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2607.27656)
- [Mobius Learning: Cyclic Depth Folding in Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2607.17843)
- [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2607.22083)
- [LoopMoE: Unifying Iterative Computation with Mixture-of-Experts for Language Modeling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2606.04438)
- [CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2606.01495)
- [LT2: Linear-Time Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2605.20670)
- [Hierarchical vs. Flat Iteration in Shared-Weight Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2604.14442)
- [Hyperloop Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2604.21254)
- [Universal YOCO for Efficient Depth Scaling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2604.01220)
- [Mixture of Universal Experts: Scaling Virtual Width via Depth-Width Transformation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2603.04971)
- [SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2603.10544)
- [SpiralFormer: Looped Transformers Can Learn Hierarchical Dependencies via Multi-Resolution Recursion](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2602.11698)
- [Depth-Recurrent Attention Mixture (Dreamer): Giving Latent Reasoning the Attention it Deserves](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2601.21582)
- [Improving Recursive Transformers with Mixture of LoRAs](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2512.12880)
- [MeSH: Memory-as-State-Highways for Recursive Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2510.07739)
- [Scaling Latent Reasoning via Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2510.25741)
- [Intra-Layer Recurrence in Transformers for Language Modeling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2505.01855)
- [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2502.13181)
- [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2502.05171)
- [MoEUT: Mixture-of-Experts Universal Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2405.16039)
- [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#paper-2402.14905)

[Back to topics](#topics)

<a id="topic-scaling"></a>

## Pretraining, stability and scaling laws

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#topic-scaling)

- [Scaling Looped Language Models: Regularization and Efficiency in Depth](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2612.13385)
- [Loop-Count Schedules in Looped Transformers: An Empirical Study](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2611.29704)
- [How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2610.40325)
- [Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2610.01153)
- [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2610.23036)
- [Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2610.06833)
- [How to Loop MoE: Flatten the Experts, Untie the Attention](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2609.35751)
- [Scaling Laws for Looped Mixture of Experts](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2609.40316)
- [SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2609.01343)
- [What Makes Recurrence Effective in Looped Language Models?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2609.36636)
- [Squeezing More from Limited Data with Recursive Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2608.26973)
- [Loop the Loopies!](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2607.16051)
- [Reproducing Recurrent Transformers: The CoTFormer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2607.19405)
- [Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2606.18524)
- [Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2606.16825)
- [A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2605.30202)
- [Simply Stabilizing the Loop via Fully Looped Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2605.18797)
- [Sparse Layers are Critical to Scaling Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2605.09165)
- [Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2605.26733)
- [How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2604.21106)
- [Parcae: Scaling Laws For Stable Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#paper-2604.12946)

[Back to topics](#topics)

<a id="topic-adaptation"></a>
<a id="adaptation-reasoning-and-depth-allocation"></a>

## Retrofitting and post-training

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#topic-adaptation)

- [Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2612.03067)
- [Best-of-Depth: Learning Exploratory Dynamics in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2611.04663)
- [Learning from Recurrence: Internalizing Depth-Induced Preferences in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2611.33468)
- [Loop Dropout: Regularizing Shared Updates in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2609.34218)
- [Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2608.08113)
- [Penelope: Localized Latent Recurrence for Efficient Structured Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2607.25915)
- [Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2608.11233)
- [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2606.31779)
- [Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2606.06574)
- [LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2605.11011)
- [Training-Free Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2605.23872)
- [Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2604.02051)
- [LoopRPT: Reinforcement Pre-Training for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2603.19714)
- [Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2602.14759)
- [Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2602.10520)
- [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2511.07384)
- [Encode, Think, Decode: Scaling test-time reasoning with recursive latent thoughts](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2510.07358)
- [DeltaLLM: Compress LLMs with Low-Rank Deltas between Shared Weights](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2501.18596)
- [Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#paper-2410.20672)

[Back to topics](#topics)

<a id="topic-adaptive"></a>

## Adaptive depth and halting

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#topic-adaptive)

- [Closing the Loop with Fixed-Point Self-Attention](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2611.40535)
- [Improving Test-Time Scaling with Adaptive Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2609.35748)
- [RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2609.03379)
- [Scheduling Recursive Reasoning in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2609.36653)
- [T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2609.15160)
- [Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2607.14427)
- [Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2606.18206)
- [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2606.29983)
- [Solve the Loop: Attractor Models for Language and Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2605.12466)
- [Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2604.21999)
- [AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2603.01914)
- [Adaptive Loops and Memory in Transformers: Think Harder or Know More?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2603.08391)
- [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2602.11451)
- [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2511.08577)
- [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2507.10524)
- [Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2502.12214)
- [CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#paper-2310.10845)

[Back to topics](#topics)

<a id="topic-systems"></a>
<a id="inference-and-serving"></a>

## Decoding, caching and execution

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#topic-systems)

- [DLA: Decomposed Latent Attention for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2612.02990)
- [LoopD: Diffusion Drafting for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2612.03418)
- [LoopMax: Aggressive Speculative Decoding for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2612.11533)
- [MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2612.15467)
- [Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2612.00989)
- [A Pipeline-Parallel System for Depth-Recurrent Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.30581)
- [Architectures and KV Replay for Depth-Recurrent Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.19446)
- [FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.34492)
- [Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.25369)
- [InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.22426)
- [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.24301)
- [Looped Models are Fast Multi-Token Predictors](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.33896)
- [LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.19649)
- [Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.13378)
- [LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.19896)
- [LoopUno: Turning Agentic Looped LLMs into Diffusion LLMs in One Hour](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-loopuno-2026)
- [One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.29092)
- [PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2611.30205)
- [BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.31633)
- [LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.21594)
- [LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.35556)
- [LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.16368)
- [RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.13041)
- [ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.10381)
- [ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.34427)
- [Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2610.41825)
- [Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2609.27373)
- [FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2609.29812)
- [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2609.17184)
- [WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2609.23033)
- [Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2608.09444)
- [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2608.13987)
- [Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2607.15456)
- [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2606.18023)
- [LoopQ: Quantization for Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2605.16343)
- [Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2605.07721)
- [Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2510.14961)
- [Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#paper-2510.24824)

[Back to topics](#topics)

<a id="topic-analysis"></a>

## Mechanistic analysis and evaluation

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#topic-analysis)

- [What Makes Recurrence Generalize Across Lengths?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2611.29171)
- [When do stored facts become available in looped transformers?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2611.28808)
- [Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.34639)
- [How Depth Growth and Looping Shape In-Context Learning in Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.31421)
- [Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.24135)
- [Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.19768)
- [Monitoring latent reasoning in looped language models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.18127)
- [On the Chain-of-Thought Monitorability of Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2610.02741)
- [Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2609.33144)
- [Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2609.01924)
- [Prediction Dynamics in Depth-Recurrent Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2609.21383)
- [Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2609.16665)
- [Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2609.39892)
- [Dynamical phase selection controls compute scaling in looped transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2608.26556)
- [Spectral Margins and Memory Routing in Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2607.10681)
- [When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2607.20594)
- [Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2606.24898)
- [One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2605.17811)
- [A Mechanistic Analysis of Looped Reasoning Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2604.11791)
- [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2604.07822)
- [Step-resolved data attribution for looped transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2602.10097)
- [Understanding Dynamic Compute Allocation in Recurrent Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2602.08864)
- [Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2601.10242)
- [Two-Scale Latent Dynamics for Recurrent-Depth Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2509.23314)
- [Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#paper-2507.02199)

[Back to topics](#topics)

<a id="topic-recursive"></a>

## Recursive reasoning and puzzle solvers

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#topic-recursive)

- [Compute Time Scaling with Recursive Models for Combinatorial Optimization](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2609.34585)
- [Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2609.01449)
- [What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2609.39967)
- [When Recursive Models Finish Computing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2609.26487)
- [Steering Recurrent Reasoners at Inference Time with Readout Feedback](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2608.24136)
- [G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2607.02491)
- [When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2606.03741)
- [Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2605.21488)
- [Probabilistic Tiny Recursive Model](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2605.19943)
- [One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2604.18839)
- [Symbol-Equivariant Recurrent Reasoning Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2603.02193)
- [Tiny Autoregressive Recursive Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2603.08082)
- [Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2512.11847)
- [Universal Reasoning Model](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2512.14693)
- [Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2511.08653)
- [Test-time Adaptation of Tiny Recursive Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2511.02886)
- [Less is More: Recursive Reasoning with Tiny Networks](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2510.04871)
- [Hierarchical Reasoning Models: Perspectives and Misconceptions](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2510.00355)
- [Hierarchical Reasoning Model](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2506.21734)
- [Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#paper-2502.15794)

[Back to topics](#topics)

<a id="topic-vision"></a>
<a id="vision-and-multimodal-models"></a>

## Vision and multimodal models

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#topic-vision)

- [IGGLoop: Instance-Grounded Gaussian Looped Transformer for Feed-Forward 4D Driving Scene Reconstruction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2611.41178)
- [LoopDVR: Looped Transformer for Efficient Dense Visual Recognition](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2611.32067)
- [LoopSight: Looped Vision Transformers with Gated Prediction Memory](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2611.28575)
- [Solv3R: 3D Looped Transformer as a Multi-view Solver](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2611.02857)
- [AdaLoop: Thinking with the Vision Encoder](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.21323)
- [Loop to Look Better: Learning Adaptive Depth for Question-Guided Perception in Vision-Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.30824)
- [One Block, Multiple Depths: Recurrent Vision Transformers with Depth-Programmed Experts](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.12448)
- [Recursive CLIP: Vision-Language Distillation with Looped Transformer Blocks](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.34563)
- [Retrofitting Recurrent Vision-Language Models from Pretrained Backbones](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.22075)
- [LoopTrack: A Simple Baseline for Parameter-Efficient Transformer Tracking](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2609.33306)
- [LoopVL: Recurrent Visual Intelligence](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2609.38426)
- [MoR-MLLM: Mixture of Recursions for Efficient Multimodal Large Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2610.08830)
- [MergeOver: Post-Training Token Merging for Recursive Vision Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2608.13141)
- [Training Crossroads for Recurrent Vision Transformers: Recurrence, Neural ODEs, and Deep Supervision](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2608.04879)
- [ReLoop-UME: Recurrent Depth with Learnable Retrieval Registers for Universal Multimodal Embedding](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2607.28751)
- [Soft Mixture-of-Recursions: Going Deeper with Recursive Vision Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2607.00774)
- [TraceViT: Grounded Trace Supervision for Visual Abstract Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2607.29586)
- [Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-cvpr2026-li-edge-recvit)
- [Déjà View: Looping Transformers for Multi-View 3D Reconstruction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2605.30215)
- [Investigating Single-Block Recurrence in Vision Transformers for Image Recognition](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2605.10661)
- [RD-ViT: Recurrent-Depth Vision Transformer for Semantic Segmentation with Reduced Data Dependence Extending the Recurrent-Depth Transformer Architecture to Dense Prediction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2605.03999)
- [LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2603.29057)
- [Looping Back to Move Forward: Recursive Transformers for Efficient and Flexible Large Multimodal Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2602.09080)
- [LoopViT: Scaling Visual ARC with Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2602.02156)
- [Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2602.07845)
- [MiniViT: Compressing Vision Transformers with Weight Multiplexing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2204.07154)
- [Sliced Recursive Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2111.05297)
- [Perceiver: General Perception with Iterative Attention](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#paper-2103.03206)

[Back to topics](#topics)

<a id="topic-diffusion"></a>

## Diffusion and flow models

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#topic-diffusion)

- [Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2612.02451)
- [LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2612.09152)
- [Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.31977)
- [dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.26275)
- [DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.30844)
- [Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.34199)
- [LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.41903)
- [LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2611.32175)
- [LiFT: Loop Flow Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2610.05538)
- [Looped Uniform Diffusion Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2610.30066)
- [LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2610.17877)
- [Looped Diffusion Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2609.40305)
- [Training-Free Hidden-State Refinement for Flow-Matching Image Generators](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2608.29160)
- [Recursive Scaling in Masked Diffusion Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2606.18022)
- [Looped Diffusion Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2605.26106)
- [ELT: Elastic Looped Transformers for Visual Generation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#paper-2604.09168)

[Back to topics](#topics)

<a id="topic-applications"></a>

## Speech, translation and other applications

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#topic-applications)

- [HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2610.28339)
- [LAST: Looped Audio Spectrogram Transformer](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2610.01926)
- [LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2610.34157)
- [Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2610.30128)
- [Depth through recurrence: Looped transformers for flow-matching TTS](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2609.29768)
- [LoopICL: Looping a single transformer block to solve tabular tasks](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2609.36108)
- [Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2609.15498)
- [Looped Language Models Improve Compositional Tool Calling](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2608.18171)
- [LatentMT: Machine Translation with Latent Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2607.18618)
- [LoopCoder: Scaling Code Intelligence via Looped Language Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2026.findings-acl.796)
- [Looped World Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2606.18208)
- [Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2606.09357)
- [Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#paper-2606.04678)

[Back to topics](#topics)

<a id="topic-context"></a>

## Surveys and neighboring approaches

[Read this topic](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#topic-context)

- [Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#paper-10.20944-preprints202610.1404.v1)
- [A Survey on Latent Reasoning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#paper-2507.06203)
- [Training Large Language Models to Reason in a Continuous Latent Space](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#paper-2412.06769)

[Back to topics](#topics)

## Model release

**SenseNova-Loop-9B** is an image–text decoder with 32 distinct layers. Its standard configuration runs the shared 24-layer middle stack twice, for 56 layer executions. [Model card and weights](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [Code](https://github.com/OpenSenseNova/SenseNova-Loop)

[Browse the model catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/models#models)

<a id="related-collections"></a>

[Related collections](https://github.com/shawnluxc/Awesome-Loop-Transformers/blob/main/docs/sources.md#related-collections)
