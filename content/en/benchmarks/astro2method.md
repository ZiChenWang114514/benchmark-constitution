# Astro2Method

Tests whether language models can choose a suitable machine-learning method for research questions drawn from astronomy papers.

## Basic information

**Short name**：Astro2Method

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Full name**：Astro2Method. The paper and the dataset card use only this name and give no longer full name.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Paper version**：arXiv:2610.30282v1. The arXiv abstract page lists only v1, with no v2.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Release date**：The arXiv v1 was submitted on 21 October 2026. The Hugging Face dataset card gives no release date for the dataset.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Tags**：Earth and astronomy; Astronomy; Method selection

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**License**：The dataset is released under CC BY 4.0, the Creative Commons Attribution 4.0 International License, and the card metadata tags it as cc-by-4.0. Source papers keep their own copyrights. The paper itself is distributed under the arXiv non-exclusive distribution license, version 1.0.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2610.30282

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Dataset**：Hugging Face dataset page: https://huggingface.co/datasets/Xingzhongfan/Astro2Method

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Paper title**：The paper title is Astro2Method: Benchmarking LLMs on Machine Learning Method Selection in Astronomy.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/pdf/2610.30282) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The paper does not name a separate initiating party. All three authors are from the Department of Computer Science at the University of Rochester in the United States.

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Authors**：Three authors, in order: Xingzhong Fan, Hangfeng He and Fatemeh Nargesian, all from the Department of Computer Science at the University of Rochester in the United States.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Maintainer**：The Hugging Face dataset is held by the user Xingzhongfan, the only owner listed on the dataset card. The card names no other maintaining party.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：Tests whether an LLM can tell which of two machine learning methods performs better on an astronomical problem, given the scientific setup. Each question gives one astronomical problem and two candidate methods, and the model must pick the one that performed better in the source paper. The paper also compares direct prompting, retrieval augmentation, web-search agents, and the source paper's pipeline description with method names masked.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper states that existing astronomy benchmarks mainly assess LLMs' astronomical knowledge. It says this leaves a gap in evaluating how well LLMs can select machine learning methods.

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

## Construction

**Question sources**：Questions come from astronomy papers. The authors searched NASA ADS for papers published from 1 January 2024 to 30 June 2026 in major astronomy journals whose titles, abstracts or keywords contain 'neural network'. The search returned 1,091 papers, of which 1,028 were downloaded, and 346 of the downloaded papers contributed questions.

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Review process**：The authors iteratively reviewed full-paper PDFs with LLM assistance to find scientific questions, machine learning method comparisons and the authors' explanations. Human experts reviewed and revised candidate comparisons, evidence, difficulty labels, setups and draft questions throughout, and the paper does not name them. Comparisons without author explanations were dropped, one paper can yield several questions, and each comparison becomes a binary question.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Quality control**：A performance difference must clear a threshold: if the source paper reports significance, the difference must be at least two standard deviations; if standard deviations σA and σB are reported, the absolute difference between mA and mB must be at least 2√(σA² + σB²); otherwise the relative improvement must be at least 10%. For higher-is-better metrics with a theoretical maximum U, relative improvement is the reduction in the gap to U. Correct answers are randomly assigned to A or B, with an overall majority baseline of 50.4% and chance at 50%.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Decontamination**：The paper describes no decontamination step. Its limitations section says the source papers are public, so it cannot rule out that some were included in the evaluated models' training data, and such prior exposure may affect accuracy.

Sources: [1](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

## Data format

**Size**：The benchmark has 500 binary-choice questions drawn from 346 papers. Of these, 376 are Easy and 124 are Hard. By journal: MNRAS 70, ApJ 105, A&A 102, PhRvD 17, ApJS 94, AJ 51, A&C 16, RAA 18, ApJL 3, Universe 2 and PASP 22. The Hugging Face card lists the test split as 500 rows.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Question types**：Binary-choice questions with options A and B. Each gives an astronomical problem and two candidate machine learning methods, and the model must pick the one that performed better in the source paper, that is, the one better suited to the scientific problem and setup. The model output is JSON with a predicted_option field and a reason of one to three sentences.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Modalities**：Text. The Hugging Face card tags the modality as Text, and the paper does not formally list any other modality.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Languages**：English. The Hugging Face card lists the language as English, and the paper does not state a language.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Difficulty**：Questions are split into Easy and Hard. Easy questions come from papers where the authors fully explain the performance difference (376 questions), and Hard questions come from papers with only a partial explanation (124 questions). Under direct prompting, the five models score 87.50% to 92.55% on Easy questions and 58.87% to 64.52% on Hard ones.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [3](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Public and hidden split**：The dataset is published publicly. The Hugging Face dataset has one split named test, with 500 rows. The dataset card does not say whether a hidden test set exists, and the paper mentions no hidden split.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

## Evaluation

**Metrics**：Accuracy, reported as a percentage, computed separately for the overall set, Easy questions and Hard questions.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Scoring**：Scored by whether the chosen option (A or B) matches the correct answer, that is, choice accuracy. The paper gives no other scoring rules.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Prompt settings**：Direct prompting uses separate system and user messages with no explicit step-by-step reasoning instruction. Retrieval uses the E5-large-v2 tokenizer, chunks of up to 400 tokens with 50-token overlap, and BM25 with k1 = 1.2 and b = 0.75; BM25 and E5 dense retrieval each contribute their top 50 results, combined by reciprocal rank fusion (RRF, constant 60), and the top K = 3 are returned. Agent runs use OpenClaw 2026.9.6; the literature search tool returns three results per search, Self-Ask allows up to six follow-up questions, CRITIC allows up to three verification rounds, and the web-search setting requires at least one search.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Comparability note**：RAG and agent experiments use only three models, GPT-5.6 Luna, DeepSeek V4.1 Flash and Qwen 3.8 Flash, while direct prompting covers five models. The source papers are public, so the evaluated models may have seen them, which may affect accuracy. The dataset card recommends randomizing option order to avoid answer-position bias and reporting overall, Easy and Hard accuracy separately.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Paper revisions**：The arXiv page lists only v1, submitted on 21 October 2026, and no later revision such as v2.

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Saturation**：The paper does not discuss saturation. Under direct prompting, the highest accuracy among the five models is 92.55% on Easy questions and 64.52% on Hard questions.

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Contamination and disputes**：The paper's limitations section says the source papers are public, so some may have entered the evaluated models' training data. The dataset card does not discuss contamination, and no other disputes appear in the pages checked.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Official board**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Results snapshot**：Table 1 of the paper reports overall, Easy and Hard accuracy (%) under direct prompting for five models: GPT-5.6 Luna 82.40, 89.63 and 60.48; GPT-6 Luna 80.40, 87.50 and 58.87; GPT-6 Astra 85.60, 92.55 and 64.52; DeepSeek V4.1 Flash 82.20, 89.10 and 61.29; Qwen 3.8 Flash 82.60, 89.89 and 60.48. Adding the source paper's pipeline description with method names masked to direct prompting raises overall accuracy by 3.8 to 5.6 points and Hard accuracy by 12.1 to 14.5 points.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Coverage note**：Direct prompting covers five models: GPT-5.6 Luna, GPT-6 Luna and GPT-6 Astra (all OpenAI models), DeepSeek V4.1 Flash, and Qwen 3.8 Flash. RAG and agent experiments use only three of them: GPT-5.6 Luna, DeepSeek V4.1 Flash and Qwen 3.8 Flash.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

## Contact

**Public email**：The first page of the paper lists three author email addresses: xfan17@ur.rochester.edu, hangfeng.he@rochester.edu and fnargesian@rochester.edu. No separate contact address for the benchmark appears on the pages checked.

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

## Original files

**Paper PDF**：Paper PDF URL: https://arxiv.org/pdf/2610.30282

Sources: [1](https://arxiv.org/pdf/2610.30282) [2](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2610.30282) (accessed 2026-12-16)

**Other documents**：The data file benchmark.json is in JSON format, about 210 kB in size, with fields question_id, paper_id, question, option_a, option_b, correct_option and difficulty. The Hugging Face dataset also offers an auto-converted Parquet branch.

Sources: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 48 fields from the official release pages.
