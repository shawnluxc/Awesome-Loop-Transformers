<a id="topic-analysis"></a>

# Mechanistic analysis and evaluation

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/analysis#topic-analysis) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-analysis)

What changes inside the loop, and when does extra depth stop helping?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2611.29171"></a>[What Makes Recurrence Generalize Across Lengths?](https://arxiv.org/abs/2611.29171) | [NeurIPS 2026 AXIOM Workshop](https://openreview.net/forum?id=r9gIjLoGX7) | — |
| <a id="paper-2611.28808"></a>[When do stored facts become available in looped transformers?](https://arxiv.org/abs/2611.28808) | arXiv | — |
| <a id="paper-2610.34639"></a>[Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models](https://arxiv.org/abs/2610.34639) | arXiv | [GitHub](https://github.com/Muuzzziiy/cql-handoff) |
| <a id="paper-2610.31421"></a>[How Depth Growth and Looping Shape In-Context Learning in Language Models](https://arxiv.org/abs/2610.31421) | arXiv | — |
| <a id="paper-2610.24135"></a>[Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/abs/2610.24135) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/150577) | [GitHub](https://github.com/magnus-sesodia/insidetheloop) |
| <a id="paper-2610.19768"></a>[Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers](https://arxiv.org/abs/2610.19768) | arXiv | — |
| <a id="paper-2610.18127"></a>[Monitoring latent reasoning in looped language models](https://arxiv.org/abs/2610.18127) | arXiv | — |
| <a id="paper-2610.02741"></a>[On the Chain-of-Thought Monitorability of Looped Language Models](https://arxiv.org/abs/2610.02741) | arXiv | — |
| <a id="paper-2609.33144"></a>[Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers](https://arxiv.org/abs/2609.33144) | arXiv | — |
| <a id="paper-2609.01924"></a>[Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?](https://arxiv.org/abs/2609.01924) | arXiv | — |
| <a id="paper-2609.21383"></a>[Prediction Dynamics in Depth-Recurrent Language Models](https://arxiv.org/abs/2609.21383) | arXiv | — |
| <a id="paper-2609.16665"></a>[Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers](https://arxiv.org/abs/2609.16665) | arXiv | — |
| <a id="paper-2609.39892"></a>[Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does](https://arxiv.org/abs/2609.39892) | arXiv | [GitHub](https://github.com/wjjpku/howloop) |
| <a id="paper-2608.26556"></a>[Dynamical phase selection controls compute scaling in looped transformers](https://arxiv.org/abs/2608.26556) | arXiv | — |
| <a id="paper-2607.10681"></a>[Spectral Margins and Memory Routing in Looped Transformers](https://arxiv.org/abs/2607.10681) | arXiv | [GitHub](https://github.com/clojure-finance/mythjure) |
| <a id="paper-2607.20594"></a>[When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers](https://arxiv.org/abs/2607.20594) | arXiv | — |
| <a id="paper-2606.24898"></a>[Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models](https://arxiv.org/abs/2606.24898) | arXiv | [GitHub](https://github.com/Rituraj003/readout-blind-spot) |
| <a id="paper-2605.17811"></a>[One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer](https://arxiv.org/abs/2605.17811) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/155435) | [GitHub](https://github.com/juchengshen/air) |
| <a id="paper-2604.11791"></a>[A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153805) | [GitHub](https://github.com/HughBlayney/looped-mechanistic-analysis) |
| <a id="paper-2604.07822"></a>[Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers](https://arxiv.org/abs/2604.07822) | [COLM 2026](https://proceedings.colm.cc/paper_files/paper/2026/hash/37050ebbbd7096719ab96cec19a4c69f-Abstract-Conference.html) | [GitHub](https://github.com/OSU-NLP-Group/Loop-Think-Generalize) |
| <a id="paper-2602.10097"></a>[Step-resolved data attribution for looped transformers](https://arxiv.org/abs/2602.10097) | [ICML 2026](https://proceedings.mlr.press/v306/kaissis26a.html) | [GitHub](https://github.com/gkaissis/step-decomposed-influence-oss) |
| <a id="paper-2602.08864"></a>[Understanding Dynamic Compute Allocation in Recurrent Transformers](https://arxiv.org/abs/2602.08864) | [ICML 2026](https://proceedings.mlr.press/v306/moosa26a.html) | [GitHub](https://github.com/merlresearch/ANIRA) |
| <a id="paper-2601.10242"></a>[Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?](https://arxiv.org/abs/2601.10242) | arXiv | — |

<details>
<summary>Reading notes and resources (23)</summary>

**What Makes Recurrence Generalize Across Lengths?**<br>
*Yoonsung Jung, November 2026*

In controlled state tracking, operation tokenization and positional encoding change how far a shared block transfers to sequences longer than training.

**When do stored facts become available in looped transformers?**<br>
*Fabio Valerio Massoli, November 2026*

Probes and interventions track when memorized facts become readable during recurrence, comparing final-only supervision with supervision at every pass.

**Cross-Loop Query Handoff: How Later Loops Redirect Two-Hop Retrieval in the Ouro Looped Language Models**<br>
*Ziyu Mu, October 2026*

Swapping late-loop queries into an early Ouro pass can repair synthetic two-hop retrieval. The effect is weaker on natural questions.

**How Depth Growth and Looping Shape In-Context Learning in Language Models**<br>
*Ferdinand Kapl, October 2026*

Comparisons with depth-grown and dense models trace how layer reuse affects in-context learning, including the contribution of induction heads.

**Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal**<br>
*Magnus Sesodia, October 2026*

Permutation traversal supplies ground truth at every hop. Interventions trace how a tied model spreads intermediate nodes across its available iterations.

**Learning to Compute Is Not Learning to Retain or Reuse in Looped Transformers**<br>
*Peilong Zhou, October 2026*

A state-machine simulator supplies exact counterfactuals, showing that an intermediate state can reveal the right answer before downstream computation can reuse it.

**Monitoring latent reasoning in looped language models**<br>
*Pawel Olszowiec, October 2026*

Five inspection lenses compare eight looped language models, distinguishing architectures that carry the prompt in state from those that reread it each pass.

**On the Chain-of-Thought Monitorability of Looped Language Models**<br>
*Han Wang, October 2026*

Eight monitoring tasks compare reasoning traces across loop depths and with matched models. Depth affects cue visibility differently across stress tests.

**Beyond the Training Horizon: Mechanisms and Limits of Length Generalization in Looped Transformers**<br>
*Jia Liang, September 2026*

Interventions on algorithmic tasks reveal two ways to carry an intermediate result, updating a fixed readout or moving state across token positions.

[Project](https://github.com/jialiang19/looped-transformer-mechanism-lengthGen)

**Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?**<br>
*Wenlong Wang, September 2026*

Causal probes of repeatedly applied Transformer blocks distinguish answer information reconstructed within each Ouro loop from a shorter readable window in Huginn. Version 2 adds an explicit test of whether an edited answer survives subsequent passes.

**Prediction Dynamics in Depth-Recurrent Language Models**<br>
*Xinyue Luo, September 2026*

Completed Huginn and Ouro trajectories reveal when later score changes preserve answer rankings. The analysis separates common score shifts from changes between candidates.

**Right Direction, Wrong Step: Geometric Analysis of Finite-Step Failure in Looped Transformers**<br>
*Zhihao Guo, September 2026*

Rescaling a model’s proposed update distinguishes a bad direction from an oversized step. Some harmful full steps improve answer support when shortened.

**Shared Weights, Selected Computations: How Looped Transformers Route What Each Loop Does**<br>
*Jiaju Wu, September 2026*

On graph walks, changing the state entering a frozen loop selects different transitions. Patching attention patterns tests this routing mechanism.

**Dynamical phase selection controls compute scaling in looped transformers**<br>
*Gunn Kim, August 2026*

Different initializations can reach similar accuracy through different dynamics. The paper connects their bifurcations to the resulting cost of inference.

**Spectral Margins and Memory Routing in Looped Transformers**<br>
*Matthias M. M. Buehlmaier, July 2026*

Small models on multi-hop copying reveal that the residual carry matters differently when training depth is fixed versus sampled.

**When Does Recurrence Become an Algorithm? Convergence Selection in Weight-Tied Looped Transformers**<br>
*Tong Zhang, July 2026*

On group word problems, the trained loop advances a computation frontier whose speed depends on the ratio of training length to loop budget.

**Dense Supervision Is Not Enough: The Readout Blind Spot in Looped Language Models**<br>
*Rituraj Sharma, June 2026*

With normalized readouts, per-loop prediction losses can leave hidden-state norms uncontrolled. Compare norm penalties, alternative readouts and normalization between passes.

**One Model, Two Roles: Emergent Specialization in a Shared Recurrent Transformer**<br>
*Jucheng Shen, May 2026*

One Transformer updates two states but receives the encoded input on only one kind of update. Freezing either state probes their emerging roles.

**A Mechanistic Analysis of Looped Reasoning Language Models**<br>
*Hugh Blayney, April 2026*

Following individual layers across repeated cycles reveals distinct fixed points within the same block and attention-head behavior that stabilizes across recurrences.

**Loop, Think, & Generalize: Implicit Reasoning in Recurrent-Depth Transformers**<br>
*Harsh Kohli, April 2026*

Controlled multi-hop tasks separate composing unseen combinations from extrapolating to longer chains. Further recurrence eventually degrades some answers.

**Step-resolved data attribution for looped transformers**<br>
*Georgios Kaissis, February 2026*

Step-Decomposed Influence breaks a training example’s influence score into contributions at each recurrence, using sketching to avoid storing individual gradients.

**Understanding Dynamic Compute Allocation in Recurrent Transformers**<br>
*Ibraheem Muhammad Moosa, February 2026*

Synthetic tasks make token difficulty observable. The authors find that allocating more compute to difficult tokens can coexist with poor length extrapolation.

**Loop as a Bridge: Can Looped Transformers Truly Link Representation Space and Natural Language Outputs?**<br>
*Guanxu Chen, January 2026*

The gap between probed knowledge and stated answers can shrink as representations deteriorate. The authors track both sides across loops.

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2509.23314"></a>[Two-Scale Latent Dynamics for Recurrent-Depth Transformers](https://arxiv.org/abs/2509.23314) | [NeurIPS 2025 UniReps Workshop](https://gladia.di.uniroma1.it/publication/2025-pappone-twoscale/) | — |
| <a id="paper-2507.02199"></a>[Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer](https://arxiv.org/abs/2507.02199) | [COLM 2025 XLLM-Reason-Plan Workshop](https://xllm-reasoning-planning-workshop.github.io/#accepted_papers) | [GitHub](https://github.com/wenquanlu/huginn-latent-cot) |

<details>
<summary>Reading notes (2)</summary>

**Two-Scale Latent Dynamics for Recurrent-Depth Transformers**<br>
*Francesco Pappone, September 2025*

Measurements distinguish small refinements within recurrent blocks from drift between blocks. Changes in step size motivate an early-exit criterion.

**Latent Chain-of-Thought? Decoding the Depth-Recurrent Transformer**<br>
*Wenquan Lu, July 2025*

Logit and Coda lenses probe intermediate arithmetic results in Huginn. What can be decoded changes with the layer and the chosen readout.

</details>
