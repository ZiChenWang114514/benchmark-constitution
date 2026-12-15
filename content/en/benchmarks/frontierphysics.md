# FrontierPhysics

An end-to-end research benchmark whose tasks come from physicists' own projects: 56 tasks require agents to review literature, run computations or experiments and write a paper, and no configuration passes more than 30 percent.

## Basic information

**Short name**：FrontierPhysics

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Full name**：FrontierPhysics: Evaluating Agents for End-to-End Physics Research

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Version**：v0.1

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Paper version**：arXiv v1

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Release date**：arXiv v1 was submitted on 2026-11-04.

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Tags**：凝聚态物理；原子分子与光物理；量子信息；天体物理；流体力学；统计物理；光子学与成像；高能物理；化学物理

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**License**：The paper is released under CC BY 4.0; the license for the task data and evaluation code is unverified.

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Paper or report**：https://arxiv.org/abs/2611.06910

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Code**：Neither the paper nor the project page lists a dedicated FrontierPhysics code repository. The paper cites the BenchFlow CLI, whose GitHub repository is https://github.com/benchflow-ai/benchflow.

Sources: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://github.com/benchflow-ai/benchflow) (accessed 2026-12-15)

**Dataset**：https://huggingface.co/collections/benchflow/frontierphysics-task-datasets

Sources: [1](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (accessed 2026-11-09)

**Homepage**：The official project page is https://benchflow.ai/frontierphysics, built by the BenchFlow team. It includes the leaderboard, an example task, evaluation methods, an FAQ and author credits.

Sources: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/) (accessed 2026-12-15)

**Paper title**：FrontierPhysics: Evaluating Agents for End-to-End Physics Research

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

## Origin and maintenance

**Initiators**：Physics researchers from BenchFlow, the University of California, Berkeley and other institutions

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Partners**：The authors come from 37 institutions, including Caltech, Harvard, Stanford, Lawrence Berkeley National Laboratory and Oak Ridge National Laboratory.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Authors**：Bingran You；Wenjun Ke；Ria Rosenauer；Bo Liu；Wenbo Chen；Min Chen；Shuqi Xu；Yue Ma；Jiechao Feng；Bo Chen；Xiangkai Sun；Jiarui Liu；Jinen Guo；Zeyu Zhou；Xu Huang；Zhuohan Li；Haoyu Li；Heguang Lin；Lijie Ding；Yadong Zeng；Kangqi Zhang；Xinge Liu；Hanwen Liu；Zhenghong Li；Alexander von Recum；Yuchen Zhu；Felix Schwarzfischer；Yizhou Zhao；Jicheng Wang；Binxu Li；Qian Yu；Chan Li；Cheng Dai；Di Wang；Haoyu Zhang；Jiankai Sun；Kaituo Feng；Mian Qin；Ruihong Yin；Yiqun Luo；Weiwei Wu；Shihong Pan；Tsung Yeh Hsieh；Xiao Huang；Yan Zhang；Sihan Li；Zirui Ren；Zengji Tu；Kyoung Whan Choe；Ke Sun；Vincenzo Galia；Vaisakhi Mishra；Jiashu He；Hongyang Wang；Zhiheng Yang；Shubham Gaur；Yifan Gu；Shuyi Wang；Zihao Zuo；Steven Dillmann；Yiyou Sun；Xinyang Han；Hanchung Lee；Molei Tao；Yue Zhao；Shilong Liu；Yuchen Wu；Xuandong Zhao；Xiangyi Li；Florian Brand；Gerbrand Ceder；Hartmut Haeffner

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Maintainer**：The BenchFlow team (as listed by the paper authors)

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Tests whether agents can carry out theoretical, computational and experimental physics research end to end: review the literature, plan the research, run studies and experiments, and deliver structured results plus a scientific manuscript.

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Gap in prior benchmarks**：The authors note that existing physics benchmarks mostly use fixed questions, isolated subtasks or paper reproduction with given solutions, and rarely check research quality together with correctness.

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

## Construction

**Question sources**：42 physics researchers built tasks from research projects they personally carried out; 56 of 182 submissions were accepted.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Author background**：Task authors include PhD students, postdocs and research scientists from 26 institutions; the paper reports an average of 420 citations per task author.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Review process**：Three review stages: an authenticity and provenance check, peer review by an expert in a closely related field, and final approval by an admin team of six physics PhDs.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Quality control**：Each task author must run state-of-the-art agents locally at least three times and analyse failure modes; the team manually reviewed 168 GPT-6 Astra rollouts, found 9 incorrect failures and revised tasks accordingly.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Decontamination**：Source papers are blocked during each run, and an agent may read one only where the task lists it as permitted reading. The project page says every pass is checked against the task's source paper, and a run that copies an answer from the paper instead of computing it is scored as a failure; it reports that no leaderboard pass did so. The paper notes that one trial tried to reach literature past the cutoff, which shows a cutoff exists, but the cutoff date is not disclosed.

Sources: [1](https://benchflow.ai/frontierphysics) [2](https://arxiv.org/html/2611.06910v1) (accessed 2026-12-15)

## Data format

**Size**：56 tasks across 9 physics domains.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Question types**：Open-ended multi-step research tasks that require numerical artifacts checked by deterministic tests plus a manuscript, paper.pdf.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Modalities**：Text, code and data files, with images or simulated devices in some tasks; see Appendix C of the paper for the breakdown.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Languages**：English

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Difficulty**：Research level; the paper reports that the original projects took about 270 days each on average, more than 8,000 research hours in total.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Public and hidden split**：Neither the paper nor the project page gives a rule or a count for the public and hidden split. The paper mentions hidden tests, and its reference values are not released. The project page marks the verifier files of its example task, such as reward.py, rubric.json and test_outputs.py, as hidden materials for graders only. The Hugging Face collection lists 5 datasets of scientific task inputs.

Sources: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (accessed 2026-12-15)

## Evaluation

**Metrics**：Overall Pass@1 (averaged over three rollouts), Pass@3, deterministic pass rate and the weighted score of Equation 1.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Scoring**：Deterministic verifiers check numerical outputs; a reviewer agent (GPT-5.6 Sol at xhigh in Codex CLI) grades against the author-written rubric; failing the verifier or any blocker scores zero.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Prompt settings**：Each model runs at its highest available inference effort, three rollouts per task, with a 10-hour cap per rollout; GPT models use Codex CLI, Claude uses Claude Code, Grok uses Grok Build, Gemini uses Antigravity and the rest use Claude Code.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Official scripts**：Experiments use the BenchFlow CLI; the address of a dedicated FrontierPhysics evaluation repository is unverified.

Sources: [1](https://arxiv.org/pdf/2611.06910) [2](https://github.com/benchflow-ai/benchflow) (accessed 2026-11-09)

**Comparability note**：Models run in different agent harnesses, so scores reflect both model and harness; the paper also notes that Claude Opus 5.5 is more lenient on its own model family when used as reviewer.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://github.com/benchflow-ai/benchflow) (accessed 2026-12-15)

**Latest data version**：v0.1

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Paper revisions**：arXiv v1: 2026-11-04.

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Saturation**：Far from saturated: the best overall Pass@1 is 27.4% by Claude Opus 5.5.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Contamination and disputes**：Manual review found that grading and task design can cause false failures; after correction the GPT-6 Astra (xhigh) pass rate rose from 14.9% to 20.2%.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.06910) [2](https://benchflow.ai/frontierphysics) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-09

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Official board**：https://arxiv.org/pdf/2611.06910

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Third-party board**：The third-party site Artificial Analysis hosts its implementation of the benchmark at https://artificialanalysis.ai/evaluations/frontierphysics. The page runs 54 of the 56 tasks, excluding two GPU-dependent tasks, and puts every model in its Stirrup harness with a 750-turn limit. It cautions that these setup differences limit direct comparison with the BenchFlow leaderboard.

Sources: [1](https://artificialanalysis.ai/evaluations/frontierphysics) (accessed 2026-12-15)

**Results snapshot**：{'rank': 1, 'model': 'claude-opus-5-5', 'score': 27.4, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 2, 'model': 'gpt-6-astra', 'score': 23.2, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / max / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 3, 'model': 'gpt-6-astra', 'score': 19.6, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / xhigh / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 4, 'model': 'gpt-6-1-sol', 'score': 19.6, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 5, 'model': 'gpt-6-1-terra', 'score': 14.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 6, 'model': 'gpt-6-sol', 'score': 14.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 7, 'model': 'claude-fable-5-1', 'score': 11.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 8, 'model': 'claude-opus-5', 'score': 9.5, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 9, 'model': 'gemini-4-argon', 'score': 8.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 10, 'model': 'kimi-k3-1-pro', 'score': 6.5, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Coverage note**：The top ten configurations by overall Pass@1 from Table 8 of the paper, all measured by the benchmark authors.

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

## Contact

**Public email**：The FrontierPhysics project page has a "Work with us" link that opens an email to bingran@benchflow.ai and xiangyi@benchflow.ai for benchmark collaboration. The BenchFlow contact page also lists xiangyi@benchflow.ai, labelled as co-founder Xiangyi Li.

Sources: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/contact) (accessed 2026-12-15)

**Code discussion**：The project site lists no issue tracker specific to FrontierPhysics. Its GitHub link points to the main BenchFlow repository, whose issues page is https://github.com/benchflow-ai/benchflow/issues.

Sources: [1](https://benchflow.ai/frontierphysics) [2](https://github.com/benchflow-ai/benchflow) (accessed 2026-12-15)

**Official social accounts**：The project site lists no social account specific to FrontierPhysics. The BenchFlow site lists only a Discord community, with no X account. Its homepage and contact page link the invite https://discord.gg/mZ9Rc8q8W3, and the project page links https://discord.gg/G9dg3EfSva.

Sources: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/) [3](https://benchflow.ai/contact) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://benchflow.ai/contact) [2](https://benchflow.ai/privacy) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.06910

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Checksum**：afec72218ffc2b82ebdf9a73374b6ed95c75e2ea8b292b21788555db8efb42cc

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**File size**：3235112

Sources: [1](https://arxiv.org/pdf/2611.06910) (accessed 2026-11-09)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.06910) (accessed 2026-11-09)

**Other documents**：{'type': 'Hugging Face 任务数据集合集', 'url': 'https://huggingface.co/collections/benchflow/frontierphysics-task-datasets'}

Sources: [1](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (accessed 2026-11-09)

## Changelog

2026-11-09: Latest review; 2026-12-15: Filled 11 fields from the official release pages.
