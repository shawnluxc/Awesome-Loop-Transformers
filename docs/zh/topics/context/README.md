<a id="topic-context"></a>

# 综述与相邻方法

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#topic-context) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-context)

深度循环与其他隐空间计算方法有哪些联系？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| <a id="paper-10.20944-preprints202610.1404.v1"></a>[Looped Language Models: A Survey and Meta-Analysis of Recurrent-Depth Transformers](https://arminazizi98.github.io/looped-lm-survey/looped-lm-survey.pdf)<br>[Preprints.org](https://doi.org/10.20944/preprints202610.1404.v1) · 2026-10 · Seyedarmin Azizi · [项目](https://arminazizi98.github.io/looped-lm-survey/) | 按训练计算量、模型大小、推理深度等控制变量整理已有结果。公开的文献库还能用来向前追溯早期论文。 |
| <a id="paper-2507.06203"></a>[A Survey on Latent Reasoning](https://arxiv.org/abs/2507.06203)<br>[arXiv](https://arxiv.org/abs/2507.06203) · 2025-07 · Rui-Jie Zhu · [项目](https://github.com/multimodal-art-projection/LatentCoT-Horizon/) | 这篇综述梳理了网络激活的递归更新、跨 token 位置的隐状态传递，以及推理轨迹压缩三类方法。 |
| <a id="paper-2412.06769"></a>[Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769)<br>[COLM 2025](https://proceedings.colm.cc/paper_files/paper/2025/hash/ed032b08a8822c3635cdcd961012ce60-Abstract-Conference.html) · [arXiv](https://arxiv.org/abs/2412.06769) · 2024-12 · Shibo Hao · [代码](https://github.com/facebookresearch/coconut) | Coconut 把最后的隐状态当作下一位置的输入嵌入。与在原位置反复经过共享层的模型对读，可以看清两种计算图。 |

论文标题下方列出已核实的发表渠道或预印本来源。点击会议或期刊名称可查看收录依据。单列 arXiv 表示目前只核实到预印本。有 arXiv 版本时，日期采用首版月份。「代码」直达作者公开的实现。
