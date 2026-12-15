# Robot Daily Exam

An agent works 10 consecutive workdays in each of six workplaces: home, office, hospital, library, restaurant, and supermarket, with a stateful user simulator. The paper uses this to cover continual interaction, persistent physical state, and cross-day self-improvement.

## Basic information

**Short name**：Robot Daily Exam

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Full name**：Robot Daily Exam: benchmarking self-improving robot-use agents in daily work

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Version**：arXiv:2612.15352v1

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Paper version**：arXiv:2612.15352v1（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Section**：机器人与具身

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Tags**：robot use; multi-day continuity; human-robot collaboration

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**License**：The paper is licensed CC BY 4.0 on arXiv

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.15352

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Code**：https://github.com/tapeo-ai/robot-daily-exam

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Dataset**：The Hugging Face dataset page is https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam, and the Harbor Hub dataset page is https://hub.harborframework.com/datasets/robot-daily-exam/robot-daily-exam. The Harbor page lists version 4.0.0, while the README run commands use the v1204 tag.

Sources: [1](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) [2](https://hub.harborframework.com/datasets/robot-daily-exam/robot-daily-exam) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Homepage**：https://github.com/tapeo-ai/robot-daily-exam

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Paper title**：Robot Daily Exam: Benchmarking Self-Improving Robot-Use Agents in Daily Work

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/html/2612.15352v1) [3](https://www.robot-daily-exam.com/) (accessed 2026-12-15)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://arxiv.org/abs/2612.15352) (accessed 2026-12-15)

**Authors**：Jiaji Deng (Alibaba Token Foundry), Hao Chen (Tencent), Yue Wu (Alibaba Token Foundry and UCAS), Zhaoyang Liu (Alibaba Token Foundry, corresponding author) and Bolin Ding (Alibaba Token Foundry). Deng, Chen and Wu contributed equally. There are five authors in total.

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

**Maintainer**：The paper and README do not name a maintainer. The code is hosted under the GitHub organization tapeo-ai, problems are reported as GitHub issues, and the paper's corresponding author is Zhaoyang Liu.

Sources: [1](https://github.com/tapeo-ai/robot-daily-exam) [2](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://arxiv.org/abs/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Control physical robots across multi-day workplaces, including human collaboration, persistent physical state, and cross-day improvement

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says most embodied benchmarks evaluate isolated tasks and leave out continual human interaction, persistent physical state, and cross-day self-improvement

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

## Construction

**Question sources**：Scenes, characters, objects and robot models were adapted from open-source 3D assets, including GRScenes, InteriorAgent, Microsoft Rocketbox, Google Scanned Objects, YCB, Poly Haven, BEHAVIOR-1K and MuJoCo Menagerie. The paper does not describe how the daily subtasks were written or where they came from.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Review process**：For each workplace, an oracle reference solution is checked for solvability: it must finish all grading units within one workday and reach a score of 100%. The paper describes no review process beyond this check, and the README does not mention peer review.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Quality control**：Official scores are computed by an isolated physical verifier from the global physical state of the simulated world. The verifier also logs drops, breakages and the user simulator's judgments, and those judgments never enter the official score.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://arxiv.org/abs/2612.15352) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) [3](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) (accessed 2026-12-15)

## Data format

**Size**：Six workplaces, 10 consecutive workdays in each

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Question types**：Multi-day robot operation with a user-routine simulator

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Modalities**：Robot control and workplace state

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Languages**：The Hugging Face dataset card carries the language tag English and has no separate language section. The paper and README do not state the language of the subtasks or the agent prompts.

Sources: [1](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) [2](https://arxiv.org/html/2612.15352v1) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Difficulty**：The paper gives the average motors-mode score of eight models for each workplace: Office 16.8%, Supermarket 12.7%, Home 10.3%, Restaurant 8.6%, Library 7.8% and Hospital 3.1%. The paper calls Hospital the most demanding workplace overall. In Restaurant and Library, models other than GPT-6.2 Astra and GPT-6.2 Sol score close to zero.

Sources: [1](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

**Public and hidden split**：The Harbor Hub page lists the dataset as Public. The Hugging Face card has a single test split and mentions no public or hidden division. The paper's hidden context refers to 42 workplace constraints disclosed at explicit, vague or implicit levels, and it is not a data split.

Sources: [1](https://hub.harborframework.com/datasets/robot-daily-exam/robot-daily-exam) [2](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) [3](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：The main metric is the 10-day mean physical score for each workplace, and the overall score is the unweighted mean of the six workplaces, reported with 95% bootstrap confidence intervals from 2,000 resamples. Secondary metrics are the count of physically verified subtask completions, the late-period gain Δ6-10 (mean of Days 6 to 10 minus mean of Days 1 to 5), drops per pick (Drop/Pick), and API cost in USD per day ($/Day) and per completed subtask ($/Completed).

Sources: [1](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

**Scoring**：The score is the share of subtasks completed (called requests in the README), judged by an isolated physical verifier against the global physical state of the simulated world, and the user simulator's judgments are not part of the official score. A model's full score consists of six runs, one per workplace, of 10 days each. The Harbor page describes the score as 100 times the daily verifier reward averaged over all 60 days of a mode, while the README says the leaderboard script reports every day and gives no average, which does not match the averaging in the paper and on Harbor.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://hub.harborframework.com/orgs/robot-daily-exam/datasets/robot-daily-exam/latest/leaderboard) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Prompt settings**：All models run in the same Codex harness with its default system prompt and reasoning effort set to high, and the README also supports running through Claude Code. The daily agent budget is 120 minutes (180 minutes for Supermarket) and excludes simulation and rendering, and each workplace day is split into 3 to 5 consecutive periods of 1,200 seconds of robot time each. Each morning the scene resets and the agent starts a new session with no dialogue history, while workspace files such as NOTES.md and skills/grasp.py and the simulated users' memories of past robot behavior persist across days. The two control modes are motors (low-level motor control) and nav (high-level navigation and end-effector pose control).

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Official scripts**：The official repository tapeo-ai/robot-daily-exam provides setup.sh, which pulls three prebuilt images (the 1204-world, 1204-render and 1204-agent tags of ghcr.io/haochen2115/rde), and the 17 exam packages under envs/robot-daily-exam/. Exams run through the Harbor CLI, which the project website pins to harbor==0.20.0, and evals/leaderboard.py summarizes the results. The same dataset can also be run from Harbor Hub without local packages.

Sources: [1](https://github.com/tapeo-ai/robot-daily-exam) [2](https://www.robot-daily-exam.com/) (accessed 2026-12-15)

**Comparability note**：All experiments use the same harness, the same scoring procedure and the same user simulator language model, DeepSeek V4.1 Flash. The ablations used only GPT-6.2 Astra and DeepSeek V4.1 Flash, and only in Restaurant and Supermarket under nav. The README says counted exams use only the Galaxea R1 Pro, while the one-request mini-v2 exam adds Dexmate Vega-1, Unitree G1 (with Dex3 hands), Mobile ALOHA and Franka Mobile.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) [2](https://hub.harborframework.com/datasets/robot-daily-exam/robot-daily-exam) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.15352v1

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) [3](https://www.robot-daily-exam.com/) (accessed 2026-12-15)

**Contamination and disputes**：The paper, README and dataset card do not mention contamination or decontamination. Table 1 lists 60 tasks for this benchmark, while the Table 2 totals are 58 items and 66 grading units, and the paper does not explain the difference.

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://huggingface.co/datasets/robot-daily-exam/robot-daily-exam) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

**Related benchmarks**：The paper and README list no derivative benchmarks. The README also states that version 2.0 is being developed on the 2.0.0-dev branch, and that outside contributions are submitted as one new folder under envs/contrib/.

Sources: [1](https://github.com/tapeo-ai/robot-daily-exam) [2](https://arxiv.org/html/2612.15352v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Official board**：The official website https://www.robot-daily-exam.com/ hosts the leaderboard and a submission form, showing motors results by default with nav available for comparison. The Harbor Hub leaderboard is at https://hub.harborframework.com/orgs/robot-daily-exam/datasets/robot-daily-exam/latest/leaderboard and was last updated on December 9, 2026, with 8 entries.

Sources: [1](https://www.robot-daily-exam.com/) [2](https://hub.harborframework.com/orgs/robot-daily-exam/datasets/robot-daily-exam/latest/leaderboard) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15352v1) [2](https://github.com/tapeo-ai/robot-daily-exam) [3](https://www.robot-daily-exam.com/) (accessed 2026-12-15)

**Results snapshot**：This filing read the first page and abstract and did not transcribe a model score table

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Coverage note**：The filing records the task setup; the model score table was not transcribed

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

## Contact

**Public email**：The README's authors and contact section lists dengjiaji@gmail.com. The project website publishes no contact email.

Sources: [1](https://github.com/tapeo-ai/robot-daily-exam) [2](https://www.robot-daily-exam.com/) (accessed 2026-12-15)

**Code discussion**：https://github.com/tapeo-ai/robot-daily-exam/issues

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://www.robot-daily-exam.com/) [2](https://github.com/tapeo-ai/robot-daily-exam) [3](https://arxiv.org/abs/2612.15352) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://www.robot-daily-exam.com/) [2](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.15352

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Checksum**：9126f4b0259cfdd15cb9a38d6ce6798a62d45c975f7fef5f3fe1843d5d4fcd4b

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**File size**：8541886

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.15352) [2](https://arxiv.org/pdf/2612.15352) [3](https://github.com/tapeo-ai/robot-daily-exam) (accessed 2026-12-11)

**Other documents**：The repository also includes ASSETS.md (sources and changes of third-party assets), CONTRIBUTING.md (contribution guide) and evals/README.md (step-by-step evaluation guide). The arXiv page also offers the TeX source, a DOI and an audio summary.

Sources: [1](https://github.com/tapeo-ai/robot-daily-exam) [2](https://arxiv.org/abs/2612.15352) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 28 fields from the official release pages.
