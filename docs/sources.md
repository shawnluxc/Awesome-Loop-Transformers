# Sources and selection

[Home](../README.md) · [English catalog](papers.md) · [中文目录](papers.zh-CN.md) · [Suggest a correction](../CONTRIBUTING.md)

## What qualifies

The central question is what happens when a Transformer applies shared parameters more than once along depth. This includes fixed layer sharing, a recurrent middle stack, token-dependent halting, methods that convert existing weights, and systems that execute the resulting models. In diffusion and flow models we look for repeated computation *inside* the denoiser. The recursive-solver topic also covers attention and MLP variants of compact puzzle solvers. The foundations and survey sections identify related architectures that readers encounter in comparisons, including ACT and Coconut.

Each paper has one primary topic. Paper counts merge preprint and proceedings versions of the same contribution. A follow-up with a new model or a distinct experiment can have its own entry. Standalone checkpoint releases appear outside the paper count.

## How this edition was assembled

The November 30, 2026 search combined arXiv, OpenAlex, OpenReview, and the ACL Anthology. We followed citations from the length-generalization work and the recurrent-depth survey, and checked the titles, dates and descriptions against author abstracts or papers. For quantitative benchmark comparisons, the separate guide links directly to the source tables. [Recurrent-depth survey](https://arminazizi98.github.io/looped-lm-survey/looped-lm-survey.pdf) · [Benchmark sources](comparisons.md)

Publication labels link to a proceedings entry, journal article, accepted conference program, or an explicit acceptance notice from the authors. Workshop and Findings labels include the track. An arXiv-only entry records the preprint while its publication venue is unconfirmed. For papers with both records, the arXiv date is the first preprint month and the venue year is the publication year.

Code links lead to a public implementation associated with the authors. Where an implementation lives inside a larger repository, the link can open the relevant file or directory. Project pages and weights have separate labels in the full catalog. [Browse papers with code](code.md)

Examples of reproducible searches from this edition are listed below. Counts describe the search service’s results on that date, before screening. Broad queries can return many unrelated papers.

| Source | Query | Returned |
| --- | --- | ---: |
| arXiv | `ti:"looped transformers" OR ti:"looped transformer"` | 120 |
| arXiv | `ti:"recurrent depth" OR ti:"looped language"` | 64 |
| arXiv | `ti:"recursive reasoning model" OR ti:"tiny recursive"` | 16 |
| arXiv | `(ti:"looped" OR ti:"recurrent-depth" OR ti:"recursive") AND (abs:"speculative decoding" OR abs:"KV cache" OR ti:"quantization")` | 171 |
| OpenAlex | `looped transformers` | 257,612 |
| OpenReview title search | `looped transformers` | 8,078 |

Coverage is strongest where the paper or proceedings record describes the shared computation. Early workshop papers, recent releases and work described under a task-specific name are especially welcome as additions.

## Related collections

- The companion bibliography to Azizi et al. includes a claims ledger for comparing compute regimes. [Survey bibliography](https://github.com/ArminAzizi98/looped-lm-survey)
- These community collections helped locate architecture names, older terminology and papers in neighboring areas. [Awesome Loop Models](https://github.com/huskydoge/Awesome-Loop-Models) · [Awesome Looped Transformers](https://github.com/HJSang/awesome-looped-transformers) · [Awesome Loop Transformer](https://github.com/asimfish/awesome_loop_transformer) · [Loop Transformers atlas](https://github.com/Mrkkew/Awesome-Loop-Transformers) · [Loop Transformers and latent reasoning](https://github.com/clutch-61/awesome-loop-transformers)
- For other examples of organizing research collections by milestone or mechanism, see [Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) and [Awesome-Efficient-dLLMs](https://github.com/MessiX77/Awesome-Efficient-dLLMs).
