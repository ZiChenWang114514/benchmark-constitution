# CaseScope

A case-level pathology benchmark for multimodal LLMs: 436 teaching and 800 atlas cases, each with several H&E fields of one lesion, six tasks and 4,679 items scored by circular evaluation over ten option rotations. The paper reports the best proprietary model correct under all rotations on 61.7% of teaching cases.

## Basic information

**Short name**：CaseScope

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Full name**：CaseScope: A Multi-Field Benchmark for Case-Level Pathology Diagnosis with Multimodal LLMs

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Version**：arXiv:2611.15325v1; six tasks with 4,679 items

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Paper version**：arXiv:2611.15325v1 (first submitted 2026-11-11)

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Release date**：2026-11-11

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Tags**：pathology; multimodal LLMs; case-level diagnosis; histology images

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. The official code repository declares the MIT License.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.15325

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Code**：https://github.com/Wenchuan-Zhang/CaseScope

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Dataset**：The data is hosted on Hugging Face at https://huggingface.co/datasets/WenchuanZhang/CaseScope. It is a gated dataset, so users must accept its conditions before accessing the files. The GitHub README gives the download command huggingface-cli download WenchuanZhang/CaseScope --repo-type dataset.

Sources: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (accessed 2026-12-15)

**Paper title**：CaseScope: A Multi-Field Benchmark for Case-Level Pathology Diagnosis with Multimodal LLMs

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Department of Pathology and Institute of Clinical Pathology, West China Hospital, Sichuan University

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Partners**：College of Computer Science, Sichuan University; Department of Pathology, Shengjing Hospital of China Medical University; Department of Pathology, Renmin Hospital of Wuhan University

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Authors**：Wenchuan Zhang, Chengyang Zhang, Fengling Li, Ting Yin, Chen Shu, Jie Chen, Shuwan Zhang, Xiaoyan Wu, Zhang Zhang, Yuhao Yi, Jiancheng Lv, Hong Bu (12 authors)

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/html/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Mirrors how pathologists integrate several fields of one lesion, from low to high power, into a case-level diagnosis, separating diagnosis, triage, grading, verification of morphological findings and finding location.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that pathology VQA mostly asks about single images, cross-scale benchmarks show two or three nested regions of one TCGA slide with LLM-generated questions, and general multi-image benchmarks probe generic cross-image relations rather than expert evidence integration.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

## Construction

**Question sources**：CaseScope-Teaching comes from a residency teaching library after de-duplication (3,291 raw image files but only 2,586 distinct) and removal of non-H&E images; CaseScope-Atlas comes from 88 published atlases.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Author background**：The authors are affiliated with the Department of Pathology and Institute of Clinical Pathology, West China Hospital, Sichuan University; the College of Computer Science, Sichuan University; the Department of Pathology, Shengjing Hospital of China Medical University; and the Department of Pathology, Renmin Hospital of Wuhan University. The paper states that four pathologists independently collected fields from the same whole-slide image (Section 3.1). The paper does not state the clinical seniority or individual qualifications of these people. Wenchuan Zhang, Chengyang Zhang and Fengling Li are marked as equal contributors, and Yuhao Yi is the corresponding author.

Sources: [1](https://arxiv.org/html/2611.15325) (accessed 2026-12-15)

**Review process**：Teaching-set labels were first pre-reviewed by a multimodal LLM, which flagged 64 cases and 7 items, and a pathologist re-examined each flagged case and item (Section 3.4); a pathologist also checked the field order of every case and corrected 76 field orders, or 17% (Section 3.2). Atlas labels were mapped by two LLMs that had to agree, and a pathologist then verified them (Section 3.6); the R1 finding-verification statements were generated by an LLM and reviewed by a pathologist (Section 4). On 297 responses, the A1 judge's exact agreement with blinded grades of 2, 1 and 0 was 80.5%, with a quadratic-weighted κ of 0.76 (Section 4). The paper does not name the reviewers.

Sources: [1](https://arxiv.org/html/2611.15325) (accessed 2026-12-15)

**Quality control**：Cases re-filed under several organ systems and names were merged by shared pictures, keeping cases with at least two H&E fields; entities that occur at several sites get a site-agnostic label and no site hint.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Decontamination**：The authors searched 228,899 public pathology images for near-duplicates of every field from both sources and found none; the paper notes that whole-image search can miss crops.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

## Data format

**Size**：CaseScope-Teaching: 436 cases, 2,448 H&E fields (median five per case), 390 entities, 18 organ systems. CaseScope-Atlas: 800 cases, 2,664 fields (median three), 453 entities without a teaching case. Six tasks with 4,679 items

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Question types**：Ten-way diagnosis, triage, grading, true or false finding statements and finding location

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Modalities**：H&E histopathology images and text

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Languages**：Each entity records both an English name and a Chinese name (Section 3.3). The code provides both English and Chinese prompt templates. The paper itself is written in English.

Sources: [1](https://arxiv.org/html/2611.15325) [2](https://raw.githubusercontent.com/Wenchuan-Zhang/CaseScope/main/casescope/prompts.py) (accessed 2026-12-15)

**Difficulty**：The paper states that the fields chosen for teaching cases and atlas figures are used to show entities, which makes them easier than finding a lesion on an unselected slide (Section 6), so the benchmark measures textbook-level ability.

Sources: [1](https://arxiv.org/html/2611.15325) (accessed 2026-12-15)

**Public and hidden split**：The paper reports only test items and describes no training or validation split (Table S2). The contamination row of Table S2 states that teaching images are private and atlas figures are published. The Hugging Face dataset card describes gated access and lists JPEG field files for both the teaching and atlas sets, but it describes no train, test, validation or hidden split, and neither the paper nor the README mentions a held-out hidden test set.

Sources: [1](https://arxiv.org/html/2611.15325) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

## Evaluation

**Metrics**：Single-pass accuracy, circular accuracy (correct under all ten option rotations), finding-verification accuracy and image gain; case-level bootstrap intervals

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Scoring**：Circular evaluation over ten option rotations; finding-verification truth follows labels (Teaching) or captions (Atlas).

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Prompt settings**：Each item is submitted as one user turn with no system prompt. In the English template, each of several images gets an “Image i:” label, preceded by a sentence stating that the H&E-stained images are fields from the same lesion of one case (the teaching-set sentence also notes that fields are ordered from low to high magnification), and the options are introduced by an “Options:” header, with each line in the form option key followed by option text. For A1, the model returns a diagnosis, two differential diagnoses and a confidence level in JSON (Section 4); open models use vLLM with greedy decoding and a limit of 1,024 new tokens, or 4,096 for reasoning models (Section 5.1). The generation settings for proprietary models are not given in the main text.

Sources: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://raw.githubusercontent.com/Wenchuan-Zhang/CaseScope/main/casescope/prompts.py) [3](https://arxiv.org/html/2611.15325) (accessed 2026-12-15)

**Official scripts**：The official repository provides three evaluation entry points: casescope/infer.py runs the model, judge.py handles answer extraction and A1 judging, and score.py computes the metrics; it also includes backends.py, prompts.py, parsing.py and data.py. The README gives the matching run commands and specifies Python 3.9 or later, and a model served through an OpenAI-compatible chat interface can be connected with --backend openai. The code is released under the MIT License.

Sources: [1](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

**Comparability note**：Open models and reasoning models have different limits on generated length (Section 5.1). Answers that cannot be parsed are passed to a judge LLM, and answers that cannot be mapped to an option count as wrong (Section 5.1). The two models marked with a dagger in the results table are single-image models that receive a numbered mosaic of the fields. Under circular evaluation, an item counts as correct only if it is answered correctly under every option rotation (Section 4).

Sources: [1](https://arxiv.org/html/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope/releases) [3](https://arxiv.org/abs/2611.15325) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-11 11:04:30 UTC.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Saturation**：Not saturated: the best open and proprietary models are correct under all ten rotations on only 17.9% and 61.7% of teaching cases.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Contamination and disputes**：The limitations note that teaching and atlas fields were chosen to illustrate an entity and are easier than unselected slides, so the benchmark measures textbook-level diagnosis; fields come in a fixed order, so field selection is untested; only H&E and site are given. Wrong answers favour the classic look-alike.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Results snapshot**：Author-run, 28 open and 4 proprietary models (Claude Sonnet 5.5, Claude Haiku 5.5, GPT-5.6-sol, GPT-5.6-luna). On Teaching, single-pass ten-way accuracy reaches at most 50.6% for open and 78.3% for proprietary models. In finding verification, open models score a median 62.0% (best 81.5%, chance 50%) with a median 3.4-point image gain; proprietary models score 83.2% to 93.2% with gains of 10.2 to 19.5 points. Keeping only the highest-power field changes open-model circular accuracy by -7.1 to +2.1 points, while removing the one-line specimen site lowers it by up to 9.4.

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Coverage note**：The main results table in the README and dataset card lists 21 models in four groups, proprietary, general open, medical and pathology, of which 17 are open models and 4 are proprietary. The abstract reports evaluating 28 open models and 4 proprietary models, while the table includes fewer than the 28 open models. The table has a grading task (C) column for the teaching set but no finding-location (G1) column, and a G1 column for the atlas set but no C column. The numbers in the table are the authors' own evaluations.

Sources: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [3](https://arxiv.org/abs/2611.15325) (accessed 2026-12-15)

## Contact

**Public email**：Emails listed in the paper: zhangwenchuan@stu.scu.edu.cn, yuhaoyi@scu.edu.cn (corresponding author Yuhao Yi)

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Code discussion**：Issues page of the official code repository: https://github.com/Wenchuan-Zhang/CaseScope/issues

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.15325

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Checksum**：25e241eab8f018564a5af38003091f17bc56193366468d1a67b614595794143a

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**File size**：13156148

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (accessed 2026-11-16)

**Other documents**：Besides the PDF, the arXiv page offers an experimental HTML version and the TeX source, and the DOI is 10.48550/arXiv.2611.15325, pending registration. The appendix after the main text includes the prompts (S6), the reader study and label quality control (S9), and inference details (S10).

Sources: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/html/2611.15325) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 19 fields from the official release pages.
