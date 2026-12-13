# Awesome Loop Transformers

> 📅 **Weekly updates** · [Recent changes](https://github.com/shawnluxc/Awesome-Loop-Transformers/commits/main/)<br>
> Every Monday, an AI agent checks primary sources for new papers, author code, model releases, and publication venues. Verified changes appear here.

A guide to papers and model releases on **looped Transformers**, which apply the same layer or stack repeatedly to refine a hidden state. Find papers by what repeats, how depth is trained, and what another pass costs at inference.

[中文](README.zh-CN.md) · [Full paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [Models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/models#models) · [Benchmark tables](docs/comparisons.md) · [Suggest a paper](CONTRIBUTING.md)

<a id="a-three-paper-reading-route"></a>

**New to recurrent depth?** Start with [Universal Transformers](https://research.google/pubs/universal-transformers/) (ICLR 2019) and its [shared block](https://github.com/tensorflow/tensor2tensor/blob/master/tensor2tensor/models/research/universal_transformer.py). Vary inference depth with [Huginn](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3b01972cf31e6fa0fe29e4b8b5c2a0a1-Abstract-Conference.html) (NeurIPS 2025) using the [authors’ code](https://github.com/seal-rg/recurrent-pretraining). Then see how the [router](https://github.com/raymin0223/mixture_of_recursions) in [Mixture-of-Recursions](https://papers.nips.cc/paper_files/paper/2025/hash/8b08bbf8b420faa6eeb4020720582ec7-Abstract-Conference.html) (NeurIPS 2025) assigns a different budget to each token.

## Browse papers

<!-- catalog:start -->

**264 papers across 13 topics** · [paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [132 papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-index) · Updated 2026-12-14

| Topic | Papers | Code | Reading question |
| --- | ---: | ---: | --- |
| [Foundations and early weight sharing](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/foundations#topic-foundations) | 12 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-foundations) | How did tied layers, repeated attention and learned halting enter the Transformer architecture? |
| [Expressivity and algorithm learning](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/theory#topic-theory) | 18 | [7](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-theory) | Which computations can a repeated block represent or learn, and under what memory and length assumptions? |
| [Language model architectures](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/architecture#topic-architecture) | 34 | [21](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-architecture) | What is shared across depth, and where do attention, experts and recurrent state sit? |
| [Pretraining, stability and scaling laws](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/scaling#topic-scaling) | 21 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-scaling) | How do training tokens, FLOPs and recurrence change the value of another pass? |
| [Retrofitting and post-training](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptation#topic-adaptation) | 19 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptation) | How can a pretrained checkpoint gain or improve a recurrent core? |
| [Adaptive depth and halting](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/adaptive#topic-adaptive) | 17 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-adaptive) | Who gets an extra pass, and how does the model decide when to stop? |
| [Decoding, caching and execution](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/systems#topic-systems) | 38 | [15](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-systems) | How do shared caches, speculation, batching and quantization affect latency and memory? |
| [Mechanistic analysis and evaluation](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/analysis#topic-analysis) | 25 | [11](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-analysis) | What changes inside the loop, and when does extra depth stop helping? |
| [Recursive reasoning and puzzle solvers](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/recursive#topic-recursive) | 20 | [12](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-recursive) | How do compact solvers update a proposed answer on puzzles and algorithmic tasks? |
| [Vision and multimodal models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/vision#topic-vision) | 28 | [14](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-vision) | Does the image encoder, the language decoder or a multimodal state get another pass? |
| [Diffusion and flow models](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/diffusion#topic-diffusion) | 16 | [4](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion) | What is reused inside a denoiser call, and how does that interact with sampler steps? |
| [Speech, translation and other applications](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/applications#topic-applications) | 13 | [3](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-applications) | Which task settings benefit from spending more computation on the same representation? |
| [Surveys and neighboring approaches](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/topics/context#topic-context) | 3 | [1](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-context) | How does recurrent depth fit among other ways to compute in latent space? |

## November 2026 reading picks

| Paper | Venue | Code |
| :--- | :--- | :--- |
| **[Learning from Recurrence](https://arxiv.org/abs/2611.33468)**<br>Can a shallow pass learn the preferences of deeper passes on the same model? The authors try this with an OLMo retrofit. | arXiv | — |
| **[FlyingStart](https://arxiv.org/abs/2611.34492)**<br>Huginn normally starts a new recurrent computation for each token. This paper uses the previous token’s converged state to initialize the next one. | arXiv | — |
| **[LoopSight](https://arxiv.org/abs/2611.28575)**<br>A vision Transformer can revisit an image patch while keeping an earlier prediction. Look at the gate that controls which predictions change. | arXiv | [GitHub](https://github.com/feufhd/LoopSight) |
| **[LoopFit](https://arxiv.org/abs/2611.32175)**<br>When should a diffusion Transformer revisit the same image patches? LoopFit compares extra passes within a denoising step with extra sampling steps at comparable cost. | arXiv | — |

<a id="open-checkpoints"></a>

## Models

| Model | What repeats | Access |
| :--- | :--- | :--- |
| [GLM-5.4](https://z.ai/blog/glm-5.4?lang=en) | The same 28 layers of the GLM-5 base run twice per forward pass. | [Coding Plan](https://zcode.z.ai/en/docs/qa) · [Availability](https://docs.z.ai/guides/overview/overview) |
| [NVIDIA Dory1.0-4B](https://arxiv.org/abs/2611.03998) | A normalized Transformer reuses its middle block, injecting the input-block output at each pass. The BF16 checkpoint defaults to two passes; the same weights support other loop counts. | [BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) · [Config](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16/blob/main/config.json) · [Code](https://github.com/huggingface/transformers/blob/main/src/transformers/models/dory/modeling_dory.py) |
| [Inkling 2 Mini](https://thinkingmachines.ai/model-card/inkling-2-mini/) | The multimodal decoder has 24 physical layers. Its middle 12 run three times, giving 48 layer applications per token. | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini) · [Code](https://github.com/huggingface/transformers/blob/main/src/transformers/models/inkling2_loop/modeling_inkling2_loop.py) |
| [Inkling 2 Mini Base](https://thinkingmachines.ai/model-card/inkling-2-mini-base/) | The released base checkpoint uses the same multimodal decoder layout: the middle 12 of 24 physical layers are shared and run three times per token, for 48 layer applications. | [Weights](https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base) · [Release](https://thinkingmachines.ai/news/inkling-2-mini-base/) |

[Browse all 19 model entries](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/models#models)

<!-- catalog:end -->

## Choose a baseline

| If you want to… | Start with | Compare |
| --- | --- | --- |
| See whether extra inference depth helps an existing LM | **Huginn** · [weights](https://huggingface.co/tomg-group-umd/huginn-0125) | Run the same weights at several depths with the same prompts and decoding settings. |
| Choose how many passes to train a model for | **LoopCoder-v2** · [paper, Table 2](https://arxiv.org/html/2606.18023v1#S3.T2) | Compare the separately trained one-, two-, three- and four-pass variants. Each is evaluated at its training depth. |
| Choose where to repeat layers | **How to Loop Your Transformer** · [§3.2](https://arxiv.org/html/2610.40325v1#S3.SS2) | Compare whole-stack and middle-stack looping under both a fixed parameter budget and fixed training FLOPs. |
| Give different tokens different compute budgets | **Mixture-of-Recursions** · [code](https://github.com/raymin0223/mixture_of_recursions) | Compare the router with fixed recursion. Read the fixed-FLOP and fixed-token rows separately. |
| Add loops to a checkpoint you already have | **Training-Free Looped Transformers** · [paper](https://arxiv.org/abs/2605.23872) | Try the untouched checkpoint, plain middle-block repetition and the authors’ damped updates. |
| Measure the speed of an existing looped decoder | **LoopSkim** · [timings](https://arxiv.org/html/2611.19896v1#A3.T7) | Compare raw decode tokens/second and identify the autoregressive engine used for each speedup. |
| Put recurrent compute into a vision-language model | **AdaLoop** · [code](https://github.com/xrhan/AdaLoop) / **SenseNova-Loop** · [weights](https://huggingface.co/sensenova/SenseNova-Loop-9B) | AdaLoop revisits the image encoder using the question. SenseNova repeats the middle of the language decoder. Choose the site that matches your hypothesis. |

## One checkpoint, four inference depths

![Huginn-0125 zero-shot scores across four inference depths. ARC-Easy rises from 49.07 to 69.91. SciQ peaks at 16 passes. All eight tasks use the same 0–100 scale.](assets/huginn-depth.png)

Going from 16 to 32 passes takes ARC-Easy from **69.49 to 69.91** and SciQ from **93.90 to 93.50** on the same Huginn checkpoint. The earlier doubling from 8 to 16 passes buys over four points on ARC-Easy. If you are picking a depth for deployment, measure the marginal gain on your task alongside decode time. [Original table](https://arxiv.org/html/2502.05171v2#S4.T1) · [Plot data](data/huginn-depth.csv)

## Coverage and contributions

The main topics cover shared Transformer layers applied repeatedly along depth. The recursive-solver section includes puzzle-specific backbones. Surveys and neighboring methods are labeled in their own section. For diffusion backbones, look for recurrence within one denoising step.

To nominate a paper, send its primary link and a sentence on what repeats. A source table or figure is especially helpful for a benchmark correction. [Contributing](CONTRIBUTING.md) · [Sources and selection](docs/sources.md) · [Machine-readable catalog](data/papers.json)
