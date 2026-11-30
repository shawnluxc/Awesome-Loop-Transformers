<a id="topic-theory"></a>

# Expressivity and algorithm learning

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/theory#topic-theory) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-theory)

Which computations can a repeated block represent or learn, and under what memory and length assumptions?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2611.31513"></a>[How to build and train your recurrent-depth model: A fixed-point perspective](https://arxiv.org/abs/2611.31513) | arXiv | [GitHub](https://github.com/tmpethick/sparrow) |
| <a id="paper-2610.14456"></a>[Learning to Extrapolate in Depth with Looped Transformers](https://arxiv.org/abs/2610.14456) | arXiv | — |
| <a id="paper-2609.37379"></a>[Looped Transformers as Optimizers](https://arxiv.org/abs/2609.37379) | arXiv | — |
| <a id="paper-2605.30757"></a>[Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation](https://arxiv.org/abs/2605.30757) | arXiv | — |
| <a id="paper-2606.00605"></a>[Looped Transformers with Layer Normalization Provably Learn the Power Method](https://arxiv.org/abs/2606.00605) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/149678) | — |
| <a id="paper-2605.06609"></a>[Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent](https://arxiv.org/abs/2605.06609) | [ICML 2026](https://proceedings.mlr.press/v306/zhang26i.html) | — |
| <a id="paper-2604.15259"></a>[Stability and Generalization in Looped Transformers](https://arxiv.org/abs/2604.15259) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/154011) | [GitHub](https://github.com/ashlab11/generalization) |

<details>
<summary>Reading notes (7)</summary>

**How to build and train your recurrent-depth model: A fixed-point perspective**<br>
*Thomas Pethick, November 2026*

A fixed-point formulation relates input injection to Halpern iteration and gives conditions under which a short backpropagation window suffices.

**Learning to Extrapolate in Depth with Looped Transformers**<br>
*Huitao Yang, October 2026*

For all-pairs graph connectivity under the stated initialization assumptions, the analysis bounds a useful depth interval before extra loops introduce false connections.

**Looped Transformers as Optimizers**<br>
*Yulong Huang, September 2026*

Interpreting recurrent states as fast weights gives a recipe for loop updates. OperLoop combines decay, adaptive steps and a local target.

**Chain-of-Thought and Compressed Looped Transformers: A Memory-Budget Separation**<br>
*Haozhou Zhang, May 2026*

A compressed recurrent state has a fixed working-memory budget. The separation from growing token scratchpads depends on this compression assumption.

**Looped Transformers with Layer Normalization Provably Learn the Power Method**<br>
*Lyumin Wu, May 2026*

For principal-component prediction, gradient training of a looped linear Transformer with layer normalization learns one power-method iteration per attention pass.

**Transformers Efficiently Perform In-Context Logistic Regression via Normalized Gradient Descent**<br>
*Chenyang Zhang, May 2026*

A softmax attention layer trained on single-step updates can be looped to execute normalized gradient descent for in-context logistic regression.

**Stability and Generalization in Looped Transformers**<br>
*Asher Labovich, April 2026*

An analysis of fixed points links input reinjection and normalization to stability. Small models on chess, Sudoku and prefix sums test the predictions.

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2505.19245"></a>[To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers](https://arxiv.org/abs/2505.19245) | arXiv | — |
| <a id="paper-2502.17416"></a>[Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/2676109d49d1eb26d6bc584a8f556305-Abstract-Conference.html) | — |
| <a id="paper-2501.10688"></a>[Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers](https://arxiv.org/abs/2501.10688) | arXiv | — |

<details>
<summary>Reading notes (3)</summary>

**To CoT or To Loop? A Formal Comparison Between Chain-of-Thought and Looped Transformers**<br>
*Kevin Xu, May 2025*

Compare looped evaluation of deterministic computation graphs with stochastic chain-of-thought on approximate inference. The formal advantages depend on the problem class.

**Reasoning with Latent Thoughts: On the Power of Looped Transformers**<br>
*Nikunj Saunshi, February 2025*

Compare a shallow stack, the same stack run repeatedly, and a deeper untied model. Their synthetic reasoning tasks separate effective depth from unique parameter count.

**Neural Algorithmic Reasoning for Hypergraphs with Looped Transformers**<br>
*Zekai Huang, January 2025*

One construction reduces a hypergraph to a graph for shortest paths. Another encodes hyperedges directly to simulate Helly’s algorithm.

</details>

## 2024

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2410.11268"></a>[Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent](https://arxiv.org/abs/2410.11268) | [AISTATS 2025](https://proceedings.mlr.press/v258/chen25i.html) | — |
| <a id="paper-2410.08292"></a>[Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?](https://arxiv.org/abs/2410.08292) | [ICML 2024](https://proceedings.mlr.press/v235/gatmiry24b.html) | — |
| <a id="paper-2410.01405"></a>[On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding](https://arxiv.org/abs/2410.01405) | [ICML 2025](https://proceedings.mlr.press/v267/xu25x.html) | [GitHub](https://github.com/kevin671/tmlt) |
| <a id="paper-2410.21698"></a>[On the Role of Depth and Looping for In-Context Learning with Task Diversity](https://arxiv.org/abs/2410.21698) | arXiv | — |
| <a id="paper-2409.15647"></a>[Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/25cc3adf8c85f7c70989cb8a97a691a7-Abstract-Conference.html) | [GitHub](https://github.com/UW-Madison-Lee-Lab/looped-tf) |
| <a id="paper-2402.01107"></a>[Simulation of Graph Algorithms with Looped Transformers](https://arxiv.org/abs/2402.01107) | [ICML 2024](https://proceedings.mlr.press/v235/back-de-luca24a.html) | [GitHub](https://github.com/watcl-lab/graphalgosimulation) |

<details>
<summary>Reading notes (6)</summary>

**Bypassing the Exponential Dependency: Looped Transformers Efficiently Learn In-context by Multi-step Gradient Descent**<br>
*Bo Chen, October 2024*

For linear vector generation, bounded conditioning lets a looped linear Transformer execute multiple gradient steps without an exponential growth in context examples.

**Can Looped Transformers Learn to Implement Multi-step Gradient Descent for In-context Learning?**<br>
*Khashayar Gatmiry, October 2024*

For in-context linear regression, the population optimum of a linear looped Transformer implements preconditioned gradient descent with a distribution-dependent preconditioner.

**On Expressive Power of Looped Transformers: Theoretical Analysis and Enhancement via Timestep Encoding**<br>
*Kevin Xu, October 2024*

A function-approximation bound motivates conditioning the scale of each pass on its time step. The paper tests the resulting depth signal experimentally.

**On the Role of Depth and Looping for In-Context Learning with Task Diversity**<br>
*Khashayar Gatmiry, October 2024*

Varying regression-task conditioning exposes a depth requirement for linear attention. The analysis also gives robustness guarantees for weight sharing under distribution shift.

**Looped Transformers for Length Generalization**<br>
*Ying Fan, September 2024*

Training targets repeated operations with known iterative solutions. Adaptive loop counts let the model execute those operations on longer algorithmic inputs.

**Simulation of Graph Algorithms with Looped Transformers**<br>
*Artur Back de Luca, February 2024*

The authors construct graph-aware attention heads that simulate traversal and shortest-path algorithms, then identify where finite precision limits the simulation.

</details>

## 2023

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2311.12424"></a>[Looped Transformers are Better at Learning Learning Algorithms](https://arxiv.org/abs/2311.12424) | [ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/b8402301e7f06bdc97a31bfaa653dc32-Abstract-Conference.html) | [GitHub](https://github.com/Leiay/looped_transformer) |
| <a id="paper-2301.13196"></a>[Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196) | [ICML 2023](https://proceedings.mlr.press/v202/giannou23a.html) | [GitHub](https://github.com/jysohn1108/Looped-Transformer) |

<details>
<summary>Reading notes (2)</summary>

**Looped Transformers are Better at Learning Learning Algorithms**<br>
*Liu Yang, November 2023*

A looped network learns in-context fitting procedures on regression problems. Compare it with an untied Transformer on the same function class and count how many iterations it needs.

**Looped Transformers as Programmable Computers**<br>
*Angeliki Giannou, January 2023*

An explicit weight construction lets a shared Transformer execute instructions in a loop. The result concerns representational capacity under the construction.

</details>
