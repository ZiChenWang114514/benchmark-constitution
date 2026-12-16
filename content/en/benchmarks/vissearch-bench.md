# VisSearch-Bench

Tests how multimodal agents organize and connect visual evidence during long-horizon open-web search.

## Basic information

**Short name**：VisSearch-Bench

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Full name**：VisSearch-Bench: Evaluating Long Horizon Visual Search in Multimodal Agents

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Version**：arXiv:2611.04894, submitted on 3 Nov 2026

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Paper version**：First arXiv version, submitted on 3 Nov 2026

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Release date**：2026-11-03

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Tags**：视觉搜索；多模态智能体

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**License**：The code repository and the Hugging Face dataset state no license. The paper page shows the arXiv non-exclusive distribution license v1.0, which covers the paper itself. The dataset card's license field shows 'unknown'.

Sources: [1](https://arxiv.org/abs/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Paper or report**：https://arxiv.org/abs/2611.04894

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Code**：The official code repository is https://github.com/antins-labs/VisSearch-Bench-v1. It is public and includes inference and evaluation code, example configurations, a usage guide and offline tests.

Sources: [1](https://github.com/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) (accessed 2026-12-15)

**Dataset**：The Hugging Face dataset address is https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1. The release is in English and has a single test split of 204 records.

Sources: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://arxiv.org/html/2611.04894) (accessed 2026-12-15)

**Homepage**：https://arxiv.org/abs/2611.04894

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Paper title**：VisSearch-Bench: Evaluating Long Horizon Visual Search in Multimodal Agents

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

## Origin and maintenance

**Initiators**：The paper lists Tsinghua University, Ant Group, and Renmin University of China.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Partners**：The paper lists only the author affiliations, namely Tsinghua University, Ant Group and Renmin University of China. The project page and the repository page list no other partner institutions.

Sources: [1](https://arxiv.org/html/2611.04894) [2](https://dingwu1021.github.io/VisSearch-Bench/) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Authors**：ZhengXian Wu; Qianhao Nie; Zhuohong Chen; Junjie Gao; Yuyao Zhang; Yunyao Yu; Hangrui Xu; Cheng Cheng; Guiyu Ma; Jin Zhang; Xingzhong Xu; Kai Yang; Haoqian Wang

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Maintainer**：The project page lists Kai Yang and Haoqian Wang as corresponding authors, and the paper marks the corresponding author with a dagger. The repository and the project page do not name a current maintainer.

Sources: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894v1) [3](https://dingwu1021.github.io/VisSearch-Bench/) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Organize visual information during long-horizon open-web search, and connect images, objects, and later search steps.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Gap in prior benchmarks**：The paper says some search tasks use an image mainly to identify an initial entity and then rely on text retrieval, so they do not show how an agent connects evidence across images.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

## Construction

**Question sources**：People wrote the tasks from public, searchable sources. They gathered images, entity relationships, and facts, then wrote a reference answer and the supporting evidence.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) (accessed 2026-12-15)

**Review process**：Automated checks and human review examine whether sources are accessible, whether answers are consistent, and whether a shortcut bypasses the intended visual requirements.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Quality control**：Each task has a reference answer, traceable evidence, and scoring rules.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) (accessed 2026-12-15)

## Data format

**Size**：204 human-written tasks, across 7 main domains and 25 subdomains.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Question types**：Set-wise visual search, sequential visual search, hybrid wide-deep search, competitive visual disambiguation, and visual-structure-guided search.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Modalities**：Images and open-web search.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Languages**：The Hugging Face release is in English, with the question text in the question_en field, and text inside the original images stays in its original language. The English version is a translation of the Chinese version VisBench-CN, and the two share IDs, categories, domains and image order. Appendix E.2 of the paper mentions a Chinese version whose question text is in question_zh, but the release pages give no address for it.

Sources: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Difficulty**：The paper and the release pages define no difficulty tiers. The visible difficulty measure is the number of reference steps: 3,593 steps in total across 204 tasks, with a mean of 17.6, a median of 17.0 and a maximum of 61. Average reference steps per task family range from 3.9 for Competitive Visual Disambiguation to 23.9 for Set-wise Visual Search. Reference steps count planning, checks and answer preparation, not tool calls.

Sources: [1](https://arxiv.org/html/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Public and hidden split**：The release has a single public test split of 204 records, with no separate public or hidden split. The paper describes no training, validation or hidden split. The paper says reference answers and scoring rules are not included in the inputs of the evaluated agents, yet the released data includes the answer and gold_trajectory fields.

Sources: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894v1) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Accuracy measures whether the full answer meets the task. Process Score measures individual results and subquestion answers.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Scoring**：Accuracy measures complete task success.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Prompt settings**：The paper compares 16 multimodal models, including direct answering and the use of search tools.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Official scripts**：The official repository provides inference code for Direct Answer and ReAct, and evaluation code for Accuracy and Process Score, run through the modules vissearch_bench.inference and vissearch_bench.evaluate. It also includes example configurations, a usage guide and offline tests. The README says the generic example configurations do not reproduce every model-specific setting or retry policy from the paper. The README lists no inference code for DeerFlow.

Sources: [1](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Comparability note**：The figure of 26.47% comes from the paper’s own experiments, not from an independent live board.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Latest data version**：arXiv:2611.04894, submitted on 3 Nov 2026

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Paper revisions**：Only the version submitted on 3 Nov 2026 was checked.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) [4](https://dingwu1021.github.io/VisSearch-Bench/) (accessed 2026-12-15)

**Contamination and disputes**：No contamination or dispute notice appears on the official pages, and the paper does not discuss training-data contamination. One point to note is that the reference answers and reference solutions are released with the data, while the paper says they are kept private from the evaluated agents.

Sources: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [4](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Related benchmarks**：The paper and the official pages list no other derivative versions or derivative benchmarks based on this benchmark. The relation between the English and Chinese versions is given in the languages field.

Sources: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) [4](https://dingwu1021.github.io/VisSearch-Bench/) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-03

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Official board**：Not disclosed

Sources: [1](https://github.com/antins-labs/VisSearch-Bench-v1) [2](https://dingwu1021.github.io/VisSearch-Bench/) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [4](https://arxiv.org/abs/2611.04894) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Results snapshot**：The paper reports that the best system fully solves only 26.47% of the tasks, even with search tools.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Coverage note**：The figure comes from the paper’s own experiments, not from an independent live board.

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) [3](https://dingwu1021.github.io/VisSearch-Bench/) (accessed 2026-12-15)

**Code discussion**：Questions and feedback are submitted through the repository's Issues page. The repository page does not mention Discussions.

Sources: [1](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://arxiv.org/abs/2611.04894) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.04894

Sources: [1](https://arxiv.org/pdf/2611.04894) (accessed 2026-11-08)

**Checksum**：6d01993344ab278f517e5f1c73e1f92ebf992a2e81da515e4024cdabe8a8f2c9

Sources: [1](https://arxiv.org/pdf/2611.04894) (accessed 2026-11-10)

**File size**：49441850

Sources: [1](https://arxiv.org/pdf/2611.04894) (accessed 2026-11-10)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.04894) (accessed 2026-11-08)

**Other documents**：The arXiv page offers the paper PDF, an experimental HTML version and the TeX source. The paper is 41 pages with 22 figures, and its appendices, including the qualitative case studies in Appendix F, are part of the same paper.

Sources: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894v1) (accessed 2026-12-15)

## Changelog

2026-11-08: Latest review; 2026-12-15: Filled 21 fields from the official release pages.
