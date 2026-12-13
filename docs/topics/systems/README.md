<a id="topic-systems"></a>

# Decoding, caching and execution

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/systems#topic-systems) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-systems)

How do shared caches, speculation, batching and quantization affect latency and memory?

## 2026

| Paper | Venue | Code |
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
<summary>Reading notes and resources (36)</summary>

**DLA: Decomposed Latent Attention for Looped Language Models**<br>
*Zhenhe Wu, December 2026*

The Transformer stack still repeats at every depth pass. DLA stores a cross-pass KV mean and compact difference codes, reconstructing old KV states for the active pass. DLA-SW keeps exact KV for recent tokens.

**LoopD: Diffusion Drafting for Looped Language Models**<br>
*Wanqi Yang, December 2026*

A shallow pass through Ouro’s shared stack becomes a low-rank-adapted diffusion drafter. A tree scheduler overlaps parallel draft-token proposals with later passes of the same stack verifying earlier tokens.

**LoopMax: Aggressive Speculative Decoding for Looped Transformers**<br>
*Haiquan Lu, December 2026*

Ouro and Huginn repeat the same physical Transformer stack within each forward pass. LoopMax drafts in parallel at shallow depth using the final-loop prefix KV, then tests candidates across recurrent depths before full-depth verification.

[Weights](https://huggingface.co/haiquanlu/Ouro-1.4B-LoopMax) · [Weights](https://huggingface.co/haiquanlu/Ouro-2.6B-LoopMax) · [Weights](https://huggingface.co/haiquanlu/Huginn-0125-LoopMax)

**MixLoop: Mixed-Depth Serving of Looped Language Models via Model-System Co-Design**<br>
*Yongjun He, December 2026*

The frozen recurrent backbone of HRM-Text or Ouro reuses its stack within each forward pass. MixLoop trains a separate LoRA for each chosen total depth and schedules mixed-depth requests at loop boundaries.

**Speculative Loop: An Empirical Analysis of Draft Depth for Loop Transformers**<br>
*Peihao Yang, December 2026*

Drafts with fewer passes through the target’s shared Transformer core and verifies at full recurrent depth. The Huginn study varies draft depth together with window length; higher acceptance need not raise throughput.

**A Pipeline-Parallel System for Depth-Recurrent Models**<br>
*Yunjia Xi, November 2026*

Loop-PP schedules each return to a GPU pipeline stage as a separate visit and explicitly routes activations back to earlier stages.

**Architectures and KV Replay for Depth-Recurrent Language Models**<br>
*Lucia Licakova, November 2026*

Repeats a 24-layer Transformer stack six times and trains it to reuse KV states across selected depth iterations.

**FlyingStart: Learned Cross-Token Warm Starts for Fixed-Point Decoding in Recurrent-Depth Language Models**<br>
*Runguo Li, November 2026*

A learned linear map turns the previous token's converged state into a starting point for the next token, keeping Huginn's stopping rule intact.

**Fold the Loop: Decoding-Time KV Memory for Looped Vision-Language Models**<br>
*Kun Zhou, November 2026*

After full prefill, FoldCache lets several loops share their group's last visual KV during decoding. Question and answer caches stay distinct across loops.

**InfuseLoop: Cross-Trajectory Latent Injection for Scalable Parallel Looped Transformers**<br>
*Zhaofeng Sun, November 2026*

InfuseLoop lets a parallel loop read already-computed states from other prediction trajectories through attention residuals while preserving causal execution.

**LoopCache: Accelerating Long-Context Self-Speculative Decoding for Looped Transformers**<br>
*Zizhuo Fu, November 2026*

Confidence changes can revise shallow drafts mid-flight. A rotating cache schedule limits how many distinct loop caches a decoding step must read.

**Looped Models are Fast Multi-Token Predictors**<br>
*Ayhan Suleymanzade, November 2026*

Floodgates appends masked future positions and adapts shallow loops to draft them together, conditioning on deep prefix caches left by verification.

**LoopFill: Pipelined Multi-Token Speculative Decoding for Looped Transformers**<br>
*Siqi Zhu, November 2026*

LoopFill combines shallow-loop predictions with suffix matches in one draft tree, then verifies candidates at full depth in a shared batch.

**Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders**<br>
*Jiaqi Leng, November 2026*

Separating the layers that write global KV from those that read it lets a causal encoder–decoder refine encoder states across rounds and share the final cache.

**LoopSkim: Lossless Multi-Depth Speculative Decoding for Looped Language Models**<br>
*Muhan Xiao, November 2026*

LoopSkim checks draft tokens against intermediate-depth readouts and commits them at full depth. Its timed comparisons report each decoder’s own autoregressive reference speed.

**LoopUno: Turning Agentic Looped LLMs into Diffusion LLMs in One Hour**<br>
*Longxuan Yu, November 2026*

Nanbeige4.2-3B executes the same 22 decoder layers twice in each forward, with LoRA on for parallel drafting and off for target verification. The released checkpoint is an adapter, not a new base model.

[Weights](https://huggingface.co/liddlefish/LoopUno-Nanbeige4.2-3B)

**One Million Tokens in 20GB: Calibration-Free 2-Bit SRFT KV-Cache Compression for Looped MoE Inference on Apple Silicon**<br>
*Mohamed Amine Bergach, November 2026*

An Apple Silicon implementation compresses distant-prefix KV for Inkling-2-Mini's global-attention visits and keeps the nearby attention window in BF16.

**PackLoop: Row-Packed Self-Speculative Decoding for Looped Language Models under Concurrency**<br>
*Runguo Li, November 2026*

PackLoop groups several speculative positions from one request at the same depth so they can share a KV-cache read under concurrent serving.

**BeNice! Closing Looping's Inference-Memory Gap via KV-Sharing**<br>
*Hayden Prairie, October 2026*

Stochastic-depth pretraining encourages similar states across loops. Post-training teaches the first loop to operate with the last loop's KV cache.

**LoopAhead: Speculating Ahead for Faster Decoding in Looped Language Models**<br>
*Zixuan Liu, October 2026*

An early-loop drafter predicts several future tokens. Deeper loops decide which branches merit more work before the full-depth model verifies them.

**LoopFold: Parallelizing Recurrent Depth in Looped Transformers**<br>
*Feichen Song, October 2026*

LoopFold predicts and then corrects later-loop states so multiple depths can run together on the same prefix. Compare serial stages and total parallel work at the chosen batch size.

**LoopQuant: Accurate and Efficient Post-Training Quantization for Looped Transformers**<br>
*Zhixiong Zhao, October 2026*

LoopQuant learns a common representation for quantization, assigns precision according to interactions across loops, and calibrates against the low-bit trajectory.

**RAMP: Recurrent Adaptive Mixed Precision for Efficient Prefill in Recurrent-Depth Language Models**<br>
*Ke Wan, October 2026*

RAMP spends fewer bits on early prefill loops and restores precision near the final state. The comparison holds the precision budget fixed.

**ResidualQuant: KV Cache Quantization for Looped Transformers with 2-Bit Residuals**<br>
*Heejun Kim, October 2026*

ResidualQuant stores the last loop's KV as a reference and compresses the differences for earlier loops, allowing different precisions across depth.

**ScaleRLT: Exact Log-Probabilities and Fast Deferred Rollouts for Reinforcement Learning on Looped Transformers**<br>
*Dezhen Lu, October 2026*

Deferred RL rollouts batch deeper loops across token positions. Replaying that schedule recovers the sampling log-probabilities for the policy update.

**Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn**<br>
*Dezhen Lu, October 2026*

Perturbation tests on Ouro and Huginn distinguish sensitivity to KV error from the magnitude of quantization error. The authors report cases where allocation predictions fail.

**Attention Routing Stabilizes Early: Working-Set Inference for Recurrent Language Models**<br>
*Ke Wan, September 2026*

WISE discovers influential context blocks with global attention in early loops, then restricts later attention to that working set while refining representations.

**FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates**<br>
*Wanqi Yang, September 2026*

FlashLoop updates selected tokens, restricts attention to selected keys and quantizes changes in KV between adjacent loops to reduce repeated inference work.

[Project](https://superone77.github.io/FlashLoop/)

**LoopSpec: Pipelined Self-Speculative Decoding for Looped Transformers**<br>
*SangLyul Cho, September 2026*

LoopSpec overlaps early drafting with full-depth verification and selectively asks a deeper loop for a second proposal, without training a separate drafter.

[Project](https://langq1225.github.io/loopspec/)

**WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models**<br>
*Hyeongju Ha, September 2026*

WaveFront batches shallow drafts for new positions with deeper checks for earlier positions in one call to the shared block.

**Depth-adaptive Inference of Looped Language Models via Continuous Depth Batching**<br>
*Kristian Schwethelm, August 2026*

Continuous depth batching rebuilds batches between recurrent steps, allowing tokens with different exit depths to share the same inference engine.

**Nanbeige4.2-3B on Apple Silicon: Fixing Deployment Bugs and Decreasing Looped Transformer Memory Overhead**<br>
*John T. Halloran, August 2026*

On Apple Silicon, the authors isolate checkpoint and cache bugs in Nanbeige4.2-3B and test chunked prefill when a second pass raises peak memory.

**Looped Latent Attention: Cross-Loop KV Compression for Looped Transformers**<br>
*James O' Neill, July 2026*

A learned codec compresses each token's KV trajectory across loops and reconstructs the loop-specific vectors when attention needs them.

**LoopCoder-v2: Only Loop Once for Efficient Test-Time Computation Scaling**<br>
*Jian Yang, June 2026*

LoopCoder-v2 trains separate 7B coding models at one to four passes. The two-pass model leads the four variants on the authors’ mean score. Table 2 shows where individual tasks differ.

[Project](https://github.com/CSJianYang/LoopCoder) · [Weights](https://huggingface.co/Multilingual-Multimodal-NLP/LoopCoder-V2)

**LoopQ: Quantization for Looped Language Models**<br>
*Rui Fang, May 2026*

LoopQ quantizes a shared backbone while calibrating activation scales, transitions and accumulated error along the actual sequence of recurrent states.

**Memory-Efficient Looped Transformer: Decoupling Compute from Memory in Looped Language Models**<br>
*Victor Conchello Vendrell, May 2026*

MELT replaces each layer's separate per-loop KV caches with one gated cache and distills a pretrained Ouro model into that layout.

</details>

## 2025

| Paper | Venue | Code |
| :--- | :--- | :--- |
| <a id="paper-2510.14961"></a>[Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models](https://arxiv.org/abs/2510.14961) | arXiv | [GitHub](https://github.com/seal-rg/recurrent-pretraining/blob/main/recpre/raven_modeling_minimal.py) |
| <a id="paper-2510.24824"></a>[Parallel Loop Transformer for Efficient Test-Time Computation Scaling](https://arxiv.org/abs/2510.24824) | arXiv | — |

<details>
<summary>Reading notes (2)</summary>

**Efficient Parallel Samplers for Recurrent-Depth Models and Their Connection to Diffusion Language Models**<br>
*Jonas Geiping, October 2025*

A diffusion-inspired sampler starts a new token on each pass while earlier tokens continue refining their latent states in parallel.

**Parallel Loop Transformer for Efficient Test-Time Computation Scaling**<br>
*Bohong Wu, October 2025*

PLT overlaps work across loop depths and token positions. Later loops read a shared KV cache and use gated sliding-window attention. This changes which token states can reach a later loop.

</details>
