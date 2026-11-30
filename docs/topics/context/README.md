<a id="topic-context"></a>

# Surveys and neighboring approaches

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/context#topic-context) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-context)

How does recurrent depth fit among other ways to compute in latent space?

| Paper and resources | What to look for |
| --- | --- |
| <a id="paper-10.20944-preprints202610.1404.v1"></a>[Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](https://arminazizi98.github.io/looped-lm-survey/looped-lm-survey.pdf)<br>[Preprints.org](https://doi.org/10.20944/preprints202610.1404.v1) · 2026-10 · Seyedarmin Azizi · [Project](https://arminazizi98.github.io/looped-lm-survey/) | Groups reported results by what was held fixed, including training compute, model size and inference depth. Its released corpus also points to earlier papers. |
| <a id="paper-2507.06203"></a>[A Survey on Latent Reasoning](https://arxiv.org/abs/2507.06203)<br>[arXiv](https://arxiv.org/abs/2507.06203) · 2025-07 · Rui-Jie Zhu · [Project](https://github.com/multimodal-art-projection/LatentCoT-Horizon/) | A survey of latent reasoning distinguishes recurrence over network activations, propagation across token positions and compression of reasoning traces. |
| <a id="paper-2412.06769"></a>[Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769)<br>[COLM 2025](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2412.06769) · 2024-12 · Shibo Hao · [Code](https://github.com/facebookresearch/coconut) | Coconut feeds the last hidden state back as the next input embedding. Compare this sequence of latent positions with looping over the same positions. |

Each title is followed by its verified publication venue or preprint source. A venue links to the publication or acceptance record. An arXiv label alone means we have only verified the preprint. Dates give the first arXiv version’s month when available. Code links open public author implementations.
