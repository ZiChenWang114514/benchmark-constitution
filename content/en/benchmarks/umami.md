# UMAMI

A dietary-decision benchmark that links food images, nutrient records and personal intake histories, with a test set of 2,708 visual questions, 406 recommendation requests and 1,220 substitutions. The authors report pair accuracy of 0.880 for a rule pipeline on question answering, while complete-request accuracy on recommendation remains low, for example 0.132 for SGL against 0.095 for random ordering.

## Basic information

**Short name**：UMAMI

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Full name**：UMAMI: A Multimodal Benchmark Dataset for Evidence-Grounded Dietary Decisions

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Version**：arXiv:2611.31068v1; three diagnostic tasks

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Paper version**：arXiv:2611.31068v1 (2026-11-23)

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Release date**：2026-11-23

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Tags**：Dietary decisions; Food visual question answering; Personalized recommendation and substitution

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under CC BY 4.0; questions, splits and derived tables use CC BY 4.0, and the code is released under the MIT license. Images retain their original licenses, including CC BY, CC BY-SA or public-domain terms

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.31068

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Code**：https://anonymous.4open.science/r/UMAMI-B3EE/

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Dataset**：https://umami-benchmark.github.io/

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Homepage**：https://umami-benchmark.github.io/

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Paper title**：UMAMI: A Multimodal Benchmark Dataset for Evidence-Grounded Dietary Decisions

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：University of Connecticut

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Partners**：University of Notre Dame (author affiliation in the paper)

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Authors**：Safal Thapaliya, Jiatan Huang, Debapriya Chatterjee, Yanfang Ye; corresponding author Chuxu Zhang

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Maintainer**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Tests whether multimodal systems can match food images to the correct nutrient records and then apply nutrient rules and personal intake history, across visual nutrient question answering, personalized food recommendation and condition-aware food substitution

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper stresses that recognizing food from an image alone does not provide nutrient information, that visually similar foods can have different nutrient profiles, and that satisfying nutrient constraints does not establish relevance to a person's later intake, so evaluation needs to connect images, nutrient records and intake histories

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Construction

**Question sources**：Nutrient and intake records come from public-use de-identified NHANES data. Images were collected independently from Recipe1M, Openverse, Wikimedia Commons, Open Food Facts and web search, then screened for agreement, safety and food identity. Evaluation separates respondents by survey cycle, duplicate-image groups by task partition, and food-code prefixes by the question-answering split

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Author background**：The authors are at the University of Connecticut MINDS Lab and the University of Notre Dame

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Review process**：A blinded human audit of 500 items from the initial collection yields population-weighted false-acceptance rates of 7.9%, 10.2% and 11.7% across three complete reviews, with mean pairwise Cohen's κ = 0.40; these estimates exclude the test-only extension and task labels

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Quality control**：Perceptual hashes and feature similarity exclude near-duplicate queries of gallery images. Static catalog attributes may be shared across splits, but behavioral edges and popularity estimates use only training respondents. Recommendation option positions are shuffled independently

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Decontamination**：The panel checkpoints and filters used to collect images are excluded from evaluation; evaluation histories of training respondents are not used at test time

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Data format

**Size**：The resource summary lists 75,857 respondents, 2,087,312 reliable eating events, 10,214 food codes (7,083 with nutrient profiles), 20,492 images and 30,274 image–food links, 8,821 gallery images, 10,179 initial queries (9,202 from a different source than their gallery counterparts) and 2,040 distributable images. Test task counts are 2,708 visual questions (1,290 pairs), 406 recommendation requests and 1,220 substitution instances (610 pairs), plus a test-only query extension of 8,428 images

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Question types**：Visual question answering uses paired items that change the visual evidence; personalized recommendation ranks under nutrient constraints and requires a complete request to be both compliant and positively relevant; condition-aware substitution requires identifying the source food and applying all nutrient constraints, or returning no replacement

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Modalities**：Food images, structured nutrient records, and personal intake and health-status records

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Difficulty**：Complete-request accuracy remains low across the evaluated systems; errors arise both in food-record selection and in nutrient-rule application

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Public and hidden split**：The dataset, task instances, evaluation code and dashboard are released on the official homepage; respondent identifiers are tokenized, and use is subject to NCHS data-use terms

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Evaluation

**Metrics**：Visual question answering reports question accuracy and pair accuracy; recommendation reports compliance, conditional relevance and complete-request accuracy; substitution reports instance accuracy and pair accuracy

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Scoring**：Pair accuracy requires both answers in a pair to be correct. Complete-request accuracy in recommendation equals compliance multiplied by conditional relevance among compliant requests

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Prompt settings**：The paper reports direct vision-language models, matching-plus-rules pipelines and retrieval-augmented configurations, which differ in evidence access and inference settings

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Official scripts**：The official homepage provides a dataset card, evaluation aggregates and a code entry point

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Comparability note**：The paper states that model comparisons are descriptive because evaluated configurations differ in evidence access, adaptation and inference settings, which limits conclusions about architectural superiority; the results also do not assess clinical dietary suitability or health outcomes

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Current status

**Checked on**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Latest data version**：The research snapshot provided on the official homepage on 2026-11-25, together with the aggregates in paper v1

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-23

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Saturation**：Not saturated: complete-request accuracy on recommendation remains low, for example 0.132 for a ranker with a shared matching filter against 0.095 for random ordering

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Contamination and disputes**：Image-to-food associations have not been fully human-validated, and some assigned records do not describe the entire depicted meal. Five gallery images were lost through overwriting, and a few further images have perceptually similar restorations rather than byte-identical originals. Eight images flagged for unsafe content were removed. Use is subject to NCHS terms that prohibit attempts to identify respondents

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Related benchmarks**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Official board**：https://umami-benchmark.github.io/

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Results snapshot**：The paper reports that on visual question answering, SigLIP2 zero-shot matching with deterministic rules and KAPING (Qwen, reasoning) both reach 0.922 question accuracy, while the rule pipeline reaches 0.880 pair accuracy against 0.765 for the leading direct model, Qwen3-VL-8B (reasoning). On recommendation, MOPI-HFRS has compliance 0.623 but complete-request accuracy 0.117, against 0.576 and 0.132 for SGL and 0.095 for random ordering. On substitution, SigLIP2 zero-shot matching with rules reaches 0.936 pair accuracy, against 0.779 for the leading direct model, MiMo-VL-7B-RL. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Coverage note**：The results are the authors' runs under the stated configurations; the official homepage also provides a JSON snapshot of the manuscript aggregates

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Code discussion**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Privacy policy**：Use is subject to National Center for Health Statistics data-use terms for NHANES

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.31068

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Checksum**：c137c76911a3d4455dccbbba50b20268d128f61c42cd7de107629ff1f213dd03

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**File size**：2651422

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

**Other documents**：The official homepage provides food-catalog and results-aggregate JSON files; the paper also discusses image licenses and the removal of eight unsafe images

Sources: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (accessed 2026-11-25)

## Changelog

2026-11-25: Initial filing.
