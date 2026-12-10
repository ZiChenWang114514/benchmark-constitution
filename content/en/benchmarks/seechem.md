# SeeChem

Checks whether vision-language models can identify spatial relations, apply chemical rules, and integrate them, using the same 3D molecules. Across 320 molecular parents there are 1,580 spatial-relation questions, 2,241 rule-application questions, and 1,600 integrated-reasoning questions. The paper evaluates 13 vision-language models.

## Basic information

**Short name**：SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Full name**：SeeChem: a diagnostic benchmark for 3D chemical reasoning in vision-language models

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Version**：arXiv:2612.14655v1

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper version**：arXiv:2612.14655v1 (2026-12-09)

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Section**：化学

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Tags**：3D molecules; stereochemistry; conformation and reaction geometry

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.14655

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Code**：https://github.com/seechem/SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) [4](https://github.com/seechem/SeeChem) [5](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [6](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) (accessed 2026-12-11)

**Dataset**：https://huggingface.co/datasets/AI4Chem-Research/SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) [4](https://github.com/seechem/SeeChem) [5](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [6](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) (accessed 2026-12-11)

**Homepage**：https://seechem.github.io/

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper title**：SeeChem: A Diagnostic Benchmark for 3D Chemical Reasoning in Vision-Language Models

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Sun Yat-sen University

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Partners**：Shandong Normal University, Nanyang Technological University, University of Oxford, Huawei Technologies, Peng Cheng Laboratory

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Authors**：Mingxian Li, Kun Xiang, and Xiao Dong (equal contribution; Xiao Dong is a corresponding author), Haoyuan Li, Zhen-Hua Zhao, Jingbin Tan, Terry Jingchen Zhang, Haiyang Hu, Yangle Fang, Kunkun Liu, Changzheng Zhang, Dandan Tu (corresponding), Xiaodan Liang (corresponding)

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Maintainer**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Design goals

**Capabilities tested**：Three stages on shared molecular instances: spatial-relation identification, chemical-rule application, and integrated chemical reasoning, covering stereochemistry (CIP priority and Re/Si faces) and conformation and reaction geometry (torsional preferences, E2 antiperiplanar geometry, Bürgi–Dunitz attack geometry)

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says existing chemistry benchmarks mainly cover molecular graphs, 2D structures, spectroscopy, and experimental procedures, leaving 3D molecular reasoning underexplored

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Construction

**Question sources**：Each molecular parent anchors paired questions that share structure and geometric context

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Author background**：Affiliations include Sun Yat-sen University, Shandong Normal University, Nanyang Technological University, the University of Oxford, Huawei, and Peng Cheng Laboratory

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Review process**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Quality control**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Decontamination**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Data format

**Size**：320 molecular parents; 1,580 spatial-relation questions, 2,241 chemical-rule questions, and 1,600 integrated-reasoning questions

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Question types**：Three-stage diagnostic questions: spatial relations, chemical rules, and integrated chemical reasoning

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Modalities**：3D molecular visual input and text

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Languages**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Difficulty**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Public and hidden split**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Evaluation

**Metrics**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Scoring**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Prompt settings**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Official scripts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Comparability note**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Current status

**Checked on**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Latest data version**：arXiv:2612.14655v1

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Saturation**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Contamination and disputes**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Related benchmarks**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Official board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Results snapshot**：The paper evaluates 13 vision-language models (2 closed-source and 11 open-source) and describes fragmented 3D molecular reasoning. Individual model scores were not transcribed cell by cell in this filing

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Coverage note**：Results are the authors' evaluation of 13 vision-language models, not an independently maintained public leaderboard

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Code discussion**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Privacy policy**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.14655

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Checksum**：c92a8739312f7bf2a26ac5a3c3496b08c87e9974dd7d266a35a5e1991267837d

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**File size**：4270346

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Changelog

2026-12-11: Initial filing. The same day, the GitHub and Hugging Face URLs from the official homepage were filled in.
