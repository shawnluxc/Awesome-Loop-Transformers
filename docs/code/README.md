<a id="code-index"></a>

# Papers with code · 有代码的论文

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [English catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics)

127 papers link to public implementations from the authors. 本页按主题列出 127 篇有作者公开实现的论文。

[Foundations and early weight sharing](#code-foundations) · [Expressivity and algorithm learning](#code-theory) · [Language model architectures](#code-architecture) · [Pretraining, stability and scaling laws](#code-scaling) · [Retrofitting and post-training](#code-adaptation) · [Adaptive depth and halting](#code-adaptive) · [Decoding, caching and execution](#code-systems) · [Mechanistic analysis and evaluation](#code-analysis) · [Recursive reasoning and puzzle solvers](#code-recursive) · [Vision and multimodal models](#code-vision) · [Diffusion and flow models](#code-diffusion) · [Speech, translation and other applications](#code-applications) · [Surveys and neighboring approaches](#code-context)

<a id="code-foundations"></a>

## Foundations and early weight sharing · 基础与早期层共享

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Sparse Universal Transformer](https://arxiv.org/abs/2310.07096) | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.12/) · [arXiv](https://arxiv.org/abs/2310.07096) | [shawntan/SUT](https://github.com/shawntan/SUT) |
| [Staircase Attention for Recurrent Processing of Sequences](https://arxiv.org/abs/2106.04279) | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/5565ab682d6c7f8d9da34ba0919974b0-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2106.04279) | [facebookresearch/ParlAI](https://github.com/facebookresearch/ParlAI/tree/main/projects/params_vs_compute/hash_ladder) |
| [Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/abs/2104.06022) | [SustaiNLP Workshop 2023](https://aclanthology.org/2023.sustainlp-1.5/) · [arXiv](https://arxiv.org/abs/2104.06022) | [takase/share_layer_params](https://github.com/takase/share_layer_params) |
| [Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://arxiv.org/abs/2101.00234) | [Findings of EMNLP 2021](https://aclanthology.org/2021.findings-emnlp.344/) · [arXiv](https://arxiv.org/abs/2101.00234) | [machelreid/subformer](https://github.com/machelreid/subformer) |
| [ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942) | [ICLR 2020](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html) · [arXiv](https://arxiv.org/abs/1909.11942) | [google-research/ALBERT](https://github.com/google-research/ALBERT) |
| [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html) · [arXiv](https://arxiv.org/abs/1909.01377) | [locuslab/deq](https://github.com/locuslab/deq) |
| [Universal Transformers](https://arxiv.org/abs/1807.03819) | [ICLR 2019](https://research.google/pubs/universal-transformers/) · [arXiv](https://arxiv.org/abs/1807.03819) | [tensorflow/tensor2tensor](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py) |

<a id="code-theory"></a>

## Expressivity and algorithm learning · 表达能力与算法学习

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [How to build and train your recurrent-depth model: A fixed-point perspective](https://arxiv.org/abs/2611.31513) | [arXiv](https://arxiv.org/abs/2611.31513) | [tmpethick/sparrow](https://github.com/tmpethick/sparrow) |
| [Stability and Generalization in Looped Transformers](https://arxiv.org/abs/2604.15259) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154011) · [arXiv](https://arxiv.org/abs/2604.15259) | [ashlab11/generalization](https://github.com/ashlab11/generalization) |
| [On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://arxiv.org/abs/2410.01405) | [ICML 2025](https://proceedings.mlr.press/v267/xu25x.html) · [arXiv](https://arxiv.org/abs/2410.01405) | [kevin671/tmlt](https://github.com/kevin671/tmlt) |
| [Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2409.15647) | [UW-Madison-Lee-Lab/looped-tf](https://github.com/UW-Madison-Lee-Lab/looped-tf) |
| [Simulation of Graph Algorithms with Looped Transformers](https://arxiv.org/abs/2402.01107) | [ICML 2024](https://proceedings.mlr.press/v235/back-de-luca24a.html) · [arXiv](https://arxiv.org/abs/2402.01107) | [watcl-lab/graphalgosimulation](https://github.com/watcl-lab/graphalgosimulation) |
| [Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2311.12424) | [Leiay/looped_transformer](https://github.com/Leiay/looped_transformer) |
| [Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196) | [ICML 2023](https://proceedings.mlr.press/v202/giannou23a.html) · [arXiv](https://arxiv.org/abs/2301.13196) | [jysohn1108/Looped-Transformer](https://github.com/jysohn1108/Looped-Transformer) |

<a id="code-architecture"></a>

## Language model architectures · 语言模型架构

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234) | [arXiv](https://arxiv.org/abs/2611.05234) | [OSU-NLP-Group/ARLoop](https://github.com/OSU-NLP-Group/ARLoop) |
| [Closing the Loop: Practical Training Recipes for Looped Language Models](https://arxiv.org/abs/2610.00673) | [arXiv](https://arxiv.org/abs/2610.00673) | [ai-forever/OrbitLM](https://github.com/ai-forever/OrbitLM) |
| [Looped GPT-BERT: Trading Parameters for Computation in Small Language Modeling](https://arxiv.org/abs/2609.09691) | [BabyLM Workshop 2026](https://aclanthology.org/2026.babylm-main.70/) · [arXiv](https://arxiv.org/abs/2609.09691) | [Survivor613/BabyLM-2026](https://github.com/Survivor613/BabyLM-2026) |
| [MoRE: Mixture of Reused Experts](https://arxiv.org/abs/2609.18176) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/52a599ccd90f6830ef316c65a60de0a7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2609.18176) | [EricQiu6/MoRE](https://github.com/EricQiu6/MoRE) |
| [Gated Recurrent Transformers: Expressive Depth through Recurrent Modulation](https://arxiv.org/abs/2608.15062) | [arXiv](https://arxiv.org/abs/2608.15062) | [Amr-Hegazy1/gated-recurrent-transformer](https://github.com/Amr-Hegazy1/gated-recurrent-transformer) |
| [Intern-S2-Mobius: Foundation Model with Decoupled Knowledge and Reasoning](https://arxiv.org/abs/2608.14290) | [arXiv](https://arxiv.org/abs/2608.14290) | [internlm/Intern-S2-Mobius](https://huggingface.co/internlm/Intern-S2-Mobius/blob/main/modeling_interns2_mobius.py) |
| [DeepLoop: Depth Scaling for Looped Transformers](https://arxiv.org/abs/2607.13491) | [arXiv](https://arxiv.org/abs/2607.13491) | [yifanzhang-pro/DeepLoop](https://github.com/yifanzhang-pro/DeepLoop) |
| [Nanbeige4.2-3B: Unlocking Agentic Capabilities in a Compact Model](https://arxiv.org/abs/2607.22083) | [arXiv](https://arxiv.org/abs/2607.22083) | [Nanbeige/Nanbeige4.2-3B](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) |
| [CART: Context-Anchored Recurrent Transformer -- A Parameter-Efficient Architecture with Learned Stability](https://arxiv.org/abs/2606.01495) | [arXiv](https://arxiv.org/abs/2606.01495) | [ccapps42/CART](https://github.com/ccapps42/CART) |
| [LT2: Linear-Time Looped Transformers](https://arxiv.org/abs/2605.20670) | [arXiv](https://arxiv.org/abs/2605.20670) | [chili-lab/LT2](https://github.com/chili-lab/LT2) |
| [SCORE: Replacing Layer Stacking with Contractive Recurrent Depth](https://arxiv.org/abs/2603.10544) | [arXiv](https://arxiv.org/abs/2603.10544) | [guillaume-osmo/autoresearch-mlx](https://github.com/guillaume-osmo/autoresearch-mlx) |
| [Improving Recursive Transformers with Mixture of LoRAs](https://arxiv.org/abs/2512.12880) | [arXiv](https://arxiv.org/abs/2512.12880) | [nlpie/modernalbert-large-v1.0](https://huggingface.co/nlpie/modernalbert-large-v1.0/blob/main/modeling_modernalbert.py) |
| [MeSH: Memory-as-State-Highways for Recursive Transformers](https://arxiv.org/abs/2510.07739) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/ef12378d988ef4dac37b200d1906056a-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2510.07739) | [LivingFutureLab/MeSH](https://github.com/LivingFutureLab/MeSH) |
| [Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741) | [arXiv](https://arxiv.org/abs/2510.25741) | [ByteDance/Ouro-1.4B](https://huggingface.co/ByteDance/Ouro-1.4B/blob/main/modeling_ouro.py) |
| [Intra-Layer Recurrence in Transformers for Language Modeling](https://arxiv.org/abs/2505.01855) | [Canadian AI 2025](https://caiac.pubpub.org/pub/reqqqozg/release/1) · [arXiv](https://arxiv.org/abs/2505.01855) | [ant-8/Layer-Recurrent-Transformers](https://github.com/ant-8/Layer-Recurrent-Transformers) |
| [RingFormer: Rethinking Recurrent Transformer with Adaptive Level Signals](https://arxiv.org/abs/2502.13181) | [Findings of EMNLP 2025](https://aclanthology.org/2025.findings-emnlp.1182/) · [arXiv](https://arxiv.org/abs/2502.13181) | [eldor-fozilov/ringformer](https://github.com/eldor-fozilov/ringformer) |
| [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2502.05171) | [seal-rg/recurrent-pretraining](https://github.com/seal-rg/recurrent-pretraining) |
| [MoEUT: Mixture-of-Experts Universal Transformers](https://arxiv.org/abs/2405.16039) | [NeurIPS 2024](https://papers.nips.cc/paper_files/paper/2024/hash/321387ba926b8e58d3591c0aeb52ffc2-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2405.16039) | [robertcsordas/moeut](https://github.com/robertcsordas/moeut) |
| [MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases](https://arxiv.org/abs/2402.14905) | [ICML 2024](https://proceedings.mlr.press/v235/liu24ce.html) · [arXiv](https://arxiv.org/abs/2402.14905) | [facebookresearch/MobileLLM](https://github.com/facebookresearch/MobileLLM) |

<a id="code-scaling"></a>

## Pretraining, stability and scaling laws · 预训练、稳定性与缩放律

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://arxiv.org/abs/2610.01153) | [arXiv](https://arxiv.org/abs/2610.01153) | [hed-ucas/LOOM](https://github.com/hed-ucas/LOOM) |
| [Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036) | [arXiv](https://arxiv.org/abs/2610.23036) | [ifm-ai/xllm-loop](https://github.com/ifm-ai/xllm-loop) |
| [Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://arxiv.org/abs/2610.06833) | [arXiv](https://arxiv.org/abs/2610.06833) | [ifm-ai/xllm-loop](https://github.com/ifm-ai/xllm-loop) |
| [How to Loop MoE: Flatten the Experts, Untie the Attention](https://arxiv.org/abs/2609.35751) | [arXiv](https://arxiv.org/abs/2609.35751) | [SR-A-W/how-to-loop-moe](https://github.com/SR-A-W/how-to-loop-moe) |
| [What Makes Recurrence Effective in Looped Language Models?](https://arxiv.org/abs/2609.36636) | [arXiv](https://arxiv.org/abs/2609.36636) | [Sphere-AI-Lab/looplm](https://github.com/Sphere-AI-Lab/looplm/tree/main/looplm_pipeline) |
| [Squeezing More from Limited Data with Recursive Transformers](https://arxiv.org/abs/2608.26973) | [arXiv](https://arxiv.org/abs/2608.26973) | [serdardoesml/recursive-lm](https://github.com/serdardoesml/recursive-lm) |
| [Loop the Loopies!](https://arxiv.org/abs/2607.16051) | [arXiv](https://arxiv.org/abs/2607.16051) | [zitian-gao/megatron-lm](https://github.com/zitian-gao/megatron-lm) |
| [Reproducing Recurrent Transformers: The CoTFormer](https://arxiv.org/abs/2607.19405) | [arXiv](https://arxiv.org/abs/2607.19405) | [COMP6258-Reproducibility-Challenge/CoTFormer](https://github.com/COMP6258-Reproducibility-Challenge/CoTFormer) |
| [Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://arxiv.org/abs/2606.16825) | [arXiv](https://arxiv.org/abs/2606.16825) | [epfml/looped-moe](https://github.com/epfml/looped-moe) |
| [Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797) | [arXiv](https://arxiv.org/abs/2605.18797) | [FuRuF-11/FullyLoopedTransformer](https://github.com/FuRuF-11/FullyLoopedTransformer) |
| [Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148156) · [arXiv](https://arxiv.org/abs/2605.09165) | [ml-ryanlee/looped-moe-scaling](https://github.com/ml-ryanlee/looped-moe-scaling) |
| [Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733) | [ICML 2026](https://icml.cc/virtual/2026/poster/61109) · [arXiv](https://arxiv.org/abs/2605.26733) | [njuyxw/STARS](https://github.com/njuyxw/STARS) |
| [How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150418) · [arXiv](https://arxiv.org/abs/2604.21106) | [kschwethelm/looped-lm-scaling](https://github.com/kschwethelm/looped-lm-scaling) |
| [Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2604.12946) | [sandyresearch/parcae](https://github.com/sandyresearch/parcae) |

<a id="code-adaptation"></a>

## Retrofitting and post-training · 模型改造与后训练

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Loop Dropout: Regularizing Shared Updates in Looped Language Models](https://arxiv.org/abs/2609.34218) | [arXiv](https://arxiv.org/abs/2609.34218) | [NUS-HPC-AI-Lab/loop-dropout](https://github.com/NUS-HPC-AI-Lab/loop-dropout) |
| [Think Deep, Speak Once: Relit, A Recursive Latent Implicit Transformer Framework](https://arxiv.org/abs/2608.08113) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=UiXmATYnrH) · [arXiv](https://arxiv.org/abs/2608.08113) | [mdgspace/Think-Deep-Speak-Once-ReLIT](https://github.com/mdgspace/Think-Deep-Speak-Once-ReLIT) |
| [Retrofitting Recurrent Depth into a Pretrained Language Model: Installation, Extrapolation, Transfer, and Retention at Two Parameter Budgets](https://arxiv.org/abs/2608.11233) | [arXiv](https://arxiv.org/abs/2608.11233) | [mshapiro123/recurrent-qwen-svgd](https://github.com/mshapiro123/recurrent-qwen-svgd) |
| [Bridging the Gap Between Latent and Explicit Reasoning with Looped Transformers](https://arxiv.org/abs/2606.31779) | [arXiv](https://arxiv.org/abs/2606.31779) | [yingfan-bot/lotus](https://github.com/yingfan-bot/lotus) |
| [Skip a Layer or Loop It? Learning Program-of-Layers in LLMs](https://arxiv.org/abs/2606.06574) | [ICML 2026](https://icml.cc/virtual/2026/poster/61483) · [arXiv](https://arxiv.org/abs/2606.06574) | [tianyi-lab/PoLar](https://github.com/tianyi-lab/PoLar) |
| [LoopUS: Recasting Pretrained LLMs into Looped Latent Refinement Models](https://arxiv.org/abs/2605.11011) | [arXiv](https://arxiv.org/abs/2605.11011) | [Thrillcrazyer/LoopUS](https://github.com/Thrillcrazyer/LoopUS) |
| [Ouroboros: Dynamic Weight Generation for Recursive Transformers via Input-Conditioned LoRA Modulation](https://arxiv.org/abs/2604.02051) | [arXiv](https://arxiv.org/abs/2604.02051) | [RightNow-AI/ouroboros](https://github.com/RightNow-AI/ouroboros) |
| [Inner Loop Inference for Pretrained Transformers: Unlocking Latent Capabilities Without Training](https://arxiv.org/abs/2602.14759) | [arXiv](https://arxiv.org/abs/2602.14759) | [jonathanlys01/looped-transformer](https://github.com/jonathanlys01/looped-transformer) |
| [Prioritize the Process, Not Just the Outcome: Rewarding Latent Thought Trajectories Improves Reasoning in Looped Language Models](https://arxiv.org/abs/2602.10520) | [ICML 2026](https://proceedings.mlr.press/v306/williams26b.html) · [arXiv](https://arxiv.org/abs/2602.10520) | [jonwill8/RLTT](https://github.com/jonwill8/RLTT) |
| [Teaching Pretrained Language Models to Think Deeper with Retrofitted Recurrence](https://arxiv.org/abs/2511.07384) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/50ee6db59fca8643dc625829d4a0eab9-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2511.07384) | [mcleish7/retrofitting-recurrence](https://github.com/mcleish7/retrofitting-recurrence) |

<a id="code-adaptive"></a>

## Adaptive depth and halting · 自适应深度与停止机制

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Improving Test-Time Scaling with Adaptive Looped Transformers](https://arxiv.org/abs/2609.35748) | [arXiv](https://arxiv.org/abs/2609.35748) | [thu-nics/TaH](https://github.com/thu-nics/TaH) |
| [RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://arxiv.org/abs/2609.03379) | [arXiv](https://arxiv.org/abs/2609.03379) | [JensenYX/RecurTrace](https://github.com/JensenYX/RecurTrace) |
| [T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://arxiv.org/abs/2609.15160) | [arXiv](https://arxiv.org/abs/2609.15160) | [YuMingQian1234/T-LoopFormer](https://github.com/YuMingQian1234/T-LoopFormer) |
| [Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) | [arXiv](https://arxiv.org/abs/2607.14427) | [jlognn/depth-recurrent-convergence](https://github.com/jlognn/depth-recurrent-convergence) |
| [Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://arxiv.org/abs/2606.18206) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148540) · [ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=8HeM93bcCq) · [arXiv](https://arxiv.org/abs/2606.18206) | [nilskiKonjIzDunava/fprm](https://github.com/nilskiKonjIzDunava/fprm) |
| [Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/abs/2606.29983) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152714) · [arXiv](https://arxiv.org/abs/2606.29983) | [Hsun-Yu/looped_stopping](https://github.com/Hsun-Yu/looped_stopping) |
| [Solve the Loop: Attractor Models for Language and Reasoning](https://arxiv.org/abs/2605.12466) | [arXiv](https://arxiv.org/abs/2605.12466) | [jacobfa/Attractor](https://github.com/jacobfa/Attractor) |
| [Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) | [arXiv](https://arxiv.org/abs/2604.21999) | [che-shr-cat/utm-jax](https://github.com/che-shr-cat/utm-jax) |
| [LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2602.11451) | [armenjeddi/loopformer](https://github.com/armenjeddi/loopformer) |
| [Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577) | [ICML 2026](https://proceedings.mlr.press/v306/fu26t.html) · [arXiv](https://arxiv.org/abs/2511.08577) | [thu-nics/TaH](https://github.com/thu-nics/TaH) |
| [Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) | [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2507.10524) | [raymin0223/mixture_of_recursions](https://github.com/raymin0223/mixture_of_recursions) |
| [CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://arxiv.org/abs/2310.10845) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1eaa5146756be028ad6fff1efcc8e6bd-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2310.10845) | [epfml/CoTFormer](https://github.com/epfml/CoTFormer) |

<a id="code-systems"></a>

## Decoding, caching and execution · 解码、缓存与执行系统

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301) | [arXiv](https://arxiv.org/abs/2611.24301) | [zZzZ9zZ9/LoopCache](https://github.com/zZzZ9zZ9/LoopCache) |
| [Looped Models are Fast Multi-Token Predictors](https://arxiv.org/abs/2611.33896) | [arXiv](https://arxiv.org/abs/2611.33896) | [MisakiTaro0414/floodgates](https://github.com/MisakiTaro0414/floodgates) |
| [One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](https://arxiv.org/abs/2611.29092) | [arXiv](https://arxiv.org/abs/2611.29092) | [aminems/inkling-1m-mlx](https://github.com/aminems/inkling-1m-mlx) |
| [LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](https://arxiv.org/abs/2610.16368) | [arXiv](https://arxiv.org/abs/2610.16368) | [Kishon-zzx/LoopQuant](https://github.com/Kishon-zzx/LoopQuant) |
| [ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](https://arxiv.org/abs/2610.10381) | [arXiv](https://arxiv.org/abs/2610.10381) | [heejunkim00/ResidualQuant](https://github.com/heejunkim00/ResidualQuant) |
| [Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](https://arxiv.org/abs/2609.27373) | [arXiv](https://arxiv.org/abs/2609.27373) | [tbn5pj/WISE_code](https://github.com/tbn5pj/WISE_code) |
| [FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](https://arxiv.org/abs/2609.29812) | [arXiv](https://arxiv.org/abs/2609.29812) | [Superone77/FlashLoop](https://github.com/Superone77/FlashLoop) |
| [LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2609.17184) | [arXiv](https://arxiv.org/abs/2609.17184) | [kaist-flexml-lab/loopspec](https://github.com/kaist-flexml-lab/loopspec) |
| [WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2609.23033) | [arXiv](https://arxiv.org/abs/2609.23033) | [summerbro-hhj/wavefront-decoding](https://github.com/summerbro-hhj/wavefront-decoding) |
| [Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](https://arxiv.org/abs/2608.09444) | [arXiv](https://arxiv.org/abs/2608.09444) | [kschwethelm/continuous-depth-batching](https://github.com/kschwethelm/continuous-depth-batching) |
| [Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/abs/2608.13987) | [arXiv](https://arxiv.org/abs/2608.13987) | [johnhalloran321/Nanbeige4.2-3B-mps-fix](https://github.com/johnhalloran321/Nanbeige4.2-3B-mps-fix) |
| [LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023) | [arXiv](https://arxiv.org/abs/2606.18023) | [yxing-bj/vllm](https://github.com/yxing-bj/vllm/blob/main/vllm/model_executor/models/iquest_loopcoder.py) |
| [Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://arxiv.org/abs/2510.14961) | [arXiv](https://arxiv.org/abs/2510.14961) | [seal-rg/recurrent-pretraining](https://github.com/seal-rg/recurrent-pretraining/blob/main/recpre/raven_modeling_minimal.py) |

<a id="code-analysis"></a>

## Mechanistic analysis and evaluation · 机制分析与评测

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/abs/2610.34639) | [arXiv](https://arxiv.org/abs/2610.34639) | [Muuzzziiy/cql-handoff](https://github.com/Muuzzziiy/cql-handoff) |
| [Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/abs/2610.24135) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150577) · [arXiv](https://arxiv.org/abs/2610.24135) | [magnus-sesodia/insidetheloop](https://github.com/magnus-sesodia/insidetheloop) |
| [Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://arxiv.org/abs/2609.39892) | [arXiv](https://arxiv.org/abs/2609.39892) | [wjjpku/howloop](https://github.com/wjjpku/howloop) |
| [Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) | [arXiv](https://arxiv.org/abs/2607.10681) | [clojure-finance/mythjure](https://github.com/clojure-finance/mythjure) |
| [Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://arxiv.org/abs/2606.24898) | [arXiv](https://arxiv.org/abs/2606.24898) | [Rituraj003/readout-blind-spot](https://github.com/Rituraj003/readout-blind-spot) |
| [One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://arxiv.org/abs/2605.17811) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155435) · [arXiv](https://arxiv.org/abs/2605.17811) | [juchengshen/air](https://github.com/juchengshen/air) |
| [A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153805) · [arXiv](https://arxiv.org/abs/2604.11791) | [HughBlayney/looped-mechanistic-analysis](https://github.com/HughBlayney/looped-mechanistic-analysis) |
| [Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/37050ebbbd7096719ab96cec19a4c69f-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2604.07822) | [OSU-NLP-Group/Loop-Think-Generalize](https://github.com/OSU-NLP-Group/Loop-Think-Generalize) |
| [Step-resolved data attribution for looped transformers](https://arxiv.org/abs/2602.10097) | [ICML 2026](https://proceedings.mlr.press/v306/kaissis26a.html) · [arXiv](https://arxiv.org/abs/2602.10097) | [gkaissis/step-decomposed-influence-oss](https://github.com/gkaissis/step-decomposed-influence-oss) |
| [Understanding Dynamic Compute Allocation in Recurrent Transformers](https://arxiv.org/abs/2602.08864) | [ICML 2026](https://proceedings.mlr.press/v306/moosa26a.html) · [arXiv](https://arxiv.org/abs/2602.08864) | [merlresearch/ANIRA](https://github.com/merlresearch/ANIRA) |
| [Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://arxiv.org/abs/2507.02199) | [COLM 2025 XLLM-Reason-Plan Workshop](https://xllm-reasoning-planning-workshop.github.io/#accepted_papers) · [arXiv](https://arxiv.org/abs/2507.02199) | [wenquanlu/huginn-latent-cot](https://github.com/wenquanlu/huginn-latent-cot) |

<a id="code-recursive"></a>

## Recursive reasoning and puzzle solvers · 递归推理与谜题求解

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://arxiv.org/abs/2605.21488) | [ICML 2026](https://icml.cc/virtual/2026/poster/61915) · [arXiv](https://arxiv.org/abs/2605.21488) | [locuslab/eqr](https://github.com/locuslab/eqr) |
| [Probabilistic Tiny Recursive Model](https://arxiv.org/abs/2605.19943) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150974) · [arXiv](https://arxiv.org/abs/2605.19943) | [amins01/ptrm](https://github.com/amins01/ptrm) |
| [One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://arxiv.org/abs/2604.18839) | [ICML 2026](https://proceedings.mlr.press/v306/cameron26a.html) · [arXiv](https://arxiv.org/abs/2604.18839) | [wwwwwwwwz/DenoisingRecursionModels](https://github.com/wwwwwwwwz/DenoisingRecursionModels) |
| [Symbol-Equivariant Recurrent Reasoning Models](https://arxiv.org/abs/2603.02193) | [ICML 2026](https://proceedings.mlr.press/v306/freinschlag26a.html) · [arXiv](https://arxiv.org/abs/2603.02193) | [ml-jku/SE-RRM](https://github.com/ml-jku/SE-RRM) |
| [Tiny Autoregressive Recursive Models](https://arxiv.org/abs/2603.08082) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=ikNCYypbT9) · [ICLR 2026 RSI Workshop](https://openreview.net/forum?id=aY5kmaNrwB) · [arXiv](https://arxiv.org/abs/2603.08082) | [pauliusrauba/autoregressive-TRM](https://github.com/pauliusrauba/autoregressive-TRM) |
| [Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://arxiv.org/abs/2512.11847) | [arXiv](https://arxiv.org/abs/2512.11847) | [AntonioRoye/TinyRecursiveModels](https://github.com/AntonioRoye/TinyRecursiveModels) |
| [Universal Reasoning Model](https://arxiv.org/abs/2512.14693) | [arXiv](https://arxiv.org/abs/2512.14693) | [UbiquantAI/URM](https://github.com/UbiquantAI/URM) |
| [Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://arxiv.org/abs/2511.08653) | [Neural Networks 2026](https://doi.org/10.1016/j.neunet.2026.109720) · [arXiv](https://arxiv.org/abs/2511.08653) | [Kaleemullahqasim/CGAR](https://github.com/Kaleemullahqasim/CGAR) |
| [Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/abs/2511.02886) | [arXiv](https://arxiv.org/abs/2511.02886) | [TrelisResearch/TinyRecursiveModels](https://github.com/TrelisResearch/TinyRecursiveModels) |
| [Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) | [arXiv](https://arxiv.org/abs/2510.04871) | [SamsungSAILMontreal/TinyRecursiveModels](https://github.com/SamsungSAILMontreal/TinyRecursiveModels) |
| [Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) | [arXiv](https://arxiv.org/abs/2506.21734) | [sapientinc/HRM](https://github.com/sapientinc/HRM) |
| [Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://arxiv.org/abs/2502.15794) | [ICML 2025](https://proceedings.mlr.press/v267/xu25q.html) · [arXiv](https://arxiv.org/abs/2502.15794) | [khalil-research/ConsFormer](https://github.com/khalil-research/ConsFormer) |

<a id="code-vision"></a>

## Vision and multimodal models · 视觉与多模态

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [LoopDVR: Looped Transformer for Efficient Dense Visual Recognition](https://arxiv.org/abs/2611.32067) | [arXiv](https://arxiv.org/abs/2611.32067) | [Intellindust-AI-Lab/LoopDVR](https://github.com/Intellindust-AI-Lab/LoopDVR) |
| [LoopSight: Looped Vision Transformers with Gated Prediction Memory](https://arxiv.org/abs/2611.28575) | [arXiv](https://arxiv.org/abs/2611.28575) | [feufhd/LoopSight](https://github.com/feufhd/LoopSight) |
| [Solv3R: 3D Looped Transformer as a Multi-view Solver](https://arxiv.org/abs/2611.02857) | [arXiv](https://arxiv.org/abs/2611.02857) | [ubc-vision/solv3r](https://github.com/ubc-vision/solv3r) |
| [AdaLoop: Thinking with the Vision Encoder](https://arxiv.org/abs/2610.21323) | [arXiv](https://arxiv.org/abs/2610.21323) | [xrhan/AdaLoop](https://github.com/xrhan/AdaLoop) |
| [LoopVL: Recurrent Visual Intelligence](https://arxiv.org/abs/2609.38426) | [arXiv](https://arxiv.org/abs/2609.38426) | [Tier-Flow/LoopVL](https://github.com/Tier-Flow/LoopVL) |
| [TraceViT: Grounded Trace Supervision for Visual Abstract Reasoning](https://arxiv.org/abs/2607.29586) | [arXiv](https://arxiv.org/abs/2607.29586) | [LiuBinnan/TraceViT](https://github.com/LiuBinnan/TraceViT) |
| [Edge-RecViT: Efficient Vision Transformer via Semantic-Refined Dynamic Recursion](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/Li_Edge-RecViT_Efficient_Vision_Transformer_via_Semantic-Refined_Dynamic_Recursion_CVPR_2026_paper.html) | [RicardoLee510520/Edge-RecViT](https://github.com/RicardoLee510520/Edge-RecViT) |
| [Déjà View: Looping Transformers for Multi-View 3D Reconstruction](https://arxiv.org/abs/2605.30215) | [NeurIPS 2026](https://neurips.cc/virtual/2026/oral/154304) · [arXiv](https://arxiv.org/abs/2605.30215) | [nv-tlabs/dvlt](https://github.com/nv-tlabs/dvlt) |
| [LA-Sign: Looped Transformers with Geometry-aware Alignment for Skeleton-based Sign Language Recognition](https://arxiv.org/abs/2603.29057) | [arXiv](https://arxiv.org/abs/2603.29057) | [mpuu00001/LA-Sign](https://github.com/mpuu00001/LA-Sign) |
| [LoopViT: Scaling Visual ARC with Looped Transformers](https://arxiv.org/abs/2602.02156) | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.1005/) · [arXiv](https://arxiv.org/abs/2602.02156) | [WenjieShu/LoopViT](https://github.com/WenjieShu/LoopViT) |
| [Recurrent-Depth VLA: Implicit Test-Time Compute Scaling of Vision-Language-Action Models via Latent Iterative Reasoning](https://arxiv.org/abs/2602.07845) | [arXiv](https://arxiv.org/abs/2602.07845) | [rd-vla/rd-vla](https://github.com/rd-vla/rd-vla) |
| [MiniViT: Compressing Vision Transformers with Weight Multiplexing](https://arxiv.org/abs/2204.07154) | [CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Zhang_MiniViT_Compressing_Vision_Transformers_With_Weight_Multiplexing_CVPR_2022_paper.html) · [arXiv](https://arxiv.org/abs/2204.07154) | [microsoft/Cream](https://github.com/microsoft/Cream/tree/main/MiniViT) |
| [Sliced Recursive Transformer](https://arxiv.org/abs/2111.05297) | [ECCV 2022](https://doi.org/10.1007/978-3-031-20053-3_42) · [arXiv](https://arxiv.org/abs/2111.05297) | [szq0214/SReT](https://github.com/szq0214/SReT) |
| [Perceiver: General Perception with Iterative Attention](https://arxiv.org/abs/2103.03206) | [ICML 2021](https://proceedings.mlr.press/v139/jaegle21a.html) · [arXiv](https://arxiv.org/abs/2103.03206) | [google-deepmind/deepmind-research](https://github.com/google-deepmind/deepmind-research/tree/master/perceiver) |

<a id="code-diffusion"></a>

## Diffusion and flow models · 扩散与流模型

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://arxiv.org/abs/2611.31977) | [arXiv](https://arxiv.org/abs/2611.31977) | [WinterCCC/Distill-to-Loop](https://github.com/WinterCCC/Distill-to-Loop) |
| [DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://arxiv.org/abs/2611.30844) | [arXiv](https://arxiv.org/abs/2611.30844) | [OneBoxCream/DyLoMo-DiT](https://github.com/OneBoxCream/DyLoMo-DiT) |
| [Looped Uniform Diffusion Language Models](https://arxiv.org/abs/2610.30066) | [arXiv](https://arxiv.org/abs/2610.30066) | [SaitejaUtpala/looped_udlm](https://github.com/SaitejaUtpala/looped_udlm) |
| [Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305) | [arXiv](https://arxiv.org/abs/2609.40305) | [OpenSenseNova/Looped-DiT](https://github.com/OpenSenseNova/Looped-DiT) |

<a id="code-applications"></a>

## Speech, translation and other applications · 语音、翻译及其他应用

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](https://arxiv.org/abs/2610.30128) | [arXiv](https://arxiv.org/abs/2610.30128) | [Elpmis117/LoopRec](https://github.com/Elpmis117/LoopRec) |
| [LoopICL: Looping a single transformer block to solve tabular tasks](https://arxiv.org/abs/2609.36108) | [arXiv](https://arxiv.org/abs/2609.36108) | [amirbalef/loopicl](https://github.com/amirbalef/loopicl) |
| [LoopCoder: Scaling Code Intelligence via Looped Language Models](https://aclanthology.org/2026.findings-acl.796/) | [Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.796/) | [IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking/blob/main/modeling_iquestloopcoder.py) |

<a id="code-context"></a>

## Surveys and neighboring approaches · 综述与相邻方法

| Paper / 论文 | Publication / 出处 | Code / 代码 |
| --- | --- | --- |
| [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) | [COLM 2025](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2412.06769) | [facebookresearch/coconut](https://github.com/facebookresearch/coconut) |
