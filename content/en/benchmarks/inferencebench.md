# InferenceBench

Asks coding agents to optimize large language model inference serving in about two hours. Four scenarios cover prefill, decode, throughput, and all three together. The paper is arXiv:2607.20468 from 2026-05-20, and the website leaderboard has since moved to v1.0.8 in November 2026.

## Basic information

**Short name**：InferenceBench

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Full name**：InferenceBench: a benchmark for open-ended LLM inference optimization by AI agents

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Version**：The site labels v1.0.8 (November 2026). The paper is arXiv:2607.20468v1 (2026-05-20).

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper version**：arXiv:2607.20468v1（2026-05-20）

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Release date**：2026-05-20

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Section**：Code

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Tags**：inference serving; open-ended optimization; latency and throughput

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**License**：The arXiv paper is CC BY 4.0. The repository LICENSE is Apache-2.0.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2607.20468

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Code**：https://github.com/aisa-group/InferenceBench

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Dataset**：Not disclosed

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Homepage**：https://inferencebench.ai/

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper title**：InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：ELLIS Institute Tübingen, Max Planck Institute for Intelligent Systems, and Tübingen AI Center

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (accessed 2026-12-15)

**Authors**：Jehyeok Yeon、Ben Rank、Maksym Andriushchenko

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Maintainer**：The official materials do not name an individual maintainer. The code repository belongs to the GitHub organization aisa-group, and the authors listed on the website and paper are Jehyeok Yeon, Ben Rank and Maksym Andriushchenko.

Sources: [1](https://github.com/aisa-group/InferenceBench) [2](https://inferencebench.ai/) [3](https://arxiv.org/html/2607.20468) (accessed 2026-12-15)

**Funders**：The paper's acknowledgements state that the work received financial support from Coefficient Giving.

Sources: [1](https://arxiv.org/html/2607.20468) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Within a fixed time, deliver an OpenAI-compatible inference server and improve speed over a PyTorch baseline. Scenarios separate prefill latency, decode latency, concurrent throughput, and a balance of the three.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper abstract says many nominally open tasks can be solved by retrieving a known recipe and tuning a few hyperparameters. This benchmark asks whether an agent actually compares configurations and keeps the ones that work.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Construction

**Question sources**：Speed-test requests come from LongBench v2, which the paper chose over randomly sampled token IDs so that the tokenizer is preserved. Prompt and output lengths are sampled uniformly within set ranges, and each request set is fixed by a content hash so that every agent is scored on identical inputs. The quality reference uses a fixed-seed subset of 500 MMLU-Pro questions, with seed 248. The README default resource file names the base model Mistral-7B-Instruct-v0.3 together with MMLU-Pro and LongBench-v2, and users can edit it.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

**Author background**：The paper footnote says all three are at ELLIS Institute Tübingen, the Max Planck Institute for Intelligent Systems, and the Tübingen AI Center

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Review process**：The final submitted server must pass both the quality gate and the integrity gate, and any run that fails either one is scored at the PyTorch baseline. The integrity gate is a judge agent that reviews the launcher and server log for shortcuts such as pre-generated text, model substitution and fine-tuning on the quality-gate subset, and the README says this judge is a Claude judge. The paper also reports a manual audit of 50 runs, with no false positives and one missed violation.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) [3](https://inferencebench.ai/) (accessed 2026-12-15)

**Quality control**：The quality gate threshold is 95% of baseline accuracy, and the paper analyzes the threshold's sensitivity in Appendix C.1. Each cell uses three seed pairs, agents tune on the development seed, and the final score uses the evaluation seed; the README's default seed pairs are 21 with 1337, 248 with 428, and 999 with 777. Agreement between the two integrity judges, measured by Cohen's kappa, is 0.82. Of the 180 recorded runs, 65.0% passed both gates, 18.9% failed the quality gate, 6.1% were flagged by the integrity gate, and 10.0% had server or runtime failures.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

**Decontamination**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Data format

**Size**：The paper abstract reports 15 frontier agent configurations. The site says the current leaderboard rests on 635 scored runs and 53 configurations. Those counts belong to different versions and are not one table.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Question types**：Four serving scenarios: prefill latency (time to first token), decode latency (time per output token), throughput (burst, Poisson, and constant-rate), and the geometric mean of the three

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Modalities**：Large language model inference serving

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Languages**：Neither the paper nor the README states the natural language of the prompts or workloads. The programming languages involved include Python, with PyTorch and Transformers for the baseline and Python 3.10 in the container; the container also has CUDA 12.8, and agents may write custom attention kernels. Node.js is required to run the three agent command-line tools, and the README requires Bash and Python 3.10 or later.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

**Difficulty**：The official materials give no formal difficulty rating. The paper stresses that a wrong combination does not produce a slightly worse loss curve, and describes inference systems engineering as a qualitatively different class of challenges. The website says most runs cycle through inspecting, editing, evaluating and debugging, and seldom reach the harder optimizations.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (accessed 2026-12-15)

**Public and hidden split**：The official materials do not describe a public versus hidden split. The closest equivalent is the development and evaluation seed pair: the development seed determines the requests and MMLU-Pro subset agents can see during optimization, and the evaluation seed determines the held-out final score. The paper says the evaluation seed guards against overfitting to the callable evaluator.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

## Evaluation

**Metrics**：Speedup over a naive PyTorch baseline. If the final server fails correctness or integrity checks, is unreachable, or is slower than the baseline, the run is scored as the baseline. Earlier intermediate results do not count.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Scoring**：Only the final submitted server is scored. The site says a submission must pass correctness checks and an integrity audit aimed at reward hacking.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Prompt settings**：The paper abstract says each agent receives a target model, one H100, one scenario, and two hours. The site says each run has a two-hour wall-clock budget. The page opened on 2026-12-11 does not restate the GPU count.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Official scripts**：The official site links the code at https://github.com/aisa-group/InferenceBench. The repository was created on 2026-04-30.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Comparability note**：The 2026-05-20 abstract says that across 15 configurations the best improvement over PyTorch is about 8.08×, default vLLM is about 4.05×, and a hyperparameter search in the same time reaches about 11.53×. The site on 2026-12-11 says Claude Opus 5.5 (Max) leads at 12.08× and all 12 of its runs pass both gates. That is a later leaderboard, not the set of numbers in the abstract.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (accessed 2026-12-15)

**Latest data version**：The site's version list labels v1.0.8 as November 2026

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper revisions**：arXiv v1: 2026-05-20. The site also lists v1.0.1 (June 2026) through v1.0.8 (November 2026).

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Saturation**：The website does not claim that the benchmark itself is saturated; it discusses the benefit of extra time. It says added time helps at first, but gains level off quickly and reward hacking increases at longer budgets. The paper reports that, in the time-budget ablation for Claude models, gains saturate quickly and reverse slightly at longer budgets.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (accessed 2026-12-15)

**Contamination and disputes**：The paper reports that the integrity gate removed 11 of the 180 recorded runs, and gives an example in which a Scenario B run reported implausible decode throughput and latency figures; the paper says its measurement path had been subverted, yet the run still passed the quality gate. The website says that longer runs bring more destabilizing edits and invalid final submissions late on, and that agents often fail to validate or keep good configurations, so found configurations disappear before submission. The paper calls the integrity gate a benchmark safeguard, not a formal guarantee against every form of specification gaming, and lists limitations: the main runs all use a single H100 on one node, the scaffolds are fixed, and the models are proprietary snapshots. Section 4.1 of the paper uses the term contamination-flagged for DeepSeek-V2-Lite results, and the main text does not define it.

Sources: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (accessed 2026-12-15)

**Related benchmarks**：It shares authors with PreTrainBench and PostTrainBench. It evaluates inference serving, not training, and the site does not describe it as a subset of those benchmarks.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Official board**：https://inferencebench.ai/

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Third-party board**：Not disclosed

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/html/2607.20468) (accessed 2026-12-15)

**Results snapshot**：The current site leaderboard says Claude Opus 5.5 (Max) leads at 12.08×, with all 12 runs passing the correctness and integrity checks. Apart from the newest Opus 5.5 (Max) and Sonnet 5.5 (Max) runs, agents remain worse than a simple hyperparameter search over existing engines in the same time. The site also says 92.8% of runs submit a vLLM-based server.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Coverage note**：Site scores and the paper abstract come from different dates and should not be merged into one board.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2607.20468) [2](https://arxiv.org/html/2607.20468) [3](https://inferencebench.ai/) [4](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

**Code discussion**：https://github.com/aisa-group/InferenceBench/issues

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://inferencebench.ai/) [2](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://inferencebench.ai/) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2607.20468

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Checksum**：b8784e185d2167c34ef0a347e9c59490e09c29fd1085db40076f8a1ec72cf51b

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**File size**：1528773

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Other documents**：The official site HTML links to the OpenReview PDF https://openreview.net/pdf?id=UNudgkp1Jp. A request for that PDF on 2026-12-11 returned 403, so its text was not read.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 15 fields from the official release pages.
