<a id="topic-scaling"></a>

# Pretraining, stability and scaling laws

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/scaling#topic-scaling) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-scaling)

How do training tokens, FLOPs and recurrence change the value of another pass?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2612.13385"></a>[Scaling Looped Language Models: Regularization and Efficiency in Depth](https://arxiv.org/abs/2612.13385) | arXiv | — |
| <a id="paper-2611.29704"></a>[Loop-Count Schedules in Looped Transformers: An Empirical Study](https://arxiv.org/abs/2611.29704) | arXiv | — |
| <a id="paper-2610.40325"></a>[How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference](https://arxiv.org/abs/2610.40325) | arXiv | — |
| <a id="paper-2610.01153"></a>[Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts](https://arxiv.org/abs/2610.01153) | arXiv | [GitHub](https://github.com/hed-ucas/LOOM) |
| <a id="paper-2610.23036"></a>[Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design](https://arxiv.org/abs/2610.23036) | arXiv | [GitHub](https://github.com/ifm-ai/xllm-loop) |
| <a id="paper-2610.06833"></a>[Towards Looped Models Done Right, Part II: Rethinking at Fixed Points](https://arxiv.org/abs/2610.06833) | arXiv | [GitHub](https://github.com/ifm-ai/xllm-loop) |
| <a id="paper-2609.35751"></a>[How to Loop MoE: Flatten the Experts, Untie the Attention](https://arxiv.org/abs/2609.35751) | arXiv | [GitHub](https://github.com/SR-A-W/how-to-loop-moe) |
| <a id="paper-2609.40316"></a>[Scaling Laws for Looped Mixture of Experts](https://arxiv.org/abs/2609.40316) | arXiv | — |
| <a id="paper-2609.01343"></a>[SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/abs/2609.01343) | arXiv | — |
| <a id="paper-2609.36636"></a>[What Makes Recurrence Effective in Looped Language Models?](https://arxiv.org/abs/2609.36636) | arXiv | [GitHub](https://github.com/Sphere-AI-Lab/looplm/tree/main/looplm_pipeline) |
| <a id="paper-2608.26973"></a>[Squeezing More from Limited Data with Recursive Transformers](https://arxiv.org/abs/2608.26973) | arXiv | [GitHub](https://github.com/serdardoesml/recursive-lm) |
| <a id="paper-2607.16051"></a>[Loop the Loopies!](https://arxiv.org/abs/2607.16051) | arXiv | [GitHub](https://github.com/zitian-gao/megatron-lm) |
| <a id="paper-2607.19405"></a>[Reproducing Recurrent Transformers: The CoTFormer](https://arxiv.org/abs/2607.19405) | arXiv | [GitHub](https://github.com/COMP6258-Reproducibility-Challenge/CoTFormer) |
| <a id="paper-2606.18524"></a>[Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers](https://arxiv.org/abs/2606.18524) | arXiv | — |
| <a id="paper-2606.16825"></a>[Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models](https://arxiv.org/abs/2606.16825) | arXiv | [GitHub](https://github.com/epfml/looped-moe) |
| <a id="paper-2605.30202"></a>[A Dual-Path Architecture for Scaling Compute and Capacity in LLMs](https://arxiv.org/abs/2605.30202) | arXiv | — |
| <a id="paper-2605.18797"></a>[Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797) | arXiv | [GitHub](https://github.com/FuRuF-11/FullyLoopedTransformer) |
| <a id="paper-2605.09165"></a>[Sparse Layers are Critical to Scaling Looped Language Models](https://arxiv.org/abs/2605.09165) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148156) | [GitHub](https://github.com/ml-ryanlee/looped-moe-scaling) |
| <a id="paper-2605.26733"></a>[Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models](https://arxiv.org/abs/2605.26733) | [ICML 2026](https://icml.cc/virtual/2026/poster/61109) | [GitHub](https://github.com/njuyxw/STARS) |
| <a id="paper-2604.21106"></a>[How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models](https://arxiv.org/abs/2604.21106) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150418) | [GitHub](https://github.com/kschwethelm/looped-lm-scaling) |
| <a id="paper-2604.12946"></a>[Parcae: Scaling Laws For Stable Looped Language Models](https://arxiv.org/abs/2604.12946) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html) | [GitHub](https://github.com/sandyresearch/parcae) |

<details>
<summary>Reading notes and resources (21)</summary>

**Scaling Looped Language Models: Regularization and Efficiency in Depth**<br>
*Boyi Zeng, December 2026*

MiMiMo runs HySparse2 self-decoder layers 2–23 twice within a forward pass, tying only the experts across the passes. The paper compares full tying and untied depth upcycling on matched-compute agentic fine-tuning.

**Loop-Count Schedules in Looped Transformers: An Empirical Study**<br>
*Konstantin Kolokolov, November 2026*

Compares fixed and sampled schedules for running the same Transformer block with pass-specific residual gates. Tracks residual convergence separately from language-model loss beyond trained depth.

**How to Loop Your Transformer: Loop Scaling, Specialization, and Parallel Inference**<br>
*Chanakya Ekbote, October 2026*

Ekbote and colleagues vary where to loop in a dense decoder. The preferred location changes when they fix model size or training FLOPs. See §3.2 for the two comparisons.

**Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts**<br>
*Di He, October 2026*

LOOM studies two obstacles to adding more MoE passes: growth of recurrent-state variance and repeated selection of the same experts.

**Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design**<br>
*Benhao Huang, October 2026*

Controlled pretraining ablations separate recurrence placement, input injection and state design. The authors then test whether those choices transfer to sparse MoE architectures.

**Towards Looped Models Done Right, Part II: Rethinking at Fixed Points**<br>
*Benhao Huang, October 2026*

This follow-up studies fixed-point behavior and how the distribution of training depths affects reuse of terminal KV states during decoding.

**How to Loop MoE: Flatten the Experts, Untie the Attention**<br>
*Shouren Wang, September 2026*

Foil combines fewer, wider expert layers with additional passes. It ties the experts and routers while giving each pass separate attention parameters.

**Scaling Laws for Looped Mixture of Experts**<br>
*Yanbei Chen, September 2026*

A scaling law jointly fits recurrence, sparsity, model size and training data. It predicts how the effective capacity gained from looping changes with expert sparsity.

**SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers**<br>
*Shaowen Wang, September 2026*

SMELT repeats the middle half of an MoE twice. Its comparison closely matches token FLOPs, non-embedding parameters and KV-cache size across four scales.

**What Makes Recurrence Effective in Looped Language Models?**<br>
*Xinlin Zhuang, September 2026*

Vary the input and output stacks and test past the training depth. Knowledge and reasoning scores can respond differently to extra passes.

**Squeezing More from Limited Data with Recursive Transformers**<br>
*Serdar Gülbahar, August 2026*

RecursiveGPT studies data-limited pretraining. The 10M- and 100M-word BabyLM settings test what extra recurrent compute buys when more text is unavailable.

**Loop the Loopies!**<br>
*Zitian Gao, July 2026*

Loopie releases two sparse model sizes and compares looped and conventional MoE pretraining under the same compute budget. Read active and total sizes separately.

[20B-A2B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [6B-A0.6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview)

**Reproducing Recurrent Transformers: The CoTFormer**<br>
*Aras Kavuncu, July 2026*

An independent CoTFormer reproduction compares recurrent variants on language-model perplexity and evaluates out-of-distribution generalization on controlled algorithmic tasks.

**Loop-μP: Residual Scaling and Hyperparameter Transfer in Looped Transformers**<br>
*Shaowen Wang, June 2026*

Loop-μP derives residual and learning-rate scaling rules for tied depth. The experiments test whether a learning rate tuned at small scale transfers across loop counts.

**Tying the Loop -- Tied Expert Layers in Mixture-of-Experts Language Models**<br>
*Martin Jaggi, June 2026*

Expert Tying shares feed-forward experts across adjacent MoE layers while preserving separate attention and routers. It isolates a narrower form of weight reuse.

**A Dual-Path Architecture for Scaling Compute and Capacity in LLMs**<br>
*Markus Frey, May 2026*

One branch loops a shared sublayer. Another uses a wide feed-forward network once. Per-token gates mix the two, separating sequential work from parameter capacity.

**Simply Stabilizing the Loop via Fully Looped Transformer**<br>
*Rao Fu, May 2026*

The Fully Looped Transformer exposes every layer to the recurrent state and injects it through existing attention. Its stability ablations increase the number of passes.

**Sparse Layers are Critical to Scaling Looped Language Models**<br>
*Ryan Lee, May 2026*

Compare dense and sparse looped models under scaling. The paper links the sparse models' advantage to successive passes choosing different experts.

**Stabilizing Recurrent Dynamics for Test-Time Scalable Latent Reasoning in Looped Language Models**<br>
*Xiao-Wen Yang, May 2026*

STARS constrains the dynamics of recurrent hidden states during training and tests whether performance survives further unrolling beyond the usual accuracy peak.

**How Much Is One Recurrence Worth? Iso-Depth Scaling Laws for Looped Language Models**<br>
*Kristian Schwethelm, April 2026*

An iso-depth sweep estimates the unique-parameter equivalent of a recurrence. It also tests how truncating gradients or adding hyper-connections changes that estimate.

**Parcae: Scaling Laws For Stable Looped Language Models**<br>
*Hayden Prairie, April 2026*

Parcae limits the spectral norm of input injection to stabilize repeated updates and fits the saturation of test-time gains as depth increases.

[Weights](https://huggingface.co/SandyResearch/parcae-140m)

</details>
