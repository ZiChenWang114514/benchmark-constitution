# HyGeoBench

A 10,000-question benchmark for remote-sensing geological interpretation, with 4,000 multiple-choice and 6,000 open-ended items, testing reasoning reliability, conflicts between priors and evidence, and spectral discrimination. The authors report that HyGeoAgent (Claude) scores 34.63, 31.76 and 71.66 on the three diagnostic metrics.

## Basic information

**Short name**：HyGeoBench

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Full name**：HyGeoBench: a benchmark of reasoning reliability, prior–evidence contrast and spectral discrimination in remote-sensing geological image interpretation

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Version**：arXiv:2611.24068v1; 10,000 questions, ten task types, 4,000 multiple-choice and 6,000 open-ended items

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Paper version**：arXiv:2611.24068v1 (2026-11-18)

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Release date**：2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Tags**：Remote-sensing geological interpretation; Hyperspectral imagery; Multimodal reasoning; Prior–evidence conflict; Spectral discrimination

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under CC-BY-4.0; no licence for the data or code is stated in the paper

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.24068

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Paper title**：Benchmarking Reasoning Reliability, Prior–Evidence Contrast, and Spectral Discrimination in Remote-Sensing Geological Image Interpretation

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：China University of Geosciences, the PRADA Lab at King Abdullah University of Science and Technology, the University of Exeter, Wuhan Polytechnic University and Tsinghua Shenzhen International Graduate School

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Authors**：Jun Wang, Fengpeng Li, Wei Han, Yuxuan Li, Tianjin Huang, Jining Yan, Sheng Wang, Kan Sun and Lizhe Wang; Jun Wang, Fengpeng Li and Wei Han contributed equally; Lizhe Wang is the corresponding author

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether multimodal models can perform hyperspectral remote-sensing geological interpretation along three axes: reasoning reliability (how stage-wise errors affect final judgements), prior–evidence contrast (how models reconcile general geological knowledge with conflicting scene evidence), and spectral discrimination (telling band-induced appearance changes from genuine geological differences)

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing remote-sensing visual-question and geological multimodal benchmarks still under-diagnose fine-grained lithological discrimination, conflicts between priors and evidence, and cross-band consistency, and that a correct final answer does not guarantee reliable reasoning

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

## Construction

**Question sources**：Questions are built by aligning hyperspectral satellite imagery with geological annotations and verified evidence; the main imagery source is DZ01 shortwave-infrared and visible–near-infrared data (10 bands in DZ01S and 16 in DZ01V), and geological reference comes from the National 1:200,000-Scale Digital Geological Map Spatial Database; single- and dual-sensor subsets cover 973, 1,299 and 1,456 lithological classes. An initial pool of 14,488 questions is reduced to 10,000

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Author background**：The authors are at the School of Computer Science and Artificial Intelligence at China University of Geosciences, the PRADA Lab at KAUST, the University of Exeter, Wuhan Polytechnic University and Tsinghua Shenzhen International Graduate School

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Review process**：The evaluation covers about 20 open- and closed-source multimodal models and agents; open-ended answers are scored by three judges, with a mean inter-judge score standard deviation of 1.64 points across all responses (0.12 for multiple-choice and 2.65 for open-ended items)

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Quality control**：Items are filtered and validated; prior–evidence pairs must address comparable geological properties with different reference conclusions, testing whether models ground priors in scene-specific evidence

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Decontamination**：The paper does not describe decontamination of model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

## Data format

**Size**：10,000 questions (4,000 multiple-choice and 6,000 open-ended) across ten task types and three diagnostic dimensions

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Question types**：Multiple-choice and open-ended questions covering hierarchical geological interpretation, prior–evidence contrast and cross-band spectral discrimination

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Modalities**：Hyperspectral or composite multi-band remote-sensing images and textual questions

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Languages**：English (the paper’s evaluation setting)

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Difficulty**：The paper gives no difficulty grades or difficulty labels. The Reasoning Reliability category (Q1 to Q5) has five capability levels, running from visual observation to geological judgment. The paper says its design difficulty covers three aspects: fine-grained discrimination, spatial reasoning and evidence integration.

Sources: [1](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Per-question scores for items Q1 to Q10, reported separately for multiple-choice and open-ended formats with aggregate means, plus overall accuracy defined as the mean score across Q1 to Q10; diagnostic scores are also reported for reasoning reliability, prior–evidence contrast and spectral discrimination

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Scoring**：Multiple-choice items are scored for correctness and open-ended items take the mean of three judges; overall accuracy is the mean of the Q1 to Q10 scores

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Prompt settings**：The evaluation includes base models, three HyGeoAgent configurations, GeoMM-Agent and a text-only baseline; HyGeoAgent integrates region observation, text knowledge retrieval, same-band image retrieval and native principal-component analysis through adaptive tool use

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Comparability note**：The paper does not provide a resolvable official code or data release URL; locally deployed models with fewer than 10 billion parameters run on NVIDIA A800 GPUs, while others are accessed through interfaces

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Saturation**：Not saturated: even stronger base models remain limited in fine-grained recognition and evidence-grounded reasoning; the authors’ HyGeoAgent (Claude) scores 34.63, 31.76 and 71.66 on the three diagnostic metrics

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Contamination and disputes**：The paper uses cases with a correct lithology answer but flawed reasoning to show that a correct final answer does not guarantee reliable geological understanding

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Results snapshot**：The paper reports an evaluation of 19 base models, three HyGeoAgent configurations, GeoMM-Agent and a text-only baseline. HyGeoAgent (Claude) scores 34.63, 31.76 and 71.66 on reasoning reliability, prior–evidence contrast and spectral discrimination, with consistent gains over the corresponding base models. In the imagery comparison used to choose the source, DZ01 attains a mean accuracy of 59.92% and a macro-F1 of 48.45%, above EMIT and EnMAP. Results are author-reported

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Coverage note**：All results are the authors’ own runs, covering about 20 open- and closed-source multimodal models and agent configurations

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.24068

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Checksum**：cb429bc949e8cd572156157a5b69e882b00a67b966ac1d4f0a4c21bba6b3341e

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**File size**：22398573

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/pdf/2611.24068) (accessed 2026-11-22)

**Other documents**：In the pages opened, there are no official files other than the paper itself. The arXiv page also offers HTML and TeX source access for the same paper.

Sources: [1](https://arxiv.org/abs/2611.24068) [2](https://arxiv.org/html/2611.24068v1) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 17 fields from the official release pages.
