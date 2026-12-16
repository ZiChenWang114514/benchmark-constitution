# MICS-Bench

Compares 19 general-domain, medical-specific, and multimodal models with frozen visual encoders in one prototype-based support-query framework, across nine imaging modalities and 38 targets.

## Basic information

**Short name**：MICS-Bench

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Full name**：MICS-Bench: a benchmark of foundation models for medical in-context segmentation

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Version**：arXiv:2612.13165v2

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Paper version**：arXiv:2612.13165v2（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Tags**：medical image segmentation; in-context learning; frozen visual encoders

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.13165

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Code**：https://github.com/hilab-git/MICS-Bench

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Dataset**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Homepage**：https://github.com/hilab-git/MICS-Bench

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Paper title**：MICS-Bench: A Benchmark of Foundation Models for Medical In-Context Segmentation

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Partners**：The paper does not list partner institutions separately and gives only the author affiliations, which are four: the School of Mechanical and Electrical Engineering at the University of Electronic Science and Technology of China, Shanghai AI Laboratory, the Department of Radiology at West China Hospital, Sichuan University, and the Department of Radiation Oncology at Sichuan Cancer Hospital and Institute.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Authors**：There are 8 authors, in order: Huamin Wang, Rongzhao Zhang, Jie Xu, Hanyu Jiang, Wenjun Liao, Shichuan Zhang, Shaoting Zhang and Guotai Wang. Guotai Wang is the corresponding author.

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Maintainer**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Funders**：The paper lists two funding sources: the National Natural Science Foundation of China, grant No. 62671118; and the Natural Science Foundation of Sichuan Province, grant No. 2025ZNSFSC0455.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Training-free medical image segmentation from in-context examples, without parameter updates

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says the ability of foundation models to adapt to new tasks without parameter updates is still underexplored for medical image segmentation

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Construction

**Question sources**：The questions come from 17 publicly available medical image datasets listed in Table 1 of the paper. Examples include the MSD series, WORD, FLARE22, REFUGE, FIVES, ISIC 2017, CAMUS and Kvasir-SEG. For each dataset and each target, 5 annotated cases are randomly chosen to form a support pool, and all remaining cases form a fixed query set.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Review process**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Quality control**：The paper does not describe a manual annotation or review procedure. Preprocessing rules are: CT is clipped to [-150, 350] HU, other modalities are normalized by the 1st and 99th percentiles, volumes are reoriented to RAS, only slices with at least 100 foreground pixels are kept, single-channel images are converted to three channels, and masks are binarized per class.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

## Data format

**Size**：Nine imaging modalities and 38 targets; 19 models evaluated

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Question types**：Training-free segmentation in a support-query setup

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Modalities**：Medical images

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Languages**：The benchmark has no natural-language question text. In the text-prompt comparison, models receive only the target class name as the prompt, and the paper does not state the language of these names.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

## Evaluation

**Metrics**：The benchmark uses two metrics. The Dice similarity coefficient (%) is twice the overlap between prediction and ground truth divided by the sum of their sizes, with a small constant added for numerical stability. The Average Symmetric Surface Distance (ASSD, in pixels) is the average of nearest-surface distances taken in both directions between the predicted and ground-truth surfaces. Tables mark Dice with ↑ and ASSD with ↓.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Scoring**：Evaluation runs K-shot settings with K equal to 1, 3 and 5. For each K, every K-case combination from the support pool is evaluated and the results are averaged, and each setting is averaged over five runs that each use a different support image. Volumetric data are segmented slice by slice and reconstructed in 3D before metrics are computed. Results are averaged over tasks within each modality, then over all modalities to give the Avg column.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Prompt settings**：The framework is training-free segmentation from support and query samples. Visual encoders stay frozen and all models share one prototype-based matching method. In the one-shot setting, the support image is perturbed with a scale factor of 0.9 or 1.1, a translation of 10% of the image size, gamma of 0.7 or 1.5, and Gaussian blur with sigma 1.0. The text-prompt comparison uses the target class name as the prompt and no support image.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Official scripts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Comparability note**：The paper says it compares only the part that all models share, namely the frozen pretrained visual encoder and the same prototype matching procedure, in order to make the comparison unified and fair. It also acknowledges that some models include structures designed specifically for segmentation, such as mask decoders, and that ad hoc adaptation of such models could change the ranking. In addition, the average Dice of SAM3 is 48.83% in Table 2 and Section 4.2 but 42.54% in Section 4.3, and the paper does not explain the difference.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.13165v2

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Paper revisions**：v2: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Contamination and disputes**：The paper reports no contamination or overlap analysis with pretraining data. The authors state that perturbations to the support set can cause large performance changes, so robustness needs to improve.

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Related benchmarks**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Official board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Results snapshot**：The paper reports that in-context segmentation ability varies substantially across target structures and model families. The score table was not transcribed cell by cell in this filing

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Coverage note**：Results are the authors' experiments in the paper, not an independent third-party board

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Contact

**Public email**：The corresponding author is Guotai Wang, at guotai.wang@uestc.edu.cn.

Sources: [1](https://arxiv.org/html/2612.13165v2) (accessed 2026-12-15)

**Code discussion**：https://github.com/hilab-git/MICS-Bench/issues

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Privacy policy**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.13165

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Checksum**：14709e9eb0ba138937c46a71968e1bd0ec55de3b60892776ea3d7a33d01cebe8

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**File size**：9025896

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13165) [2](https://arxiv.org/pdf/2612.13165) [3](https://github.com/hilab-git/MICS-Bench) (accessed 2026-12-11)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 19 fields from the official release pages.
