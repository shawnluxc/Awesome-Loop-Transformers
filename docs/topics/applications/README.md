<a id="topic-applications"></a>

# Speech, translation and other applications

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/applications#topic-applications) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-applications)

Which task settings benefit from spending more computation on the same representation?

## 2026

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2610.28339"></a>[HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction](https://arxiv.org/abs/2610.28339) | arXiv | — |
| <a id="paper-2610.01926"></a>[LAST: Looped Audio Spectrogram Transformer](https://arxiv.org/abs/2610.01926) | arXiv | — |
| <a id="paper-2610.34157"></a>[LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth](https://arxiv.org/abs/2610.34157) | arXiv | — |
| <a id="paper-2610.30128"></a>[Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation](https://arxiv.org/abs/2610.30128) | arXiv | [GitHub](https://github.com/Elpmis117/LoopRec) |
| <a id="paper-2609.29768"></a>[Depth through recurrence: Looped transformers for flow-matching TTS](https://arxiv.org/abs/2609.29768) | arXiv | — |
| <a id="paper-2609.36108"></a>[LoopICL: Looping a single transformer block to solve tabular tasks](https://arxiv.org/abs/2609.36108) | arXiv | [GitHub](https://github.com/amirbalef/loopicl) |
| <a id="paper-2609.15498"></a>[Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG](https://arxiv.org/abs/2609.15498) | arXiv | — |
| <a id="paper-2608.18171"></a>[Looped Language Models Improve Compositional Tool Calling](https://arxiv.org/abs/2608.18171) | arXiv | — |
| <a id="paper-2607.18618"></a>[LatentMT: Machine Translation with Latent Reasoning](https://arxiv.org/abs/2607.18618) | arXiv | — |
| <a id="paper-2026.findings-acl.796"></a>[LoopCoder: Scaling Code Intelligence via Looped Language Models](https://aclanthology.org/2026.findings-acl.796/) | Findings of ACL 2026 | [Hugging Face](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking/blob/main/modeling_iquestloopcoder.py) |
| <a id="paper-2606.18208"></a>[Looped World Models](https://arxiv.org/abs/2606.18208) | arXiv | — |
| <a id="paper-2606.09357"></a>[Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition](https://arxiv.org/abs/2606.09357) | arXiv | — |
| <a id="paper-2606.04678"></a>[Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers](https://arxiv.org/abs/2606.04678) | arXiv | — |

<details>
<summary>Reading notes and resources (13)</summary>

**HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction**<br>
*Ziang Liu, October 2026*

HistoLoop reuses a Transformer at progressively finer spatial scales so each tissue location can draw on context already updated at coarser scales.

**LAST: Looped Audio Spectrogram Transformer**<br>
*Haider Al-Tahan, October 2026*

LAST first encodes the full spectrogram, then revisits only the class token with the shared blocks while holding audio features fixed.

**LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth**<br>
*Huizhe Zhang, October 2026*

LoopGR alternates a shared recommendation decoder with a lightweight context updater and distills longer recurrent trajectories into a lower-budget model.

**Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation**<br>
*Zhanshuo Cao, October 2026*

LoopRec assigns an exit decision to each item in a recommendation history, allowing a shared block to spend extra steps on selected items.

**Depth through recurrence: Looped transformers for flow-matching TTS**<br>
*Jiabao Ai, September 2026*

Flow-matching speech synthesis compares repeating each block consecutively with cycling through a group, measuring intelligibility under different sampler budgets.

**LoopICL: Looping a single transformer block to solve tabular tasks**<br>
*Amir Rezaei Balef, September 2026*

LoopICL repeatedly updates coupled cell and row representations of a table with one block, using a learned exit gate to set the inference budget.

**Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG**<br>
*Pawel Olszowiec, September 2026*

A 12-lead ECG study trains tied and untied encoders under the same protocol, comparing how their hidden states move even at similar classification accuracy.

**Looped Language Models Improve Compositional Tool Calling**<br>
*Andrei Cristian Popescu, August 2026*

Matched fine-tuning recipes compare looped and conventional LMs on single calls and dependent tool sequences. The effect varies with the need to compose calls.

**LatentMT: Machine Translation with Latent Reasoning**<br>
*Wei-Rui Chen, July 2026*

LatentMT adapts a looped LM for translation in 32 directions. Track where improvements saturate as more reasoning steps are added.

**LoopCoder: Scaling Code Intelligence via Looped Language Models**<br>
*Jian Yang, July 2026*

LoopCoder folds a dense checkpoint into a shared block before continued pretraining on code and text. Its instruct and thinking variants share that starting recipe.

[Project](https://ids-lab-asia.github.io/projects/loopcoder/) · [Thinking](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking) · [Evaluation](https://github.com/IQuestLab/IQuest-Coder-V1) · [Instruct](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Instruct)

**Looped World Models**<br>
*Hongyuan Adam Lu, June 2026*

LoopWM repeatedly refines a latent environment state with one shared Transformer block, using inference depth as a budget for world-model prediction.

**Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition**<br>
*Thomas Rolland, June 2026*

Speech encoders provide a controlled test of where and how often to reuse layers. The authors vary both layer placement and recursion count.

**Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers**<br>
*Yacouba Kaloga, June 2026*

LARM alternates latent refinement with CTC supervision checkpoints in a shared speech encoder, then measures word error as inference depth increases.

</details>
