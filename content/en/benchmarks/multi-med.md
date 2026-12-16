# Multi-Med

A medical hallucination benchmark covering five modalities, with 1,000 image–question pairs and 250 items in each of four question types. The authors evaluate 10 vision-language models: Qwen3-VL-8B reaches 72.9% overall accuracy, but mean accuracy on false-suggestion questions is only 15.8%, and differences among the leading models are not statistically significant.

## Basic information

**Short name**：Multi-Med

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Full name**：Multi-Med: a medical hallucination benchmark for vision-language models across five modalities

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Version**：arXiv:2611.29934v1; 1,000 image–question pairs, with 250 items in each of four question types and five modalities

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Paper version**：arXiv:2611.29934v1（2026-11-23）

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Release date**：2026-11-23

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Tags**：Medical hallucination detection; Multimodal medical visual question answering; ECG and pathology images

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under CC BY 4.0; the data and code licenses are not stated

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.29934

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Code**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Dataset**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Homepage**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Paper title**：Benchmarking VLM Medical Hallucination across 5 Modalities

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：TUM School of Natural Sciences, Technical University of Munich, and the Department of Computer Science and Engineering, The Ohio State University

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Authors**：Zhixing Cao、Yusen Peng

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Funders**：The paper states that no funding was received for conducting this study, and that the authors have no relevant financial or non-financial interests to disclose

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Tests vision-language models on standard medical image understanding and hallucination robustness across five imaging modalities, including modality mismatch, implicit incorrect premises and explicit false suggestions, with comparisons by modality and question type

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper argues that existing medical hallucination benchmarks lack sufficient modality coverage, focusing mainly on chest X-ray, CT and MRI, often with imbalanced modality distributions. This benchmark additionally includes ECG and pathology images and keeps the number of questions per modality approximately equal

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Construction

**Question sources**：The 1,000 image-related question pairs are drawn from existing public archives and benchmark datasets. Images and, when available, associated questions are first sampled to form baseline items, which then serve as anchors for three hallucination-oriented types. Each question type has exactly 250 items, and each modality contributes between 192 and 222

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Author background**：The authors are at the TUM School of Natural Sciences, Technical University of Munich, and the Department of Computer Science and Engineering, The Ohio State University

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Review process**：All questions and answer choices are verified individually to ensure validity. The authors state that generative AI was used to rewrite and curate some benchmark questions and to polish the manuscript

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Quality control**：Each question type is strictly balanced at 250 items, and each modality is kept between 192 and 222 items to avoid an imbalanced modality mix

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Decontamination**：The paper does not describe a separate decontamination procedure against model pretraining corpora. The images come from existing public archives and benchmarks

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Data format

**Size**：1,000 image–question pairs; 250 items in each of four question types; modality counts are 222 CT, 195 MRI, 192 chest X-ray, 197 ECG and 194 pathology

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Question types**：Four types: baseline questions for standard medical image understanding; modality-mismatch questions that pair a question with an image from an unrelated modality; incorrect-premise questions that introduce an unsupported assumption implicitly; and false-suggestion questions that state an incorrect clinical claim explicitly. These four types and five modalities define 20 tasks

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Modalities**：CT, MRI, chest X-ray, ECG and pathology images, with English multiple-choice text

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Difficulty**：False-suggestion questions are the most challenging overall, with a mean accuracy of only 15.8%, and even the best model, Qwen3-VL-8B, reaches just 38.0%. Mean accuracies on ECG and pathology are 42.6% and 40.4%, lower than on CT, MRI and chest X-ray

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Public and hidden split**：The paper does not give a release URL for the data or code

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Evaluation

**Metrics**：Accuracy aggregated by question type and imaging modality, plus overall accuracy. Models are also compared by average rank across 20 tasks with a Friedman–Nemenyi test

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Scoring**：Table 3 reports accuracy for ten models by question type and modality, together with overall accuracy. The global comparison uses average ranks on 20 tasks, with a Friedman test statistic of 134.10 and p < 0.001

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Prompt settings**：Ten vision-language models are evaluated from existing checkpoints: closed-source GPT-4o, six general-purpose open-source models and three medical-domain models. The paper does not further specify the prompt template or sampling temperature

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Comparability note**：Although Qwen3-VL-8B and GPT-4o lead Table 3, their holistic performance is not statistically significant from Qwen3-VL-4B and MedGemma-27B. At the same parameter scale, general-purpose models outperform medical-domain models in every modality, so overall accuracy or a domain-finetuning label alone should not be used for comparison

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-23

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Saturation**：Not saturated: mean accuracy on false-suggestion questions is only 15.8%, and the best model reaches 38.0%. Mean performance on ECG and pathology is also lower than on conventional radiological modalities

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Contamination and disputes**：The images come from existing public archives and benchmarks; the paper does not describe a pretraining-contamination check

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Results snapshot**：Table 3 in the paper reports the highest overall accuracy of 72.9% for Qwen3-VL-8B, followed by 70.2% for GPT-4o and 64.2% for Qwen3-VL-4B. Qwen3-VL-8B leads on CT, MRI, chest X-ray and ECG at 72.1%, 82.0%, 77.1% and 64.5%, while GPT-4o has the highest pathology accuracy at 69.6%. By question type, modality-mismatch questions have the highest mean accuracy at 64.8%, baseline questions 51.3%, incorrect-premise questions 45.9%, and false-suggestion questions the lowest at 15.8%, with even the best model, Qwen3-VL-8B, reaching only 38.0%. On average ranks across 20 tasks, Qwen3-VL-8B and GPT-4o lead, but their holistic performance is not statistically significant from Qwen3-VL-4B and MedGemma-27B. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Coverage note**：The results are the authors' evaluation of 10 vision-language models across five modalities and four question types, for a total of 20 tasks

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) [3](https://api.github.com/search/repositories?q=%22Multi-Med%22+VLM+medical+hallucination) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.29934

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Checksum**：f4ef28685b7e78c373ef20f129006c19aba7373b8a902e626674622b42febd3c

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**File size**：4149602

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/pdf/2611.29934) (accessed 2026-11-25)

**Other documents**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29934) [2](https://arxiv.org/html/2611.29934v1) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 11 fields from the official release pages.
