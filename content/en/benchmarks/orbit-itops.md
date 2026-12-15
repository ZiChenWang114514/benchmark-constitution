# ORBIT

An IT-operations reasoning benchmark of 3,178 evidence-grounded multiple-choice, open-ended and troubleshooting items drawn from monitoring documentation, runbooks and Stack Overflow and reviewed by three ITOps-experienced authors. The paper reports five models doing well on multiple choice but much worse on open-ended and troubleshooting items, with rankings shifting by format.

## Basic information

**Short name**：ORBIT

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Full name**：Orbit: An Evidence-Grounded Benchmark for Evaluating LLMs on IT Operations Reasoning

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Version**：arXiv:2611.15718v1; 3,178 items generated, 3,019 evaluated

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Paper version**：arXiv:2611.15718v1 (first submitted 2026-11-11)

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Release date**：2026-11-11

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Section**：Reasoning

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Tags**：IT operations; root-cause analysis; evidence traceability; LLM judges

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under CC BY-NC-ND 4.0. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.15718

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Code**：The paper says the code and data are released anonymously at https://anonymous.4open.science/r/orbit-BC6B.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Dataset**：The paper says the data is released as questions, reference answers, reasoning traces and source references, at the same anonymous address https://anonymous.4open.science/r/orbit-BC6B. Internal documents are cited only by path and pinned commit and are not redistributed, and public pages are linked rather than copied.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Paper title**：Orbit: An Evidence-Grounded Benchmark for Evaluating LLMs on IT Operations Reasoning

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Indian Institute of Information Technology Dharwad

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Partners**：IBM Software (India), National University of Singapore, Indian Association for the Cultivation of Science

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Authors**：Sathwik Narkedimilli, Rakshit Verma, Rahul Soni, Ankit Kushwaha, Balaji Ganesan, Kaustabha Ray, Sunil Saumya, Pratibha Moogi (8 authors)

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

## Design goals

**Capabilities tested**：Whether LLMs can link deployment history, scaling rules, metrics and documentation into one causal chain for fault diagnosis and multi-hop reasoning in IT operations, rather than recall a single fact.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that assistants built into observability platforms use private models and data and cannot be compared, and that a single accuracy number hides which abilities are missing; it contrasts prior ITOps benchmarks on operational grounding, multi-entity reasoning, evidence traceability and reasoning annotations.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

## Construction

**Question sources**：Sources include APM documentation for Instana, Dynatrace and Datadog, cloud and infrastructure docs, operational wikis and runbooks (including an internal repository) and forums such as Stack Overflow. Of 2,803 items with a recorded source, 2,005 cite the internal repository and 798 cite public pages (794 Stack Overflow threads and 4 Wikipedia pages).

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Author background**：Three authors with software engineering and ITOps experience reviewed every candidate.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Review process**：A four-stage human-in-the-loop pipeline: assemble a knowledge base, generate evidence-grounded items, label difficulty, reasoning type and cohort, then expert validation and revision; reviewers judged correctness, reasoning, operational validity and answer-evidence fit, with majority vote for disputes and expert adjudication for hard cases.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Quality control**：Cleaning removed 172 exact duplicate rows covering 135 identifiers. After validation, Llama 3.3 70B rewrote 470 open-ended answers and 113 sets of distractors, and these rewrites were not re-reviewed. Of 438 sampled troubleshooting threads, 208 items passed a cross-vendor audit by GPT-5.5 against their threads, experts have not yet reviewed the kept items, and a 30-item expert review is pending. In a grader study on 100 responses, human consensus and a three-LLM ensemble reached κ = 0.80.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Decontamination**：The paper does not measure how much rewriting and duplicate removal reduce verbatim overlap. Troubleshooting threads were posted between 2009 and 2022, before the evaluated models were trained, so models may recall accepted answers, and reasoning-heavy items may be memorized for the same reason. The planned provenance split and temporal holdout in Appendix P have not been run.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Data format

**Size**：3,178 items generated, 2,803 (88.2%) with at least one recorded source; 3,019 evaluated closed-book

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Question types**：Multiple-choice, open-ended and troubleshooting items

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Modalities**：Text

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Languages**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Difficulty**：Items are labeled hard or standard. The corpus has 740 hard items (23.3%) and 2,438 standard items (76.7%). In the evaluation set, 2,384 multiple-choice items are standard and 129 are hard, and 285 of the 298 open-ended items are hard.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Evaluation

**Metrics**：Accuracy by item type; open-ended and troubleshooting items use an independent judge, with corrected significance tests, effect sizes and the smallest detectable model difference

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Scoring**：One independent LLM judge; the paper shows self-judging inflates acceptance.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Prompt settings**：The evaluation is closed-book: models see the question, and for multiple-choice items the options, but no evidence. Answers use greedy decoding through the watsonx.ai chat interface, the judge runs at temperature 0, and full prompts are in Appendix H. Granite 4.0 H Small's multiple-choice answers came from an earlier text-interface run, and on 216 shared items each run got 186 right. The few-shot results come from a self-judged pass that the released harness cannot reproduce, and they appear only in Appendix L.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Official scripts**：The paper names no separate official evaluation script. It refers to a released harness, and the code is anonymously linked at https://anonymous.4open.science/r/orbit-BC6B.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Comparability note**：The paper does not compare ORBIT scores directly with scores from other benchmarks, because they are not on a common scale, and running the same models on ORBIT, OpsEval and OpenRCA is left to future work. Temperature 0 does not guarantee identical outputs across provider versions, and the few-shot results cannot be reproduced with the released harness. The smallest detectable differences are about 3.0 points overall, 11.4 points on open-ended items and 10.4 points on troubleshooting items.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-11 16:57:27 UTC.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Saturation**：The paper does not use the term saturation. The authors state that no frontier or reasoning model is included, so the accuracy ceiling on ORBIT is unknown.

Sources: [1](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Contamination and disputes**：The paper reports that an options-only run without the question scores 30.9% with Llama 3.3 70B and 32.7% with Mistral Medium (chance 25%); self-judging moved Llama 3.3 70B from second to last on open-ended items and accepted up to 75% of answers to defective items; some kept items have not yet been re-reviewed by experts; internal documentation contains infrastructure identifiers and personal data and is cited by path and pinned commit, not released.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Results snapshot**：Author-run on five models, closed-book. Under the independent judge, all five answer most multiple-choice items correctly, between a third and just over half of open-ended items, and a minority of troubleshooting items; rankings change with the item format.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Coverage note**：The paper has no official leaderboard. Its results cover only five models the authors ran themselves, namely Llama 3.3 70B, Mistral Small 3.1 (24B), Llama 4 Maverick (17B-128E), Granite 4.0 H Small and Mistral Medium (2505), all closed-book. The tables give accuracy overall and for each question type, split multiple-choice items into standard and hard and into diagnostic and other, and split open-ended items into multi-hop items.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/html/2611.15718) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.15718

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Checksum**：39dc73d6a6a187cd43b46dd8bb427740ebb85dfdd62f9be392ac6d8b5a1174dc

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**File size**：3199756

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

**Other documents**：The paper states a release of questions, reference answers, reasoning traces and source references, with code under MIT and data under CC BY-SA 4.0; the release location is unverified.

Sources: [1](https://arxiv.org/abs/2611.15718) [2](https://arxiv.org/pdf/2611.15718) (accessed 2026-11-16)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 20 fields from the official release pages.
