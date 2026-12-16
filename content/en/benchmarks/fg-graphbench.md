# FG-GraphBench

FG-GraphBench tests whether multimodal models understand fine-grained objects and relations through question answering, captioning and description, including 43,384 FG-QA items. In the authors' runs, the companion method FiGRA reaches 59.59% overall question-answering accuracy; no verifiable official data or code link was found.

## Basic information

**Short name**：FG-GraphBench

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Full name**：FG-GraphBench: a fine-grained multimodal scene-graph benchmark for visual understanding

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Version**：arXiv:2611.25408v1; three tasks, FG-QA, FG-Caption and FG-Description, with a companion method FiGRA

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Paper version**：arXiv:2611.25408v1（2026-11-19）

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Release date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Tags**：Fine-grained visual understanding; Multimodal scene graphs; Visual question answering and description

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under the arXiv non-exclusive distribution license; no code or data license is stated in the paper, and no resolvable official repository was found

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.25408

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://github.com/search?q=FiGRA&type=repositories) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://huggingface.co/papers/2611.25408) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Paper title**：FG-GraphBench: Benchmarking and Enhancing Fine-Grained Visual Understanding with Multimodal Scene Graphs

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：the Department of Computer Science at Beijing Institute of Technology and the School of Airspace Science and Engineering at Shandong University

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Partners**：Per the author affiliations: the Department of Computer Science at Beijing Institute of Technology and the School of Airspace Science and Engineering at Shandong University

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Authors**：Sicheng Liu, Xunkai Li, Ziyu Han, Xingnan Zhang, Ru Zhang and Rong-Hua Li; corresponding author Rong-Hua Li

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether multimodal large language models can recognise fine-grained visual entities and understand their relationships, tested through fine-grained visual question answering, image captioning and image description, and whether those abilities improve when fine-grained multimodal scene graphs are introduced

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing scene-graph benchmarks do not adequately cover fine-grained entities and their relationships, and that existing methods for fine-grained visual understanding have yet to use such graph-structured information effectively in multimodal large language models

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Construction

**Question sources**：The three tasks are built on existing scene-graph sources: FG-QA from GQA, excluding images that overlap with MS COCO Captions, FG-Caption from COCO, and FG-Description from Action Genome. Construction has two stages: vocabulary-based grounding and two rounds of vision-language-model discovery expand the entity set and filter unreliable items, then holistic visual relations are predicted and dependency relations are built with a dependency candidate tree. Relative to the original graphs, node counts rise to 155,373, 491,677 and 1,244,016 for FG-Description, FG-Caption and FG-QA, and edge counts to 336,586, 1,421,056 and 3,523,486

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Author background**：The authors are from the Department of Computer Science at Beijing Institute of Technology and the School of Airspace Science and Engineering at Shandong University

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Review process**：Human annotators inspect newly introduced nodes and edges against the original images and masks. The quality check covers 100 FG-QA samples, 74 FG-Description samples and 100 FG-Caption samples, split into simple and high-risk groups by how much the graph was expanded relative to the original

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Quality control**：Human inspection reports entity accuracy of 88.0% to 90.4% and relation accuracy of 83.4% to 86.0% for newly added elements; fine-grained entity and relation accuracies are slightly lower, at 85.1% to 86.0% and 79.8% to 82.2%. FG-QA has four question types: 24,824 queryRel, 6,977 verifyRel, 6,974 existRel and 4,609 chooseRel items, 43,384 in total, of which 55.19% are three-hop

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Decontamination**：GQA images that overlap with MS COCO Captions are excluded when building FG-QA; the paper does not report decontamination against model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Data format

**Size**：FG-QA has 43,384 questions; expanded node counts are 155,373 for FG-Description, 491,677 for FG-Caption and 1,244,016 for FG-QA, with 336,586, 1,421,056 and 3,523,486 edges. Each dataset is split 6:2:2 into training, validation and test sets; the paper states that the training set is used for training, the test set for model selection and the validation set for final evaluation. Per-split sample counts in Table 12 could not be read reliably from the text extract and are marked unverified

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Question types**：FG-QA is fine-grained relational question answering, with query, verify, exist and choose relation types; FG-Caption is fine-grained image captioning; FG-Description is fine-grained image-description generation

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Modalities**：Images, scene graphs and text

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Difficulty**：In FG-QA, 55.19% of questions are three-hop reasoning; the paper reports 59.59% overall accuracy for its method on FG-QA

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Public and hidden split**：Each dataset is split 6:2:2 into training, validation and test. The paper states that the test set is used for model selection and the validation set for final evaluation, which differs from common naming, so the original wording should be followed. The official data-release URL is unverified

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Evaluation

**Metrics**：FG-QA reports overall and per-type accuracy, WUPS and macro-F1, plus alternative-answer-set accuracy; FG-Description and FG-Caption report BLEU, CIDEr, ROUGE-L, METEOR and CLIP-Score, with BLEU-4 often used in comparison tables

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Scoring**：Question answering is scored by matches to the reference or alternative answers; generation tasks use standard text-generation and image-text similarity metrics. The paper also compares scene-graph quality with entity accuracy and CAPTURE, among other measures

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Prompt settings**：The paper evaluates several multimodal large language models with and without fine-grained scene graphs and with the authors' FiGRA method; detailed prompt templates appear in the paper and appendix, and unverified hyperparameters are not restated here

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.25408v1) [2](https://github.com/search?q=FG-GraphBench&type=repositories) (accessed 2026-12-15)

**Comparability note**：Scene graphs are expanded by an automatic pipeline and then checked on a human sample; quality figures refer to newly added nodes and edges and do not imply that the full graphs are error-free. Removing different fractions of nodes lowers question-answering accuracy, for example from 59.59% to 53.09% in the paper

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://github.com/search?q=FiGRA&type=repositories) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-19

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Saturation**：Not shown to be saturated: the authors' FiGRA method reaches 59.59% overall accuracy on FG-QA and is highest on all four question types; accuracy falls when some graph nodes are removed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Contamination and disputes**：No resolvable official code or data link was found in the paper or the fetched pages. The split description assigns model selection to the test set and final evaluation to the validation set, contrary to common practice, and should be followed as written

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Related benchmarks**：The authors also propose FiGRA, a method for bringing fine-grained multimodal scene graphs into multimodal large language models, but the method itself is not a separate benchmark

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Results snapshot**：The paper reports that FiGRA reaches 59.59% overall accuracy on FG-QA and the highest accuracy on all four question types; after some scene-graph nodes are removed, accuracy can fall to 53.09%. The authors also say FG-GraphBench attains the highest entity accuracy and CAPTURE scores across four multimodal large language models. These figures are the authors' own runs. Line-by-line numbers from the full model-comparison tables are left to the paper and are not fully transcribed here

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Coverage note**：All results are the authors' own runs; the paper reports both the benchmark and the enhancement method FiGRA. No official evaluation script or leaderboard was found, so external reproductions could not be checked

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

## Contact

**Public email**：Corresponding-author email listed in the paper: lironghuabit@126.com

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Code discussion**：Not disclosed

Sources: [1](https://github.com/search?q=FG-GraphBench&type=repositories) [2](https://github.com/search?q=FiGRA&type=repositories) [3](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.25408

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Checksum**：073e9ac2b8db085342bfa537fad83d0b27869c4d97fb2733000900908d393cd4

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**File size**：3782496

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (accessed 2026-11-22)

**Other documents**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 12 fields from the official release pages.
