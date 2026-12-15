# AnalogLayoutWorld

An agentic analog layout benchmark of 40 expert-reviewed SKY130 fixed-netlist tasks in an open-source EDA environment, graded independently on design rules, layout-versus-schematic, post-layout simulation and engineering quality. The paper reports the team's internal Novara system first and GPT-6 Astra second.

## Basic information

**Short name**：AnalogLayoutWorld

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Full name**：AnalogLayoutWorld: An Open Benchmark for Agentic Analog Layout Design

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Version**：arXiv:2611.16991v1; 40 tasks

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Paper version**：arXiv:2611.16991v1 (first submitted 2026-11-12)

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Release date**：2026-11-12

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Tags**：integrated circuit design; analog layout; electronic design automation; coding agents

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.16991

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Code**：The official code repository is https://github.com/Nova-Silicon/AnalogLayoutWorld. Its description calls it the official implementation of AnalogLayoutWorld, and it is written in Python under the Apache-2.0 license. The paper itself gives no code link.

Sources: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://arxiv.org/abs/2611.16991) (accessed 2026-12-15)

**Dataset**：The paper gives no separate dataset link. The 40 tasks are in the tasks directory of the repository at https://github.com/Nova-Silicon/AnalogLayoutWorld/tree/main/tasks, and each task includes circuit inputs, instructions and testbench files. A search of Hugging Face datasets for AnalogLayoutWorld returned no results.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/tree/main/tasks) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://huggingface.co/datasets?search=AnalogLayoutWorld) [4](https://arxiv.org/abs/2611.16991) (accessed 2026-12-15)

**Homepage**：The official homepage is https://nova-silicon.github.io/, the NovaSilicon company website. Its Research section has an AnalogLayoutWorld entry that describes independent physical, electrical and layout-quality evaluation, and lists 40 expert-reviewed tasks and 13 general-purpose configurations.

Sources: [1](https://nova-silicon.github.io/) (accessed 2026-12-15)

**Paper title**：AnalogLayoutWorld: An Open Benchmark for Agentic Analog Layout Design

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Nova-Silicon Team (the paper is credited to the team)

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Partners**：The paper states no partner institutions. The acknowledgments thank the Analog Design Bench team for openly releasing circuit data, and thank researchers from Shanghai Artificial Intelligence Laboratory and Fudan University for their advice. These are acknowledgments, not statements of partnership.

Sources: [1](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

**Authors**：NovaSilicon Team (1 authors)

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Maintainer**：The maintainer is the NovaSilicon team, and the repository sits under the Nova-Silicon GitHub organization. The NovaSilicon homepage footer gives the company name as Shanghai Xinxingyuan Intelligent Technology Co., Ltd. The repository README has no maintainer information.

Sources: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [4](https://nova-silicon.github.io/) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://nova-silicon.github.io/) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether coding agents can turn fixed transistor-level netlists into device placements and interconnects and refine them with verification feedback, completing analog layout design end to end.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that agent benchmarks in IC design mostly target digital design, from functionally verified RTL generation to workload-to-GDS flows, while analog layout needs domain knowledge, geometric reasoning and iterative verification and lacked an open end-to-end evaluation.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

## Construction

**Question sources**：Circuits come from Analog Design Bench Team (2026) and Leibl et al.; each task combines a fixed SKY130 transistor-level netlist with electrical specifications and an executable validation procedure.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Author background**：Analog circuit experts contributed to task selection and to task design and review.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Review process**：The paper says analog circuit experts took part in task selection and in the design and review of netlists, specifications and validation procedures. It gives no number of reviewing experts, no review protocol and no agreement measure.

Sources: [1](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

**Quality control**：All circuits pass pre-layout simulation, giving a verified electrical baseline for layout generation.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

## Data format

**Size**：40 expert-reviewed fixed-netlist layout tasks

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Question types**：Multi-step interactive layout in an open-source EDA environment

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Modalities**：Netlists, layout files, code and tool output

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Languages**：Task instructions and documentation are available in English and Chinese. The circuit inputs are transistor-level SPICE netlists on the SKY130 process. Submissions consist of the layout file submission/layout.gds and Python source code under submission/src/. The paper does not name a programming language for the agents' scripts, and the repository's run instructions require Python 3.12 or later.

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) (accessed 2026-12-15)

**Difficulty**：The paper reports a task-level correlation of ρs = −0.73 between device count and mean task score, and concludes that larger circuits tend to be more difficult for the evaluated systems. It also reports that some systems show stronger negative correlations, with ρs from −0.82 to −0.44. The abstract states that 91.1% of attempts produce GDS layouts, while the share meeting all acceptance criteria is much lower.

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://arxiv.org/abs/2611.16991) (accessed 2026-12-15)

**Public and hidden split**：The paper and the protocol document define no public and hidden split and no held-out tasks. The protocol says agents receive only the task's public environment and instructions, and verification uses the task's own inputs and trusted tests. The repository README says each task includes circuit inputs, instructions and testbench files.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：Design rule checking, layout-versus-schematic checking, parasitic extraction and post-layout simulation, plus geometric and engineering-quality measurements, combined into a per-task score; the mean total over 40 tasks is reported

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Scoring**：Graded independently with metrics co-designed with engineers; agents freely choose design and verification workflows with their harnesses' native tools, and the environment offers no benchmark-specific tools or custom interfaces.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Prompt settings**：Table 1 of the paper labels configurations with reasoning levels, for example DeepSeek V4.1 Flash [max], while the repository documentation states that no harness sets a reasoning or effort level, except that Kimi Code sets context size and capability environment variables. Neither the paper nor the repository documentation publishes a shared system prompt or prompt template, and task instructions are available in English and Chinese. Each task gets three independent attempts, and each attempt has a 10800 second agent budget for generation, debugging and self-checks. The paper provides no shared benchmark-specific tools or MCP interfaces, so agents use the native execution tools of their own harnesses.

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/agents.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) (accessed 2026-12-15)

**Official scripts**：The official repository at https://github.com/Nova-Silicon/AnalogLayoutWorld is the official implementation under the Apache-2.0 license. It provides an alw command-line tool, where alw list shows all 40 tasks, and runs go through the Harbor framework with results written to result.json under the jobs directory. The scoring rules are in docs/protocol.md. The NovaSilicon homepage still labels evaluation code as coming soon, which does not match the run instructions in the repository, and the paper gives no separate link to evaluation scripts.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [4](https://nova-silicon.github.io/) (accessed 2026-12-15)

**Comparability note**：The paper states that all configurations face the same task collection and scoring criteria, so the contrasts are meaningful, but the text does not discuss how the harness affects results. The same model scores differently under different harnesses, for example DeepSeek V4.1 Flash [max] scores 0.1974 under Claude Code and 0.2246 under DSH. Novara is the authors' in-house system, deployed locally on the authors' cluster with no external APIs, and the paper does not say whether its evaluation was run independently. The paper states that the three-hour budget excludes grading, which begins after the agent terminates or times out.

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://arxiv.org/abs/2611.16991) (accessed 2026-12-15)

**Latest data version**：The repository has no release tags, and its Releases section is empty. Its configuration and data files are named paper-v1, for example configs/paper-v1/tasks.json and src/analoglayoutworld/data/paper-v1.json. The repository was last updated on December 1, 2026.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://github.com/Nova-Silicon) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-12 15:56:13 UTC.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Saturation**：Not saturated; the paper notes that under fixed budgets, gains depend on reasoning efficiency and on turning environment feedback into verified improvements.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Contamination and disputes**：The top score comes from Novara, an unreleased agent system developed internally by the authors' team, so it is not a like-for-like comparison with public models.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://nova-silicon.github.io/) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

**Results snapshot**：Author-run. The team's internal agent system Novara has the highest aggregate score (0.8154), followed by GPT-6 Astra (0.7483). GPT-6 Astra leads on design rule checking and all-case post-layout simulation, while Novara leads on layout-versus-schematic and credited engineering quality.

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Coverage note**：Table 1 has 14 rows, covering 13 model and harness combinations and the in-house Novara system. Each row averages three independent trials per task across the 40 tasks.

Sources: [1](https://arxiv.org/html/2611.16991v1) (accessed 2026-12-15)

## Contact

**Public email**：Contact email listed in the paper: xinxingyuan-sh@nova-silicon.com

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Code discussion**：The repository's Issues page is enabled, and it shows 0 open issues. The discussion entry point is https://github.com/Nova-Silicon/AnalogLayoutWorld/issues.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/issues) (accessed 2026-12-15)

**Official social accounts**：The NovaSilicon homepage lists no social media accounts such as X, LinkedIn or Discord. Its external links are the GitHub organization page at https://github.com/Nova-Silicon and an email address, and it also links to a WeChat article that introduces the company.

Sources: [1](https://nova-silicon.github.io/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://nova-silicon.github.io/) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.16991

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Checksum**：7e8824d78e6f7c5257c00ffe5769d8a82d28184618fd0fb63401f361796c3b3e

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**File size**：8496840

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (accessed 2026-11-16)

**Other documents**：The repository's docs directory contains protocol.md, running.md, agents.md, images.md and an index README.md. The root directory has LICENSING.md, and the README also links to THIRD_PARTY_NOTICES.md and the Chinese version README.zh-CN.md in the root. The paper's TeX source is available from arXiv at arxiv.org/src/2611.16991.

Sources: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/LICENSING.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [4](https://arxiv.org/abs/2611.16991) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 23 fields from the official release pages.
