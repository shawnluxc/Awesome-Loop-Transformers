# Awesome Loop Transformers

A field guide to **looped Transformers** for researchers choosing a baseline. Find the shared layers, the compute budget, the checkpoint and the experiment that tests whether another pass helps.

[中文导读](README.zh-CN.md) · [Paper guide](docs/papers.md) · [Benchmark comparisons](docs/comparisons.md) · [Contribute](CONTRIBUTING.md)

![Huginn-0125 zero-shot scores across four inference depths. ARC-Easy rises from 49.07 to 69.91. SciQ peaks at 16 passes. All eight tasks use the same 0–100 scale.](assets/huginn-depth.png)

Going from 16 to 32 passes takes ARC-Easy from **69.49 to 69.91** and SciQ from **93.90 to 93.50** on the same Huginn checkpoint. The earlier doubling from 8 to 16 passes buys over four points on ARC-Easy. If you are picking a depth for deployment, measure the marginal gain on your task alongside decode time. [Original table](https://arxiv.org/html/2502.05171v2#S4.T1) · [Plot data](data/huginn-depth.csv)

## Choose a baseline

| If you want to… | Start with | Compare |
| --- | --- | --- |
| See whether extra inference depth helps an existing LM | **Huginn** · [weights](https://huggingface.co/tomg-group-umd/huginn-0125) | Run the same weights at several depths with the same prompts and decoding settings. |
| Choose how many passes to train a model for | **LoopCoder-v2** · [paper, Table 2](https://arxiv.org/html/2606.18023v1#S3.T2) | Compare the separately trained one-, two-, three- and four-pass variants. Each is evaluated at its training depth. |
| Give different tokens different compute budgets | **Mixture-of-Recursions** · [code](https://github.com/raymin0223/mixture_of_recursions) | Compare the router with fixed recursion. Read the fixed-FLOP and fixed-token rows separately. |
| Add loops to a checkpoint you already have | **Training-Free Looped Transformers** · [paper](https://arxiv.org/abs/2605.23872) | Try the untouched checkpoint, plain middle-block repetition and the authors’ damped updates. |
| Measure the speed of an existing looped decoder | **LoopSkim** · [timings](https://arxiv.org/html/2611.19896v1#A3.T7) | Compare raw decode tokens/second and identify the autoregressive engine used for each speedup. |
| Put recurrent compute into a vision-language model | **AdaLoop** · [code](https://github.com/xrhan/AdaLoop) / **SenseNova-Loop** · [weights](https://huggingface.co/sensenova/SenseNova-Loop-9B) | AdaLoop revisits the image encoder using the question. SenseNova repeats the middle of the language decoder. Choose the site that matches your hypothesis. |

## A three-paper reading route

1. **What repeats?** Start with the Universal Transformer. Each pass updates the hidden states of the same token positions using shared weights. The authors also describe how individual positions can halt. [Dehghani et al.](https://arxiv.org/abs/1807.03819)
2. **What does depth buy at fixed model size?** Read Huginn’s Table 1 horizontally for task differences and vertically for the effect of more passes on one checkpoint. Its Table 4 includes a separately trained fixed-depth baseline. [Geiping et al., Tables 1 and 4](https://arxiv.org/html/2502.05171v2#S4.T1)
3. **What changes when training compute is scarce?** Compare whole-stack and middle-stack looping under two constraints. In the dense models studied, the whole-stack design generally leads at fixed parameter count, while the middle-stack design makes better use of a fixed training-FLOP budget. [Ekbote et al., §3.2](https://arxiv.org/html/2610.40325v1#S3.SS2)

## Scope and updates

We include models that apply a shared Transformer block or stack more than once along depth, plus methods that train, analyze or serve these models. The scope includes fixed-depth sharing, token-adaptive recurrence, vision encoders and diffusion backbones. For a diffusion model, the shared block must repeat *within* a denoising step to qualify through this criterion.

**2026-11-30** · Initial selection of 23 papers and one model release. The four benchmark comparisons link directly to the authors’ tables. Corrections, new checkpoints and results that change a baseline choice are welcome. [Browse the collection](docs/papers.md) · [Contribution guide](CONTRIBUTING.md)
