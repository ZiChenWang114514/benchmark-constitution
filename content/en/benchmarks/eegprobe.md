# EEGProbe

A signal-grounded benchmark for whether general-purpose vision–language models can extract and reason from minimally processed, channel-wise EEG, with 620 questions across 13 subtasks in classification, cross-modal alignment and neurophysiological reasoning. Under a unified zero-shot protocol the paper evaluates 11 models; the strongest, GPT-5.6 Sol, reaches only 41.63% overall. A Hugging Face dataset page exists, while the paper also says evaluation resources will be made public upon publication.

## Basic information

**Short name**：EEGProbe

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Full name**：EEGProbe: Do Vision-Language Models Really Understand EEG? A Benchmark for Signal-Grounded EEG Signals Evaluation

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Version**：arXiv:2611.20779v1; 620 questions and 13 subtasks

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Paper version**：arXiv:2611.20779v1 (first submitted 2026-11-16)

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Release date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Tags**：electroencephalography; vision–language models; neurophysiological reasoning; cross-modal alignment

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. The Hugging Face dataset card had not finalized a dataset license as of 2026-11-19.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.20779

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://arxiv.org/html/2611.20779v1) [3](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Dataset**：https://huggingface.co/datasets/2122ZHU/EEGProbe

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Paper title**：EEGProbe: Do Vision-Language Models Really Understand EEG? A Benchmark for Signal-Grounded EEG Signals Evaluation

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：Kyushu University (Graduate School of Information Science and Electrical Engineering; Faculty of Arts and Science) and the Department of Civil Engineering, Sichuan University of Science and Engineering

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Partners**：The paper names no collaborating institutions or industry partners beyond the author affiliations. Its EEG data come from 15 publicly released or research-accessible datasets, and models are evaluated through interfaces such as the OpenAI API and OpenRouter.

Sources: [1](https://arxiv.org/html/2611.20779v1) [2](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

**Authors**：Haozhe Zhu, Dan Yuan, Chenghao Gu, Feike Xu, Yue Wen, Shin'ichi Konomi (6 authors; Haozhe Zhu and Dan Yuan are co-first authors; corresponding authors are Yue Wen and Shin'ichi Konomi)

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Maintainer**：The dataset page is owned by the Hugging Face account 2122ZHU. The citation in the dataset card gives the author as Anonymous, and neither arXiv page names a maintaining organization.

Sources: [1](https://huggingface.co/datasets/2122ZHU/EEGProbe) [2](https://arxiv.org/abs/2611.20779) (accessed 2026-12-15)

**Funders**：JSPS KAKENHI grants JP23H03507 and JP23K02469, and JST SPRING grant JPMJSP2136

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

## Design goals

**Capabilities tested**：Whether general-purpose vision–language models can extract information and reason from minimally processed, channel-wise EEG without task-specific feature engineering or EEG-specific adaptation, across classification, cross-modal alignment and neurophysiological reasoning.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper notes that most EEG systems are designed for a single task and that it remains unclear whether VLM capabilities extend to electrophysiological signals. EEGProbe emphasizes preserved temporal structure and limited benchmark-induced processing to reduce shortcut answers.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

## Construction

**Question sources**：620 EEG-centered questions in 13 subtasks and three capability categories: EEG signal classification, EEG cross-modal alignment and EEG neurophysiological reasoning. Items undergo signal-necessity testing and expert verification.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Author background**：The paper does not describe how questions were written or who wrote them, and says only that candidate instances came from the source datasets. Each remaining item was checked by two authors with EEG analysis experience, for answer accuracy and whether the EEG signal is actually needed. Reference answers for open-ended items were also written by authors with EEG analysis experience.

Sources: [1](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

**Review process**：The review has three steps. First, a signal-necessity test removes the EEG input and gives each question to ChatGPT, Qwen, Claude and Grok, and any item that one of them answers correctly is dropped; the number of dropped items is not reported. Second, two authors with EEG analysis experience check each remaining item for answer correctness and EEG necessity, and no inter-rater agreement is reported. Third, experts set the rubric weights for open-ended items and settle substantive disagreements among the LLM judges.

Sources: [1](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

**Quality control**：Temporal structure is preserved where possible and benchmark-induced processing is minimized. Signal-necessity testing is followed by expert review. Open-ended items are scored with a rubric against expert reference answers.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Decontamination**：The paper reports no check for pretraining-data contamination and no deduplication step. The leakage controls it describes are the signal-necessity test, expert verification, and benchmark-trial-disjoint splits used in its diagnostic analyses.

Sources: [1](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

## Data format

**Size**：620 questions, 13 subtasks and three capability categories.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Question types**：Closed- and open-ended EEG-grounded questions covering classification, alignment and reasoning

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Modalities**：Channel-wise EEG signals (as visual or time-series inputs) and text questions

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Languages**：English (the dataset card is tagged language:en)

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Difficulty**：Multiple-choice items have four options, so chance level is 25%. Response types break down as 40.3% class-label, 32.3% candidate matching, 14.0% open-ended and 13.4% closed-form. EEG windows range from under one second to about 30 seconds. The strongest model, GPT-5.6 Sol, scores 41.63% overall, the mean across the 11 models is 33.88%, and no model exceeds 50%.

Sources: [1](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

**Public and hidden split**：The paper uses a unified zero-shot protocol. A Hugging Face dataset page is public, but on 2026-11-19 the dataset API listed only README.md and.gitattributes, so it is unverified whether the full evaluation files have been uploaded. The paper’s data-availability statement says resources will be made public upon publication.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

## Evaluation

**Metrics**：Overall score under the unified protocol, plus subtask or category scores. Open-ended items use component rubric scores.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Scoring**：Eleven open- and closed-source VLMs are evaluated zero-shot under a shared protocol. Open-ended answers are judged with a rubric against expert references.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Prompt settings**：The evaluation is zero-shot, and instances, prompts, options and scoring were frozen before evaluation. EEG is given as multichannel time series, rounded and serialized as structured numerical text, with no images. The paper does not report prompt templates, system prompts or decoding parameters, and optional reasoning or thinking modes were disabled. Multiple-choice answers use the final valid option, while ambiguous or contradictory answers and requests with no valid response after retries count as incorrect.

Sources: [1](https://arxiv.org/html/2611.20779) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://arxiv.org/html/2611.20779v1) [3](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Comparability note**：Open-weight models ran on RunPod GPUs with vLLM, other models were accessed through the OpenAI API and OpenRouter, and model identifiers were fixed in advance. A model that cannot take a fixed instance in its native context is left out rather than fed modified data. BRI and FBA rubric scores are marked provisional until experts verify them. Table 3 has footnotes on the mixed input set for Qwen on BRI and on final-label parsing for MiniMax on DQA.

Sources: [1](https://arxiv.org/html/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://arxiv.org/html/2611.20779v1) [3](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Latest data version**：Hugging Face dataset 2122ZHU/EEGProbe; the API recorded lastModified 2026-10-07. The file list observed on the access date is incomplete.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Paper revisions**：Only arXiv v1 is available; the first submission date is 2026-11-16.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Saturation**：Not saturated. The strongest model, GPT-5.6 Sol, reaches only 41.63% overall, and the paper highlights cross-modal alignment as a major bottleneck, including near-chance behavior.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Contamination and disputes**：This benchmark is distinct from the existing eeg-bench resource. The paper reports weak use of fine-grained EEG evidence and neurophysiological interpretation. Inference-time neurophysiological guidance can change predictions, but that does not establish reliable EEG understanding. The dataset license is not finalized on the card.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Results snapshot**：All author-run on 11 representative open- and closed-source VLMs. The strongest model, GPT-5.6 Sol, scores 41.63% overall. Cross-modal EEG alignment is described as a major bottleneck. The paper also analyzes how temporal, spectral, spatial and physiological structure relates to successes and failures.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Coverage note**：Scale and the headline score come from the abstract and conclusion; subtask names come from the methods overview. Full per-subtask tables are not copied into this snapshot.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

## Contact

**Public email**：zhu.haozhe.305@s.kyushu-u.ac.jp、yuan.dan.718@s.kyushu-u.ac.jp、gu.chenghao.564@s.kyushu-u.ac.jp、xu.feike.383@s.kyushu-u.ac.jp、wenyue@suse.edu.cn、konomi.shinichi.848@m.kyushu-u.ac.jp

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Code discussion**：Neither the paper nor the dataset card gives a code repository, so there is no GitHub Issues channel. The dataset page has a Hugging Face community discussion area.

Sources: [1](https://huggingface.co/datasets/2122ZHU/EEGProbe) [2](https://arxiv.org/html/2611.20779v1) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://huggingface.co/datasets/2122ZHU/EEGProbe) [2](https://arxiv.org/abs/2611.20779) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.20779

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Checksum**：9b0ea029bbd995f9e49004fa6467272d478be969e137fbfaccd047581491a814

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**File size**：8275861

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-11-19)

**Other documents**：Besides the PDF, arXiv offers an experimental HTML version and a TeX source package. The table of contents lists Appendix A, titled Examples of Open-Ended Reference Answers and Scoring Rubrics. The dataset card currently lists no data files.

Sources: [1](https://arxiv.org/abs/2611.20779) [2](https://arxiv.org/html/2611.20779v1) [3](https://huggingface.co/datasets/2122ZHU/EEGProbe) (accessed 2026-12-15)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 18 fields from the official release pages.
