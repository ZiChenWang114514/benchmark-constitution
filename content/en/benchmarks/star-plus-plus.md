# STAR++

A multi-filter astronomical super-resolution benchmark built from 2,019 Hubble science images, with 1,697,816 flux-consistent low- and high-resolution pairs across 36 filters. The authors report that their FISR++ model reaches a PSNR of 35.42 and a Flux Error of 0.4341.

## Basic information

**Short name**：STAR++

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Full name**：STAR++: a physical-aware benchmark and framework for astronomical super-resolution across multiple filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Version**：arXiv:2611.24023v1; 1,697,816 flux-consistent low- and high-resolution image pairs, 36 filters and 2,019 Hubble science images

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Paper version**：arXiv:2611.24023v1 (2026-11-18)

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Release date**：2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Tags**：Astronomical super-resolution; Flux consistency; Cross-filter generalisation; Hubble Space Telescope imaging

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under CC-BY-4.0; no licence for the data or code is stated in the paper

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.24023

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) [4](https://huggingface.co/datasets/KUOCHENG/STAR) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Paper title**：STAR++: A Physical-Aware Benchmark and Framework for Astronomical Super-Resolution across Multiple Filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：Hefei University of Technology, the University of Science and Technology of China, the Chinese University of Hong Kong, Shanghai Artificial Intelligence Laboratory and Tianjin University

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Partners**：Shanghai Artificial Intelligence Laboratory is a secondary or internship affiliation for some authors

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Authors**：Guohang Zhuang, Jiaze Li, Kuo-Cheng Wu, Hao Du, Jinyang Huang, Xiang Zhang, Wanli Ouyang and Yan Lu; Guohang Zhuang and Jiaze Li contributed equally

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Funders**：The JC STEM Lab of AI for Science and Engineering, funded by The Hong Kong Jockey Club Charities Trust, and the Research Grants Council of Hong Kong (project CUHK14213224); part of the first author’s work was done during an internship at Shanghai Artificial Intelligence Laboratory

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Design goals

**Capabilities tested**：Whether models can reconstruct high-resolution star fields from lower-resolution astronomical observations under many filters, while preserving stellar flux, star locations and profiles, and generalising to unseen filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing astronomical super-resolution benchmarks cover few filters and lack systematic evaluation on unseen filters, that existing methods often fail to keep stellar flux consistent across spatial resolutions, and that the setting is more spatially ill-posed than natural-image super-resolution

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Construction

**Question sources**：Flux-consistent low- and high-resolution pairs are generated from 2,019 Hubble Space Telescope science images, covering 36 filters from 222.4 to 906.0 nm; images contain on average about 55 celestial objects and include multiple objects, object interactions and weak lensing; the benchmark extends the earlier STAR dataset from one filter to 36 filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Author background**：Author affiliations include the School of Computer Science and Information Engineering at Hefei University of Technology, the University of Science and Technology of China, the Chinese University of Hong Kong, Shanghai Artificial Intelligence Laboratory and the School of Cyber Security at Tianjin University

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Review process**：In addition to standard reconstruction quality, a Flux Error (FE) metric evaluates models from a physical perspective; methods are compared on unseen interpolation and extrapolation filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Quality control**：The data-generation pipeline is described as flux-preserving, to keep photometric consistency across spatial resolutions; the paper proposes a spatial-ambiguity disentanglement loss that separates pixel-shift uncertainty from image reconstruction

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Decontamination**：The paper does not describe decontamination of model pretraining corpora; evaluation emphasises generalisation to unseen filters

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Data format

**Size**：1,697,816 flux-consistent low- and high-resolution image pairs from 2,019 Hubble science images, covering 36 filters (222.4 to 906.0 nm)

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Question types**：Field-level astronomical image super-resolution, with flux preservation and cross-filter generalisation

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Modalities**：Multi-filter astronomical image pairs and filter metadata

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Public and hidden split**：The paper defines four splits: training with 29 filters, 1,008 images and 922,586 pairs; validation with 29 filters, 237 images and 162,593 pairs; an unseen-interpolation test set with four filters (F435W, F555W, F606W, F625W), 606 images and 523,137 pairs; and an unseen-extrapolation test set with three filters (F218W, F225W, F850LP), 168 images and 89,500 pairs. Splits are made by sky region. The paper does not say whether the test labels are public or hidden.

Sources: [1](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Peak signal-to-noise ratio (PSNR), structural similarity (SSIM) and Flux Error (FE), together with stellar centroid offsets

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Scoring**：Methods are compared on reconstruction quality, flux accuracy and generalisation to unseen filters; Flux Error measures physical consistency

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Prompt settings**：Not a language-model prompting setup; the authors’ FISR++ model uses a filter-aware adapter and a spatial-ambiguity disentanglement loss, and drops the uncertainty term at inference to produce a clean high-resolution image

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (accessed 2026-12-15)

**Comparability note**：The paper does not provide a resolvable official code or data release URL; the abstract says approximately 1.7 million pairs, while the statistics table gives an exact total of 1,697,816

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Saturation**：The authors report that their FISR++ model reaches a PSNR of 35.42 and a Flux Error of 0.4341 on STAR++ and outperforms the compared methods, while presenting the set as a large-scale benchmark for further study

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Contamination and disputes**：The paper does not discuss contamination with pretraining corpora or other public benchmarks. The authors say the splits are made by sky region and that they verified there is no overlapping sky coverage or shared raw exposures across splits. No disputes or corrections are recorded in v1 of the paper.

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Results snapshot**：Reported in the paper: the authors’ FISR++ model attains a PSNR of 35.42 and a Flux Error of 0.4341 on STAR++, a 1.1 dB PSNR improvement over the conference-version FISR, with smaller stellar centroid offsets on unseen interpolation and extrapolation filters. Results are author-reported

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Coverage note**：All results are the authors’ own runs, compared with super-resolution methods including bicubic interpolation, SwinIR and FISR

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

## Contact

**Public email**：Author emails listed in the paper: guohang_zhuang@mail.hfut.edu.cn, hjy@hfut.edu.cn, zhuangguohang@pjlab.org.cn, jz_li@mail.ustc.edu.cn, dh97@mail.ustc.edu.cn, 12guocheng@gmail.com, wlouyang@ie.cuhk.edu.hk, luyan@pjlab.org.cn and zhangxiang@ieee.org

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.24023

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Checksum**：8d55ae672a0d2f7add6a3ae6881012e167978ec2744c781dc216a530e1c0fd19

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**File size**：8809298

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (accessed 2026-11-22)

**Other documents**：The arXiv page offers the paper as a PDF, an experimental HTML version and TeX source files.

Sources: [1](https://arxiv.org/abs/2611.24023) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 15 fields from the official release pages.
