# SWE-Recreation

SWE-Recreation asks agents to understand and rebuild 54 real websites and Android apps from pixels and pointer-keyboard actions alone, against 1,446 hidden workflow requirements. In the authors' runs, five systems reach at most 0.530 weighted fidelity and 22.9% fully reproduced requirements under application-equal averaging, scored by Kimi Code with Kimi K3.

## Basic information

**Short name**：SWE-Recreation

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Full name**：SWE-Recreation: a benchmark of coding agents for software recreation

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Version**：arXiv:2611.26311v1; 54 real applications and 1,446 hidden requirements

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Paper version**：arXiv:2611.26311v1（2026-11-19）

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Release date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Section**：Code

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Tags**：Software recreation; Black-box interface interaction; Coding agents

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under the arXiv non-exclusive distribution license; the fetched GitHub repository does not publish a license file

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.26311

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Code**：https://github.com/nologistic/recreate-anything

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Dataset**：https://github.com/nologistic/recreate-anything

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

**Paper title**：SWE-Recreation: Benchmarking Coding Agents for Software Recreation

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：Tsinghua Shenzhen International Graduate School, Tsinghua University and The Chinese University of Hong Kong

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) (accessed 2026-12-15)

**Authors**：Zhiyao Xu, Zhanjie Ding, Hongyao Yu and Jingyu Xiao; Xu, Ding and Yu are equal first authors

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Maintainer**：The GitHub repository nologistic/recreate-anything is owned by the account nologistic, and its contributors list is empty. The paper does not name a maintainer. Jingyu Xiao submitted the paper to arXiv on 19 November 2026.

Sources: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/abs/2611.26311) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether an agent can explore an unfamiliar application and rebuild a runnable replica from rendered pixels and pointer and keyboard input alone, without access to the DOM, source, logs or back-end, so that hidden multistep, stateful workflows pass an adaptive judge

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing web and computer-use benchmarks, and work that writes code from screenshots or specifications, usually tell the agent what to achieve, supply a demonstration, or let it read internals; interactive-reconstruction benchmarks also use observations chosen by someone else, so they do not test whether an agent can understand and rebuild software by using it as a person would

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

## Construction

**Question sources**：54 real applications, comprising 28 websites and 26 Android apps, with 1,446 human-authored hidden requirements: 848 on the web (mean 30.3 per app, range 12 to 57) and 598 on Android (mean 23.0 per app, range 13 to 77). An explicit exclusion set covers behaviour that cannot be faithfully reproduced or verified on a single machine, with 438 web exclusion entries; persistence requirements are 16.9% (143) of web items and 22.6% (135) of Android items

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Author background**：The authors are from Tsinghua Shenzhen International Graduate School, Tsinghua University and The Chinese University of Hong Kong

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Review process**：A vision-language model drafts each checklist from an exploration trace, and a second annotator verifies it against the live application, removing ambiguous or untestable items; the paper says more than 95% of the reviewed judge decisions were deemed correct by the experts

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Quality control**：A code layer enforces cited observation frames, a closed grade vocabulary, complete requirement coverage and a fixed report schema; persistence requirements need before, after and post-reload or restart evidence for full credit; one fixed judge model grades every system and is not among the evaluated systems

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Decontamination**：The paper describes no decontamination or leakage-prevention procedure. Appendix A notes that live targets have no deterministic reset and could already be present in pretraining data. The paper also states that the workflow set W is never revealed to the agent, and that replicas use public fictional assets so no real user data is needed.

Sources: [1](https://arxiv.org/html/2611.26311v1) (accessed 2026-12-15)

## Data format

**Size**：The full benchmark has 54 applications and 1,446 requirements. The balanced study covers 16 common websites and all 26 Android apps, for 42 targets and 1,111 requirements; the web functional-type analysis uses 513 web requirements

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Question types**：Hidden-workflow recreation: the agent must explore the reference, implement a replica and check its own work; an adaptive judge exercises each workflow and grades full, partial, placeholder or broken against the expected outcomes

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Modalities**：Interface screenshot pixels, pointer and keyboard actions, and generated code for a runnable replica

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Languages**：The paper does not state the natural language of the apps or interfaces. It says the Android replicas target a fixed native stack without naming it. The repository README specifies Python 3.12 for the environment and says the Android pipeline generates Kotlin and Compose projects.

Sources: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

**Difficulty**：Difficulty varies by application and workflow: the paper notes that 26 of 36 Trello requirements concern automation, while Desmos Geometry has a mean of 0.203 and a range of only 0.066, indicating uniformly low scores

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Public and hidden split**：The scored requirement checklists are hidden from the agent; the exclusion set is neither required of the agent nor scored

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

## Evaluation

**Metrics**：Weighted Fidelity Score averages requirement credit with weights 1, 0.5, 0.25 and 0 for full, partial, placeholder and broken; the paper also reports the full-credit share, persistence WFS, exploration coverage, discovery-to-implementation, visual similarity and exploration-action ratio. The main comparison uses application-equal averaging

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Scoring**：The fixed judge model GPT-6-Astra adaptively exercises hidden workflows through the human-like interface and grades them with pixel evidence; a separate post-hoc judge estimates exploration coverage. Coverage is an estimate over sampled keyframes rather than ground truth, and missing judgements are excluded rather than counted as non-reach

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Prompt settings**：The agent sees only rendered pixels and acts through pointer and keyboard, with no task hints or privileged access; the paper reports different exploration depth and time, for example 167.9 steps and 45.1 minutes for DeepSeek versus 133.9 steps and 112.9 minutes for Kimi

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Official scripts**：The paper says the code and data are at https://github.com/nologistic/recreate-anything ; the repository describes the evaluation infrastructure

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Comparability note**：Scores describe whole systems, including planning, tool use and context management. The balanced study uses 42 targets rather than all 54 applications, and some metrics have different denominators because the number of available targets varies; rankings can change with the application mix. The results are descriptive, and the paper says repeated runs, independent annotation and controlled interventions are needed to explain them

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-19

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Saturation**：Not saturated: under application-equal averaging, five frontier systems reach at most 0.530 weighted fidelity and 22.9% fully reproduced requirements, and partial credit remains the largest share even for the strongest replicas

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Contamination and disputes**：Exploration coverage is a post-hoc judge estimate over sampled keyframes: negative judgements do not verify omissions, and positive judgements may cover only part of a workflow; Android exports provide task-level grades and coverage but no rationales, screenshots or a verified specification-ID mapping. Web functional types are AI-assisted and lack independent human validation

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-12-15)

**Results snapshot**：Reported in the paper on the 42-target application-macro comparison: Kimi Code with Kimi K3 reaches 0.530 WFS and 22.9% full credit; DeepSeek Harness with V4.1-Flash scores 0.472; ZCode with GLM-5.3-Flash 0.362; Codex with GPT-6-Sol 0.352; and Claude Code with Opus 4.8 0.277. Kimi has the highest combined visual similarity (0.295) and exploration-action ratio (0.535). These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Coverage note**：All results are the authors' own runs; the five evaluated systems are Kimi Code with Kimi K3, DeepSeek Harness with V4.1-Flash, ZCode with GLM-5.3-Flash, Codex with GPT-6-Sol, and Claude Code with Opus 4.8. Main WFS figures use 42 targets and persistence WFS uses 38 targets

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

## Contact

**Public email**：Author emails listed in the paper: xu-zy25@mails.tsinghua.edu.cn, dingzj25@mails.tsinghua.edu.cn, 3075401625@qq.com and jyxiao@link.cuhk.edu.hk

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Code discussion**：https://github.com/nologistic/recreate-anything/issues

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/html/2611.26311v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/html/2611.26311v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.26311

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Checksum**：936d5868dbb12c8f32d9669efd62b215e94d760ce96afdf766292849b4238ccd

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**File size**：1190951

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (accessed 2026-11-22)

**Other documents**：The repository also contains README.zh-CN.md, USAGE.md and AGENTS.md, plus a docs directory with notes on architecture, API contract, evaluation contract, metrics, Android platform and security model. It also includes review_specs for review checklists, android_targets for the Android target registry, android_apks for target packages, android_seeds for seed materials, sample_apps, and schemas. The arXiv abstract page also links the TeX source of the paper.

Sources: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/abs/2611.26311) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 12 fields from the official release pages.
