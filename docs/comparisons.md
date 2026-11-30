# Four comparisons for choosing a baseline

[Home](../README.md) · [Paper guide](papers.md) · [中文导读](../README.zh-CN.md)

All scores below come from the authors’ published tables or preprints. Each comparison keeps its own metric and baseline. The Huginn plot can be regenerated locally with the [CSV](../data/huginn-depth.csv) and [plotting script](../scripts/plot_huginn.py).

## 1. Vary inference depth on one checkpoint

**Huginn-0125.** Geiping et al. evaluate a 3.5B checkpoint pretrained on 800B tokens. The input and output stacks are applied once while the shared core runs 4, 8, 16 or 32 times. The eight tasks below are zero-shot, with normalized accuracy where available. [Architecture §3.1](https://arxiv.org/html/2502.05171v2#S3.SS1) · [Table 1](https://arxiv.org/html/2502.05171v2#S4.T1)

| Passes | ARC-Easy | ARC-Challenge | HellaSwag | MMLU | OpenBookQA | PIQA | SciQ | WinoGrande |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4  | 49.07 | 27.99 | 43.46 | 23.39 | 28.20 | 64.96 | 80.00 | 55.24 |
| 8  | 65.11 | 35.15 | 58.54 | 25.29 | 35.40 | 73.45 | 92.10 | 55.64 |
| 16 | 69.49 | 37.71 | 64.67 | 31.25 | 37.60 | 75.79 | 93.90 | 57.77 |
| 32 | 69.91 | 38.23 | 65.21 | 31.38 | 38.80 | 76.22 | 93.50 | 59.43 |

For an inference-depth experiment, this gives four reference points with identical weights. For an architecture comparison, turn to Table 4. At 180B training tokens, the fixed-depth model gets 46.42 on ARC-Easy and the recurrent checkpoint at 32 passes gets 53.62. Count decode time separately when using either comparison to choose a serving depth. [Table 4](https://arxiv.org/html/2502.05171v2#S5.T4)

## 2. Vary depth during training and evaluation together

**LoopCoder-v2.** Yang et al. train four 7B models on the same 18T-token recipe and evaluate each at its training depth. Here one pass is the ordinary baseline and two passes means one extra pass. The reported mean spans ten coding, agent and tool-use columns. [Training protocol §3.1](https://arxiv.org/html/2606.18023v1#S3.SS1) · [Table 2](https://arxiv.org/html/2606.18023v1#S3.T2)

| Training and evaluation passes | SWE-bench Verified | Mind2Web | Ten-benchmark mean |
| ---: | ---: | ---: | ---: |
| 1 | 43.0 | 35.3 | 38.0 |
| 2 | 64.4 | 34.5 | 46.5 |
| 3 | 27.6 | 35.1 | 36.9 |
| 4 | 22.4 | 41.4 | 34.3 |

Two passes is a sensible starting point for replicating this particular parallel-loop coding recipe. Four passes wins on Mind2Web even though the mean falls. To study early exit on one checkpoint, hold its training depth fixed in a separate experiment.

## 3. Fix training FLOPs, then fix the token count

**Mixture-of-Recursions.** Bae et al. compare a vanilla Transformer with a two-recursion, expert-choice router using recursion-wise KV caching. The parameter counts below exclude embeddings. Lower FineWeb validation negative log-likelihood (NLL) and higher average few-shot accuracy are better. The same vanilla row serves as the control in both comparisons. [Table 3](https://arxiv.org/html/2507.10524v3#S3.T3)

| Variant | Parameters | Training FLOPs (×10¹⁸) | Training tokens | FineWeb NLL | Few-shot avg. (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vanilla | 315M | 16.5 | 20B | 2.7824 | 42.3 |
| MoR, equal FLOPs | 167M | 16.5 | 27B | 2.7511 | 43.1 |
| MoR, equal tokens | 167M | 12.3 | 20B | 2.7749 | 42.9 |

The equal-FLOP comparison lets the routed model see 7B additional tokens. The equal-token comparison shows how much training compute each model uses on the same volume of data. These are training measurements. Use a serving benchmark to estimate decode latency.

## 4. Read absolute speed alongside the speedup

**LoopSkim.** Xiao and Li time greedy decoding of Ouro-1.4B with one request at a time on one NVIDIA H200 in BF16. The authors report the geometric mean across five tasks. Table 1 measures each decoder against autoregressive decoding in its own engine. Table 7 gives the absolute speeds below. Prefill is outside this timing window. [Table 1 and timing protocol](https://arxiv.org/html/2611.19896v1#S4.T1) · [Table 7](https://arxiv.org/html/2611.19896v1#A3.T7)

| Decoder | Own-engine AR (tok/s) | Decoder (tok/s) | Reported speedup vs own AR |
| --- | ---: | ---: | ---: |
| LoopSpec | 141.9 | 420.5 | 2.97× |
| LoopSkim, no trained head | 164.2 | 728.8 | 4.44× |
| LoopSkim + draft head | 164.2 | 906.3 | 5.52× |

A deployment comparison should record the reference engine for every ratio. If your workload batches requests or includes long prompt prefill, time that workload directly. The paper’s additional batch and context-length experiments provide starting configurations. [Experiments](https://arxiv.org/html/2611.19896v1#S4)

### Figure provenance

The homepage figure plots the four Huginn rows above at their reported values, with a common vertical scale and a base-two horizontal scale. The paper reports point estimates in Table 1. Regenerate the PNG with Python and Matplotlib using `python3 scripts/plot_huginn.py` from the repository root. Figure preparation used the scientific-visualization workflow described in [Kassis et al. (2026)](https://doi.org/10.48550/arXiv.2609.00065).
