<a id="topic-diffusion"></a>

# 扩散与流模型

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#topic-diffusion) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion)

一次调用去噪器会复用哪些计算，它与采样步数如何配合？

| 论文与资源 | 这篇看什么 |
| --- | --- |
| <a id="paper-2611.31977"></a>[Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://arxiv.org/abs/2611.31977)<br>[arXiv](https://arxiv.org/abs/2611.31977) · 2026-11 · Chenru Wang · [代码](https://github.com/WinterCCC/Distill-to-Loop) | Dooop 用预训练扩散教师初始化循环学生，让每一轮的输出都拟合教师，最终同一个学生可以按不同深度推理。 |
| <a id="paper-2611.26275"></a>[dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275)<br>[arXiv](https://arxiv.org/abs/2611.26275) · 2026-11 · Handa Li | dLoop 将预训练扩散语言模型改造成循环去噪器，先对同一个部分掩码序列反复细化，再决定写回哪些 token。 |
| <a id="paper-2611.30844"></a>[DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://arxiv.org/abs/2611.30844)<br>[arXiv](https://arxiv.org/abs/2611.30844) · 2026-11 · Lernie Li · [代码](https://github.com/OneBoxCream/DyLoMo-DiT) · [项目](https://oneboxcream.github.io/DyLoMo-DiT/) | DyLoMo-DiT 复用中段层、用稀疏专家路由 token，并根据当前去噪的噪声水平分配内部执行轮数。 |
| <a id="paper-2611.34199"></a>[Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](https://arxiv.org/abs/2611.34199)<br>[arXiv](https://arxiv.org/abs/2611.34199) · 2026-11 · Gen Li | Loop4D 在分开的外观与几何流中复用扩散 Transformer 模块，并用跨模态连接联合预测图像和三维几何。 |
| <a id="paper-2610.05538"></a>[LiFT: Loop Flow Transformers](https://arxiv.org/abs/2610.05538)<br>[arXiv](https://arxiv.org/abs/2610.05538) · 2026-10 · Mohammad Mahdi Derakhshani | LiFT 给共享 DiT 核心的每一轮分配一个中间回归目标，再检验同一更新轨迹能否延伸到训练深度之外。 |
| <a id="paper-2610.30066"></a>[Looped Uniform Diffusion Language Models](https://arxiv.org/abs/2610.30066)<br>[arXiv](https://arxiv.org/abs/2610.30066) · 2026-10 · Saiteja Utpala · [代码](https://github.com/SaitejaUtpala/looped_udlm) | 在均匀扩散语言模型的每个去噪步内复用早期 Transformer 层，固定训练目标和采样器以检验循环本身。 |
| <a id="paper-2610.17877"></a>[LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](https://arxiv.org/abs/2610.17877)<br>[arXiv](https://arxiv.org/abs/2610.17877) · 2026-10 · Zipeng Wang | LoopREG 用预训练视觉编码器监督最后一次共享模块更新后的状态，再对同一权重追加推理轮次。 |
| <a id="paper-2609.40305"></a>[Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305)<br>[arXiv](https://arxiv.org/abs/2609.40305) · 2026-09 · Yong Xien Chng · [代码](https://github.com/OpenSenseNova/Looped-DiT) · [权重](https://huggingface.co/collections/sensenova/looped-dit) | 在单个去噪步内重复执行共享块。比较计算预算时，需要分别考虑块的循环次数和图像采样的去噪步数。 |
| <a id="paper-2608.29160"></a>[Training-Free Hidden-State Refinement for Flow-Matching Image Generators](https://arxiv.org/abs/2608.29160)<br>[arXiv](https://arxiv.org/abs/2608.29160) · 2026-08 · Yuanyi Yan | 在预训练流匹配生成器的每次去噪调用内重复部分层，使内部细化轮数与外层采样步数成为两个独立的计算选择。 |
| <a id="paper-2606.18022"></a>[Recursive Scaling in Masked Diffusion Models](https://arxiv.org/abs/2606.18022)<br>[arXiv](https://arxiv.org/abs/2606.18022) · 2026-06 · Alba Carballo-Castro | R-MDM 在写回掩码 token 前多次执行共享去噪 Transformer，解码策略同时决定运行几轮、放开哪些位置。 |
| <a id="paper-2605.26106"></a>[Looped Diffusion Language Models](https://arxiv.org/abs/2605.26106)<br>[NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152196) · [arXiv](https://arxiv.org/abs/2605.26106) · 2026-05 · Sanghyun Lee | 在掩码扩散语言模型中选择性重复早中段 Transformer 层，并在相同训练 FLOP 预算下与常规基线比较。 |
| <a id="paper-2604.09168"></a>[ELT: Elastic Looped Transformers for Visual Generation](https://arxiv.org/abs/2604.09168)<br>[ECCV 2026](https://doi.org/10.1007/978-3-032-37324-3_17) · [arXiv](https://arxiv.org/abs/2604.09168) · 2026-04 · Sahil Goyal | ELT 在训练时用最后一轮指导中间各轮，使同一个图像或视频生成器可按不同深度运行。 |

论文标题下方列出已核实的发表渠道或预印本来源。点击会议或期刊名称可查看收录依据。单列 arXiv 表示目前只核实到预印本。有 arXiv 版本时，日期采用首版月份。「代码」直达作者公开的实现。
