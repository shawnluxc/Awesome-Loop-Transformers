<a id="topic-adaptive"></a>

# Adaptive depth and halting

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/adaptive#topic-adaptive) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptive)

Who gets an extra pass, and how does the model decide when to stop?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2611.40535"></a>[Closing the Loop with Fixed-Point Self-Attention](https://arxiv.org/abs/2611.40535) | NeurIPS 2026 | — |
| <a id="paper-2609.35748"></a>[Improving Test-Time Scaling with Adaptive Looped Transformers](https://arxiv.org/abs/2609.35748) | arXiv | [GitHub](https://github.com/thu-nics/TaH) |
| <a id="paper-2609.03379"></a>[RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory](https://arxiv.org/abs/2609.03379) | arXiv | [GitHub](https://github.com/JensenYX/RecurTrace) |
| <a id="paper-2609.36653"></a>[Scheduling Recursive Reasoning in Looped Transformers](https://arxiv.org/abs/2609.36653) | arXiv | — |
| <a id="paper-2609.15160"></a>[T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing](https://arxiv.org/abs/2609.15160) | arXiv | [GitHub](https://github.com/YuMingQian1234/T-LoopFormer) |
| <a id="paper-2607.14427"></a>[Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers](https://arxiv.org/abs/2607.14427) | arXiv | [GitHub](https://github.com/jlognn/depth-recurrent-convergence) |
| <a id="paper-2606.18206"></a>[Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers](https://arxiv.org/abs/2606.18206) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/148540)<br>[ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=8HeM93bcCq) | [GitHub](https://github.com/nilskiKonjIzDunava/fprm) |
| <a id="paper-2606.29983"></a>[Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping](https://arxiv.org/abs/2606.29983) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152714) | [GitHub](https://github.com/Hsun-Yu/looped_stopping) |
| <a id="paper-2605.12466"></a>[Solve the Loop: Attractor Models for Language and Reasoning](https://arxiv.org/abs/2605.12466) | arXiv | [GitHub](https://github.com/jacobfa/Attractor) |
| <a id="paper-2604.21999"></a>[Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning](https://arxiv.org/abs/2604.21999) | arXiv | [GitHub](https://github.com/che-shr-cat/utm-jax) |
| <a id="paper-2603.01914"></a>[AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth](https://arxiv.org/abs/2603.01914) | arXiv | — |
| <a id="paper-2603.08391"></a>[Adaptive Loops and Memory in Transformers: Think Harder or Know More?](https://arxiv.org/abs/2603.08391) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=F87X9c107e) | — |
| <a id="paper-2602.11451"></a>[LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation](https://arxiv.org/abs/2602.11451) | [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4edfc7fb472789e31de455f8735ecbc3-Abstract-Conference.html) | [GitHub](https://github.com/armenjeddi/loopformer) |

<details>
<summary>Reading notes and resources (13)</summary>

**Closing the Loop with Fixed-Point Self-Attention**<br>
*Mrinal Mathur, November 2026*

Iterates the attention sublayer within a single layer, recomputing queries and keys from the current state with values held fixed. The stopping rule controls attention iterations, not repeats of the full Transformer block.

**Improving Test-Time Scaling with Adaptive Looped Transformers**<br>
*Yichen You, September 2026*

TaH2 directs iterations to selected tokens. Its compute-matched analysis shows why a steeper test-time scaling curve alone can conceal a weaker starting point.

[Weights](https://huggingface.co/nics-efc/TaH2-1.7B-max2)

**RecurTrace: Adaptive Latent Reasoning with Loop-Time Memory**<br>
*Yuxiang Wang, September 2026*

RecurTrace lets each repeated layer attend along its own loop history. Earlier iterations become accessible when the model chooses how to refine a token.

**Scheduling Recursive Reasoning in Looped Transformers**<br>
*Boyuan Wang, September 2026*

TAPS adjusts the size of a recurrent update online according to progress and fluctuation along the trajectory. It changes how far each pass moves.

**T-LoopFormer: Token-Level Elastic-Depth Looped Transformers with Dynamic Routing**<br>
*Mingqian Yu, September 2026*

T-LoopFormer routes each token from its hidden state and maintains separate caches by recursion depth, so active tokens attend to matching-depth states.

**Per-Token Fixed-Point Convergence in Depth-Recurrent Transformers**<br>
*Joe Logan, July 2026*

On a 135M-class checkpoint, the paper compares stopping when successive predictions stabilize with training a router to predict convergence for each token.

**Fixed-Point Reasoners: Stable and Adaptive Deep Looped Transformers**<br>
*Sajad Movahedi, June 2026*

FPRM uses convergence toward a fixed point to halt a looped Transformer. Puzzle experiments test the approach without a hierarchy of nested loops.

**Stabilizing Extrapolation in Looped Transformers via Learned Stochastic Stopping**<br>
*Hsun-Yu Kuo, June 2026*

Varying or learning the stopping time during training changes extrapolation on algorithmic tasks. Stabilizing a computation can also preserve a suboptimal solution.

**Solve the Loop: Attractor Models for Language and Reasoning**<br>
*Jacob Fein-Ashley, May 2026*

An attractor refines a backbone's proposed embeddings to convergence. Implicit differentiation lets the authors study variable-depth refinement in language modeling and puzzles.

[Weights](https://huggingface.co/jacobfa1/attractor-140m)

**Universal Transformers Need Memory: Depth-State Trade-offs in Adaptive Recursive Reasoning**<br>
*Grigory Sapunov, April 2026*

On Sudoku-Extreme, learned scratchpad tokens can reduce the number of adaptive iterations at similar accuracy. Halting initialization affects whether training succeeds.

**AdaPonderLM: Gated Pondering Language Models with Token-Wise Adaptive Depth**<br>
*Shixiang Song, March 2026*

AdaPonderLM learns per-token stopping during pretraining. Once a token halts, later iterations reuse its cached keys and values.

**Adaptive Loops and Memory in Transformers: Think Harder or Know More?**<br>
*Markus Frey, March 2026*

A learned gate controls how many times each layer runs. A separate memory bank supplies storage. Compare their effects on math and commonsense tasks.

**LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation**<br>
*Ahmadreza Jeddi, February 2026*

LoopFormer conditions the shared block on time and step size. A shortcut-consistency objective trains the same model to operate under several user-specified compute budgets.

[Weights](https://huggingface.co/collections/armenjeddi/loopformer)

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2511.08577"></a>[Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning](https://arxiv.org/abs/2511.08577) | [ICML 2026](https://proceedings.mlr.press/v306/fu26t.html) | [GitHub](https://github.com/thu-nics/TaH) |
| <a id="paper-2507.10524"></a>[Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation](https://arxiv.org/abs/2507.10524) | [NeurIPS 2025](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html) | [GitHub](https://github.com/raymin0223/mixture_of_recursions) |
| <a id="paper-2502.12214"></a>[Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement](https://arxiv.org/abs/2502.12214) | arXiv | — |

<details>
<summary>Reading notes and resources (3)</summary>

**Think-at-Hard: Dynamic Looped Transformers for Improved Reasoning**<br>
*Tianyu Fu, November 2025*

Think-at-Hard learns which first-pass predictions to revisit, then applies depth-aware adapters to those tokens. Read the oracle comparison for potential gains from selective iteration.

[Weights](https://huggingface.co/nics-efc/TaH-plus-1.7B)

**Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation**<br>
*Sangmin Bae, July 2025*

Mixture-of-Recursions learns which tokens continue through a shared stack. Recursion-wise caching stores keys and values only for tokens active at that depth.

**Zero Token-Driven Deep Thinking in LLMs: Unlocking the Full Potential of Existing Parameters via Cyclic Refinement**<br>
*Guanghao Li, February 2025*

ZTT leaves the input and output layers outside the loop. Learned zero-token keys enter attention within the shared middle and supply an early-exit signal.

</details>

## 2023

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2310.10845"></a>[CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference](https://arxiv.org/abs/2310.10845) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/1eaa5146756be028ad6fff1efcc8e6bd-Abstract-Conference.html) | [GitHub](https://github.com/epfml/CoTFormer) |

<details>
<summary>Reading notes (1)</summary>

**CoTFormer: A Chain-of-Thought Driven Architecture with Budget-Adaptive Computation Cost at Inference**<br>
*Amirkeivan Mohtashami, October 2023*

CoTFormer retains intermediate computation at the token level and allocates variable compute per token. Its experiments trace quality as the inference budget changes.

</details>
