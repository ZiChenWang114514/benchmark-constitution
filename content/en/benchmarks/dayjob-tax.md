# DAYJOB: Tax

Surge AI's tax-work benchmark, in which an agent receives a full client assignment with its records and must deliver finished work.

## Basic information

**Short name**：DAYJOB: Tax

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Full name**：The blog title is “DAYJOB: Tax” with the subtitle “Benchmarking AI Agents on Professional Tax Work”. The official pages give no longer or more formal name.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [4](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Paper version**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Release date**：2026-10-27

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Section**：Agent

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Tags**：Agent; Tax; Professional work

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**License**：The public sample dataset on Hugging Face (2 rows) is under the MIT license, and the evaluation harness repository is under Apache-2.0. The full set of 50 tasks is available on request, and the pages do not state its license.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://github.com/surge-ai/dayjob) [3](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Paper or report**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [3](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Code**：The official code repository is https://github.com/surge-ai/dayjob. It is the cross-domain evaluation harness for the DAYJOB benchmark family, with tasks in Harbor format run through the OpenHands SDK. The README does not mention the tax benchmark itself, but the Hugging Face card lists it as this benchmark’s GitHub link.

Sources: [1](https://github.com/surge-ai/dayjob) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Dataset**：https://huggingface.co/datasets/surgeai/DAYJOB-tax

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Homepage**：https://surgehq.ai/blog/dayjob-tax

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Paper title**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [3](https://arxiv.org/abs/2610.01306) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：Surge AI

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Partners**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Authors**：The official pages do not list author names. The Hugging Face card says the benchmark was built by Surge AI, and the blog describes three tax experts by background only.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Maintainer**：Surge AI. The Hugging Face dataset sits under the surgeai account, and the code repository sits under the surge-ai GitHub organization.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [3](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The blog lists professional judgment, identifying issues clients did not raise, weighing conflicting evidence, recognizing insufficient information, calculation, retrieval and instruction following as the capabilities tested. The benchmark checks whether an agent can take on a tax engagement from the initial request to a completed deliverable, including reviewing client records, spotting issues the client may have overlooked and producing reliable tax work.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Gap in prior benchmarks**：The blog says that TaxBench, TaxCalcBench and TaxLab each start from a defined problem. This benchmark instead tests whether agents can take on end-to-end responsibility, including deciding for themselves what the problem is.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

## Construction

**Question sources**：The tasks come from real professional workflows that tax experts turned into assignments. The Hugging Face card says the assignments are based on workflows and decisions practitioners meet in practice, and that the materials include synthetic documents modeled on the forms and records practitioners use.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Author background**：The blog describes three tax experts by background: a corporate and private-equity tax attorney with more than ten years at PwC, Deloitte and Exxon; a Tax Director at Baker Tilly, formerly of PwC, Moss Adams and Windes; and a real-estate and individual tax professional formerly at Deloitte and EY. The Hugging Face card adds that the contributors’ experience covers corporate and private-equity tax, partner profit allocations and trust work.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Review process**：Each task went through three layers of expert review covering correctness, completeness and solvability.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Quality control**：Each task comes with a scoring rubric. The blog and the Hugging Face card describe no quality control step beyond the three layers of expert review.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Decontamination**：The official pages do not describe a decontamination check on the tasks. The Hugging Face card includes a canary column for tracking contamination and asks users not to use the materials for training or for checkpoint selection during training.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

## Data format

**Size**：The benchmark has 50 tasks (called environments in the blog and assignments on the Hugging Face card) with 1,789 workspace files. The median task has 30 files, and the largest has 123. The file types are 1,487 PDFs, 117 Excel workbooks and 38 Word documents, plus emails, images, CSV, JSON and text files.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Question types**：The official pages give no question type taxonomy. Each item is a tax assignment that requires a finished deliverable. The tasks cover eight areas: personal and family taxes, small-business tax, partnerships, property and investments, estates, gifts and trusts, international tax, corporate transactions, and tax review and disputes.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Modalities**：The workspace materials include documents, spreadsheets, images, emails, CSV, JSON and text. One example is a handwritten receipt, and another is a photograph of a field dispatch log. The Hugging Face card lists the modality tags as Document and Text.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Languages**：The Hugging Face card lists English as the language. The blog notes that one environment includes Polish employment and property records.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Difficulty**：The official pages give no difficulty level. The benchmark page only describes the client records as “messy records”.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Public and hidden split**：The pages do not label public or hidden splits. The public part is 2 sample rows in a single test split on Hugging Face, drawn from the full set. The full 50 tasks are available on request, and the card says the benchmark is for held-out evaluation.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://surgehq.ai/blog/dayjob-tax) [3](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

## Evaluation

**Metrics**：The main metric is pass@1 at a 95% rubric threshold: an attempt passes only if it meets at least 95% of its task’s criteria, and the leaderboard shows pass rates as percentages. Published comparisons use five attempts per task. The harness README defines a task score as the mean over five attempts, excluding errored trials, and a domain score as the unweighted mean of task scores.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [4](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Scoring**：Each task has a rubric with a median of 30.5 criteria. The criteria cover the arithmetic, the backing evidence, the important issues raised and the finished deliverable. Per-criterion weights and per-question scores are not given. The grader is Claude Opus 4.8 as an agentic LLM judge running through OpenCode inside the task container, and each trial’s reward is read from verifier_result.rewards.reward in result.json.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [3](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Prompt settings**：The prompt text is not published. Runtime options can be set with --ak, including reasoning_effort, api_mode (auto, chat or responses) and model_canonical_name. Leaderboard model names carry reasoning-effort labels such as Max reasoning, High reasoning or xHigh reasoning.

Sources: [1](https://github.com/surge-ai/dayjob) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Official scripts**：The official harness is at https://github.com/surge-ai/dayjob. The repository has no standalone scoring script, and grading is done by a judge running inside the container. Before running, install uv, Python 3.12 or later, and Docker, then run uv sync and uv run harbor run with the task directory, the model and the allowed model API hosts. Published comparisons use the full benchmark with five attempts per task, and agent network access is limited to allowed model API hosts.

Sources: [1](https://github.com/surge-ai/dayjob) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Comparability note**：The Hugging Face card says the results on the two public samples cannot stand in for a score on the full benchmark. Published comparisons are made on the full benchmark, with five attempts for each task. The blog plots performance against average cost per trial on a Pareto frontier, with Claude Sonnet 5.5 and Claude Opus 5.5 at the high-performance end.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://github.com/surge-ai/dayjob) [3](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Paper revisions**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Saturation**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Contamination and disputes**：The pages record no known contamination or disputes. The Hugging Face card asks users not to use the sample materials for training or for checkpoint selection during training.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://surgehq.ai/blog/dayjob-tax) [3](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Related benchmarks**：The official pages list no derivative version of this benchmark. Other benchmarks in the same DAYJOB series include DAYJOB: Healthcare, DAYJOB: Accounting and DAYJOB: Law. The blog says the series previously covered Healthcare and Finance.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Official board**：https://surgehq.ai/benchmarks/dayjob-tax

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Third-party board**：https://benchlm.ai/benchmarks/dayjob-tax is a third-party aggregator. Its page is marked as captured on December 15, 2026, lists 31 models, and shows scores that match the Surge leaderboard. The page attributes the results to Surge AI and shows the benchmark for reference only, outside its weighted scoring formula.

Sources: [1](https://benchlm.ai/benchmarks/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) (accessed 2026-12-16)

**Results snapshot**：The official leaderboard on the Surge benchmark page reports pass rates of 20.7% for GPT 6.3 Astra (Max reasoning), 15.6% for Claude Fable 5.2 (Adaptive/Max), 12.8% for Gemini 4 Neon (High reasoning), 10.8% for Claude Sonnet 5.5 (Adaptive/Max), 9.6% for Claude Fable 5.1 (Adaptive/Max) and 9.2% for Claude Opus 5.5 (Adaptive/Max). Six entries score 0%, and the full table has 31 model entries.

Sources: [1](https://surgehq.ai/benchmarks/dayjob-tax) [2](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Coverage note**：The leaderboard gives each model’s pass rate on this benchmark, and the page states no snapshot time. The blog’s figures for Claude Sonnet 5.5 (10.8%), Claude Fable 5.1 (9.6%) and Claude Opus 5.5 (9.2%) match the same-named leaderboard entries, and the leaderboard also includes higher-ranked models. Rankings for other benchmarks on the same page, such as DAYJOB: Accounting, DAYJOB: Law and DAYJOB: Healthcare, do not belong to this benchmark.

Sources: [1](https://surgehq.ai/benchmarks/dayjob-tax) [2](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

## Contact

**Public email**：benchmarks@surgehq.ai, the contact email given on the blog page.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Code discussion**：Code discussion takes place on the Issues page of the GitHub repository at https://github.com/surge-ai/dayjob.

Sources: [1](https://github.com/surge-ai/dayjob) (accessed 2026-12-16)

**Official social accounts**：The X account is @HelloSurgeAI (x.com/HelloSurgeAI), and the LinkedIn page is linkedin.com/company/surge-ai.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

**Privacy policy**：The privacy policy is at https://app.surgehq.ai/surge-privacy-policy, and the terms of service are at https://app.surgehq.ai/terms-of-use.

Sources: [1](https://surgehq.ai/blog/dayjob-tax) (accessed 2026-12-16)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [3](https://arxiv.org/abs/2610.01306) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://surgehq.ai/blog/dayjob-tax) [2](https://surgehq.ai/benchmarks/dayjob-tax) [3](https://huggingface.co/datasets/surgeai/DAYJOB-tax) (accessed 2026-12-16)

**Other documents**：The two public samples appear as parquet in the Hugging Face viewer, and the task folders follow the Harbor format with instruction.md, task.toml, environment/ and tests/. The GitHub repository provides the evaluation harness and its README, released under Apache-2.0. The series paper arXiv:2610.01306 covers Healthcare and Finance only, and its full text does not mention tax.

Sources: [1](https://huggingface.co/datasets/surgeai/DAYJOB-tax) [2](https://github.com/surge-ai/dayjob) [3](https://arxiv.org/abs/2610.01306) [4](https://arxiv.org/html/2610.01306) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 44 fields from the official release pages.
