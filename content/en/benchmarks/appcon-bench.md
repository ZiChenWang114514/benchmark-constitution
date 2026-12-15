# AppCon-Bench

A benchmark of material appearance constancy in vision-language models, with five tasks, 3,000 trials and 21,000 human responses from 420 participants. The authors report human accuracy of 0.802 on T1 against 0.770 for the best model, Qwen3.8-27B, and find that humans still significantly outperform the evaluated models on the matching tasks.

## Basic information

**Short name**：AppCon-Bench

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Full name**：AppCon-Bench: Perception and Misperception of Material Appearance in Vision-Language Models

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Version**：arXiv:2611.27453v1; five tasks and 3,000 trials

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Paper version**：arXiv:2611.27453v1（2026-11-20）

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Release date**：2026-11-20

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Section**：Materials

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Tags**：Material appearance constancy; Vision-language model perception; Geometry and illumination changes

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license; the data and code licenses are not stated

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.27453

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Paper title**：AppCon-Bench: Perception and Misperception of Material Appearance in Vision-Language Models

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：University of Zaragoza – I3A

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Authors**：Santiago Jimenez-Navarro、Ana Serrano、Belen Masia

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Funders**：European Union ERC grant 101220555 (PROXIE); a Gobierno de Aragón predoctoral grant EMC/590/2025 to Santiago Jimenez-Navarro; and grant PID2022-141539NB-I00 funded by MICIU/AEI/10.13039/501100011033 and by ERDF, EU

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Tests whether vision-language models can keep material identity judgements stable under changes in geometry or illumination, and compares their successes, failures and systematic misperceptions with those of human observers, across reference matching with and without context, multi-candidate selection with variable answer cardinality, and pairwise comparisons of material identity and perceived attributes

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper notes that prior work has probed vision-language models on color, size and shape constancy, but that constancy for material appearance attributes such as gloss and metallicness, and its alignment with human judgements, remains less systematically evaluated

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Construction

**Question sources**：Stimuli are realistic renderings of single objects with varied materials, shapes and illuminations. The five tasks comprise 3,000 trials and 21,000 human responses from 420 participants, 84 per task

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Author background**：The authors are at the University of Zaragoza I3A

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Review process**：A human baseline is collected from 420 participants. Differences in accuracy between each model and humans are tested with McNemar's test and are significant except where marked. Agreement with humans is also reported as Cohen's κ and as setup-level Spearman and Kendall correlations

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Quality control**：T4 reports a sample-level F1 score and a candidate-level Matthews correlation coefficient. In T5 only the first question has an objective ground truth; the later questions are purely perceptual and have no objective ground-truth answers

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Decontamination**：The paper does not describe a separate decontamination procedure against model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Data format

**Size**：Five tasks with 3,000 trials, 21,000 human responses and 420 participants (84 per task)

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Question types**：T1 is reference matching; T2 is two-alternative forced choice with added context; T3 is three-alternative forced choice with added context; T4 uses multiple candidates and variable answer cardinality; T5 is pairwise comparison without a reference, including material identity and perceived-attribute questions

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Modalities**：Images and English question text

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Difficulty**：The paper ranks T1 setups into ten difficulty deciles by human accuracy and also reports performance on each agent's hardest 20% of trials

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Public and hidden split**：The paper does not describe a public and hidden split and does not give a data-release URL

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Evaluation

**Metrics**：Accuracy and Cohen's κ with humans for T1, T2, T3 and T5 question 1; F1, Matthews correlation and setup-difficulty correlations with humans for T4; some analyses use chance-corrected accuracy

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Scoring**：Accuracy is the proportion of correct responses; T4 computes a sample-level F1 score and a candidate-level Matthews correlation coefficient across six candidate options

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Prompt settings**：Section 3.3 states that each trial was evaluated seven times per model with different random seeds, to assess response variability. Model configurations and inference details are given in the supplementary material.

Sources: [1](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Comparability note**：Humans significantly outperform models on the matching tasks; similar overall accuracy does not imply the same sensitivity to geometry and illumination changes; the later T5 questions have no objective ground truth

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-20

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Saturation**：Not saturated: humans still significantly outperform the evaluated vision-language models on the matching tasks, for example 0.802 versus 0.770 for the best model, Qwen3.8-27B, on T1

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Contamination and disputes**：The paper does not discuss whether the materials and illumination maps it uses could overlap with VLM training data. The Discussion lists these limitations: the benchmark relies on controlled renderings and does not capture the full diversity of real-world objects, and the synthetic geometries may partly explain the larger human and VLM differences under geometry changes. Section 3.1 also notes that controlled changes to material parameters do not necessarily produce perceptually linear changes in appearance.

Sources: [1](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Results snapshot**：Table 1 in the paper reports human accuracy of 0.802, 0.773, 0.637 and 0.633 on T1–T3 and T5 question 1, with an F1 of 0.476 on T4. The best-performing vision-language model named by the authors, Qwen3.8-27B, scores 0.770, 0.745, 0.595 and 0.683 on those tasks, with an F1 of 0.443 on T4. Humans significantly outperform models on the T1–T4 matching tasks; on T5 question 1 some larger models match or exceed humans. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Coverage note**：The results are the authors' evaluation of human observers and the tested vision-language models

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

## Contact

**Public email**：Emails listed in the paper: s.jimenez@unizar.es, anase@unizar.es, bmasia@unizar.es

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.27453

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Checksum**：63d12eb63d8203cf656e54326213e4b28d70ddd3bc84402a634a24f34e8d759d

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**File size**：46232680

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.27453) [2](https://arxiv.org/pdf/2611.27453) (accessed 2026-11-25)

**Other documents**：The paper refers to supplementary material, which contains the model configurations and inference details. The paper gives neither a name nor a download address for it.

Sources: [1](https://arxiv.org/html/2611.27453) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 15 fields from the official release pages.
