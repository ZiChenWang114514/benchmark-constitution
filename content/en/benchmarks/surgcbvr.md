# SurgCBVR

A surgical content-based video-to-video retrieval benchmark of eight public datasets, with 76,489 clips and about 106 hours of video, in Scene and Workflow tiers. The authors report that a trained VideoMAE V2 head reaches 67.0% mean within-dataset short-clip mAP, while frozen features barely exceed the 30.5% duration-only baseline.

## Basic information

**Short name**：SurgCBVR

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Full name**：SurgCBVR: a multi-domain benchmark for content-based surgical video-to-video retrieval

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Version**：arXiv:2611.23347v1; 76,489 clips from 679 cases, about 106 hours, eight public datasets

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Paper version**：arXiv:2611.23347v1 (2026-11-17)

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Release date**：2026-11-17

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Tags**：Surgical video retrieval; Content-based retrieval; Surgical workflow; Surgical foundation models

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under CC-BY-4.0; the benchmark is built from eight public surgical datasets, and the authors say they redistribute processed clips and annotations under the original licences where permitted, for non-commercial research; the exact code and data licence texts are unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.23347

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Code**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Dataset**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Homepage**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Paper title**：SurgCBVR: A Multi-Domain Benchmark for Content-Based Surgical Video-to-Video Retrieval

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：Harvard Medical School, Stanford University and the University of Bern

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Partners**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Authors**：Mohammad Eslami, Mousa Moradi, Negin Ghamsarian, Nazlee Zebardast, Jennifer L Lindsey, Sophia Y. Wang, Lucia Sobrin, Rishi P Singh and Tobias Elze

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Maintainer**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Design goals

**Capabilities tested**：Whether models can retrieve clinically similar surgical video clips by content within the same procedure type: the Scene tier retrieves the same operative state (a phase, a training task or polyp histology) at three temporal granularities and three playback speeds; the Workflow tier retrieves and localises phase transitions and workflow deviations

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that surgical computer vision has concentrated on frame-level classification, detection or segmentation, that prior video-to-video retrieval work either did not release its data or focused on text-to-video retrieval, and that a reproducible multi-domain benchmark with standardised relevance, case-level splits and cross-dataset evaluation was lacking

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Construction

**Question sources**：Annotations for phases, steps and actions from eight public surgical datasets are turned into retrieval tasks, covering ophthalmic (cataract and minimally invasive glaucoma surgery), laparoscopic (cholecystectomy), robotic-assisted (prostatectomy and porcine-model training tasks) and colonoscopy, across six procedure types

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Author background**：The authors are at Harvard Medical School, Stanford University and the University of Bern; the paper lists the contact email moha_esla@meei.harvard.edu, which is line-broken in the PDF

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Review process**：Retrieval is restricted to the same procedure type and evaluated within datasets, across datasets and in pooled galleries; each tier is compared with a phase-classifier oracle and a duration-only baseline so that label and length shortcuts are measured rather than rewarded

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Quality control**：All clips share a fixed length and frame count; relevance is graded by surgical semantics; splits are at case level; cross-dataset evaluation uses only labels shared by both datasets, measuring robustness to a change of hospital, equipment and annotation team

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Decontamination**：Splits are at case level; in the cross-dataset setting, queries and galleries come from different source datasets. The paper does not describe decontamination of model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Data format

**Size**：76,489 clips from 679 cases, totalling about 106 hours; the Scene tier has 74,765 clips and 40 classes, and the Workflow tier has 1,724 transition clips

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Question types**：Video-to-video retrieval: Scene retrieves matching operative states across patients and sites, and Workflow retrieves and localises phase transitions

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Modalities**：Surgical video clips with phase or histology labels

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Languages**：English (annotations and paper)

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Difficulty**：The authors say frozen features barely exceed a timing-only baseline, and trained heads lose up to half their accuracy across datasets; colonoscopy histology remains close to chance (45.5%)

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Public and hidden split**：Train and test splits are at case level; the prostatectomy test split contains three patients, and the authors treat those results as indicative

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Evaluation

**Metrics**：Mean average precision (mAP), together with R@1, R@5, R@10, P@10 and nDCG@10; nDCG@10 uses graded gains (2 for the same phase, 1 for a neighbour)

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Scoring**：Metrics are computed within datasets, across datasets and in pooled galleries; the main Scene table reports mAP on short clips with within-dataset galleries, per procedure and averaged over six procedures

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Prompt settings**：Not a language-model prompting setup; the evaluation covers frozen generic and surgical encoders, video retrieval methods, and contrastive retrieval heads trained on SurgCBVR

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Official scripts**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Comparability note**：Code and data links in the paper are placeholders (github:xx, huggingface:xx), and no resolvable official release URL was found at the time of access; the authors call colonoscopy and prostatectomy pilot procedures; SurgVU is close to saturation once a head is trained

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Current status

**Checked on**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-17

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Saturation**：Not saturated: frozen features barely exceed a duration-only baseline; a trained VideoMAE V2 head reaches 67.0% mean Scene mAP within datasets on short clips, but cross-dataset transfer and colonoscopy histology remain far from an upper bound

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Contamination and disputes**：The authors emphasise that the benchmark evaluates operative-state and workflow retrieval, not incident retrieval, and excludes cross-procedure retrieval; fixed-length clips couple temporal context and playback speed at longer granularities

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Related benchmarks**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Official board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Results snapshot**：Reported in the paper (within-dataset Scene short-clip mAP, averaged over six procedures): after training a supervised contrastive head, VideoMAE V2 scores 67.0%, V-JEPA 2 66.5% and DINOv2 61.6%; among frozen encoders, PeskaVLP scores 41.1% and ViSiL 37.9%, against a duration-only baseline of 30.5% and chance of 23.0%. On Workflow, frozen ViSiL is the best frozen method at 19.1% and 45.7% in the two reported columns. On colonoscopy histology, no method is reliably above chance (45.5%). Results are author-reported

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Coverage note**：All results are the authors’ own runs, covering six generic or surgical encoders, two video retrieval methods, contrastive heads trained on this benchmark, and a classifier-oracle baseline

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Contact

**Public email**：Contact email listed in the paper: moha_esla@meei.harvard.edu (the address is line-broken in the PDF)

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Code discussion**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Privacy policy**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.23347

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Checksum**：88b5b3e0a350af63d240eb254cfbade2767afa829b8a5398395845b6e829f868

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**File size**：19007559

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2611.23347) [2](https://arxiv.org/pdf/2611.23347) (accessed 2026-11-22)

## Changelog

2026-11-22: Initial filing.
