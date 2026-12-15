# ComplexIF

ComplexIF tests multi-turn, multi-constraint instruction following, with 1,245 program-verifiable tasks and 1,471 rubric tasks. The paper reports that the strongest model, Gemini 3.1 Pro, has a verifiable task-level pass rate of only 48.4%, with a 14-model average of 25.1%, and that no model leads on both the verifiable and rubric splits.

## Basic information

**Short name**：ComplexIF

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Full name**：ComplexIF, a challenging multi-turn, multi-constraint instruction-following benchmark

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Version**：arXiv:2611.29775v1; 1,245 verifiable-split tasks and 1,471 rubric-split tasks

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Paper version**：arXiv:2611.29775v1（2026-11-22）

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Release date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Section**：Language

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Tags**：Instruction following; Multi-turn dialogue; Multiple constraints; Verifiable and rubric scoring

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**License**：The paper is distributed on arXiv under CC BY 4.0; the authors plan to release ComplexIF for public evaluation but do not publish a license for the benchmark itself. Upstream benchmarks used in construction include MIT, Apache-2.0 and CC BY-NC 4.0 licences. The code URL given in the paper was an empty repository on 25 November 2026.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.29775

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Code**：The paper lists https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark and says it plans a public evaluation release; on 25 November 2026 the repository was empty and had no README or license

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Dataset**：The paper says it plans to release the benchmark for public evaluation, but no published dataset page was found on 25 November 2026

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/html/2611.29775v1) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

**Paper title**：ComplexIF: A Challenging Multi-Turn, Multi-Constraint Instruction-Following Benchmark

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：University of Utah

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Partners**：New York University, George Washington University, Google DeepMind and the University of Pennsylvania (per the author affiliations)

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Authors**：Zhichao Xu, Bingsen Chen and Yawei Wang (equal contribution), with Tao Li, Haoyu Wang, Dan Roth and Vivek Srikumar

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/html/2611.29775v1) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether language models can satisfy several constraints at once in a multi-turn conversation. The benchmark has two complementary splits: a verifiable split of format constraints checked by programs, and a rubric split of semantic instructions, such as tone or audience, checked by an LLM judge.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper argues that widely used benchmarks such as IFEval are approaching saturation, are mostly single-turn, carry few constraints, and usually test either format constraints or semantic instructions, so they do not reflect realistic use in which constraints arrive across turns, must hold jointly, and often mix both kinds.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Construction

**Question sources**：Verifiable-split seed requests come from InFoBench, StructFlowBench and the first turns of Multi-IF, with constraints from the IFBench test set; rubric seeds come from AdvancedIF. A user-simulator LLM synthesizes the user side of the conversation, and constraints are rewritten into turns and checked by a program. Generators are GPT-5.4 (1,010 tasks) and Claude Opus 4.6 (235 tasks).

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Author background**：Affiliations are the University of Utah, New York University, George Washington University, Google DeepMind and the University of Pennsylvania. Zhichao Xu, Bingsen Chen and Yawei Wang contributed equally. No corresponding author is marked.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Review process**：Verifiable tasks use a pass@8 solvability filter: up to eight final responses are drawn and a task is kept only if at least one satisfies every constraint, so every kept task could be solved by a frontier model at construction time. The appendix notes three tasks affected by a later checker update.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Quality control**：A rewritten user turn is discarded unless a program confirms that no number or quoted phrase of the original constraint was changed or dropped. The solvability check leaves 2,243 verifiable tasks, then length filtering and balanced sub-sampling yield the final 1,245. On the rubric split, 2,044 items are labeled by a deterministic detector and 7,959 by an LLM judge; main results average three judges: Claude Opus 4.6, GPT-5.5 and GPT-OSS 120B.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/html/2611.29775v1) (accessed 2026-12-15)

## Data format

**Size**：Verifiable split: 1,245 tasks and 2,132 constraints, with 1 to 3 constraints and 4 to 10 user turns per task. Rubric split: 1,471 tasks and 10,003 items, with a median of 6 items per task (range 1 to 20), 1 to 10 user turns, and 529 tasks with a system prompt.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Question types**：Multi-turn, multi-constraint instruction following: format constraints checked by Python programs on the verifiable split, and semantic instructions checked by an LLM judge on the rubric split.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Modalities**：Text

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Difficulty**：The authors say difficulty comes mainly from satisfying several constraints at once rather than from conversation length; with three constraints, most models keep about a third of their single-constraint pass rate.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Public and hidden split**：The paper says it plans a public evaluation release; on 25 November 2026 the official repository was empty, and no separate hidden split is described.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Evaluation

**Metrics**：Task-level pass rate (every constraint must be satisfied) and constraint-level pass rate; the rubric split also reports item-level satisfaction.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Scoring**：Verifiable constraints are decided by Python programs. Rubric items are scored by three LLM judges and averaged. Figure 2 reports task-level and constraint-level pass rates on both splits with 95% confidence intervals.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Prompt settings**：Fourteen proprietary and open-weight models are evaluated. Decoding settings are in Appendix B. The authors also study reasoning on three open-weight models whose reasoning setting can be controlled.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Official scripts**：The paper lists https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark ; on 25 November 2026 the repository was empty and no usable evaluation scripts were present.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Comparability note**：The verifiable split covers one to three constraints and four to ten user turns. Rubric scores depend on the judge, though the authors say model rankings stay stable. A new model can be compared with these results from its final responses and the same checkers and judges.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/html/2611.29775v1) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1; public data release is unverified

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-22

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Saturation**：Not saturated: the strongest model, Gemini 3.1 Pro, satisfies every constraint on only 48.4% of verifiable tasks, and the average over 14 models is 25.1%; the mean constraint-level pass rate is 37.5%, and only the two Gemini models exceed one half. The authors say Claude Opus 4.6 leads on the rubric split, and no model leads on both splits.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Contamination and disputes**：The paper notes three tasks affected by a later checker update. When the benchmark is released, earlier assistant turns and rubric items were generated by proprietary models and remain subject to the providers' terms of use.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.29775v1) [2](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Official board**：https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.29775v1) [2](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) [3](https://llm-stats.com/benchmarks/complexif) [4](https://benchmarklist.com/benchmarks/complexif/) (accessed 2026-12-15)

**Results snapshot**：Reported in the paper: Gemini 3.1 Pro has the highest verifiable task-level pass rate at 48.4%, with a 14-model average of 25.1% and a mean constraint-level pass rate of 37.5%. On the rubric split, models satisfy 90.6% of individual rubric items, more than twice the verifiable constraint rate; Claude Opus 4.6 leads on the rubric split, and no model leads on both. The best open-weight model, Qwen3.6 27B, already matches both Sonnet models.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Coverage note**：All results are the authors' own runs, covering 14 proprietary and open-weight models.

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

**Code discussion**：The repository's Issues tab opens, and it listed 0 open issues when checked. The README does not say how to ask questions or report problems.

Sources: [1](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark/issues) [2](https://raw.githubusercontent.com/zhichaoxu-shufe/ComplexIF-Benchmark/main/README.md) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) [2](https://arxiv.org/abs/2611.29775) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.29775

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Checksum**：8005383cfaba560812158fc9e38b3818c4409a18ccf942f4b6613b875f557ef8

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**File size**：686406

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2611.29775) [2](https://arxiv.org/pdf/2611.29775) [3](https://github.com/zhichaoxu-shufe/ComplexIF-Benchmark) (accessed 2026-11-25)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 10 fields from the official release pages.
