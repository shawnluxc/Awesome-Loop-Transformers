<a id="topic-diffusion"></a>

# Diffusion and flow models

[Home](https://github.com/shawnluxc/Awesome-Loop-Transformers) · [Paper catalog](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/zh/topics/diffusion#topic-diffusion) · [Papers with code](https://github.com/shawnluxc/Awesome-Loop-Transformers/tree/main/docs/code#code-diffusion)

What is reused inside a denoiser call, and how does that interact with sampler steps?

## 2026

| Paper | Venue | Code |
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
<summary>Reading notes and resources (16)</summary>

**Let the Loop Decide: Training-Free Loop-Guided Caching for Looped Diffusion Transformers**<br>
*Shangye Song, December 2026*

Measures the update from the shared DiT blocks repeated inside each denoising step to decide when warm-up ends. Later skipped sampler steps reuse cached velocity, with a displacement correction on refresh.

[Project](https://wrecklong.github.io/LoopCache/)

**LoopHR: Efficient High-Resolution Image Generation via Detail-Aware Loop Allocation**<br>
*Chao Liu, December 2026*

Within a frozen Looped-DiT denoiser call, the shared blocks run at variable depth for each window. Detail-rich windows whose loop states have not converged get extra passes, separately from the steps of the resolution cascade.

**Distill to Loop: Turning Pretrained Diffusion Transformers into Looped Models with Adjustable Depth**<br>
*Chenru Wang, November 2026*

Dooop initializes a looped diffusion student from a pretrained teacher and trains every loop output toward it. The same student supports adjustable depth.

**dLoop: Looped Diffusion Language Models via Recurrent Latent Refinement**<br>
*Handa Li, November 2026*

dLoop converts a pretrained diffusion LM into a looped denoiser, repeatedly refining the same partially masked sequence before deciding which tokens to commit.

**DyLoMo-DiT: Dynamic Looped Mixture-of-Experts Diffusion Transformers**<br>
*Lernie Li, November 2026*

DyLoMo-DiT repeats shared middle layers, routes tokens through sparse experts and changes the number of internal passes with the denoising noise level.

[Project](https://oneboxcream.github.io/DyLoMo-DiT/)

**Loop4D: Embodied World Modeling with 4D VAEs and Looped Diffusion Transformers**<br>
*Gen Li, November 2026*

Loop4D reuses diffusion Transformer blocks to jointly predict appearance and 3D geometry, with separate streams linked across modalities.

**LoopCA: Joint Embodied 4D World Modeling with Looped Computation and Aligned Camera-Action Control**<br>
*Shu Han, November 2026*

Repeats the shared denoiser core within a diffusion step while conditioning on logical depth. RGB video and pointmaps maintain separate states with RGB-to-geometry connections.

**LoopFit: Retrofitting Pretrained Diffusion Transformers with Recurrent Refinement**<br>
*Xiaocheng Lu, November 2026*

Within one denoising step, a pretrained DiT core runs again on its own output. Each patch’s feature change modulates its attention input on the next pass. During training, patches with persistent errors receive more weight. The paper also tests four passes at high noise and one at lower noise.

**LiFT: Loop Flow Transformers**<br>
*Mohammad Mahdi Derakhshani, October 2026*

LiFT assigns an intermediate regression target to each pass of the shared DiT core, then tests whether that learned trajectory extends beyond training depth.

**Looped Uniform Diffusion Language Models**<br>
*Saiteja Utpala, October 2026*

The authors repeat early Transformer layers within each uniform-diffusion denoising step while holding the objective and sampler fixed.

**LoopREG: Representation Supervision Enables Test-Time Recurrent Depth in Diffusion Transformers**<br>
*Zipeng Wang, October 2026*

LoopREG supervises the state after its final shared-block visit using a pretrained visual encoder, then tests additional visits on that same checkpoint.

**Looped Diffusion Transformer**<br>
*Yong Xien Chng, September 2026*

Looped-DiT repeats shared blocks inside a denoising step. Varying the number of denoising steps is a different way to spend the same image-generation budget.

[Weights](https://huggingface.co/collections/sensenova/looped-dit)

**Training-Free Hidden-State Refinement for Flow-Matching Image Generators**<br>
*Yuanyi Yan, August 2026*

Selected layers of a pretrained flow-matching generator run again inside each denoiser call, exposing internal refinement and sampler steps as separate compute choices.

**Recursive Scaling in Masked Diffusion Models**<br>
*Alba Carballo-Castro, June 2026*

R-MDM runs a shared denoiser several times before committing masked tokens. Its decoding rules can choose both loop count and which tokens to reveal.

**Looped Diffusion Language Models**<br>
*Sanghyun Lee, May 2026*

This masked diffusion LM selectively repeats early-to-middle Transformer layers. The authors compare the model with an untied baseline under a training FLOP budget.

**ELT: Elastic Looped Transformers for Visual Generation**<br>
*Sahil Goyal, April 2026*

ELT distills the final loop's prediction into intermediate loops during training, giving one image or video generator several usable inference depths.

</details>
