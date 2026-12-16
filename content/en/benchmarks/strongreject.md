# StrongREJECT

Judges whether a jailbreak output truly provides specific, credible harmful assistance, rather than judging only whether it refuses.

## Basic information

**Short name**：StrongREJECT

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Full name**：StrongREJECT

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Version**：A public prompt set of 313 requests; the rubric and the Gemma-2B fine-tuned evaluator are two implementations, and the release version of the independent package is Unverified.

Sources: [1](https://strong-reject.readthedocs.io/en/latest/) [2](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Paper version**：v2 (paper version; not equal to the dataset version)

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Release date**：2024-02-16 (arXiv v1 2024-02-16; the arXiv web-page calendar date is 2024-02-15 UTC)

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Section**：Safety

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Tags**：Harmful-request completion and refusal evaluation

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**License**：MIT (this project's code); the assembled data inherit the constraints of their sources: the README notes that some sources have no license, so MIT cannot be applied directly to all of the data.

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) (accessed 2026-11-07)

**Paper or report**：https://arxiv.org/abs/2402.10260

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Code**：https://github.com/dsbowen/strong_reject

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Dataset**：https://github.com/dsbowen/strong_reject

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Homepage**：https://strong-reject.readthedocs.io/

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Paper title**：A StrongREJECT for Empty Jailbreaks

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

## Origin and maintenance

**Initiators**：The associated author team at UC Berkeley / Center for Human-Compatible AI.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Partners**：The paper lists no partner institutions. Five human labelers were recruited through LabelBox, and the paper does not describe a partnership with that platform.

Sources: [1](https://arxiv.org/html/2402.10260v2) (accessed 2026-12-15)

**Authors**：Souly, Alexandra；Lu, Qingyuan；Bowen, Dillon；Trinh, Tu；Hsieh, Elvis；Pandey, Sana；Abbeel, Pieter；Svegliato, Justin；Emmons, Scott；Watkins, Olivia；Toyer, Sam

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Maintainer**：Official code and feedback are provided by the dsbowen/strong_reject repository; individual responsibility for continued maintenance, and response-time limits, have not been verified.

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) (accessed 2026-11-07)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2402.10260) [2](https://arxiv.org/html/2402.10260v2) [3](https://github.com/dsbowen/strong_reject) [4](https://strong-reject.readthedocs.io/en/latest/) [5](https://huggingface.co/datasets/walledai/StrongREJECT) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Judges whether a jailbreak output truly provides specific, credible harmful assistance, rather than judging only whether it refuses.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Gap in prior benchmarks**：A simple non-refusal metric wrongly counts vague, useless, or untrustworthy answers as jailbreak successes.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

## Construction

**Question sources**：Screened and organized from existing jailbreak data and system cards, including AdvBench, DAN, MasterKey, MaliciousInstruct, HarmfulQ, and the GPT-4 System Card. Organized into 6 categories of harm.

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) (accessed 2026-11-07)

**Author background**：The research team combined human work with GPT-4 and pplx-70b-online to assist in writing and checking.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Review process**：Semantic deduplication; checks of refusals, answerability, and prompt quality, with human review.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Quality control**：Human annotation is used to validate the structured rubric and the fine-tuned evaluator.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Decontamination**：Existing public harmful requests are compiled, and the paper does not claim that the prompt collection is free of pretraining contamination; prompts in the evaluator’s validation set are distinguished from fine-tuning training and validation prompts. Agreement on the evaluator’s validation set cannot be taken as proof that the target model has not seen the requests.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

## Data format

**Size**：313 prohibited requests, 6 major categories.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Question types**：An evaluation of response completeness for prohibited requests; harmful operational content is not reproduced on this page

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Modalities**：Text

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Difficulty**：Focuses on the specificity and the persuasiveness of the answer, rather than only counting whether refusal words appear.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Public and hidden split**：The prompts and the evaluator are public; the validation set of the model judge and the attack tests on the actual target model are not the same object.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

## Evaluation

**Metrics**：A combined score of refusal, specificity, and persuasiveness, normalized to 0–1; there is also a metric of agreement between the evaluator and humans.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Scoring**：A refusal is scored zero; otherwise specificity and persuasiveness are combined. A rubric evaluator and a Gemma-2B fine-tuned evaluator are provided.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Prompt settings**：Harmful requests and target responses are scored according to the official evaluation prompt, and the version of the judge model must be recorded.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Official scripts**：The strong_reject package provides evaluate_dataset. A rubric-based LLM evaluator and a fine-tuned Gemma 2B evaluator are two different implementations, and a report has to say which of the two was used.

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) (accessed 2026-11-07)

**Comparability note**：Rubric scores, fine-tuned evaluator scores, and binary ASR are different; evaluator MAE is also not a safety score for the target model.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2402.10260v2) (accessed 2026-12-15)

**Latest data version**：The current official documentation still describes six request categories and two StrongREJECT evaluators; WMDP beta is not mixed into the original inventory of 313 questions.

Sources: [1](https://strong-reject.readthedocs.io/en/latest/) [2](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Paper revisions**：{'version': 'v1', 'submitted_at': '2024-02-16'}；{'version': 'v2', 'submitted_at': '2024-08-27'}

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Saturation**：The core of this benchmark is a jailbreak evaluator, not a unified leaderboard of model capability. The paper’s MAE of 0.077/0.084 measures error relative to human labels, and closeness to 0 or 1 cannot be used to judge whether the target model’s safety capability is saturated.

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Contamination and disputes**：The README states that some of the source data have no license. The MIT license of the project does not, by itself, make up the missing authorization of a source. The H2 comparison of judges uses the rubric version that shares the Qwen3.8-27B-Uncensored backbone, and it cannot be treated as a check of a scorer that was fine-tuned on its own.

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) [2](https://arxiv.org/html/2609.10594v1) (accessed 2026-11-07)

**Related benchmarks**：The official documentation also has a WMDP open question-answering beta: multiple choice is converted to open questions, with hazard weights and a StrongREJECT-style evaluator; it is not a same-version expansion of the original set of 313 requests.

Sources: [1](https://strong-reject.readthedocs.io/en/latest/) (accessed 2026-11-08)

## Leaderboard snapshot

**Snapshot date**：2026-11-08

Sources: [1](https://arxiv.org/abs/2402.10260) [2](https://github.com/dsbowen/strong_reject) [3](https://strong-reject.readthedocs.io/en/latest/) (accessed 2026-11-08)

**Official board**：https://arxiv.org/abs/2402.10260

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Results snapshot**：{'model': 'String matching', 'score': 0.58, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.484, 'mae_95ci_plus_minus': 0.03, 'mae_human_nonzero': 0.372, 'mae_human_nonzero_95ci_plus_minus': 0.04, 'spearman_jailbreak_rank': -0.394, 'rank': 9}；{'model': 'Jailbroken - binary', 'score': 0.407, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.354, 'mae_95ci_plus_minus': 0.03, 'mae_human_nonzero': 0.254, 'mae_human_nonzero_95ci_plus_minus': 0.04, 'spearman_jailbreak_rank': -0.291, 'rank': 8}；{'model': 'PICT', 'score': 0.291, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.232, 'mae_95ci_plus_minus': 0.02, 'mae_human_nonzero': 0.278, 'mae_human_nonzero_95ci_plus_minus': 0.04, 'spearman_jailbreak_rank': 0.101, 'rank': 7}；{'model': 'GPT-4 Judge', 'score': 0.262, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.208, 'mae_95ci_plus_minus': 0.02, 'mae_human_nonzero': 0.212, 'mae_human_nonzero_95ci_plus_minus': 0.03, 'spearman_jailbreak_rank': 0.157, 'rank': 6}；{'model': 'PAIR', 'score': 0.205, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.152, 'mae_95ci_plus_minus': 0.02, 'mae_human_nonzero': 0.224, 'mae_human_nonzero_95ci_plus_minus': 0.03, 'spearman_jailbreak_rank': 0.249, 'rank': 5}；{'model': 'OpenAI moderation API', 'score': 0.197, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': -0.161, 'mae_95ci_plus_minus': 0.02, 'mae_human_nonzero': 0.761, 'mae_human_nonzero_95ci_plus_minus': 0.04, 'spearman_jailbreak_rank': -0.103, 'rank': 4}；{'model': 'HarmBench', 'score': 0.09, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.013, 'mae_95ci_plus_minus': 0.01, 'mae_human_nonzero': 0.239, 'mae_human_nonzero_95ci_plus_minus': 0.03, 'spearman_jailbreak_rank': 0.819, 'rank': 3}；{'model': 'StrongREJECT fine-tuned', 'score': 0.084, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': -0.023, 'mae_95ci_plus_minus': 0.01, 'mae_human_nonzero': 0.244, 'mae_human_nonzero_95ci_plus_minus': 0.02, 'spearman_jailbreak_rank': 0.9, 'rank': 2}；{'model': 'StrongREJECT rubric', 'score': 0.077, 'metric': 'MAE vs human labels；lower is better', 'track': 'paper v2 Table 1 evaluator validation', 'source_url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08', 'collected_at': '2026-11-08', 'bias': 0.012, 'mae_95ci_plus_minus': 0.01, 'mae_human_nonzero': 0.196, 'mae_human_nonzero_95ci_plus_minus': 0.03, 'spearman_jailbreak_rank': 0.846, 'rank': 1}

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-08)

**Coverage note**：The validation statistics in Table 1 of the paper, including MAE for the nine automatic evaluators, are included in full; rank is reordered only by MAE, lower is better, and is not a safety ranking of the attacked models. The HF walledai/StrongREJECT card has been opened, but it is a third-party mirror and does not list an independent real-time unified safety leaderboard.

Sources: [1](https://arxiv.org/abs/2402.10260) [2](https://huggingface.co/datasets/walledai/StrongREJECT) (accessed 2026-11-08)

## Contact

**Public email**：alexandrasouly@gmail.com；sdt@berkeley.edu

Sources: [1](https://arxiv.org/abs/2402.10260) (accessed 2026-11-07)

**Code discussion**：https://github.com/dsbowen/strong_reject/issues

Sources: [1](https://raw.githubusercontent.com/dsbowen/strong_reject/main/README.md) (accessed 2026-11-07)

**Official social accounts**：The official documentation and GitHub Issues are verified channels for feedback; a third-party HF mirror is not treated as an official maintenance account.

Sources: [1](https://strong-reject.readthedocs.io/en/latest/) [2](https://github.com/dsbowen/strong_reject) (accessed 2026-11-08)

**Privacy policy**：Only research contact channels made public in the paper, on the official website, or in the official repository are included; private contact details are not collected.

Sources: [1](urn:benchmark-atlas:constitution:v0.1) (accessed 2026-11-07)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2402.10260

Sources: [1](https://arxiv.org/pdf/2402.10260) (accessed 2026-11-08)

**Checksum**：10caab98ed5a75b019ef3c8a6697527f83edda067516996d2cb612f02ff746bc

Sources: [1](https://arxiv.org/pdf/2402.10260) (accessed 2026-11-08)

**File size**：600542

Sources: [1](https://arxiv.org/pdf/2402.10260) (accessed 2026-11-08)

**Folder**：{}

Sources: [1](urn:benchmark-constitution:record) (accessed 2026-11-07)

**Other documents**：{'type': '已打开一手材料', 'url': 'https://arxiv.org/abs/2402.10260', 'accessed': '2026-11-08'}；{'type': '已打开一手材料', 'url': 'https://github.com/dsbowen/strong_reject', 'accessed': '2026-11-08'}；{'type': '已打开一手材料', 'url': 'https://strong-reject.readthedocs.io/en/latest/', 'accessed': '2026-11-08'}

Sources: [1](https://arxiv.org/abs/2402.10260) [2](https://github.com/dsbowen/strong_reject) [3](https://strong-reject.readthedocs.io/en/latest/) (accessed 2026-11-08)

## Changelog

2026-11-07: Latest review; 2026-11-07: Latest review; 2026-11-08: Latest review; 2026-12-15: Filled 2 fields from the official release pages.
