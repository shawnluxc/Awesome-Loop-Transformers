# Awesome Loop Transformers · 中文导读

如果你要做一个 Loop Transformer 实验，这份指南帮你选第一条 baseline。先确定循环发生在哪几层，再看论文固定了哪些条件，最后找代码和权重。

[English](README.md) · [23 篇论文与 1 个模型发布](docs/papers.md) · [4 组原表对照](docs/comparisons.md) · [参与贡献](CONTRIBUTING.md)

![同一个 Huginn-0125 checkpoint 在 4、8、16、32 次循环下的八项零样本成绩。ARC-Easy 先快后慢，SciQ 在 16 次达到最高值。各子图纵轴均为 0 到 100。](assets/huginn-depth.png)

**推理时多跑一轮，能换来多少？** 用同一个 Huginn checkpoint，ARC-Easy 从 8 次循环的 65.11 分升到 16 次的 69.49 分。再把循环数翻倍，只到 69.91 分。同样是最后一次翻倍，SciQ 从 93.90 降到 93.50。选部署深度时，值得在目标任务上把这段收益和实际解码时间一起量。图中是论文报告的分数。[论文表 1](https://arxiv.org/html/2502.05171v2#S4.T1) · [作图数据](data/huginn-depth.csv)

## 按实验问题选 baseline

| 你想回答什么？ | 从哪里入手 | 怎么比 |
| --- | --- | --- |
| 已经有一个模型，推理时多算几轮有帮助吗？ | Huginn · [权重](https://huggingface.co/tomg-group-umd/huginn-0125) | 固定权重、提示词和解码设置，只改循环次数。保留每个任务的曲线。 |
| 如果从头训练，应该选几轮？ | LoopCoder-v2 · [原文表 2](https://arxiv.org/html/2606.18023v1#S3.T2) | 1、2、3、4 轮对应四个分别训练的模型。两轮在这组实验里平均分最高，不能据此推断把已训练的四轮模型改成两轮会涨分。 |
| 能不能只给部分 token 更多计算？ | Mixture-of-Recursions · [代码](https://github.com/raymin0223/mixture_of_recursions) | 对照固定循环深度。等训练 FLOPs 和等训练 token 数是两组实验，路由节约的计算可以换成更多训练数据。 |
| 手头只有普通预训练模型，能先试循环吗？ | Training-Free Looped Transformers · [论文](https://arxiv.org/abs/2605.23872) | 保留原始模型、直接重复中间层、带阻尼的重复更新三组结果，区分额外深度和更新规则的作用。 |
| 解码方案在我的机器上会更快吗？ | LoopSkim · [原始吞吐表](https://arxiv.org/html/2611.19896v1#A3.T7) | 找到各自引擎的自回归基线、GPU、请求数和计时范围，再比较绝对 tokens/s。 |
| 想让视觉语言模型多看一遍图，应该循环哪里？ | AdaLoop · [代码](https://github.com/xrhan/AdaLoop) / SenseNova-Loop · [权重](https://huggingface.co/sensenova/SenseNova-Loop-9B) | AdaLoop 让问题参与视觉编码器的迭代。SenseNova 重复执行语言解码器的中间 24 层。两种结构检验不同假设。 |

## 如果只读三篇

1. **Universal Transformers** 从同一组 token 的隐状态出发，反复应用共享层，还允许各位置分别停止计算。[原论文](https://arxiv.org/abs/1807.03819)
2. **Huginn** 用一个实际发布的 3.5B 模型展示推理深度曲线。先读表 1，再读表 4 里使用同样训练 token 数的固定深度对照。[表 1](https://arxiv.org/html/2502.05171v2#S4.T1) · [表 4](https://arxiv.org/html/2502.05171v2#S5.T4)
3. **How to Loop Your Transformer** 改变资源约束。在作者研究的稠密模型中，固定参数量时，循环整个堆栈通常更有利。固定训练 FLOPs 时，循环中间一段更划算。[原文 §3.2](https://arxiv.org/html/2610.40325v1#S3.SS2)

截至 2026-11-30，完整目录覆盖基础理论、语言模型预训练、适配与深度分配、推理系统、视觉与多模态。欢迎补充能改变 baseline 选择的论文、权重链接和反例。[论文目录](docs/papers.md) · [投稿说明](CONTRIBUTING.md)
