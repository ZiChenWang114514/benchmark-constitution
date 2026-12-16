# Spec2Repo

Generates a software repository from a behavioral specification and an empty workspace: 150 tasks in five languages, 16,597 tests, and 1,962 capabilities. The metric is the functional completion rate, the fraction of capabilities that pass every test.

## Basic information

**Short name**：Spec2Repo

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Full name**：Spec2Repo: benchmarking coding agents on software generation from behavioral specifications

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Version**：arXiv:2612.13254v2; 150 tasks

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Paper version**：arXiv:2612.13254v2（2026-12-08）

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Release date**：2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Section**：Code

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Tags**：repository-level code generation; behavioral specifications; functional completion rate

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**License**：The paper is licensed CC BY 4.0 on arXiv

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.13254

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Code**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Homepage**：https://openenvision.github.io/Spec2Repo

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Paper title**：Spec2Repo: Benchmarking Coding Agents on Software Generation from Behavioral Specifications

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Appendix A of the paper states that Chuan Xiao and Zhengbo Jiao conceived and led the project. The project page lists three affiliations: AIDATA (Alibaba Group), Qwen (Alibaba Token Hub) and DAMO Academy (Alibaba Group).

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Partners**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Authors**：The paper has 47 authors, listed in the order shown on the arXiv page: Chuan Xiao, Zhengbo Jiao, Yiming Cheng, Juanxi Tian, Weiwei Xu, Bingxiang He, Hongyu Xian, Zhikang Chen, Chenhang Cui, Rui Huang, Jiadong Hou, Zhiqian Li, Junming Liu, Tailai Chen, Yuxin Tang, Yanghao Zhou, Jiahao Ni, Yangfu Li, Yanhan Zhou, Chenyu Liu, Zijian Zhou, Kaijie Zhang, Weidong Tang, Xin Yan, Qinglong Wang, Tianle Pu, Lingxiao Jing, Bofan Zhu, Zifan Zhang, Tianyi Jiang, Baojie Wang, Haizhao Fan, Fushun Cui, Qinlei Xie, De Hua, Chenxu Zhang, Jianghan Shen, Haitian Li, Mingyu Luo, Shanyu Rong, Wanhua Li, Zhijiang Guo, Mouxiang Chen, Qi Wang, Jingyuan Zhang, Wei Wang and Bing Zhao. The project page marks Chuan Xiao and Zhengbo Jiao as project leads, Wanhua Li, Zhijiang Guo, Mouxiang Chen, Qi Wang, Jingyuan Zhang and Wei Wang as senior advisors, and Bing Zhao as corresponding author.

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Maintainer**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/abs/2612.13254) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Generate a multi-component software repository, checked only through its declared public interface, from a behavioral specification and an empty workspace

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper moves evaluation from snippet-level code generation to specification-constrained repository implementation, and scores capabilities rather than a single pass count

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

## Construction

**Question sources**：Tasks come from open-source GitHub projects. Selected repositories must be sizable (each several thousand lines of code), coordinate multiple components, expose multiple public views, ship tests that run offline, and carry low memorization risk. Libraries whose core behavior is defined by a widely known public standard are excluded.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Author background**：The paper does not describe the individual professional background of the task writers. Specifications and tests were drafted with language model assistance and then manually inspected by the authors, and ten authors each took 15 of the 150 problems. Appendix A credits Chuan Xiao, Zhengbo Jiao, Yiming Cheng, Juanxi Tian, Bingxiang He and Weiwei Xu.

Sources: [1](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Review process**：Specifications and tests were first drafted with language model assistance and then manually inspected by the authors. Ten authors divided the 150 problems, 15 each.

Sources: [1](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Quality control**：Quality control is one stage of a five-stage construction pipeline: project sampling, specification writing, test construction, quality control and release. Each test must pass on the reference implementation, fail on an interface-only stub, and trace to a stated requirement. Quality control runs three checks, solvability, non-triviality and specification alignment, and a failure returns the task to an earlier stage. Static checks also reject tests that call symbols outside the declared public interface.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Decontamination**：To guard against passing tests by reproducing memorized code, the paper argues that recalling source code from training data is not enough to pass these tests. Problems derived from well-known open-source projects therefore have their specifications edited to depart from upstream behavior in several places before any model is evaluated, and the edited tests are called mutated test cases. The reference solution is patched to match and must pass them, while the upstream library must fail them. The paper's example is the agate task, where the specification requires nulls last in both sort orders but upstream agate puts them first in descending order, so two tests fail on upstream and pass on the patched reference. The paper reports no counts of excluded projects, mutations or recall rates.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

## Data format

**Size**：150 tasks, five programming languages, 16,597 test cases, and 1,962 capabilities

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Question types**：Repository generation from a behavioral specification; tests check the declared public interface

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Modalities**：Text specifications and code repositories

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Languages**：Five languages, 150 tasks in total: Python 67, TypeScript 28, Rust 24, Java 17 and Go 14 tasks.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Difficulty**：The paper gives no explicit difficulty levels and reports only task size statistics. Per-task medians are 3,796 specification words, 97 tests and 12.5 capabilities, with ranges of 1,078 to 18,287 words and 2 to 28 capabilities. The project page also gives a median of 8 cross-view invariants.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Public and hidden split**：The paper describes no public and hidden split and no train or test split. All test cases are hidden, and the agent never sees the test cases or the reference solution. The project page states that the tasks and hidden tests are not publicly released.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

## Evaluation

**Metrics**：Functional completion rate: a capability counts only when all of its test cases pass

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Scoring**：The primary metric is functional completion rate (FCR): a capability counts as complete only when all of its hidden tests pass, and partial pass rates earn no credit. FCR is computed as FCR(P) = (1/|C|) Σ_c ∏_{t∈T_c} r(t,P), the share of capabilities that are complete. The paper also reports test pass rate, the number of fully resolved tasks (all tests pass) and the number of almost-resolved tasks (at most one capability undelivered).

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://arxiv.org/abs/2612.13254) (accessed 2026-12-15)

**Prompt settings**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Official scripts**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Comparability note**：The CLI agent differs by model: GPT 5.6 Sol uses Codex CLI, the other models use Claude Code, and every model is also run under mini-swe-agent. mini-swe-agent has a maximum output of 32,768 tokens, while the two CLI agents use their default maximum output. All models use high reasoning effort, and Claude Opus 5 also uses adaptive thinking.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.13254v2; 150 tasks

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Paper revisions**：v2: arXiv version dated 2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Saturation**：The paper and project page make no saturation judgment. Among the published results, the best configuration reaches 73.2% functional completion rate (Claude Opus 5 with mini-swe-agent), 13 of 150 tasks (8.7%) are fully resolved, and 118 tasks are resolved by no configuration.

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Contamination and disputes**：Appendix F of the paper only describes the construction measures above and reports no numerical results for contamination checks or recall rates. In the paper and project page reviewed, no public disputes or errata are recorded.

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.13254v2) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Official board**：The leaderboard section of the project page (on-page anchor #leaderboard) is at https://openenvision.org/Spec2Repo/. It ranks 12 configurations, six models each under two scaffolds, by functional completion rate. Evaluation of a model or scaffold requires contacting the authors.

Sources: [1](https://openenvision.org/Spec2Repo/) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Results snapshot**：The paper reports a large-scale evaluation of six frontier language models. Per-model functional completion rates were not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Coverage note**：Results are the authors' evaluation, not an independent third-party board

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

## Contact

**Public email**：The project page lists two email addresses: frostlin2005@gmail.com for evaluation requests, and xiongdao@alibaba-inc.com as the footer contact.

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://openenvision.org/Spec2Repo/) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) [2](https://arxiv.org/html/2612.13254v2) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://openenvision.org/Spec2Repo) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.13254

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Checksum**：09f921588ef439e4ef232ed9d76ceba9f3a36af402b3feaee825b536b4b63d58

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**File size**：1361226

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13254) [2](https://arxiv.org/pdf/2612.13254) [3](https://openenvision.github.io/Spec2Repo) (accessed 2026-12-11)

**Other documents**：The project page provides a BibTeX citation entry and the DOI 10.13140/RG.2.2.35899.86567.

Sources: [1](https://openenvision.org/Spec2Repo/) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 28 fields from the official release pages.
