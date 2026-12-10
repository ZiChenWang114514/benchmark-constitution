# InferenceBench

Asks coding agents to optimize large language model inference serving in about two hours. Four scenarios cover prefill, decode, throughput, and all three together. The paper is arXiv:2607.20468 from 2026-05-20, and the website leaderboard has since moved to v1.0.8 in November 2026.

## Basic information

**Short name**：InferenceBench

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Full name**：InferenceBench: a benchmark for open-ended LLM inference optimization by AI agents

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Version**：The site labels v1.0.8 (November 2026). The paper is arXiv:2607.20468v1 (2026-05-20).

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper version**：arXiv:2607.20468v1 (2026-05-20)

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Release date**：2026-05-20

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Section**：代码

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

**Partners**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Authors**：Jehyeok Yeon, Ben Rank, and Maksym Andriushchenko

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Maintainer**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Funders**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Design goals

**Capabilities tested**：Within a fixed time, deliver an OpenAI-compatible inference server and improve speed over a PyTorch baseline. Scenarios separate prefill latency, decode latency, concurrent throughput, and a balance of the three.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper abstract says many nominally open tasks can be solved by retrieving a known recipe and tuning a few hyperparameters. This benchmark asks whether an agent actually compares configurations and keeps the ones that work.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Construction

**Question sources**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Author background**：The paper footnote says all three are at ELLIS Institute Tübingen, the Max Planck Institute for Intelligent Systems, and the Tübingen AI Center

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Review process**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Quality control**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Decontamination**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Data format

**Size**：The paper abstract reports 15 frontier agent configurations. The site says the current leaderboard rests on 635 scored runs and 53 configurations. Those counts belong to different versions and are not one table.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Question types**：Four serving scenarios: prefill latency (time to first token), decode latency (time per output token), throughput (burst, Poisson, and constant-rate), and the geometric mean of the three

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Modalities**：Large language model inference serving

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Languages**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Difficulty**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Public and hidden split**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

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

**Checked on**：2026-12-11

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Latest data version**：The site's version list labels v1.0.8 as November 2026

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Paper revisions**：arXiv v1: 2026-05-20. The site also lists v1.0.1 (June 2026) through v1.0.8 (November 2026).

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Saturation**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Contamination and disputes**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Related benchmarks**：It shares authors with PreTrainBench and PostTrainBench. It evaluates inference serving, not training, and the site does not describe it as a subset of those benchmarks.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Official board**：https://inferencebench.ai/

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Third-party board**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Results snapshot**：The current site leaderboard says Claude Opus 5.5 (Max) leads at 12.08×, with all 12 runs passing the correctness and integrity checks. Apart from the newest Opus 5.5 (Max) and Sonnet 5.5 (Max) runs, agents remain worse than a simple hyperparameter search over existing engines in the same time. The site also says 92.8% of runs submit a vLLM-based server.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Coverage note**：Site scores and the paper abstract come from different dates and should not be merged into one board.

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

## Contact

**Public email**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Code discussion**：https://github.com/aisa-group/InferenceBench/issues

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Official social accounts**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

**Privacy policy**：Unverified

Sources: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (accessed 2026-12-11)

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

2026-12-11: Initial filing.
