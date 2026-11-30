<a id="topic-recursive"></a>

# Recursive reasoning and puzzle solvers

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/recursive#topic-recursive) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-recursive)

How do compact solvers update a proposed answer on puzzles and algorithmic tasks?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2609.34585"></a>[Compute Time Scaling with Recursive Models for Combinatorial Optimization](https://arxiv.org/abs/2609.34585) | arXiv | — |
| <a id="paper-2609.01449"></a>[Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning](https://arxiv.org/abs/2609.01449) | [NeurIPS 2026 BeNTo Workshop](https://arxiv.org/abs/2609.01449#:~:text=Accepted) | — |
| <a id="paper-2609.39967"></a>[What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling](https://arxiv.org/abs/2609.39967) | arXiv | — |
| <a id="paper-2609.26487"></a>[When Recursive Models Finish Computing](https://arxiv.org/abs/2609.26487) | arXiv | — |
| <a id="paper-2608.24136"></a>[Steering Recurrent Reasoners at Inference Time with Readout Feedback](https://arxiv.org/abs/2608.24136) | arXiv | — |
| <a id="paper-2607.02491"></a>[G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models](https://arxiv.org/abs/2607.02491) | arXiv | — |
| <a id="paper-2606.03741"></a>[When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning](https://arxiv.org/abs/2606.03741) | [ICML 2026 CompLearn Workshop](https://openreview.net/forum?id=7n485sq1xH) | — |
| <a id="paper-2605.21488"></a>[Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning](https://arxiv.org/abs/2605.21488) | [ICML 2026](https://icml.cc/virtual/2026/poster/61915) | [GitHub](https://github.com/locuslab/eqr) |
| <a id="paper-2605.19943"></a>[Probabilistic Tiny Recursive Model](https://arxiv.org/abs/2605.19943) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150974) | [GitHub](https://github.com/amins01/ptrm) |
| <a id="paper-2604.18839"></a>[One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models](https://arxiv.org/abs/2604.18839) | [ICML 2026](https://proceedings.mlr.press/v306/cameron26a.html) | [GitHub](https://github.com/wwwwwwwwz/DenoisingRecursionModels) |
| <a id="paper-2603.02193"></a>[Symbol-Equivariant Recurrent Reasoning Models](https://arxiv.org/abs/2603.02193) | [ICML 2026](https://proceedings.mlr.press/v306/freinschlag26a.html) | [GitHub](https://github.com/ml-jku/SE-RRM) |
| <a id="paper-2603.08082"></a>[Tiny Autoregressive Recursive Models](https://arxiv.org/abs/2603.08082) | [ICLR 2026 LIT Workshop](https://openreview.net/forum?id=ikNCYypbT9)<br>[ICLR 2026 RSI Workshop](https://openreview.net/forum?id=aY5kmaNrwB) | [GitHub](https://github.com/pauliusrauba/autoregressive-TRM) |

<details>
<summary>Reading notes (12)</summary>

**Compute Time Scaling with Recursive Models for Combinatorial Optimization**<br>
*Zhengxi Zhang, September 2026*

A graph-aware TRM varies both recurrent depth and the number of sampled solutions. The same backbone is tested on routing and independent-set problems.

**Diffusion as a Training Curriculum for Timestep-Free Iterative Reasoning**<br>
*Mariia Drozdova, September 2026*

A timestep-free denoiser carries hidden state across iterations. Changing the test-time noise schedule probes what the diffusion curriculum taught the solver.

**What Limits Recursive Reasoning Models: Optimization, Architecture and Test-Time Scaling**<br>
*Yuliana Shakhvalieva, September 2026*

A common training pipeline compares HRM, TRM and URM. The ablations vary the gradient horizon, batch size and update to the recurrent state.

**When Recursive Models Finish Computing**<br>
*Hare Krishna, September 2026*

The authors track attention and MLP variants of TRM beyond their usual Sudoku budget, distinguishing the first correct solution from continued state updates.

**Steering Recurrent Reasoners at Inference Time with Readout Feedback**<br>
*Shunsuke Kamiya, August 2026*

Intermediate readout probabilities steer the next latent update in trained puzzle solvers. Compare the intervention with simply extending the rollout or sampling extra trajectories.

**G-RRM: Guiding Symbolic Solvers with Recurrent Reasoning Models**<br>
*Timo Bertram, July 2026*

A recurrent solver proposes assignments for a symbolic search algorithm. Compare backtracking and SAT solvers to see when they can recover from incorrect neural hints.

**When to Re-Plan: Subgoal Persistence in Hierarchical Latent Reasoning**<br>
*Ayushi Chadha, June 2026*

A slow module sets a direction for several fast updates. Varying how long that direction persists tests when replanning helps on ARC tasks.

**Equilibrium Reasoners: Learning Attractors Enables Scalable Reasoning**<br>
*Benhao Huang, May 2026*

Equilibrium Reasoners vary the length of a trajectory and the number of initializations. These distinguish extra refinement from broader exploration.

**Probabilistic Tiny Recursive Model**<br>
*Amin Sghaier, May 2026*

Gaussian noise creates different TRM solution trajectories. The original halting head ranks them without retraining the puzzle solver.

**One Step Forward and K Steps Back: Better Reasoning with Denoising Recursion Models**<br>
*Chris Cameron, April 2026*

A shared Transformer learns to undo corruption over several refinement steps. Intermediate training states give the solver a path from a noisy puzzle to a solution.

**Symbol-Equivariant Recurrent Reasoning Models**<br>
*Richard Freinschlag, March 2026*

Symbol-equivariant layers make the solver behave consistently when digits or colors are permuted. Sudoku size transfer tests that inductive bias.

**Tiny Autoregressive Recursive Models**<br>
*Paulius Rauba, March 2026*

A controlled conversion to autoregressive TRM holds blocks, tokens and objective fixed. The full design shows no consistent gain on the character-level tasks tested.

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2512.11847"></a>[Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute](https://arxiv.org/abs/2512.11847) | arXiv | [GitHub](https://github.com/AntonioRoye/TinyRecursiveModels) |
| <a id="paper-2512.14693"></a>[Universal Reasoning Model](https://arxiv.org/abs/2512.14693) | arXiv | [GitHub](https://github.com/UbiquantAI/URM) |
| <a id="paper-2511.08653"></a>[Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion](https://arxiv.org/abs/2511.08653) | [Neural Networks 2026](https://doi.org/10.1016/j.neunet.2026.109720) | [GitHub](https://github.com/Kaleemullahqasim/CGAR) |
| <a id="paper-2511.02886"></a>[Test-time Adaptation of Tiny Recursive Models](https://arxiv.org/abs/2511.02886) | arXiv | [GitHub](https://github.com/TrelisResearch/TinyRecursiveModels) |
| <a id="paper-2510.04871"></a>[Less is More: Recursive Reasoning with Tiny Networks](https://arxiv.org/abs/2510.04871) | arXiv | [GitHub](https://github.com/SamsungSAILMontreal/TinyRecursiveModels) |
| <a id="paper-2510.00355"></a>[Hierarchical Reasoning Models: Perspectives and Misconceptions](https://arxiv.org/abs/2510.00355) | arXiv | — |
| <a id="paper-2506.21734"></a>[Hierarchical Reasoning Model](https://arxiv.org/abs/2506.21734) | arXiv | [GitHub](https://github.com/sapientinc/HRM) |
| <a id="paper-2502.15794"></a>[Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction](https://arxiv.org/abs/2502.15794) | [ICML 2025](https://proceedings.mlr.press/v267/xu25q.html) | [GitHub](https://github.com/khalil-research/ConsFormer) |

<details>
<summary>Reading notes (8)</summary>

**Tiny Recursive Models on ARC-AGI-1: Inductive Biases, Identity Conditioning, and Test-Time Compute**<br>
*Antonio Roye-Azar, December 2025*

An ARC-AGI-1 checkpoint study separates the effects of latent updates, puzzle identifiers and voting over augmented inputs.

**Universal Reasoning Model**<br>
*Zitian Gao, December 2025*

URM tests which Universal Transformer components matter on puzzles, then adds short convolutions and truncates the training gradient through depth.

**Accelerating Training Speed of Tiny Recursive Models with Curriculum Guided Adaptive Recursion**<br>
*Kaleem Ullah Qasim, November 2025*

A curriculum increases recursion depth during training and changes the weights assigned to intermediate losses. Sudoku ablations isolate the two choices.

**Test-time Adaptation of Tiny Recursive Models**<br>
*Ronan Killian McGovern, November 2025*

Pretraining and competition-time adaptation use distinct budgets. The ARC experiments compare updating the whole recursive model, LoRA weights or task embeddings.

**Less is More: Recursive Reasoning with Tiny Networks**<br>
*Alexia Jolicoeur-Martineau, October 2025*

TRM replaces HRM’s two networks with one small recurrent network. The comparison asks how much hierarchy the puzzle solver needs.

**Hierarchical Reasoning Models: Perspectives and Misconceptions**<br>
*Renee Ge, September 2025*

The authors vary HRM design choices on grid tasks. Read alongside the original paper to identify alternative explanations for its results.

**Hierarchical Reasoning Model**<br>
*Guan Wang, June 2025*

Two shared modules run at different speeds. Follow how the slower planning state and the faster state exchange information on puzzles.

**Self-Supervised Transformers as Iterative Solution Improvers for Constraint Satisfaction**<br>
*Yudong W. Xu, February 2025*

ConsFormer learns one improvement to a constraint assignment, then applies it repeatedly at test time. Its training signal comes from differentiable constraint violations.

</details>
