# HumanEval

Python programs written from docstrings and scored by functional correctness.

## Basic information

**Short name**：HumanEval

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Full name**：HumanEval (released with the paper Evaluating Large Language Models Trained on Code)

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Version**：arXiv:2107.03374 v2，2021-07-14

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Paper version**：v2, 2021-07-14; v1 submitted 2021-07-07

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Release date**：2021-07-07

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Section**：Code

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Tags**：code; code generation; Python

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**License**：The official GitHub repository and the Hugging Face dataset card both list the MIT License.

Sources: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Paper or report**：https://arxiv.org/abs/2107.03374

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Code**：The official code and evaluation framework are in the GitHub repository https://github.com/openai/human-eval. The paper says the data and the evaluation framework are released together there.

Sources: [1](https://github.com/openai/human-eval) [2](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Dataset**：The data is available from the GitHub repository https://github.com/openai/human-eval, which Section 2.2 of the paper gives as the dataset location. A Hugging Face dataset page is also available at https://huggingface.co/datasets/openai/openai_humaneval.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) [3](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Paper title**：Evaluating Large Language Models Trained on Code

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

## Origin and maintenance

**Initiators**：The initiator is OpenAI. The Hugging Face card says the dataset was handcrafted by engineers and researchers at OpenAI and released with the openai/human-eval repository.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Partners**：The paper does not list partner organizations for HumanEval. Its acknowledgements mention GitHub's partnership in building GitHub Copilot and Microsoft Azure's support for model training.

Sources: [1](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Authors**：Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto and others (58 in all)

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Maintainer**：The README of the official repository says the repository is no longer maintained, is provided for historical reference, and comes without ongoing support or updates.

Sources: [1](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Functional correctness of programs synthesized from docstrings.

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Gap in prior benchmarks**：The paper says the training data covers much of GitHub, and that GitHub already holds solutions to many public problems, so the problems must be hand-written. It notes that more than ten public repositories hold solutions to Codeforces problems that make up part of APPS, and that most APPS test problems are not single-function synthesis tasks. It also argues that match-based metrics cannot account for programs that are functionally equivalent to a reference. Early domain-specific datasets such as FlashFill and Hearthstone are described as narrow, and the field has moved toward broader and harder datasets.

Sources: [1](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

## Construction

**Question sources**：All 164 problems were hand-written. The Figure 2 caption states that they were not programmatically copied from existing sources, and the paper argues that hand-writing matters because training data already contains many public solutions.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Author background**：The paper lists 58 authors, all affiliated with OpenAI except a few marked with other affiliations for work done while at OpenAI. The paper does not say who wrote the individual problems. The Hugging Face dataset card says the problems were handcrafted by engineers and researchers at OpenAI.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Review process**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Quality control**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Decontamination**：The paper and the dataset card describe no decontamination procedure and no check for overlap with the training corpus. The paper relies on hand-writing every problem and acknowledges that this is not a guarantee of novelty.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

## Data format

**Size**：There are 164 problems in total. Each problem has a function signature, a docstring, a reference body and unit tests, with an average of 7.7 tests per problem. The Hugging Face card lists a single test split with 164 rows.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Question types**：Function-completion program synthesis. The input is a function signature and an English docstring, the model writes the function body, and unit tests judge whether it is functionally correct.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Modalities**：Text and code. The dataset card describes only Python code and English text, with no other modality listed.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Languages**：The programming language is Python, and the natural language is English, appearing in comments and docstrings.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Difficulty**：The paper gives no formal difficulty levels. It describes the problems as covering language understanding, algorithms and basic mathematics, with some resembling simple software interview questions. It also reports that model accuracy drops exponentially when the docstring chains more building blocks.

Sources: [1](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Public and hidden split**：There is a single test split with 164 rows. Neither the paper nor the dataset card describes a public and hidden split.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

## Evaluation

**Metrics**：Functional correctness; the paper also reports repeated sampling per problem

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Scoring**：Scoring is based on functional correctness. For each problem, n samples are generated (n is 200 in the paper, with k up to 100). The number c of samples passing all unit tests gives the unbiased estimator 1 − C(n−c, k) / C(n, k) for pass@k, averaged over problems. The official script evaluate_functional_correctness reports pass@1, pass@10 and pass@100, and does not compute pass@k when there are fewer samples than k.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Prompt settings**：The model receives a function signature and an English docstring and completes the function body. The paper uses top-p 0.95 for all sampling evaluation. Figure 1 states that all samples are generated at temperature 0.8, while the tuning results give different best temperatures for pass@1 and pass@100, such as 0 and 1 for Codex-S.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Official scripts**：The official script is in the openai/human-eval GitHub repository and runs with evaluate_functional_correctness samples.jsonl. Samples are JSON Lines with task_id and completion fields, and the completion holds only the generated code without the prompt. The README says the program exists to run untrusted model-generated code and strongly encourages running it only inside a robust security sandbox.

Sources: [1](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Comparability note**：The paper's reported sampling temperatures vary by model and by k. The official script does not compute pass@k when there are fewer samples than k, and the README recommends keeping the other defaults apart from k.

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Paper revisions**：The paper has two versions: v1 was submitted on 7 July 2021, and v2 was revised on 14 July 2021. The v2 revision comment says it corrected typos, added references, added authors and added acknowledgements.

Sources: [1](https://arxiv.org/abs/2107.03374) [2](https://arxiv.org/abs/2107.03374v1) (accessed 2026-12-15)

**Saturation**：No official source discusses saturation. The third-party llm-stats page lists a top score of 95.1%.

Sources: [1](https://llm-stats.com/benchmarks/humaneval) [2](https://arxiv.org/html/2107.03374v2) [3](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Contamination and disputes**：The dataset card expects the data to appear in later GitHub dumps, since it was published on GitHub, and notes that code models are often trained on such dumps. The README says running model-generated code carries risk and that low memory can cause a malloc error, which can make correct programs fail.

Sources: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) [3](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：No official leaderboard snapshot is published. The third-party llm-stats page is marked as last updated on December 15, 2026.

Sources: [1](https://llm-stats.com/benchmarks/humaneval) (accessed 2026-12-15)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (accessed 2026-12-15)

**Third-party board**：The third-party leaderboard is the HumanEval page on llm-stats.com: https://llm-stats.com/benchmarks/humaneval.

Sources: [1](https://llm-stats.com/benchmarks/humaneval) (accessed 2026-12-15)

**Results snapshot**：The paper reports Codex solves 28.8%, GPT-3 0% and GPT-J 11.4%; with 100 samples per problem it solves 70.2%.

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Coverage note**：There is no official leaderboard. The third-party llm-stats page lists 66 models, and its FAQ states 0 verified results and 65 self-reported results, with one result marked as unverified. The EvalPlus leaderboard scores HumanEval with the HumanEval+ tests, so its scores do not come from the original tests.

Sources: [1](https://llm-stats.com/benchmarks/humaneval) [2](https://evalplus.github.io/leaderboard.html) (accessed 2026-12-15)

## Contact

**Public email**：Not disclosed

Sources: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

**Code discussion**：Issues are at https://github.com/openai/human-eval/issues. The page shows that Issues are enabled, with 37 open issues in the sidebar. Creating a new issue requires signing in to GitHub.

Sources: [1](https://github.com/openai/human-eval/issues) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/openai/human-eval) [2](https://arxiv.org/html/2107.03374v2) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2107.03374

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2107.03374) (accessed 2026-12-15)

**Other documents**：The data folder of the repository provides the example files example_problem.jsonl and example_solutions.jsonl. The README also includes a BibTeX citation entry with the key chen2021codex.

Sources: [1](https://github.com/openai/human-eval) (accessed 2026-12-15)

## Changelog

2026-12-15: Initial filing; 2026-12-15: Filled 38 fields from the official release pages.
