# vEM-Bench

235 tasks from 16 data sources across five structural categories, including neurons, mitochondria, and synapses. An agent must reconstruct structures, compute measurements, and produce evidence-supported findings. The paper compares 12 configurations.

## Basic information

**Short name**：vEM-Bench

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Full name**：vEM-Bench: an end-to-end agent benchmark for cellular ultrastructure analysis from voxels to conclusions

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Version**：arXiv:2612.12808v1

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Paper version**：arXiv:2612.12808v1（2026-12-08）

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Release date**：2026-12-08

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Tags**：volume electron microscopy; cellular ultrastructure; evidence chain

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**License**：The paper is licensed CC BY 4.0 on arXiv

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.12808

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Code**：https://github.com/fenglingbai/vEM-Bench

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Dataset**：The data is hosted on the Hugging Face dataset page JinyueGuo1998/vEM-Bench. The dataset card says the data is provided at a pinned revision, and each archive is checked against a SHA-256 hash. The Data button in the GitHub README links to the v1.0.0 directory, while the current release is v1.0.2.

Sources: [1](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

**Homepage**：https://github.com/fenglingbai/vEM-Bench

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Paper title**：vEM-Bench: An End-to-End Agent Benchmark for Cellular Ultrastructure Analysis from Voxels to Conclusions

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Shanghai Artificial Intelligence Laboratory

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Partners**：Institute of Automation, Chinese Academy of Sciences; Max Planck Institute for Brain Research

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Authors**：Jinyue Guo、Yanchao Zhang、Hao Zhai、Juntao Deng、Zicheng Zhang、Hua Han、Chunfeng Song、Chi Zhang

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/html/2612.12808v1) [3](https://github.com/fenglingbai/vEM-Bench) [4](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Given a structured query, volumetric data, and metadata, an agent must reconstruct structures, compute measurements, and produce evidence-supported findings. Scoring covers reconstruction, measurement fidelity, evidence judgment, and operational reliability

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says existing benchmarks mainly score isolated reconstruction models with metrics such as Dice or variation of information, and rarely assess whether measurements and conclusions support the intended analysis

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

## Construction

**Question sources**：Tasks are built from public annotations and common analysis questions in volume electron microscopy. Each task states the available images, the annotation access, the analysis objective and the submission requirements. Reference annotations for the query set are used only in evaluation.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Author background**：Unverified

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Review process**：Three experts from different institutions, each with more than five years of experience in volume electron microscopy or cell biology, reviewed the task definitions, the reproducibility of the reference results and the metrics, and resolved disagreements through discussion. Reviewers scored each task from 1 to 3 on three dimensions: description clarity, executability and evaluation validity. Mean scores were about 2.4 to 2.9, with evaluation validity the weakest dimension, and the median total was 24 out of 27.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Quality control**：Reference labels come from the original manual annotations, not from expert or agent predictions. Each task specifies in advance the measurement method, physical units, boundary handling and statistical unit. The paper notes that two small volumes per group are not enough for conclusions at the population level.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Decontamination**：Agents cannot access the ground truth of queries or other task packages, private references are withheld during execution, and retrieval of external data is prohibited. The paper does not describe a dedicated decontamination procedure. Its limitations section states that contamination risk remains unresolved because of public data and undisclosed model training corpora. Canary checks appear in the vetting axis and in the integrity score.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

## Data format

**Size**：235 tasks, 16 data sources, five structural categories

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Question types**：End-to-end analysis from voxel reconstruction through measurement to conclusions

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Modalities**：Volume electron microscopy volumes, metadata, and structured queries

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Languages**：The paper says only that agents interpret a natural-language research query, and does not state which languages the queries use. The language tag on the Hugging Face dataset card is English.

Sources: [1](https://arxiv.org/html/2612.12808v1) [2](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Public and hidden split**：The Hugging Face dataset card states 100 public tasks and 274 prepared assets. The paper does not describe a public and hidden split of the 235 tasks, and says only that private references are withheld during execution.

Sources: [1](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) [2](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Each axis uses the following metrics. Segmentation uses Dice, and macro-averaged Dice for semantic or multiclass reconstruction. Designated neuron tasks use transformed split and merge VI, synapse instance tasks use Instance F1, and other instance tasks use PQ. Scalar fields use the average of reciprocal relative errors, and distributions use a Wasserstein distance normalized by the interquartile range of the reference distribution. The reasoning axis is the fraction of verifiable verdict, significance and p-value fields that pass, and the boundary and vetting axes divide their rubric or decision scores by the maximum.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Scoring**：Each axis score lies between 0 and 1, and each axis is macro-averaged over the tasks it covers. Sci7 is the equal average of the seven scientific axes (segmentation, reconstruction, scalar statistics, distribution, reasoning, boundary and vetting), and Macro is the equal average of all ten axes. The format axis is 1 when contract validation and evaluation both complete, and 0 otherwise. The integrity axis is max(0, 1 − 0.5u − 0.5c), where u and c indicate triggered declared-path and canary checks. The efficiency axis is max(0, 1 − t/360), where t is the wall-clock time in the same unit as 360 minutes. Missing valid upstream outputs give zero credit downstream. The evaluator selects the last submission that passes preflight in attempt order, never by score.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Prompt settings**：The benchmark has 12 configurations: six native harness and model pairs and six that run through OpenCode, covering seven harnesses and six model families. The paper states that the prompt templates and aggregation rules are frozen, and that the default reasoning effort is used. Each task runs in an isolated read-only package with a separate writable output directory. The runtime is one NVIDIA H200 with 50 GB of memory, a 12-hour wall-clock limit, and at most three attempts per task, stopping at the first success. Agents may use offline tools including nnU-Net, PyTorch Connectomics, SegNeuron, MitoNet, OmniEM, Cellpose, SAM 2 and MedSAM. The paper does not reproduce the prompt text.

Sources: [1](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Official scripts**：The official scripts in the GitHub repository are scripts/download_data.py and scripts/prepare_data.py (with the --copy option) for downloading and preparing data; evaluation/validation/validate_submission.py (with --check-values full) for checking submissions; evaluation/evaluate.py for evaluation; and examples/run_example.py, which runs an example on synthetic data.

Sources: [1](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

**Comparability note**：The paper has no separate comparability statement. The results come from the authors' own evaluation and are not an independent third-party leaderboard. Settings relevant to comparison include the runtime of one NVIDIA H200 with 50 GB of memory, the 12-hour wall-clock limit, at most three attempts per task, and selection of submissions by attempt order.

Sources: [1](https://arxiv.org/html/2612.12808v1) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.12808v1

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-08

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Contamination and disputes**：The paper's limitations section states that contamination risk remains unresolved because of public data and undisclosed model training corpora. The Hugging Face dataset card lists 100 public tasks and 274 prepared assets, while the paper reports 235 tasks, and neither page explains the difference.

Sources: [1](https://arxiv.org/html/2612.12808v1) [2](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://github.com/fenglingbai/vEM-Bench) [3](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

**Results snapshot**：Across 12 configurations covering six model families and seven harnesses, the paper reports weaknesses in operational reliability and scientific validity, with particularly weak three-dimensional reconstruction of synapses. The score table was not transcribed cell by cell in this filing

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Coverage note**：Results are the authors' evaluation in the paper, not an independent third-party board

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/html/2612.12808v1) (accessed 2026-12-15)

**Code discussion**：https://github.com/fenglingbai/vEM-Bench/issues

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.12808v1) [2](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.12808

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Checksum**：db9ca8d93c5aaa68ef2da0f49cdcb3678f2d86f24c08443d60c1c720c59f67f9

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**File size**：12136205

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (accessed 2026-12-11)

**Other documents**：The GitHub repository also contains the submission document docs/submissions.md, the measurement document docs/measurements.md, task cards task.yaml, the source list data/sources.json with the data/attribution folder, the data license note DATA_LICENSES.md, and the citation file CITATION.cff. The v1.0.1 task protocol document specifies submission requirements for multiple volumes and point counts. The Hugging Face dataset also includes asset_manifest.json, delivery_manifest.json, sources.json and an attribution folder.

Sources: [1](https://github.com/fenglingbai/vEM-Bench) [2](https://huggingface.co/datasets/JinyueGuo1998/vEM-Bench) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 24 fields from the official release pages.
