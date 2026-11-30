<a id="topic-applications"></a>

# 语音、翻译及其他应用

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#topic-applications) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-applications)

在哪些任务中，对同一表示多算几轮值得付出额外开销？

## 2026

| 论文 | 发表渠道 | 代码 |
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
<summary>阅读笔记与资源 (13)</summary>

**HistoLoop: Coarse-to-Fine Spatial Context Integration with a Looped Transformer for Histology-Based Spatial Gene Expression Prediction**<br>
*Ziang Liu，2026 年 10 月*

HistoLoop 在由粗到细的空间尺度上复用 Transformer，使每个组织位置都能读取经过较粗尺度整合的上下文。

**LAST: Looped Audio Spectrogram Transformer**<br>
*Haider Al-Tahan，2026 年 10 月*

LAST 先编码整幅音频频谱，再固定音频特征，只让分类 token 经过共享模块继续细化。

**LoopGR: Parameter-Efficient Scaling for Generative Recommendation via Recurrent Depth**<br>
*Huizhe Zhang，2026 年 10 月*

LoopGR 交替运行共享推荐解码器和轻量上下文更新器，再将较长的递归轨迹蒸馏给计算预算更低的模型。

**Think Harder Where It Matters: Item-Level Adaptive Recursion for Sequential Recommendation**<br>
*Zhanshuo Cao，2026 年 10 月*

LoopRec 在推荐历史的每个物品位置学习退出决策，让共享模块把额外迭代留给需要更多计算的物品。

**Depth through recurrence: Looped transformers for flow-matching TTS**<br>
*Jiabao Ai，2026 年 9 月*

在流匹配语音合成中比较逐块连续重复与成组循环，并改变采样步数，观察权重复用顺序对可懂度的影响。

**LoopICL: Looping a single transformer block to solve tabular tasks**<br>
*Amir Rezaei Balef，2026 年 9 月*

LoopICL 用单个共享模块同时细化表格单元与样本行的表示，并通过学习到的退出门控制推理预算。

**Same path, different walk: a mechanistic comparison of looped and stacked transformer encoders on 12-lead ECG**<br>
*Pawel Olszowiec，2026 年 9 月*

在相同训练流程下对比共享与非共享编码器，检验两者在十二导联心电图分类精度相近时，内部表示轨迹有何差异。

**Looped Language Models Improve Compositional Tool Calling**<br>
*Andrei Cristian Popescu，2026 年 8 月*

在相同微调配置下比较独立工具调用与存在依赖的调用序列，检验任务是否需要组合多个调用会怎样影响循环的收益。

**LatentMT: Machine Translation with Latent Reasoning**<br>
*Wei-Rui Chen，2026 年 7 月*

LatentMT 将循环语言模型适配到 32 个翻译方向，并检验随着隐式推理步数增加，翻译质量何时趋于饱和。

**LoopCoder: Scaling Code Intelligence via Looped Language Models**<br>
*Jian Yang，2026 年 7 月*

LoopCoder 把稠密检查点折叠成共享块，再用代码与文本继续预训练。指令版和推理版从这套方案出发。

[项目](https://ids-lab-asia.github.io/projects/loopcoder/) · [推理权重](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking) · [评测](https://github.com/IQuestLab/IQuest-Coder-V1) · [指令权重](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Instruct)

**Looped World Models**<br>
*Hongyuan Adam Lu，2026 年 6 月*

LoopWM 用一个共享 Transformer 模块反复细化环境隐状态，把推理轮数作为世界模型预测的计算预算。

**Rethinking Depth: A study of the Recursive-Transformer for Speech Recognition**<br>
*Thomas Rolland，2026 年 6 月*

用语音识别编码器分别改变权重复用的位置与轮数，考察把循环放在不同编码阶段的影响。

**Test-Time Compute Scaling for ASR with Depth-Conditioned Looped Transformers**<br>
*Yacouba Kaloga，2026 年 6 月*

LARM 在共享语音编码器中交替安排隐状态细化和 CTC 监督点，通过词错率观察增加推理深度的效果。

</details>
