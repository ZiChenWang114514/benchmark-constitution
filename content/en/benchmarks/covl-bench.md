# CoVL-Bench

Built for vehicle-infrastructure cooperation rather than single-vehicle intelligence, combining cross-view understanding and trajectory generation in one vision-language reasoning and planning benchmark. The code repository is buaa-linx/CoVL-Bench.

## Basic information

**Short name**：CoVL-Bench

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Full name**：CoVL-Bench: a vision-language reasoning and planning benchmark for cooperative autonomous driving

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Version**：arXiv:2612.14725v1

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Paper version**：arXiv:2612.14725v1（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Section**：机器人与具身

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Tags**：vehicle-infrastructure cooperation; trajectory planning; cross-view

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**License**：The paper is licensed CC BY 4.0 on arXiv

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.14725

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Code**：https://github.com/buaa-linx/CoVL-Bench

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Dataset**：Not disclosed

Sources: [1](https://github.com/buaa-linx/CoVL-Bench) [2](https://arxiv.org/abs/2612.14725) [3](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Homepage**：https://github.com/buaa-linx/CoVL-Bench

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Paper title**：A Vision-Language Reasoning and Planning Benchmark for Cooperative Autonomous Driving

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Beihang University

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Partners**：Nanyang Technological University, Tsinghua University, Beijing University of Technology, Chang'an University

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Authors**：Ying Yuan and Wenze Zhang (equal contribution), Chunmian Lin (corresponding), Lei Yang, Chuang Zhang, Kan Guo, Zhanwen Liu

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Funders**：The acknowledgements name these funders: the National Natural Science Foundation of China (grant numbers U24B20127, 52402394, 52672525, T2588101 and 52302397), the Fundamental and Interdisciplinary Disciplines Breakthrough Plan of the Ministry of Education of China (grant number JYB2025XDXM123), and the Beijing Natural Science Foundation (grant number L259015).

Sources: [1](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Cross-view understanding and trajectory generation for cooperative driving

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says multimodal models have advanced single-vehicle intelligence, while vehicle-infrastructure cooperation still lacks a benchmark for cross-view understanding together with trajectory generation

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

## Construction

**Question sources**：The questions are built on V2X-Seq. Each sample contains three synchronized ego-vehicle and infrastructure images from a 1.5-second window, sampled every 0.5 seconds. Gemini-3 generates scene semantics from dual-view images, relative position cues, priors and constraints, and GPT-5.5 turns those semantics into open-ended questions and answers, each with a rationale.

Sources: [1](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Review process**：Five expert annotators carry out the verification. Each instance is reviewed independently by three of them, and their judgments are merged by majority vote. The outcomes are 90.13% accepted, 5.23% sent for revision and 4.64% rejected.

Sources: [1](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Quality control**：A human-in-the-loop pipeline covers the alignment, enrichment, annotation and verification of heterogeneous views. The concrete review rules and outcomes are described in the review process entry.

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

## Data format

**Size**：CoVL-QA is made of more than 10K scene descriptions, each specific to a viewpoint, and 164K question-answer pairs. The split is made at the scene level, with 45 scenes for training and 21 for validation. The paper gives no test split and no per-split question counts.

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Question types**：The questions are open-ended and free-form. They span six semantic categories running from perception to decision, such as object awareness, lane localization, macro traffic conditions, visibility, risk forecasting and safety planning. 96.28% of samples cover at least four categories, safety planning makes up 21.1% of the annotations, 81.45% of the QA pairs are unique, and 21.60% of the dataset needs infrastructure evidence to answer.

Sources: [1](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Modalities**：Multi-view vision and trajectories

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

**Public and hidden split**：The paper does not describe a public versus hidden split. It gives only a scene-level training set of 45 scenes and a validation set of 21 scenes.

Sources: [1](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Question answering is measured with BLEU, ROUGE-L, CIDEr and GPT Score. Planning is measured with L2 error and collision rate under the UniAD and ST-P3 planners. UniAD reports per-step results, while ST-P3 uses accumulated trajectories. Table 3 reports L2 error at 1 s, 2 s and 3 s, plus the average.

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

**Scoring**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Prompt settings**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://github.com/buaa-linx/CoVL-Bench) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

**Comparability note**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14725v1) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/buaa-linx/CoVL-Bench) [2](https://arxiv.org/abs/2612.14725) [3](https://arxiv.org/html/2612.14725v1) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.14725v1

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Contamination and disputes**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/html/2612.14725v1) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

**Results snapshot**：This filing confirmed the task framing and did not transcribe scene counts or model scores

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Coverage note**：Scene counts and the score table were not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Code discussion**：https://github.com/buaa-linx/CoVL-Bench/issues

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/buaa-linx/CoVL-Bench) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/buaa-linx/CoVL-Bench) [2](https://arxiv.org/abs/2612.14725) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.14725

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Checksum**：bba3809853212514fd6a0533fd069bd0849d3e353d50b0f19b1798200e7c200b

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**File size**：1526609

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://arxiv.org/pdf/2612.14725) [3](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-11)

**Other documents**：The arXiv page also offers an HTML version and the TeX source of the paper. The README lists no data packages, attachments or other documents.

Sources: [1](https://arxiv.org/abs/2612.14725) [2](https://github.com/buaa-linx/CoVL-Bench) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 26 fields from the official release pages.
