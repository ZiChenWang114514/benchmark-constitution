# AI4Sci-Bench

One hundred end-to-end analysis tasks built from working research groups across life sciences, chemistry and materials, clinical and population health, physics, mathematics, and neuroscience. The best of seven frontier models passes 24.3% of single attempts, and 31 tasks are passed by none.

## Basic information

**Short name**：AI4Sci-Bench

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Full name**：AI4Sci-Bench: end-to-end science tasks for AI agents

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Version**：arXiv:2612.13502v1

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Paper version**：arXiv:2612.13502v1（2026-12-08）

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Release date**：2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Section**：General science

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Tags**：end-to-end scientific analysis; verifiable experimental results; multi-domain science workflows

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**License**：The paper is licensed CC BY-NC-SA 4.0 on arXiv

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.13502

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Code**：https://github.com/scaleapi/ai4sci-benchmark-public

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-11)

**Dataset**：https://huggingface.co/datasets/ScaleAI/AI4SCI-bench

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-11)

**Homepage**：https://github.com/scaleapi/ai4sci-benchmark-public

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-11)

**Paper title**：AI4Sci-Bench: End-To-End Science Tasks for AI Agents

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Scale AI (affiliation 1 on the first page); contributors from universities, institutes, and national laboratories

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Partners**：Scientists and principal investigators from more than 10 universities, institutes and national laboratories built the tasks. The project page shows logos of Harvard University, Massachusetts General Hospital, Oak Ridge National Laboratory, Duke University, Georgia Tech, the University of Toronto, Boston University, Georgetown University, Stony Brook University and Rutgers University. It lists Harvard SPH and Harvard SEAST as task sources.

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) (accessed 2026-12-15)

**Authors**：The first page lists a large collaboration. Equal-contribution marks include Guangze Luo and Weijun Luo; corresponding marks also include Mohamed Elfeki. The PDF first page is the full list

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Maintainer**：The maintainers are Scale Labs and Scale AI. The project page names Scale Inc. as maintainer and carries its copyright notice. The Hugging Face dataset card says Scale AI maintains the dataset.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

## Design goals

**Capabilities tested**：Within a time limit the agent chooses its own method on the group's inputs (raw instrument files, public data, or a simulator) and domain software; a verifier reruns the code against sealed references

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper targets computational science whose results can be checked against ground truth, and measures the decision chain from raw data to a correct result rather than whether scientific software merely runs

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

## Construction

**Question sources**：Tasks are analyses that contributing scientists and principal investigators perform in their own research, from more than 10 universities, institutes, and national laboratories

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Author background**：Tasks come from the contributing research groups; affiliation 1 on the first page is Scale AI

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Review process**：Contributors submit a short proposal covering the task (a question with its starting data or simulator), the open-source tools used, and the check that separates correct from incorrect answers. The project page says proposals get a reply within two weeks, and selected ones are built into full tasks with the contributor. Tasks went through 7.1 iterations on average, 3.4 of them major or minor editions.

Sources: [1](https://labs.scale.com/ai4science/contribute) [2](https://labs.scale.com/ai4science/tasks) (accessed 2026-12-15)

**Quality control**：Each reference solution is run through the real verifier and compared with the oracle_reward recorded in tasks/manifest.json. Some reference solutions score below 1.0, and the oracle_note field in the manifest gives the reason. Verifiers check a hash manifest before scoring. The project page says every agent result is checked against the answer the contributing expert accepted, which stays private and is used only for grading.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/contribute) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Decontamination**：Task instructions, task.toml files, most documentation and most code carry the canary string SCIAGENT-BENCHMARK-DO-NOT-TRAIN GUID d8ec8e24-034f-4b1a-9c5f-55d52f1e7047. Data files such as CSV, JSON and binaries do not, so filtering should also use repository and dataset paths. Sealed files stay off GitHub so that browsing agents cannot find answers. Access to the gated Hugging Face dataset requires an organizational or institutional email, and users must agree not to train on the files, redistribute them, or place them where evaluated agents can reach them.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

## Data format

**Size**：100 end-to-end analysis tasks

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Question types**：End-to-end scientific analysis: inputs, domain software, and a time limit, checked by a verifier against sealed references

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Modalities**：Raw instrument files, public data or a simulator, and domain software

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Languages**：Not disclosed

Sources: [1](https://labs.scale.com/ai4science/tasks) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://github.com/scaleapi/ai4sci-benchmark-public) (accessed 2026-12-15)

**Difficulty**：Tasks fall into three tiers: T1 has known answers and asks the agent to recover hidden parameters or predict withheld measurements; T2 is an expert workflow on real data, asking the agent to reproduce an expert's output from raw files without being given the method; and T3 is an open problem that seeks unpublished results, graded against a sealed reference or frozen baseline, where a zero pass rate is valid. The 33 public tasks in GitHub split into 7 T1, 13 T2 and 13 T3, and counting the 100-task list on the project page gives 20 T1, 41 T2 and 39 T3.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/tasks) (accessed 2026-12-15)

**Public and hidden split**：The public GitHub repository holds 33 tasks, with instructions, Harbor configuration, environments, verifier entry points, and grader code that reveals no answers. The gated Hugging Face dataset holds the sealed part: sealed references, held-out data, answer keys, solution folders and most hash manifests. In 21 of the 33 tasks, grader code would reveal answers, so it sits in the sealed part. The dataset card lists no splits and says more tasks will be released soon, and the project page says some tasks use held-out or unseen replays.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science/tasks) (accessed 2026-12-15)

## Evaluation

**Metrics**：The reported metrics are pass@1, pass@3 and pass^3. pass@1 is the mean pass rate over single attempts, reported overall and by tier. pass@3 is the share of tasks with at least one passing attempt, and pass^3 is the share of tasks where all three attempts pass. The GitHub README also records cost, output tokens and agent time per attempt.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science) (accessed 2026-12-15)

**Scoring**：A trial passes when the verifier reward is 1.0. Verifiers compare the files the agent submits with sealed references, and most check a hash manifest first. Among the 33 public tasks, one multi-step task is graded stage by stage, with material returned to the agent between stages. For T3 tasks, the milestones are checked by rerunning the agent's code.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/tasks) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Prompt settings**：Agents receive the raw inputs, domain software and a time limit from the contributing group, and choose their own method. The project page gives 1.5 to 8 hours per attempt, but three of its tasks have a 1-hour limit, outside that range. Runs use the Harbor framework with an agent such as claude-code or codex, reasoning effort is set per run, and each task is run three times per model and effort setting. Each task sets its resources, timeouts and network policy in task.toml, mostly 4 cores and up to 16 GB of memory, with one task needing 16 cores and up to 56 GB, and agents can reach only allowlisted hosts.

Sources: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/tasks) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Official scripts**：Official evaluation runs on the Harbor framework. The GitHub repository provides tools/fetch_inputs.py for third-party inputs, tools/prepare-gated for rebuilding gated files, and tools/harbor_patches, a Harbor patch needed by the multi-step task. Each task has a verifier entry point, and a reference solution can be run in Harbor's oracle mode as a check.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Comparability note**：The data card says 7 tasks depend on third-party inputs that are not hosted and must be fetched or rebuilt with scripts. The task ukb-aou-sdoh-harmonization needs a page-text index built by users from their own copies of the source pages, and the two holdout contexts of prs-disclosure-overlap were rebuilt from published sources on 2026-12-05. The data card added GPT-6.3 Astra results on 2026-12-14, while the top row of the project page results table, when opened, was GPT-6.2 Astra (Max) at 24.3% pass@1.

Sources: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://labs.scale.com/ai4science) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.13502v1

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Saturation**：Not saturated: the best single-attempt pass rate is 24.3%, and 31 tasks are passed by none

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Contamination and disputes**：The data card records an update on 2026-12-08 that added canary lines, updated hash lists and fixed prepare steps, and users who restored the gated files before that date should rerun the download command. The paper reports that the team replaced the reference magnetic ground state of uranium nitride after reproducing an agent's lower-energy result. The pages checked report no contamination incidents.

Sources: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://arxiv.org/abs/2612.13502) [3](https://labs.scale.com/papers/ai4sci) (accessed 2026-12-15)

**Related benchmarks**：The Hugging Face dataset card lists no derivative datasets beyond the GitHub repository and the Hugging Face Space.

Sources: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Official board**：The official results table is in the Results section of the project page at https://labs.scale.com/ai4science#results, and the page has no separate leaderboard link. The dataset card says the leaderboard and task list are in the Hugging Face Space at https://huggingface.co/spaces/ScaleAI/AI4SCI-bench, but no leaderboard appeared when that Space was opened.

Sources: [1](https://labs.scale.com/ai4science) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [4](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Results snapshot**：Of seven frontier models, the best passes 24.3% of single attempts, and 31 tasks are passed by none. The paper also describes two cases where agents produced results the contributing experts did not already have; one corrected the reference after the authors reproduced it

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Coverage note**：Scores are the paper's summary of single attempts by seven frontier models, not an independent third-party leaderboard

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) [3](https://labs.scale.com/ai4science/contribute) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Code discussion**：https://github.com/scaleapi/ai4sci-benchmark-public/issues

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/contribute) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (accessed 2026-12-15)

**Privacy policy**：The project page footer links to Scale's privacy policy at https://scale.com/legal/privacy, and the pages checked give no benchmark-specific privacy policy.

Sources: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/contribute) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.13502

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Checksum**：88e48207ff9c621a656594f1f7f6ac55b1851a01459493d2a16c156fbd17ebb9

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**File size**：627539

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-11)

**Other documents**：The GitHub repository contains tasks/manifest.json, which records each task's oracle_reward and oracle_note, and a tools directory with scripts for fetching inputs, rebuilding gated files and patching Harbor. The project page links to the paper PDF, which is hosted at static.remotasks.com.

Sources: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/papers/ai4sci) [3](https://arxiv.org/pdf/2612.13502) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-11: Added the GitHub and Hugging Face URLs from the paper's Data Availability section.; 2026-12-15: Filled 21 fields from the official release pages.
