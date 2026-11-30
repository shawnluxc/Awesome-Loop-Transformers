<a id="topic-foundations"></a>

# Foundations and early weight sharing

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/foundations#topic-foundations) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-foundations)

How did tied layers, repeated attention and learned halting enter the Transformer architecture?

## 2023

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2310.07096"></a>[Sparse Universal Transformer](https://arxiv.org/abs/2310.07096) | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.12/) | [GitHub](https://github.com/shawntan/SUT) |

<details>
<summary>Reading notes (1)</summary>

**Sparse Universal Transformer**<br>
*Shawn Tan, October 2023*

Sparse experts and a stick-breaking halting rule give the Universal Transformer two ways to allocate compute, tested on translation and formal languages.

</details>

## 2021

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2108.10417"></a>[Recurrent multiple shared layers in Depth for Neural Machine Translation](https://arxiv.org/abs/2108.10417) | arXiv | — |
| <a id="paper-2107.05407"></a>[PonderNet: Learning to Ponder](https://arxiv.org/abs/2107.05407) | [ICML 2021 AutoML Workshop](https://openreview.net/pdf?id=1EuxRTe0WN) | — |
| <a id="paper-2106.04279"></a>[Staircase Attention for Recurrent Processing of Sequences](https://arxiv.org/abs/2106.04279) | [NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/5565ab682d6c7f8d9da34ba0919974b0-Abstract-Conference.html) | [GitHub](https://github.com/facebookresearch/ParlAI/tree/main/projects/params_vs_compute/hash_ladder) |
| <a id="paper-2104.06022"></a>[Lessons on Parameter Sharing across Layers in Transformers](https://arxiv.org/abs/2104.06022) | [SustaiNLP Workshop 2023](https://aclanthology.org/2023.sustainlp-1.5/) | [GitHub](https://github.com/takase/share_layer_params) |
| <a id="paper-2101.00234"></a>[Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers](https://arxiv.org/abs/2101.00234) | [Findings of EMNLP 2021](https://aclanthology.org/2021.findings-emnlp.344/) | [GitHub](https://github.com/machelreid/subformer) |

<details>
<summary>Reading notes (5)</summary>

**Recurrent multiple shared layers in Depth for Neural Machine Translation**<br>
*GuoLiang Li, August 2021*

Both the encoder and decoder repeat blocks in depth. English–German and English–French translation experiments compare these models with deep untied Transformers.

**PonderNet: Learning to Ponder**<br>
*Andrea Banino, July 2021*

This adaptive-compute precursor learns when to stop by trading prediction quality against compute, with tests on synthetic extrapolation and question answering.

**Staircase Attention for Recurrent Processing of Sequences**<br>
*Da Ju, June 2021*

The staircase moves a processing window across tokens. Setting its forward step to zero yields a ladder that repeatedly applies a weight-shared Transformer.

**Lessons on Parameter Sharing across Layers in Transformers**<br>
*Sho Takase, April 2021*

Compare three assignments of a small parameter bank to Transformer depth, including cycling through the bank in forward or reversed order.

**Subformer: Exploring Weight Sharing for Parameter Efficiency in Generative Transformers**<br>
*Machel Reid, January 2021*

Subformer combines sandwich-style layer sharing with factorized embeddings. Its translation, summarization and language-modeling experiments compare ways to reduce generative model size.

</details>

## 2020

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2002.08614"></a>[Balancing Cost and Benefit with Tied-Multi Transformers](https://arxiv.org/abs/2002.08614) | [NGT Workshop 2020](https://aclanthology.org/2020.ngt-1.3/) | — |

<details>
<summary>Reading notes (1)</summary>

**Balancing Cost and Benefit with Tied-Multi Transformers**<br>
*Raj Dabre, February 2020*

Supervising each encoder–decoder depth pairing makes several translation depths usable at inference. The experiments also test recurrent stacking and distillation.

</details>

## 2019

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-1909.11942"></a>[ALBERT: A Lite BERT for Self-supervised Learning of Language Representations](https://arxiv.org/abs/1909.11942) | [ICLR 2020](https://iclr.cc/virtual_2020/poster_H1eA7AEtvS.html) | [GitHub](https://github.com/google-research/ALBERT) |
| <a id="paper-1909.01377"></a>[Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) | [NeurIPS 2019](https://proceedings.neurips.cc/paper_files/paper/2019/hash/01386bd6d8e091c2ab4c7c7de644d37b-Abstract.html) | [GitHub](https://github.com/locuslab/deq) |

<details>
<summary>Reading notes (2)</summary>

**ALBERT: A Lite BERT for Self-supervised Learning of Language Representations**<br>
*Zhenzhong Lan, September 2019*

ALBERT ties parameters across encoder layers and factorizes the embedding matrix. It is a fixed-depth reference for parameter savings, with two distinct sources of compression.

**Deep Equilibrium Models**<br>
*Shaojie Bai, September 2019*

Root finding solves for the equilibrium of a tied transformation, and implicit differentiation trains it. The paper includes a self-attention language model.

</details>

## 2018

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-1807.05353"></a>[Recurrent Stacking of Layers for Compact Neural Machine Translation Models](https://arxiv.org/abs/1807.05353) | [AAAI 2019](https://ojs.aaai.org/index.php/AAAI/article/view/4590) | — |
| <a id="paper-1807.03819"></a>[Universal Transformers](https://arxiv.org/abs/1807.03819) | [ICLR 2019](https://research.google/pubs/universal-transformers/) | [GitHub](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py) |

<details>
<summary>Reading notes (2)</summary>

**Recurrent Stacking of Layers for Compact Neural Machine Translation Models**<br>
*Raj Dabre, July 2018*

A translation encoder and decoder each reuse one layer six times. The six-layer untied system gives a direct parameter-sharing baseline.

**Universal Transformers**<br>
*Mostafa Dehghani, July 2018*

All token positions repeatedly apply a shared transition. The adaptive variant lets individual positions halt. Start here for the original depth recurrence.

</details>

## 2016

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-1603.08983"></a>[Adaptive Computation Time for Recurrent Neural Networks](https://arxiv.org/abs/1603.08983) | arXiv | — |

<details>
<summary>Reading notes (1)</summary>

**Adaptive Computation Time for Recurrent Neural Networks**<br>
*Alex Graves, March 2016*

A differentiable halting rule lets an RNN spend extra steps on difficult inputs. Compare its gains on arithmetic with the smaller language-modeling gains.

</details>
