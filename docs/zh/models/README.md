<a id="models"></a>

# 使用循环深度的模型

[返回首页](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [论文目录](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh#topics) · [English](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/models#models)

点击模型名可查看开发团队的架构说明，权重链接指向相应检查点。最近核对日期为 2026-12-14。

## 托管模型

| 模型 | 循环位置 | 获取方式 |
| :--- | :--- | :--- |
| [GLM-5.4](https://www.zhipuai.cn/zh/research/164) | 一次前向计算中，GLM-5 基座的同一组 28 层执行两遍。 | [Coding Plan](https://zcode.z.ai/en/docs/qa) · [开放状态](https://docs.z.ai/guides/overview/overview) |

GLM-5.4 已向 GLM Coding Plan 订阅用户开放。智谱已公布权重开放计划，通用 Model API 待安全评估后开放。

## 开放权重 · 语言与代码

| 模型 | 循环位置 | 获取方式 |
| :--- | :--- | :--- |
| [NVIDIA Dory1.0-4B](https://arxiv.org/abs/2611.03998) | 归一化 Transformer 在每轮循环中复用中间块，并重新注入输入块的输出。BF16 版本默认运行两遍，同一份权重支持改变循环次数。 | [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) · [配置](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/blob/main/config.json) · [代码](https://github.com/huggingface/transformers/blob/main/src/transformers/models/dory/modeling_dory.py) |
| [Nanbeige4.2-3B](https://arxiv.org/abs/2607.22083) | 隐状态依次穿过 22 层解码器，再用同一组层跑第二遍。基础版和后训练版采用相同结构。 | [基础版](https://huggingface.co/Nanbeige/Nanbeige4.2-3B-Base) · [后训练版](https://huggingface.co/Nanbeige/Nanbeige4.2-3B) · [代码](https://huggingface.co/Nanbeige/Nanbeige4.2-3B/blob/main/modeling_nanbeige.py) |
| [Ouro 1.4B / 2.6B](https://ouro-llm.github.io/) | 两个规格的配置都设为对共享解码层栈运行四遍。每轮结束时，退出头估计是否停止。 | [1.4B](https://huggingface.co/ByteDance/Ouro-1.4B) · [2.6B](https://huggingface.co/ByteDance/Ouro-2.6B) · [推理版](https://huggingface.co/ByteDance/Ouro-1.4B-Thinking) · [代码](https://huggingface.co/ByteDance/Ouro-1.4B/blob/main/modeling_ouro.py) |
| [IQuest-Coder-V1-40B-Loop](https://aclanthology.org/2026.findings-acl.796/) | Loop 变体用同一套解码器权重执行两遍，第二遍的注意力结合当前及先前的上下文。 | [指令版](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Instruct) · [推理版](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking) · [代码](https://huggingface.co/IQuestLab/IQuest-Coder-V1-40B-Loop-Thinking/blob/main/modeling_iquestloopcoder.py) |
| [LoopCoder-v2](https://arxiv.org/abs/2606.18023) | 公开的 7B 编程模型使用两轮 Parallel Loop Transformer。论文还评测了以其他循环次数单独训练的模型。 | [权重](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2) · [代码](https://github.com/yxing-bj/vllm/blob/main/vllm/model_executor/models/iquest_loopcoder.py) |
| [Loopie preview](https://arxiv.org/abs/2607.16051) | 这两个稀疏 MoE 检查点逐层重复计算。两份配置均将层循环设为两遍，整模型循环设为一遍。 | [6B-A0.6B](https://huggingface.co/zitian-gao/Loopie-6B-A0.6B-preview) · [20B-A2B](https://huggingface.co/zitian-gao/Loopie-20B-A2B-preview) · [代码](https://github.com/zitian-gao/megatron-lm) |
| [OrbitLM-1.8B-Thinking](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking) | 该解码器从头预训练，将同一组 24 层执行四遍，每遍结束后用退出门读取隐状态。 | [权重](https://huggingface.co/ai-forever/OrbitLM-1.8B-Thinking/tree/main) · [代码](https://github.com/ai-forever/OrbitLM) |
| [MobileLLM-LS 125M / 350M](https://arxiv.org/abs/2402.14905) | Meta 的 LS 变体将每个块连续执行两遍，再进入下一个块。申请下载权重需接受 Meta 的研究许可。 | [125M](https://huggingface.co/facebook/MobileLLM-125M-layer-share) · [350M](https://huggingface.co/facebook/MobileLLM-350M-layer-share) · [代码](https://github.com/facebookresearch/MobileLLM) |
| [Recurloop (113M, 400M, 766M, 1.3B)](https://arxiv.org/abs/2612.03907) | 四个基础版检查点都在前置层和输出层之间重复执行共享的 Transformer 核心。发布仓库提供单遍解码与并行 KV 解码的参考实现。 | [113M](https://huggingface.co/zgcagi/Recurloop-113M) · [400M](https://huggingface.co/zgcagi/Recurloop-400M) · [766M](https://huggingface.co/zgcagi/Recurloop-766M) · [1.3B](https://huggingface.co/zgcagi/Recurloop-1.3B) · [代码](https://github.com/zgcagi/Recurloop) |

## 开放权重 · 多模态

| 模型 | 循环位置 | 获取方式 |
| :--- | :--- | :--- |
| [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) | 多模态解码器共有 24 个物理层，中间 12 层各执行三遍，每个 token 共经过 48 层次。 | [权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [代码](https://github.com/huggingface/transformers/blob/main/src/transformers/models/inkling2_loop/modeling_inkling2_loop.py) |
| [Inkling 2 Mini Base](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) | 该公开检查点是后训练前的基座。一次前向中，24 个物理层里的中间 12 层共享权重并执行三遍，每个词元共经历 48 次层应用。 | [权重](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) · [Release](https://thinkingmachines.ai/news/inkling-2-mini-base/) |
| [SenseNova-Loop-9B](https://github.com/OpenSenseNova/SenseNova-Loop) | 图文解码器将中间 24 层执行两遍，32 个物理层合计执行 56 层次。 | [权重](https://huggingface.co/sensenova/SenseNova-Loop-9B) · [代码](https://huggingface.co/sensenova/SenseNova-Loop-9B/blob/main/modeling_sensenova_loop.py) |
| [LoopVL](https://arxiv.org/abs/2609.38426) | 内外两级循环反复更新图文联合状态。发布配置将外循环设为两轮，内循环设为三轮。 | [权重](https://huggingface.co/TierFlow/LoopVL) · [配置](https://huggingface.co/TierFlow/LoopVL/blob/main/config.json) · [代码](https://github.com/Tier-Flow/LoopVL) |

## 开放权重 · 研究模型

| 模型 | 循环位置 | 获取方式 |
| :--- | :--- | :--- |
| [Huginn-0125](https://arxiv.org/abs/2502.05171) | 四层共享核心位于两层输入栈和两层输出栈之间。推理时可以调节核心的迭代次数。 | [权重](https://huggingface.co/tomg-group-umd/huginn-0125) · [代码](https://github.com/seal-rg/recurrent-pretraining) |
| [ARLoop-1.2B](https://arxiv.org/abs/2611.05234) | 该检查点将 24 个物理层执行三遍，并用注意力残差读取先前各层的中间状态。 | [权重](https://huggingface.co/osunlp/ARLoop-1.2B) · [代码](https://github.com/OSU-NLP-Group/ARLoop) |
| [Parcae-140M](https://arxiv.org/abs/2604.12946) | 共享循环块在每轮迭代时接收输入表示。作者约束输入注入，以提高增加推理深度时的稳定性。 | [权重](https://huggingface.co/SandyResearch/parcae-140m) · [代码](https://github.com/sandyresearch/parcae) |
| [ALBERT-base-v2](https://arxiv.org/abs/1909.11942) | 编码器在 12 层深度上复用同一组参数；发布配置的深度固定。 | [权重](https://huggingface.co/albert/albert-base-v2) · [配置](https://huggingface.co/albert/albert-base-v2/blob/main/config.json) · [代码](https://github.com/google-research/albert) |
| [HRM · ARC-AGI-2](https://arxiv.org/abs/2506.21734) | 两个循环 Transformer 模块以不同频率更新。处理谜题网格时，低层模块运行多步后，高层状态才更新一次。 | [权重](https://huggingface.co/sapientinc/HRM-checkpoint-ARC-2) · [代码](https://github.com/sapientinc/HRM) |
