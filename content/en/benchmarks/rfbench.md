# RFBench

A benchmark of 10,000 two-port passive RF layouts with full-wave electromagnetic simulation and seven multimodal tasks. The authors report that untuned models have a 0.0% valid-and-simulatable rate on layout generation, while their Qwen3 GRPO adapter reaches 83.2% and 86.4% on T1a and T1b.

## Basic information

**Short name**：RFBench

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Full name**：RFBench: a simulator-grounded multimodal benchmark for passive RF layout design and understanding

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Version**：arXiv:2611.23410v1; 10,000 two-port planar layouts and seven tasks

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Paper version**：arXiv:2611.23410v1 (2026-11-17)

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Release date**：2026-11-17

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Tags**：Radio-frequency electromagnetic simulation; Passive layout design; Multimodal circuit understanding; Scattering-parameter prediction

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under the arXiv non-exclusive distribution license; the code and data URLs listed in the paper could not be opened at the time of access, so their licence texts are unverified

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.23410

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Code**：The paper lists https://github.com/jerry66s6/RFBench

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Dataset**：The paper lists https://huggingface.co/datasets/Jerry1030/RFBench

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Paper title**：RFBench: A Simulator-Grounded Multimodal Benchmark for Passive RF Layout Design and Understanding

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：Department of Electrical and Computer Engineering, University of California, Los Angeles

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) (accessed 2026-12-15)

**Authors**：Jiarui Cui and Boxun Yan; the two authors contributed equally

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/html/2611.23410) [3](https://github.com/jerry66s6/RFBench) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether multimodal models can connect passive radio-frequency design intent, editable metal-layout geometry and full-wave electromagnetic behaviour, across specification-conditioned layout generation, representation translation, response prediction, simulator-based validation, design diagnosis and improvement, structural understanding and response classification

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that although multimodal models can interpret diagrams and generate structured outputs, their ability to connect passive RF design intent, layout geometry and electromagnetic behaviour lacked a unified simulator-grounded dataset and evaluation protocol

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Construction

**Question sources**：10,000 two-port planar layouts simulated with ADS Momentum, with no exact duplicates; each sample provides editable geometric primitives, a raster image, a 16×16 occupancy grid, complex S-parameters at 201 frequency points on a common 1 to 10 GHz grid, a structural category and an RF response label, after deterministic consistency checks

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Author background**：The authors are in Electrical and Computer Engineering at the University of California, Los Angeles; the listed emails are jiaruicui99@ucla.edu and boxun@ucla.edu

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Review process**：The seven tasks use held-out model outputs or independent ADS evaluation; the authors do not treat a single aggregate score as the primary leaderboard criterion and report cross-task aggregations and sensitivity analyses in supplementary tables

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Quality control**：Incomplete layouts or responses are discarded; the final corpus has 10,000 unique design identifiers and 10,000 distinct primitive geometries, with finite S-parameters at every frequency point, under deterministic consistency checks

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Decontamination**：The paper states that all reported benchmark scores are computed from held-out model outputs or independent ADS evaluation

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Data format

**Size**：10,000 two-port planar layouts; T1 and some tasks use a shared 1,000-design panel, T4 uses a balanced 250-target subset, and T5 has 100 cases (64 positive and 36 negative)

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Question types**：Specification-conditioned and constrained layout generation, representation translation, S-parameter response prediction, ADS simulation validation, diagnosis and redesign, structural understanding and response classification

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Modalities**：Editable geometric primitives, layout images, occupancy grids, complex S-parameters and textual or structured specifications

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.23410) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Public and hidden split**：Evaluation scores are computed on held-out designs or independent simulations; exact split proportions beyond the task subsets above are unverified

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Evaluation

**Metrics**：Task-specific measures including port and on-metal validity, simulatable yield, S-parameter landmark mean absolute error, exact match, foreground F1, and category accuracy and F1; the strict T4 criterion requires all 12 landmarks within 3 dB and counts ADS failures as unsuccessful

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Scoring**：Metrics are reported per task rather than as a single primary score; Valid on generation tasks is the share of simulatable valid layouts

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Prompt settings**：The comparison includes closed- and open-source multimodal models and the authors’ Qwen3 supervised-fine-tuning and GRPO adapters; supplementary material gives reward branches and launch commands

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Official scripts**：The paper says code and data will be released at the listed GitHub and Hugging Face URLs, but those addresses could not be opened at the time of access

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Comparability note**：On 2026-11-22 the GitHub repository listed in the paper returned 404 and the Hugging Face dataset interface returned 401, so released files, licences and download counts could not be verified; the authors’ trained adapters are far above untuned general models on several tasks and should be compared separately

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-17

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Saturation**：Not saturated: on the Valid metric for layout generation, untuned Claude 4.5 and GPT-5.4-mini score 0.0%, while Qwen3 GRPO reaches 83.2% and 86.4% on T1a and T1b

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Contamination and disputes**：The paper states that no design identifier appears in both partitions, and Appendix C says the released panel verifier checks split counts and joins and excludes evaluation IDs from every adaptation split. The paper does not discuss whether the evaluated base models may have seen similar data during pretraining. The recorded limitations are that the layouts are two-port planar designs on a single substrate stack, response labels are imbalanced by construction, and ADS project files and the simulator are not redistributed.

Sources: [1](https://arxiv.org/html/2611.23410) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://github.com/jerry66s6/RFBench) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Results snapshot**：Reported in the paper: on the shared 1,000-design T1a/T1b generation tasks, untuned models have Valid of 0.0%, while Qwen3 GRPO reaches 83.2% and 86.4%, with a strict T4 landmark pass rate of 2.8%. On representation-translation tasks, Qwen3 supervised fine-tuning attains 99.4% exact match on primitive inputs. Results are author-reported

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Coverage note**：All results are the authors’ own runs, covering AnalogSeeker, Claude 4.5, GPT-5.4-mini, Llama 3.2-11B, Qwen3-VL-8B and the authors’ Qwen3 supervised-fine-tuning and GRPO adapters

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

## Contact

**Public email**：Author emails listed in the paper: jiaruicui99@ucla.edu and boxun@ucla.edu

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Code discussion**：The GitHub repository https://github.com/jerry66s6/RFBench has an Issues page, which showed 0 open issues when it was opened. The page gives no guidance on what kind of problem to report, and the “New issue” button requires signing in. The README gives no instructions for discussion or contact either.

Sources: [1](https://github.com/jerry66s6/RFBench/issues) [2](https://github.com/jerry66s6/RFBench) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/jerry66s6/RFBench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.23410

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Checksum**：752e3ff527a73e662c9a7d28de6ec4d3a9339d0a0175626c34cce39a1d0b9bde

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**File size**：1362190

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (accessed 2026-11-22)

**Other documents**：Besides the paper PDF, the arXiv abstract page lists the TeX source (https://arxiv.org/src/2611.23410) and an experimental HTML version. The GitHub repository contains an evaluation/reported_results folder with per-model summaries behind the paper's tables. The Hugging Face dataset contains data, benchmark (task1 to task7) and splits folders, plus a split_summary.json file.

Sources: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 13 fields from the official release pages.
