# CAE-Bench

A benchmark for whether AI agents can develop reusable computer-aided engineering solvers that generalize to unseen inputs. The RC7 release has 80 computational tasks: 13 prescribed-PDE tasks, 43 fluid-mechanics tasks, and 24 fixed-problem tasks adapted from CFDCodeBench without held-out cases. Among 12 models, GPT-6.1 Sol scores 65.24 overall at medium effort, but only 50.35 on the 56 tasks with varying physical inputs; a solver can score full marks on public cases and 0 on held-out cases. Code is released under Apache 2.0.

## Basic information

**Short name**：CAE-Bench

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Full name**：CAE-Bench: Benchmarking AI Agents for Reusable CAE Solver Development

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Version**：RC7; 80 computational tasks

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Paper version**：arXiv:2611.21273v1 (first submitted 2026-11-16); results use the RC7 release

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Release date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Tags**：computer-aided engineering; PDE solvers; fluid mechanics; agent code generation

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the Creative Commons Attribution 4.0 International license. The official code repository uses Apache License 2.0.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.21273

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Code**：https://github.com/AXeonV/CAE-Bench

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Dataset**：https://github.com/AXeonV/CAE-Bench

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Homepage**：The official homepage is https://cae-bench.github.io/, which the code repository README lists as its homepage. The page shows only the tagline 'Reusable solvers. Changing inputs.' and nothing else.

Sources: [1](https://cae-bench.github.io/) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

**Paper title**：CAE-Bench: Benchmarking AI Agents for Reusable CAE Solver Development

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：Southern University of Science and Technology; Eastern Institute of Technology, Ningbo; and Peking University

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Partners**：The paper lists no partner institutions. Its acknowledgments thank the High Performance Computing Platform of Eastern Institute of Technology, Ningbo for computing resources, and Wei Zhang of Southern University of Science and Technology for access to a Titan workstation.

Sources: [1](https://arxiv.org/html/2611.21273v1) (accessed 2026-12-15)

**Authors**：Zhiyu Zhou, Tianyou Liu, Xinping Yang, Yiyao Liu, Jiayi Dong, Yihan Lin, Haokai Ye, Yifan Lu, Zeyu Dong, Yansong Li, Shengqi Zhang (11 authors; Zhiyu Zhou and Tianyou Liu contributed equally; corresponding author Yansong Li)

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Maintainer**：Neither the paper nor the homepage gives a maintainer organization or name. The code repository owner is the GitHub account AXeonV, the RC7 release page shows the GitHub account JimZhouZZY as the releaser, and the Hugging Face dataset owner is the account jimzhouzzy2006.

Sources: [1](https://github.com/AXeonV/CAE-Bench) [2](https://github.com/AXeonV/CAE-Bench/releases/tag/caeoj-qbank-20261029-rc7) [3](https://huggingface.co/datasets/jimzhouzzy2006/CAE-Bench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether an agent can develop a reusable CAE solver from a few public cases and generalize to held-out cases whose geometry, materials, initial states or boundary conditions were not seen during development, rather than writing a one-off solver for fixed inputs.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper argues that prior benchmarks mostly test solver development or simulation on a given problem or given inputs, whereas an industrial CAE solver must generalize to inputs withheld during development. If those inputs are visible, an agent could even store the answer.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Construction

**Question sources**：RC7 contains 80 computational tasks: 13 prescribed-PDE tasks, 43 fluid-mechanics tasks, and 24 fixed-problem tasks adapted from CFDCodeBench, which have no held-out cases and are reported separately. References come from analytical solutions, existing datasets and established simulation software.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

**Review process**：The paper does not describe a task review process. Section 5 notes that some reference results have no independent check of their numerical accuracy. Appendix B.3 says the authors do not promise that all reference data are credible enough. Appendix A.2 says the validator neither verifies nor corrects physical results.

Sources: [1](https://arxiv.org/html/2611.21273v1) (accessed 2026-12-15)

**Quality control**：Each case has inputs and a scoring reference. Public cases provide inputs and format-correct template outputs with random values during development; held-out cases are used only for evaluation. Evaluation calls the solver entry point solve.py. Infrastructure tests are excluded from the final report.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Decontamination**：Held-out cases are inaccessible during development. Public example outputs are randomized and supply format only. Fixed-problem tasks have no held-out cases and are reported separately from tasks with varying inputs.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Data format

**Size**：RC7: 80 computational tasks, comprising 13 prescribed-PDE tasks, 43 fluid-mechanics tasks and 24 fixed-problem tasks. Tasks with varying physical inputs number 56.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Question types**：Agent development of a reusable solver, evaluated on public and held-out cases

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Modalities**：Task instructions, DATA.md, CONTRACT.md, HDF5 and Gmsh mesh files, physical setup in problem.json, and numerical field outputs

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) [3](https://huggingface.co/datasets/jimzhouzzy2006/CAE-Bench) (accessed 2026-12-15)

**Public and hidden split**：Public cases are used in development and evaluation; held-out cases are used only for evaluation. The 24 fixed-problem tasks have no held-out cases. A data format and SDK support task registration and evaluation on a researcher’s own infrastructure.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Evaluation

**Metrics**：The score of each task is the mean of its case scores; the headline is the equal-weight mean of task scores on a 0–100 scale. Results are reported for varying-input, prescribed-PDE, fluid-mechanics, fixed-problem and overall columns.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Scoring**：An agent that fails to submit a solver scores 0. Many zero scores come from failing accuracy checks after a successful, correctly formatted run. The paper also compares reasoning-effort settings and reports mean API cost per task.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Prompt settings**：The agent framework is mini-swe-agent 2.4.6, and its initial prompt consists of the task instructions, DATA.md and the shared CONTRACT.md. Reasoning effort varies by model: OpenAI Luna models were tested at none, low, medium, high, xhigh and max, and other models at one or more of low, medium, high or thinking. Agents use a shell to read and write files and run programs, with network access only during development and a 30 to 120 minute development limit, on 8 vCPUs and 24 GiB of memory per agent, and evaluation runs without network access; the paper does not state an iteration limit.

Sources: [1](https://arxiv.org/html/2611.21273v1) (accessed 2026-12-15)

**Official scripts**：https://github.com/AXeonV/CAE-Bench

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Comparability note**：The paper says scores reflect only the selected cases. Held-out source data may have appeared in training data, and public and held-out cases differ in inputs, so score gaps cannot be attributed solely to withholding. Gemini models ran locally with Harbor while other models ran on Hugging Face Jobs, and Qwen3.8-Flash at medium effort has 79 of 80 reports. The authors state that they cannot access Claude-series models in China, so these were not evaluated.

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://cae-bench.github.io/) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

**Latest data version**：RC7

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Paper revisions**：Only arXiv v1 is available; the first submission date is 2026-11-16. A date line in the PDF reads 17 November 2026; the official first-public date is the arXiv submission date. The evaluation snapshot corresponds to RC7.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Saturation**：Not saturated. GPT-6 Sol, GPT-6.1 Sol and GPT-6 Astra score full marks on all 24 fixed-problem tasks, but only 39.90, 50.35 and 49.79 on tasks with varying physical inputs. A solver may score full marks on all public cases of a task and 0 on at least one held-out case.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Contamination and disputes**：The authors state that they could not evaluate Claude models because of access restrictions. Higher reasoning effort is not always better: GPT-6 Luna scores 42.25 on varying-input tasks at xhigh and 38.18 at max, failing to submit a solver on 17 tasks. Seeing fixed inputs during development would allow answer memorization, which is why held-out cases exist.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Related benchmarks**：The official sources disclose no benchmark derived from CAE-Bench, and the README mentions no derivative benchmarks or forks, with the repository showing 0 forks. The upstream sources the paper uses include 24 fixed problems adapted from CFDCodeBench and 11 tasks adapted from PDEBench, comprising 210 cases.

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) [3](https://cae-bench.github.io/) [4](https://github.com/AXeonV/CAE-Bench/releases/tag/caeoj-qbank-20261029-rc7) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21273v1) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

**Results snapshot**：All author-run on 12 models across reasoning settings. In Table 4, at medium or high effort, the highest overall score is 65.24 for GPT-6.1 Sol medium, then 64.85 for GPT-6 Astra medium and 62.49 for Gemini 4 Argon medium. GPT-5.6 Sol leads prescribed-PDE tasks at 87.27, and GPT-6.1 Sol leads fluid-mechanics tasks at 40.25. The lowest overall score is 27.10 for GLM-5.3-Flash high.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Coverage note**：Task counts come from the introduction and Section 2; model scores come from Table 4 and Sections 4.2–4.3. Full reproduction notes are in Appendices B and C.

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Contact

**Public email**：Corresponding author Yansong Li: ysli@eitech.edu.cn

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Code discussion**：https://github.com/AXeonV/CAE-Bench/issues; repository metadata recorded 6 open items on 2026-11-19 (this count may include pull requests).

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Official social accounts**：Not disclosed

Sources: [1](https://cae-bench.github.io/) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://cae-bench.github.io/) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.21273

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Checksum**：f597ba3143097044093415ccd92d52fc2bcb8a2a64053752592d9bdcf4544653

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**File size**：402893

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

**Other documents**：The repository provides a data format and SDK for task registration and evaluation. The arXiv abs page lists a source size of about 5,060 KB, which differs from the 402,893-byte generated PDF; the downloaded PDF is complete (17 pages, valid EOF).

Sources: [1](https://arxiv.org/abs/2611.21273) [2](https://github.com/AXeonV/CAE-Bench) (accessed 2026-11-19)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 14 fields from the official release pages.
