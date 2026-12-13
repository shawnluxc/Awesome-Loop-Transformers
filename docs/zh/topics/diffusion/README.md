<a id="topic-diffusion"></a>

# 扩散与流模型

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#topic-diffusion) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion)

一次调用去噪器会复用哪些计算，它与采样步数如何配合？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2612.02451"></a>[Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers](https://arxiv.org/abs/2612.02451) | arXiv | — |
| <a id="paper-2612.09152"></a>[LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation](https://arxiv.org/abs/2612.09152) | arXiv | — |
| <a id="paper-2611.31977"></a>[Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth](https://arxiv.org/abs/2611.31977) | arXiv | [GitHub](https://github.com/WinterCCC/Distill-to-Loop) |
| <a id="paper-2611.26275"></a>[dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement](https://arxiv.org/abs/2611.26275) | arXiv | — |
| <a id="paper-2611.30844"></a>[DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers](https://arxiv.org/abs/2611.30844) | arXiv | [GitHub](https://github.com/OneBoxCream/DyLoMo-DiT) |
| <a id="paper-2611.34199"></a>[Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers](https://arxiv.org/abs/2611.34199) | arXiv | — |
| <a id="paper-2611.41903"></a>[LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control](https://arxiv.org/abs/2611.41903) | arXiv | — |
| <a id="paper-2611.32175"></a>[LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement](https://arxiv.org/abs/2611.32175) | arXiv | — |
| <a id="paper-2610.05538"></a>[LiFT: Loop Flow Transformers](https://arxiv.org/abs/2610.05538) | arXiv | — |
| <a id="paper-2610.30066"></a>[Looped Uniform Diffusion Language Models](https://arxiv.org/abs/2610.30066) | arXiv | [GitHub](https://github.com/SaitejaUtpala/looped_udlm) |
| <a id="paper-2610.17877"></a>[LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers](https://arxiv.org/abs/2610.17877) | arXiv | — |
| <a id="paper-2609.40305"></a>[Looped Diffusion Transformer](https://arxiv.org/abs/2609.40305) | arXiv | [GitHub](https://github.com/OpenSenseNova/Looped-DiT) |
| <a id="paper-2608.29160"></a>[Training-Free Hidden-State Refinement for Flow-Matching Image Generators](https://arxiv.org/abs/2608.29160) | arXiv | — |
| <a id="paper-2606.18022"></a>[Recursive Scaling in Masked Diffusion Models](https://arxiv.org/abs/2606.18022) | arXiv | — |
| <a id="paper-2605.26106"></a>[Looped Diffusion Language Models](https://arxiv.org/abs/2605.26106) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/152196) | — |
| <a id="paper-2604.09168"></a>[ELT: Elastic Looped Transformers for Visual Generation](https://arxiv.org/abs/2604.09168) | [ECCV 2026](https://doi.org/10.1007/978-3-032-37324-3_17) | — |

<details>
<summary>阅读笔记与资源 (16)</summary>

**Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers**<br>
*Shangye Song，2026 年 12 月*

量化单个去噪步内反复执行共享 DiT 块带来的更新，据此结束预热。随后被跳过的采样步复用速度缓存，在刷新时补偿位移。

[项目](https://wrecklong.github.io/LoopCache/)

**LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation**<br>
*Chao Liu，2026 年 12 月*

冻结的 Looped-DiT 在一次去噪器前向中按窗口分配共享块的重复次数，给细节丰富且隐状态尚未收敛的窗口更多循环；这与分辨率级联的采样步是两回事。

**Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth**<br>
*Chenru Wang，2026 年 11 月*

Dooop 用预训练扩散教师初始化循环学生，让每一轮的输出都拟合教师，最终同一个学生可以按不同深度推理。

**dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement**<br>
*Handa Li，2026 年 11 月*

dLoop 将预训练扩散语言模型改造成循环去噪器，先对同一个部分掩码序列反复细化，再决定写回哪些 token。

**DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers**<br>
*Lernie Li，2026 年 11 月*

DyLoMo-DiT 复用中段层、用稀疏专家路由 token，并根据当前去噪的噪声水平分配内部执行轮数。

[项目](https://oneboxcream.github.io/DyLoMo-DiT/)

**Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers**<br>
*Gen Li，2026 年 11 月*

Loop4D 在分开的外观与几何流中复用扩散 Transformer 模块，并用跨模态连接联合预测图像和三维几何。

**LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control**<br>
*Shu Han，2026 年 11 月*

在一个去噪步内重复调用共享去噪核心，并按逻辑深度调制。RGB 视频和点图保留各自的状态，并通过外观到几何的连接交换信息。

**LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement**<br>
*Xiaocheng Lu，2026 年 11 月*

在同一个去噪步内，预训练 DiT 的核心层会再次处理自己的输出。每个图像块上一轮的特征变化会调节它下一轮的注意力输入。训练时，连续几轮仍有较大误差的图像块获得更高的损失权重。论文还比较了高噪声时算四轮、低噪声时算一轮的调度方式。

**LiFT: Loop Flow Transformers**<br>
*Mohammad Mahdi Derakhshani，2026 年 10 月*

LiFT 给共享 DiT 核心的每一轮分配一个中间回归目标，再检验同一更新轨迹能否延伸到训练深度之外。

**Looped Uniform Diffusion Language Models**<br>
*Saiteja Utpala，2026 年 10 月*

在均匀扩散语言模型的每个去噪步内复用早期 Transformer 层，固定训练目标和采样器以检验循环本身。

**LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers**<br>
*Zipeng Wang，2026 年 10 月*

LoopREG 用预训练视觉编码器监督最后一次共享模块更新后的状态，再对同一权重追加推理轮次。

**Looped Diffusion Transformer**<br>
*Yong Xien Chng，2026 年 9 月*

在单个去噪步内重复执行共享块。比较计算预算时，需要分别考虑块的循环次数和图像采样的去噪步数。

[权重](https://huggingface.co/collections/sensenova/looped-dit)

**Training-Free Hidden-State Refinement for Flow-Matching Image Generators**<br>
*Yuanyi Yan，2026 年 8 月*

在预训练流匹配生成器的每次去噪调用内重复部分层，使内部细化轮数与外层采样步数成为两个独立的计算选择。

**Recursive Scaling in Masked Diffusion Models**<br>
*Alba Carballo-Castro，2026 年 6 月*

R-MDM 在写回掩码 token 前多次执行共享去噪 Transformer，解码策略同时决定运行几轮、放开哪些位置。

**Looped Diffusion Language Models**<br>
*Sanghyun Lee，2026 年 5 月*

在掩码扩散语言模型中选择性重复早中段 Transformer 层，并在相同训练 FLOP 预算下与常规基线比较。

**ELT: Elastic Looped Transformers for Visual Generation**<br>
*Sahil Goyal，2026 年 4 月*

ELT 在训练时用最后一轮指导中间各轮，使同一个图像或视频生成器可按不同深度运行。

</details>
