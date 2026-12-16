# EVD-Bench

A standardized EEG-to-image retrieval benchmark on THINGS-EEG2, covering 10 participants, a 200-image test gallery and 13 systems, with separate within-subject, joint-subject and strict leave-one-subject-out regimes. The authors report a mean Top-1 of 58.65% for Visual Blur within subject, falling to 12.91% under leave-one-subject-out.

## Basic information

**Short name**：EVD-Bench

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Full name**：EVD-Bench: A Comprehensive Benchmark for EEG-to-Image Decoding

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Version**：arXiv:2611.30061v1; 13 systems and three participant-access regimes on THINGS-EEG2

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Paper version**：arXiv:2611.30061v1（2026-11-23）

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Release date**：2026-11-23

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Tags**：EEG-to-image retrieval; Cross-subject generalization; Pairing-dependence diagnosis

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under CC BY-NC-ND 4.0; the protocol is built on the existing public THINGS-EEG2 dataset, and no license is stated for the protocol code itself

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.30061

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Dataset**：The benchmark is built on the existing THINGS-EEG2 data; a separate release URL for this protocol is unverified

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Paper title**：EVD-Bench: A Comprehensive Benchmark for EEG-to-Image Decoding

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：The Hong Kong University of Science and Technology (Guangzhou)

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Authors**：Kieren Yu、Qian Zhang、Ziyang Liu、Chang Huang、Jintai Chen、Kaishun Wu

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Under a shared gallery and standardized EEG input, tests concept-level zero-shot EEG-to-image retrieval in three participant-access regimes—within-subject, joint-subject and strict leave-one-subject-out—and uses matched-wrong and zero-input controls to quantify dependence on correct EEG–stimulus pairing, while also varying trial averaging, gallery size and difficulty

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper argues that the same Top-1 score on a 200-way gallery may come from a per-participant system, a pooled model over all participants, or a model that never saw the test participant, differences that can exceed most architectural changes, so comparison is misleading unless these regimes are standardized

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Construction

**Question sources**：The data come from ten participants in THINGS-EEG2. Retrieval is concept-level zero-shot: systems are fitted on 1,488 concepts, selected on 166 validation concepts, and then rank the correct image among 200 images from 200 disjoint test concepts

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Author background**：The authors are at The Hong Kong University of Science and Technology (Guangzhou)

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Review process**：All three regimes use the same gallery, standardized input, and common epoch, batch and selection rules. Checkpoints maximize source-subject-macro Top-1. Each system is trained with three seeds

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Quality control**：Paired controls recompute retrieval under matched-wrong, shuffled and zero EEG while holding checkpoints, queries and the gallery fixed. Training updates are fixed by regime at 23,400, 234,000 and 210,600

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Decontamination**：The 200 test concepts are disjoint from the 1,654 concepts used for EEG–image fitting and validation. Strict leave-one-subject-out trains and selects on nine source participants and tests the tenth

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Data format

**Size**：Ten participants and a shared 200-image test gallery; 1,488 fitting concepts, 166 validation concepts and 200 disjoint test concepts; 13 retrieval systems are compared; the common EEG input is the onset-aligned 1-second window at 200 Hz with 63 channels

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Question types**：200-way EEG-to-image retrieval, reported as Top-1 and Top-5 accuracy, compared across three participant-access regimes and further diagnostic conditions

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Modalities**：EEG signals and natural images

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Languages**：English reporting; visual targets are image-encoder features

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Difficulty**：Strict leave-one-subject-out is substantially harder than within-subject evaluation: for example, Visual Blur has mean Top-1 of 58.65% within subject and 12.91% under leave-one-subject-out

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Public and hidden split**：Test concepts are disjoint from training and validation concepts; the paper does not give a release URL for the protocol code or additional data

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Evaluation

**Metrics**：Top-1 and Top-5 accuracy on the shared 200-way gallery; paired gains of correct input over zero and matched-wrong EEG; plus calibration and robustness diagnostics

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Scoring**：Table 1 reports per-subject means ± standard deviation over three training seeds, and an equally weighted mean across the ten subject means; the highest and second-highest means in each column of a setting are marked

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Prompt settings**：This is not a prompt-based evaluation. Training uses the authors' original optimizers and learning rates, 200 epochs, batch size 128 and no early stopping, without a hyperparameter search

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Comparability note**：The same accuracy in different papers may correspond to different participant-access regimes, trial averaging or visual targets. Unlabeled target calibration is reported separately from strict leave-one-subject-out. The present benchmark is offline retrieval on ten participants

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Latest data version**：The paper v1 protocol on THINGS-EEG2

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-23

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Saturation**：Not saturated: the highest mean strict leave-one-subject-out Top-1 is only 12.91% for Visual Blur, and even within subject most methods remain well below 58.65%

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Contamination and disputes**：Test concepts are disjoint from fitting and validation concepts; the paper notes that visual pretraining may have included these concepts and does not assume their absence

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Results snapshot**：Table 1 in the paper reports a within-subject mean Top-1 of 58.65% ± 4.91 for Visual Blur, ahead of ATS at 34.92% and AlignVis at 34.73%. AlignVis reaches 45.17% under joint-subject training and ranks first among the 13 methods by mean joint Top-1. Strict leave-one-subject-out is much lower: Visual Blur 12.91%, ATS 10.49%, Brain-HIVE 10.21% and UBP 9.57%. These figures are the authors' reproductions or evaluations under the unified protocol

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Coverage note**：The results are the authors' evaluation of 13 systems in three access regimes, with three training seeds

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/html/2611.30061) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.30061

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Checksum**：953ef008ec82d1b3b89b9af638b140ce975cd7a1b24758c517e2853100f1043c

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**File size**：15081337

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.30061) [2](https://arxiv.org/pdf/2611.30061) (accessed 2026-11-25)

**Other documents**：Besides the PDF, the arXiv abstract page also lists an HTML full text (arxiv.org/html/2611.30061v1) and a TeX source file (arxiv.org/src/2611.30061).

Sources: [1](https://arxiv.org/abs/2611.30061) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 13 fields from the official release pages.
