<a id="topic-systems"></a>

# 解码、缓存与执行系统

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#topic-systems) · [有代码的论文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-systems)

共享缓存、投机解码、批处理和量化会怎样改变延迟与显存？

## 2026

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2612.02990"></a>[DLA: Decomposed Latent Attention for Looped Language Models](https://arxiv.org/abs/2612.02990) | arXiv | — |
| <a id="paper-2612.03418"></a>[LoopD: Diffusion Drafting for Looped Language Models](https://arxiv.org/abs/2612.03418) | arXiv | — |
| <a id="paper-2612.11533"></a>[LoopMax: Aggressive Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2612.11533) | arXiv | [GitHub](https://github.com/haiquanlu/LoopMax) |
| <a id="paper-2612.15467"></a>[MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design](https://arxiv.org/abs/2612.15467) | arXiv | — |
| <a id="paper-2612.00989"></a>[Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers](https://arxiv.org/abs/2612.00989) | arXiv | — |
| <a id="paper-2611.30581"></a>[A Pipeline-Parallel System for Depth-Recurrent Models](https://arxiv.org/abs/2611.30581) | arXiv | — |
| <a id="paper-2611.19446"></a>[Architectures and KV Replay for Depth-Recurrent Language Models](https://arxiv.org/abs/2611.19446) | arXiv | — |
| <a id="paper-2611.34492"></a>[FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models](https://arxiv.org/abs/2611.34492) | arXiv | — |
| <a id="paper-2611.25369"></a>[Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models](https://arxiv.org/abs/2611.25369) | arXiv | — |
| <a id="paper-2611.22426"></a>[InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers](https://arxiv.org/abs/2611.22426) | arXiv | — |
| <a id="paper-2611.24301"></a>[LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.24301) | arXiv | [GitHub](https://github.com/zZzZ9zZ9/LoopCache) |
| <a id="paper-2611.33896"></a>[Looped Models are Fast Multi-Token Predictors](https://arxiv.org/abs/2611.33896) | arXiv | [GitHub](https://github.com/MisakiTaro0414/floodgates) |
| <a id="paper-2611.19649"></a>[LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2611.19649) | arXiv | — |
| <a id="paper-2611.13378"></a>[Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders](https://arxiv.org/abs/2611.13378) | arXiv | — |
| <a id="paper-2611.19896"></a>[LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2611.19896) | arXiv | — |
| <a id="paper-loopuno-2026"></a>[LoopUno: Turning Agentic Looped LLMs into Diffusion LLMs in One Hour](https://fengsxy.github.io/LoopUno/) | Author technical report | [GitHub](https://github.com/fengsxy/LoopUno) |
| <a id="paper-2611.29092"></a>[One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon](https://arxiv.org/abs/2611.29092) | arXiv | [GitHub](https://github.com/aminems/inkling-1m-mlx) |
| <a id="paper-2611.30205"></a>[PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency](https://arxiv.org/abs/2611.30205) | arXiv | — |
| <a id="paper-2610.31633"></a>[BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing](https://arxiv.org/abs/2610.31633) | arXiv | — |
| <a id="paper-2610.21594"></a>[LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models](https://arxiv.org/abs/2610.21594) | arXiv | — |
| <a id="paper-2610.35556"></a>[LoopFold: Parallelizing Recurrent Depth in Looped Transformers](https://arxiv.org/abs/2610.35556) | arXiv | — |
| <a id="paper-2610.16368"></a>[LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers](https://arxiv.org/abs/2610.16368) | arXiv | [GitHub](https://github.com/Kishon-zzx/LoopQuant) |
| <a id="paper-2610.13041"></a>[RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models](https://arxiv.org/abs/2610.13041) | arXiv | — |
| <a id="paper-2610.10381"></a>[ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals](https://arxiv.org/abs/2610.10381) | arXiv | [GitHub](https://github.com/heejunkim00/ResidualQuant) |
| <a id="paper-2610.34427"></a>[ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers](https://arxiv.org/abs/2610.34427) | arXiv | — |
| <a id="paper-2610.41825"></a>[Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn](https://arxiv.org/abs/2610.41825) | arXiv | — |
| <a id="paper-2609.27373"></a>[Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models](https://arxiv.org/abs/2609.27373) | arXiv | [GitHub](https://github.com/tbn5pj/WISE_code) |
| <a id="paper-2609.29812"></a>[FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates](https://arxiv.org/abs/2609.29812) | arXiv | [GitHub](https://github.com/Superone77/FlashLoop) |
| <a id="paper-2609.17184"></a>[LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers](https://arxiv.org/abs/2609.17184) | arXiv | [GitHub](https://github.com/kaist-flexml-lab/loopspec) |
| <a id="paper-2609.23033"></a>[WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models](https://arxiv.org/abs/2609.23033) | arXiv | [GitHub](https://github.com/summerbro-hhj/wavefront-decoding) |
| <a id="paper-2608.09444"></a>[Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching](https://arxiv.org/abs/2608.09444) | arXiv | [GitHub](https://github.com/kschwethelm/continuous-depth-batching) |
| <a id="paper-2608.13987"></a>[Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead](https://arxiv.org/abs/2608.13987) | arXiv | [GitHub](https://github.com/johnhalloran321/Nanbeige4.2-3B-mps-fix) |
| <a id="paper-2607.15456"></a>[Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers](https://arxiv.org/abs/2607.15456) | arXiv | — |
| <a id="paper-2606.18023"></a>[LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2606.18023) | arXiv | [GitHub](https://github.com/yxing-bj/vllm/blob/main/vllm/model_executor/models/iquest_loopcoder.py) |
| <a id="paper-2605.16343"></a>[LoopQ: Quantization for Looped Language Models](https://arxiv.org/abs/2605.16343) | arXiv | — |
| <a id="paper-2605.07721"></a>[Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models](https://arxiv.org/abs/2605.07721) | arXiv | — |

<details>
<summary>阅读笔记与资源 (36)</summary>

**DLA: Decomposed Latent Attention for Looped Language Models**<br>
*Zhenhe Wu，2026 年 12 月*

每轮仍重复运行共享的 Transformer 层栈。DLA 保存跨轮 KV 均值和低维差分编码，为当前轮重建历史 KV；DLA-SW 对近期词元保留精确 KV。

**LoopD: Diffusion Drafting for Looped Language Models**<br>
*Wanqi Yang，2026 年 12 月*

把 Ouro 共享层栈的一次浅层执行加上低秩适配，作为扩散起草器。调度树让新词元的并行起草与早先词元的深层验证重叠。

**LoopMax: Aggressive Speculative Decoding for Looped Transformers**<br>
*Haiquan Lu，2026 年 12 月*

Ouro 与 Huginn 在一次前向中重复执行同一组 Transformer 层。LoopMax 用末轮前缀 KV 进行浅层并行起草，在全深度验证前先跨循环深度检验候选。

[权重](https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax) · [权重](https://huggingface.co/haiquanlu/Ouro-2.6B-LoopMax) · [权重](https://huggingface.co/haiquanlu/Huginn-0125-LoopMax)

**MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design**<br>
*Yongjun He，2026 年 12 月*

HRM-Text 或 Ouro 的冻结循环骨干在一次前向中复用层栈。MixLoop 给每种目标总深度训练独立 LoRA，并在循环边界调度不同深度的请求。

**Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers**<br>
*Peihao Yang，2026 年 12 月*

用目标模型的共享核心少跑几轮起草，再用完整循环深度验证。Huginn 实验同时改变起草深度与窗口长度；接受率提高未必让吞吐变快。

**A Pipeline-Parallel System for Depth-Recurrent Models**<br>
*Yunjia Xi，2026 年 11 月*

同一微批会反复经过相同流水线阶段。Loop-PP 为每次访问分配调度位置，并显式安排向前面阶段回传激活。

**Architectures and KV Replay for Depth-Recurrent Language Models**<br>
*Lucia Licakova，2026 年 11 月*

将同一组 24 层 Transformer 重复执行六次，并在训练中让部分轮次复用其他轮次的 KV 状态。

**FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models**<br>
*Runguo Li，2026 年 11 月*

把上一个 token 收敛后的状态线性变换成下一个 token 的初值，再用 Huginn 原有的停止规则决定要算几轮。

**Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models**<br>
*Kun Zhou，2026 年 11 月*

完整预填充之后，同组循环在解码时共用组内最后一轮的视觉 KV。问题与回答 token 仍保留各轮自己的缓存。

**InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers**<br>
*Zhaofeng Sun，2026 年 11 月*

InfuseLoop 通过注意力残差读取其他预测轨迹中已经算出的状态，在遵守因果顺序的同时保持多轮并行。

**LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers**<br>
*Zizhuo Fu，2026 年 11 月*

浅层草稿可以随中间轮次的置信度变化而修正。轮换读取各轮 KV，让长上下文解码每步少读缓存。

**Looped Models are Fast Multi-Token Predictors**<br>
*Ayhan Suleymanzade，2026 年 11 月*

Floodgates 在序列末尾追加多个掩码位置，训练浅层循环联合起草，并读取验证阶段留下的深层前缀缓存。

**LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers**<br>
*Siqi Zhu，2026 年 11 月*

把浅层预测和上下文后缀匹配放进同一棵草稿树，再把不同深度的候选组成一批，由完整深度验证。

**Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders**<br>
*Jiaqi Leng，2026 年 11 月*

在因果编码器–解码器中分开写入与读取全局 KV 的层。对编码器循环细化，再让多轮共用最终缓存。

**LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models**<br>
*Muhan Xiao，2026 年 11 月*

用中间深度的读出筛选草稿 token，再由完整深度确认。速度比应和各自引擎的自回归基线对应起来。

**LoopUno: Turning Agentic Looped LLMs into Diffusion LLMs in One Hour**<br>
*Longxuan Yu，2026 年 11 月*

Nanbeige4.2-3B 每次前向把同一组 22 层解码器执行两遍。并行起草时启用 LoRA，目标验证时关闭；发布的是适配器，而非新的基座权重。

[权重](https://huggingface.co/liddlefish/LoopUno-Nanbeige4.2-3B)

**One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon**<br>
*Mohamed Amine Bergach，2026 年 11 月*

针对 Apple Silicon 上的循环 MoE 推理，压缩全局注意力访问的远端前缀 KV，同时保留 BF16 的局部窗口。

**PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency**<br>
*Runguo Li，2026 年 11 月*

在多请求服务中，让同一请求的几个候选位置在同一深度一起前进，以共用一次 KV 读取。

**BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing**<br>
*Hayden Prairie，2026 年 10 月*

先用随机深度预训练让不同轮次的状态趋近，再在后训练中让第一轮学会使用最后一轮的 KV。

**LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models**<br>
*Zixuan Liu，2026 年 10 月*

浅层起草多个后续 token，较深的轮次筛选值得继续计算的分支，最后由完整深度验证。

**LoopFold: Parallelizing Recurrent Depth in Looped Transformers**<br>
*Feichen Song，2026 年 10 月*

先预测再修正后续循环的状态，以便在同一前缀上并行计算多个深度。实验里要同时看串行阶段数和并行总工作量。

**LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers**<br>
*Zhixiong Zhao，2026 年 10 月*

LoopQuant 先学习适合量化的共享表示，再依据各轮的相互影响分配精度，并沿低比特推理轨迹做校准。

**RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models**<br>
*Ke Wan，2026 年 10 月*

预填充时先以低精度执行早期循环，在接近终态时恢复高精度。论文在相同精度预算下比较精度放置的位置。

**ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals**<br>
*Heejun Kim，2026 年 10 月*

保存最后一轮的 KV 作为参照，对较早轮次与参照之间的差值做低比特量化，并允许各轮采用不同精度。

**ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers**<br>
*Dezhen Lu，2026 年 10 月*

在强化学习采样时把多个位置的深层循环推迟到一起执行，再重放同一调度，恢复策略更新需要的采样对数概率。

**Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn**<br>
*Dezhen Lu，2026 年 10 月*

在 Ouro 和 Huginn 上分别测量模型对 KV 扰动的敏感度和量化造成的实际误差，也报告基于敏感度分配预算失效的情形。

**Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models**<br>
*Ke Wan，2026 年 9 月*

WISE 在早期循环用全局注意力找出重要上下文片段，后续循环只在这些片段上计算注意力并继续细化隐状态。

**FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates**<br>
*Wanqi Yang，2026 年 9 月*

FlashLoop 只更新部分 token，只让注意力访问选中的键，并量化相邻轮次的 KV 差值，以减少重复计算和存储。

[项目](https://superone77.github.io/FlashLoop/)

**LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers**<br>
*SangLyul Cho，2026 年 9 月*

LoopSpec 重叠执行浅层起草和完整深度验证，并按需请较深的一轮再提一个候选，省去单独训练草稿模型。

[项目](https://langq1225.github.io/loopspec/)

**WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models**<br>
*Hyeongju Ha，2026 年 9 月*

把新位置的浅层起草与较早位置的深层验证合进同一次共享模块调用，形成沿位置和深度推进的对角线。

**Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching**<br>
*Kristian Schwethelm，2026 年 8 月*

在相邻循环之间重新组批，使退出深度不同的 token 能共用同一个推理引擎。论文对比了 Ouro 和 Huginn。

**Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead**<br>
*John T. Halloran，2026 年 8 月*

在 Apple Silicon 上定位 Nanbeige4.2-3B 的权重加载与缓存问题，并用分块预填充缓解第二次前向带来的峰值内存压力。

**Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers**<br>
*James O' Neill，2026 年 7 月*

沿循环方向压缩同一 token 的 KV 轨迹，等注意力实际读取时再重建对应轮次的键和值。

**LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling**<br>
*Jian Yang，2026 年 6 月*

分别训练一至四轮的 7B 代码模型，两轮在作者的平均分上领先。表 2 可查看单项任务的差别。

[项目](https://github.com/CSJianYang/LoopCoder) · [权重](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2)

**LoopQ: Quantization for Looped Language Models**<br>
*Rui Fang，2026 年 5 月*

对共享主干做量化，同时沿真实循环轨迹校准激活尺度、相邻状态的衔接和累积误差。

**Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models**<br>
*Victor Conchello Vendrell，2026 年 5 月*

MELT 让同一层的多轮循环共用一个门控更新的 KV 缓存，再把预训练 Ouro 蒸馏到这种缓存布局。

</details>

## 2025

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| <a id="paper-2510.14961"></a>[Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://arxiv.org/abs/2510.14961) | arXiv | [GitHub](https://github.com/seal-rg/recurrent-pretraining/blob/main/recpre/raven_modeling_minimal.py) |
| <a id="paper-2510.24824"></a>[Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824) | arXiv | — |

<details>
<summary>阅读笔记 (2)</summary>

**Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models**<br>
*Jonas Geiping，2025 年 10 月*

受扩散采样启发，每次前向启动一个新 token，同时让先前 token 在后台并行细化隐状态。

**Parallel Loop Transformer for Efficient Test-Time Computation Scaling**<br>
*Bohong Wu，2025 年 10 月*

PLT 让不同循环和不同 token 位置上的计算重叠，后续循环使用共享 KV 缓存和带门控的滑窗注意力。

</details>
