# ARE-bench

A research-agent benchmark of 75 tasks drawn from real researcher sessions with replayed workspaces, spanning seven research stages and scored by 1,173 binary checklist items. The paper reports the strongest model, GPT-6.1-Sol, passing every item on only 66.2% of tasks.

## Basic information

**Short name**：ARE-bench

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Full name**：ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Version**：arXiv:2611.14364v1; 75 tasks, 1,173 checklist items

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Paper version**：arXiv:2611.14364v1 (first submitted 2026-11-10)

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Release date**：2026-11-10

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Tags**：research agents; stateful workspaces; checklist scoring; long-horizon tasks

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.14364

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) [3](https://arebench.com) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com/#/tasks) [3](https://arebench.com) (accessed 2026-12-15)

**Homepage**：https://arebench.com

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Paper title**：ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Shanghai Artificial Intelligence Laboratory

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Partners**：Fudan University, East China Normal University, Shanghai Jiao Tong University, Renmin University of China, Peking University

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Authors**：Jiahang Lin, Wanying Ren, Wanghan Xu, Huayu Sha, Yang Shu, Zhonghang Lu, Chengjun Pan, Yi Dong, Shichun Liu, Yuyang Hu, Shihan Dou, Honglin Guo, Huijie Lv, Pujun Zheng, Zhe Sun, Yuankai Ying, Yiding Wang, Jiahao Chen, Zhixiong Yang, Dingbo Yuan, Yicheng Zou, Zhecan Wang, Guoxiu He, Xiaoyu Xing, Qi Zhang, Tao Gui, Xuanjing Huang (27 authors)

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arebench.com) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

## Design goals

**Capabilities tested**：Whether research agents can advance one step of an ongoing project while respecting earlier session decisions and handling workspaces with unfinished files, outdated versions and failed attempts.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that many research-agent benchmarks emphasize standalone tasks and self-contained workflows in clean or curated workspaces, whereas real requests depend on earlier decisions and messy workspace state, so high scores do not necessarily mean reliable delivery.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

## Construction

**Question sources**：Tasks come from real researcher sessions, paired with in-project workspaces replayed to the moment of the request.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Author background**：The paper says the tasks come from the sessions and project workspaces of recruited researchers. It gives no number of researchers and no disciplines, career stages, titles or institutions. The workflow has three roles: a curator selects researcher sessions, a builder compiles each request into visible instructions, replays the workspace and produces the checklist, and a validator tests each task. The paper does not say whether people or automated systems fill these roles, but it states that writing rubrics remains a human judgment process and that, in human review, the task author checks every failed item.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) (accessed 2026-12-15)

**Review process**：A three-stage pipeline: the Curator normalizes raw sessions, verifies requirements against the full interaction and labels them by a requirement taxonomy; the Builder compiles the request and still-valid history into the instruction, replays the workspace and compiles a hidden rubric into a binary checklist; the Validator calibrates the judge, checks the package, runs actors and sends every task to human review, returning failures to the Builder.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Quality control**：An empty delivery should score near zero and a fabricated delivery that looks complete should score clearly below actor runs; every label cites quoted evidence, and all quotes are audited against the source.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Decontamination**：The rubric and a provenance package (raw wording, source turns, path mappings, replay logs and anonymization decisions) form the hidden evaluation set.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

## Data format

**Size**：75 tasks across seven research stages (Survey, Design, Data and Env., Code, Execution, Analysis, Writing), 33 requirements and 150 sub-requirements, with 1,173 binary checklist items (15.6 per task on average)

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Question types**：Multi-step research requests in real workspaces

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Modalities**：Text, code and files

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Languages**：Unverified

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Difficulty**：Curation rule S2 requires selected tasks to be of medium or high difficulty. By stage, the design and execution stages rank among the hardest for every model. The paper reports the per-stage instance success rate (Table 9) and the gap between the best and worst model in each stage (Table 10).

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) (accessed 2026-12-15)

**Public and hidden split**：The paper does not describe a split into public and hidden parts and gives no task counts for either part. It says the rubrics and provenance package form the hidden evaluation set, and that the provenance package is access-controlled and kept out of agent inputs. It also says only the workspace files needed to reproduce each task are released, without stating which of the 75 tasks are public.

Sources: [1](https://arxiv.org/html/2611.14364v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Instance success rate (share of tasks with every checklist item passed); checklist item success rate (partial credit)

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Scoring**：Three rollouts per task; each verifiable checklist item is pass or fail, excluding non-triggered conditional items.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Prompt settings**：Agent harness: GPT-6.1-Sol uses Codex, and the other models use Claude Code. The harness versions used for GPU and research batches are Codex 0.118.0 or Claude Code 2.1.283, and no version is given for CPU batches. CPU tasks run in E2B sandboxes or Docker, and GPU tasks run in Docker. Time limits are 30 minutes to 6 hours for CPU tasks and 2, 3, 4, 6 or 48 hours for GPU tasks; a run that reaches its limit is scored on the artifacts delivered by then. Each model runs three rollouts per task. The main text gives no system prompt, turn limit, sampling temperature or reasoning setting.

Sources: [1](https://arxiv.org/html/2611.14364v1) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (accessed 2026-12-15)

**Comparability note**：The paper notes that GPT-6.1-Sol runs with Codex while the other models run with Claude Code, so cross-model differences reflect the model and the harness together. It also notes that source sessions may over-represent certain projects, tools or researcher groups, so the scores should be read as evidence about the released task distribution rather than as a universal measure of scientific ability. Replay can lose context, anonymization can remove clues, and the checklist evaluator can miss evidence or over-credit plausible claims. GLM-5.3 issues the verdicts, and deepseek-v4.1-flash-1017 and qwen3.8-flash serve as judges in a sensitivity analysis.

Sources: [1](https://arxiv.org/html/2611.14364v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) [3](https://arebench.com) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arebench.com) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-10 17:21:31 UTC.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Saturation**：Not saturated: the strongest model reaches 66.2% instance success; Design and Execution are among the hardest stages for every model.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Contamination and disputes**：The paper finds that checklist item success spans only 13.1 points across models while instance success spans 40.4 points, so models satisfy most items but differ in meeting all of them; stage rankings diverge from overall rankings.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Official board**：The official leaderboard is on the project homepage at https://arebench.com/#/leaderboard

Sources: [1](https://arebench.com) [2](https://arebench.com/#/leaderboard) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arebench.com/#/leaderboard) [2](https://arxiv.org/abs/2611.14364) (accessed 2026-12-15)

**Results snapshot**：Author-run on seven frontier models with three rollouts per task. GPT-6.1-Sol reaches 66.2% instance success and Claude Opus 5.5 56.9%; the other five stay below 40%, and Qwen3.8-27B reaches only 25.8%.

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Coverage note**：The results reported in the paper are the authors' own runs, covering seven frontier models with three runs per task. Table 3 of the paper lists the archived model identifiers, such as gpt-6.1-sol, claude-opus-5-5 and kimi-k3. The homepage states that testing another model requires contacting the official email address.

Sources: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (accessed 2026-12-15)

## Contact

**Public email**：Contact email stated on the official homepage: 25213050261@m.fudan.edu.cn

Sources: [1](https://arebench.com) (accessed 2026-11-19)

**Code discussion**：Not disclosed

Sources: [1](https://arebench.com) [2](https://arxiv.org/abs/2611.14364) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arebench.com) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arebench.com) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.14364

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Checksum**：fb8f375d824ed5d301f0bfce44f2ed96306665d4c865c562c8a635adb27d7f4c

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**File size**：1490259

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

**Other documents**：Project page: https://arebench.com

Sources: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (accessed 2026-11-16)

## Changelog

2026-11-16: Latest review; 2026-11-19: Added public contact emails; 2026-12-15: Filled 17 fields from the official release pages.
