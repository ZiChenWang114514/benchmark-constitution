# NatureBench-Harbor

Ninety prebuilt Harbor tasks for NatureBench, covering cellular omics, proteins, biomedical modeling, molecular design, physical modeling and relational reasoning. Inspected tasks use schema_version 1.4 and contain instruction.md, task.toml, a Dockerfile and tests/, with no solution/ or harbor-canary found.

## Basic information

**Short name**：NatureBench-Harbor

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Full name**：Prebuilt Harbor tasks for NatureBench

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (accessed 2027-01-01)

**Version**：The Hugging Face dataset provides 90 converted NatureBench tasks. dataset.toml names the collection naturebench/naturebench.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (accessed 2027-01-01)

**Paper version**：The corresponding paper is arXiv:2606.24530v2, submitted 2026-06-23 and revised 2026-07-06.

Sources: [1](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Release date**：The Hugging Face dataset was created on 2026-08-31, and the last recorded modification is 2026-11-24. The paper was first submitted on 2026-06-23.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Section**：General science

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Tags**：scientific machine learning；coding agents；cellular omics；protein biology；biomedical modeling；molecular design；physical modeling；relational reasoning

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**License**：The dataset LICENSE is MIT, with copyright listed for Frontis.AI and Tsinghua University, and it covers only the original benchmark contributions. Third-party data remain under the original licenses in each task licenses/ directory. The dataset card marks the license as other.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/LICENSE) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Openness**：Fully open

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Paper or report**：https://arxiv.org/abs/2606.24530

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Code**：https://github.com/FrontisAI/NatureBench

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench) (accessed 2027-01-01)

**Dataset**：https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Homepage**：https://frontisai.github.io/NatureBench/

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Paper title**：NatureBench: Can Coding Agents Match the Published SOTA of Nature-Family Papers?

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

## Origin and maintenance

**Initiators**：The paper affiliations include Horizon Research, Frontis.AI and Tsinghua University. The dataset account is FrontisAI.

Sources: [1](https://arxiv.org/html/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Partners**：The paper page lists Horizon Research, Frontis.AI and Tsinghua University.

Sources: [1](https://arxiv.org/html/2606.24530) (accessed 2027-01-01)

**Authors**：Yuru Wang, Lejun Cheng, Yuxin Zuo, Sihang Zeng, Bingxiang He, Che Jiang, Junlin Yang, Yuchong Wang, Kaikai Zhao, Weifeng Huang, Kai Tian, Zhenzhao Yuan, Jincheng Zhong, Weizhi Wang, Ning Ding, Bowen Zhou, Kaiyan Zhang.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Maintainer**：FrontisAI

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench) (accessed 2027-01-01)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

## Design goals

**Capabilities tested**：The benchmark tests whether coding agents can match or surpass the published state of the art on scientific machine-learning problems from Nature-family papers, rather than only reproducing the original method.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) [3](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Gap in prior benchmarks**：The paper says paper-based benchmarks mostly measure re-implementation of a published method, while engineering-optimization benchmarks do not require the domain reasoning of the natural sciences. NatureBench asks the agent to find a competitive method itself.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://arxiv.org/html/2606.24530) (accessed 2027-01-01)

## Construction

**Question sources**：The paper says about 5,500 papers were collected from ten Nature-family journals published between 2022 and 2025, and a three-stage build-then-verify pipeline yielded 90 tasks. The Hugging Face manifest counts six domains: Cellular Omics 31, Protein Biology 16, Biomedical Modeling 14, Physical Modeling 13, Molecular Design 11, and Relational Reasoning 5.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Author background**：The paper authors are affiliated with Horizon Research, Frontis.AI and Tsinghua University. Tasks are built from published papers by the NatureGym pipeline, and a human confirms critical corrections.

Sources: [1](https://arxiv.org/html/2606.24530) [2](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Review process**：The paper describes three stages, paper filtering, dataset acquisition and task-package construction, each followed by an independent review, with a human confirming critical corrections.

Sources: [1](https://arxiv.org/html/2606.24530) (accessed 2027-01-01)

**Quality control**：The paper requires public data and fully automatic evaluation, and uses an information firewall that removes the source method. The Harbor guide says a separate verifier reads the final best score and runs the validity judge.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (accessed 2027-01-01)

**Decontamination**：The paper says the information firewall removes the source method from each task package. The leaderboard page says web search and web fetch are disabled. The two inspected task packages do not contain a harbor-canary string.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) [3](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) [4](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s42256-022-00447-x.tar.gz) (accessed 2027-01-01)

## Data format

**Size**：The Hugging Face page states 90 rows, manifest.jsonl has 90 records, and the task archives correspond to 90 distinct task ids.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Question types**：Scientific machine-learning tasks in containers. An agent reads the task brief and data, produces a solution in the workspace, may submit repeatedly to the evaluation service, and is finally scored by a separate verifier.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (accessed 2027-01-01)

**Modalities**：Inputs vary by source paper and include omics tables, sequences, images, structures and molecules. The dataset card marks the language as English.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Languages**：English

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Difficulty**：The leaderboard page states a reference solve budget of 4 hours per task. The Harbor guide lists cpu, gpu_low and gpu_high compute groups; gpu_low needs one RTX 3090 or RTX 4090, and gpu_high needs one A800 or A100.

Sources: [1](https://frontisai.github.io/NatureBench/) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (accessed 2027-01-01)

**Public and hidden split**：The 90 Harbor task packages can be downloaded directly from this dataset. In the inspected archives, evaluation ground truth sits in environment/sidecar/evaluation/ground_truth/, while test inputs are visible to the agent. The original NatureBench packages are separately at FrontisAI/NatureBench.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) (accessed 2027-01-01)

## Evaluation

**Metrics**：The primary metric is the SOTA-normalized relative gap g. Surpass-SOTA is the share of judge-valid tasks with g>0.1, and Match-SOTA is the share with g>=0. A validity judge is used to detect shortcuts such as fabricated outputs and feedback gaming.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Scoring**：The Harbor guide says the reward for a valid scored run equals the best aggregate improvement, and a run with no score or an invalid judge verdict receives reward -1. The leaderboard ranks by Surpass-SOTA, then Match-SOTA.

Sources: [1](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Prompt settings**：The paper and the leaderboard page say web search is disabled. The Harbor reference run defaults to a 14,400-second solve budget that excludes evaluator time; the agent timeout in task.toml is 43,200 seconds as a wall-clock cap that includes evaluation.

Sources: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) [3](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [4](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) (accessed 2027-01-01)

**Official scripts**：This dataset distributes rendered Harbor task packages. The inspected archives s41467-025-63412-3 and s42256-022-00447-x each contain task.toml (schema_version 1.4), instruction.md, environment/Dockerfile and tests/, with no solution/ directory, and the inspected files have no harbor-canary string. The official downloader, adapter and run configuration are in the harbor/ directory of the GitHub repository.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) [3](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s42256-022-00447-x.tar.gz) [4](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [5](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (accessed 2027-01-01)

**Comparability note**：The strongest result in the paper abstract and the headline numbers on the current leaderboard page are not the same snapshot: the paper HTML says Claude Opus 4.7 surpassed the published SOTA on 17.8% of tasks, while the leaderboard page says the best Surpass-SOTA is 23.3%. Comparisons need a fixed reference setup, compute budget and retrieval setting.

Sources: [1](https://arxiv.org/html/2606.24530) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

## Current status

**Checked on**：2027-01-01

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) [3](https://github.com/FrontisAI/NatureBench) (accessed 2027-01-01)

**Latest data version**：The last Hugging Face modification is recorded as 2026-11-24, commit f942d6baa044c33988d1a3e968bf9d7cabeaa5b8.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Paper revisions**：arXiv records v1 submitted on 2026-06-23 and v2 revised on 2026-07-06.

Sources: [1](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Saturation**：The leaderboard page states a best Surpass-SOTA of 23.3% and a best Match-SOTA of 57.8%. The publishers have not declared saturation.

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Contamination and disputes**：The leaderboard page opened for this filing showed the headline rates, but the main table rows were empty in the fetch, so unread per-model scores are not entered.

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Related benchmarks**：This dataset is the prebuilt Harbor distribution of NatureBench. The original packages are at https://huggingface.co/datasets/FrontisAI/NatureBench.

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

## Leaderboard snapshot

**Snapshot date**：2027-01-01

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Official board**：https://frontisai.github.io/NatureBench/

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Third-party board**：Not disclosed

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Results snapshot**：[{"rank": null, "model": "leaderboard headline", "score": 23.3, "unit": "%", "metric": "best Surpass-SOTA", "track": "full 90-task track", "harness": "reference setup", "source_url": "https://frontisai.github.io/NatureBench/", "accessed": "2027-01-01", "result_type": "leaderboard headline"}, {"rank": null, "model": "leaderboard headline", "score": 57.8, "unit": "%", "metric": "best Match-SOTA", "track": "full 90-task track", "harness": "reference setup", "source_url": "https://frontisai.github.io/NatureBench/", "accessed": "2027-01-01", "result_type": "leaderboard headline"}]

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Coverage note**：Only the best Surpass-SOTA and Match-SOTA written on the leaderboard page are recorded. Per-model scores in the main table were not displayed in this fetch, so they are not filled in.

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

## Contact

**Public email**：The paper corresponding-author email is zhangkaiyan@frontis.cn.

Sources: [1](https://arxiv.org/html/2606.24530) (accessed 2027-01-01)

**Code discussion**：https://github.com/FrontisAI/NatureBench/issues

Sources: [1](https://github.com/FrontisAI/NatureBench) (accessed 2027-01-01)

**Official social accounts**：Unverified

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

**Privacy policy**：Unverified

Sources: [1](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2606.24530

Sources: [1](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2606.24530) (accessed 2027-01-01)

**Folder**：Not disclosed

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (accessed 2027-01-01)

**Other documents**：[{"title": "NatureBench-Harbor dataset", "url": "https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor"}, {"title": "NatureBench Harbor guide", "url": "https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md"}, {"title": "NatureBench leaderboard", "url": "https://frontisai.github.io/NatureBench/"}, {"title": "Original NatureBench packages", "url": "https://huggingface.co/datasets/FrontisAI/NatureBench"}]

Sources: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [3](https://frontisai.github.io/NatureBench/) (accessed 2027-01-01)

## Changelog

2027-01-01: Initial filing.
