# ENC-QA

A diagnostic benchmark for electronic navigational chart understanding, with 77,312 questions from 6,612 NOAA charts and an 8,227-question progressive subset. Ten open-weight vision-language models have near-zero accuracy on fine-grained symbol recognition, and the highest change-criticality accuracy is 62.7%; supplying both perceptual and spatial evidence raises criticality accuracy by 23.5 percentage points.

## Basic information

**Short name**：ENC-QA

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Full name**：ENC-QA: A Diagnostic Benchmark for Vision-Language Models on Electronic Navigational Charts

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Version**：arXiv:2611.27858v1; 77,312 questions from 6,612 NOAA electronic navigational charts

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Paper version**：arXiv:2611.27858v1（2026-11-20）

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Release date**：2026-11-20

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Tags**：Electronic navigational chart understanding; Spatial reasoning; Navigational change criticality

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under CC BY 4.0; the data and code licenses are not stated

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.27858

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) [3](https://api.github.com/search/repositories?q=ENC-QA+navigational+charts) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) [3](https://huggingface.co/api/datasets?search=ENC-QA) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Paper title**：ENC-QA: A Diagnostic Benchmark for Vision-Language Models on Electronic Navigational Charts

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：University of Minnesota Twin Cities and Oak Ridge National Laboratory

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Partners**：The paper gives no separate list of partner institutions. The authors are affiliated with the University of Minnesota Twin Cities and Oak Ridge National Laboratory, and computing resources came from the Neural Signals and Computations lab through access to its server.

Sources: [1](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Authors**：Jiyoon Pyo、Jacob Arndt、Yao-Yi Chiang、Dalton Lunga

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Funders**：The manuscript was authored by UT-Battelle, LLC under U.S. Department of Energy contract DE-AC05-00OR22725. The authors also thank a laboratory that provided access to a computational server funded in part by NSF CAREER Award 2340338 (PI Dr. Adam Charles) and NIH NIBIB award R01EB037653

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Tests whether vision-language models can recognize fine-grained nautical features on electronic navigational charts, reason about their spatial relations, and use perceptual and spatial evidence to judge the navigational significance of chart updates, across ENC perception, spatial reasoning, joint perception and spatial reasoning, and application

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper argues that although vision-language models offer a promising approach to nautical-chart interpretation, systematic evaluation of fine-grained feature recognition, chart-based spatial reasoning, and the use of navigational knowledge to assess chart updates remains limited

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Construction

**Question sources**：The 77,312 questions are derived from 6,612 NOAA electronic navigational charts. Of these, 8,227 form a progressive subset that decomposes selected chart-change cases into linked questions from change detection to criticality assessment

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Author background**：The authors are at the University of Minnesota Twin Cities and Oak Ridge National Laboratory

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Review process**：On 8,646 change-criticality cases requiring expert review, initial and senior reviewers agreed on 8,118 cases (93.9%), with Cohen's κ = 0.862. On 99 model responses requiring semantic judgement, two human annotators agreed on 93 (κ = 0.840), and the judge model agreed with the human consensus on 87 of those 93 (93.5%, κ = 0.827)

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Quality control**：Discrete textual answers are scored by normalized exact match; numerical distance questions are counted correct when relative error is within 10%. Free-form answers that cannot be matched deterministically are judged by a model judge and checked against human consensus

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Decontamination**：The paper does not describe a separate decontamination procedure against model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Data format

**Size**：77,312 questions derived from 6,612 electronic navigational charts; 8,227 of them form the progressive subset

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Question types**：Subtasks under four capability categories, including isolated and in-context symbol recognition, symbol–text association, topological, metric and directional spatial reasoning, path-based and feature-relation joint questions, and application questions on travel direction, travel permission and change criticality

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Modalities**：Chart raster images and English question-answer text

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Difficulty**：Accuracy is near zero on isolated and in-context symbol recognition; change-criticality accuracy remains close to the 50% random-guess baseline for most models

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Public and hidden split**：The paper does not give a release URL for the data or code

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Evaluation

**Metrics**：Accuracy by category and subtask; numerical items use mean absolute percentage error and count a prediction correct within 10% relative error; change criticality is also reported as percentage-point gains under controlled evidence conditions

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Scoring**：Answers are first extracted from designated answer tags and then matched. Responses that need semantic judgement are scored by GPT-5.6 Sol. Zero-shot evaluation uses temperature 0, disabled sampling, standardized answer-format instructions and a common maximum output length

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Prompt settings**：Ten open-weight vision-language models are evaluated from fixed checkpoints, choosing variants with about 30 billion total parameters when available, or the largest available variant, all in a zero-shot setting

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.27858v1) [2](https://api.github.com/search/repositories?q=ENC-QA+navigational+charts) (accessed 2026-12-15)

**Comparability note**：No single model consistently leads every subtask. Category-level averages can hide near-zero fine-grained failures on symbol recognition. Even when both perceptual and spatial evidence are supplied, change-criticality accuracy reaches only 81.0%

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) [3](https://api.github.com/search/repositories?q=ENC-QA+navigational+charts) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-20

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Saturation**：Not saturated: isolated symbol-recognition accuracy is near zero, and the highest change-criticality accuracy is only 62.7%, with most models near the 50% chance level

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Contamination and disputes**：The paper does not discuss contamination of model pretraining corpora. The LLM usage statement names GPT-6, while the judge model is named GPT-5.6 Sol, and the paper does not explain how the two relate.

Sources: [1](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.27858v1) [2](https://huggingface.co/api/datasets?search=ENC-QA) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Results snapshot**：Table 1 in the paper reports zero-shot results for ten open-weight models. Symbol-recognition accuracy is near zero, for example 0.2% isolated-symbol accuracy for Qwen3.8-27B. The highest change-criticality accuracy is 62.7% for Ovis2.6-30B-A3B, with most models near the 50% chance baseline. The highest application-category average is 65.6% for LLaVA-OneVision-7B, and the highest spatial-reasoning average is 59.4% for Qwen3.8-27B. On the progressive subset, supplying both perceptual and spatial evidence raises change-criticality accuracy by 23.5 percentage points to 81.0%, while irrelevant evidence lowers it by 7.8 points. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Coverage note**：The results are the authors' zero-shot evaluation of 10 open-weight vision-language models

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

## Contact

**Public email**：Emails listed in the paper: py000005@umn.edu, yaoyi@umn.edu, arndtjw@ornl.gov, lungadd@ornl.gov

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.27858v1) [2](https://api.github.com/search/repositories?q=ENC-QA+navigational+charts) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.27858

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Checksum**：a706f64f482fd653e81215fd1f3045956b63ca731ed417b338e8011fa0355c85

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**File size**：5276045

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.27858) [2](https://arxiv.org/pdf/2611.27858) (accessed 2026-11-25)

**Other documents**：Footnote 3 of Appendix B.1 mentions a supplementary render_validation folder that contains the original US4FL1WK ENC vector data and its rendering at the evaluated scale. The paper does not say whether this folder is publicly released and describes no other supplementary files.

Sources: [1](https://arxiv.org/html/2611.27858v1) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 14 fields from the official release pages.
