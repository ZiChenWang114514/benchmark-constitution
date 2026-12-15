# OpenPhysics-Bench

Gives long-horizon coding agents open problems in physics and quantum information and checks whether they make verifiable progress.

## Basic information

**Short name**：OpenPhysics-Bench

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Full name**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Version**：The latest version is 1.0.3, released on 4 December 2026.

Sources: [1](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Paper version**：The paper is available on arXiv only as version v1.

Sources: [1](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Release date**：The first public release, version 1.0.0, came out on 1 December 2026, and the paper was submitted to arXiv on 11 December 2026.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [3](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Tags**：Physics; Open problems; Coding agents

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**License**：The code repository is released under the Apache License 2.0. The Hugging Face task dataset uses a custom term set, openphysics-bench-terms, which requires an access request and acceptance of the terms, bars training and public redistribution, and requires citation. The paper is listed on arXiv under CC BY 4.0.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench/blob/main/LICENSE) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) [3](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [4](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2612.18501

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Code**：The official code repository is https://github.com/OpenRSI-Foundation/openphysics-bench, which contains RSI-Harness and the task fetching and scoring scripts. The official website also links a GitHub repository at https://github.com/OpenRSI-Foundation/openrsi-physics.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://openrsi.foundation/openrsi-physics/) [3](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Dataset**：https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Homepage**：https://openrsi.foundation/openrsi-physics/, the OpenRSI-Physics website of the OpenRSI Foundation.

Sources: [1](https://openrsi.foundation/openrsi-physics/) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Paper title**：OpenPhysics-Bench: Measuring Autonomous AI Research at the Frontier of Physics

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The benchmark is an initiative of the OpenRSI Foundation, under the project name OpenRSI-Physics.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://openrsi.foundation/openrsi-physics/) (accessed 2026-12-16)

**Partners**：The acknowledgments thank Google DeepMind, NVIDIA, Moonshot AI, MiniMax and Tencent for model access and API support, and AfterQuery for supporting the expert review process.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Authors**：The paper lists 73 authors in total, and the first five are Yixiong Chen, Yue Ma, Shujia Liang, Bo Liu and Yichen Feng. The 14-person core team is affiliated with Johns Hopkins University, University of California San Diego, Stanford University, University of Washington, Cornell University, University of Hong Kong, University of California Berkeley, Google, Harvard University and Texas A&M University; the 3 problem authors are Bartłomiej Czech, Xiaoyan Fan and Huanhai Zhou; and the 5-member advisory committee is Shang Wang, Robert S. MacKay, Radha Poovendran, Péter Kránitz and Alan Yuille.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Maintainer**：The current maintainer is the OpenRSI Foundation, whose maintainers review the problem challenge issues in the code repository. The paper's correspondence author is Yixiong Chen.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://openrsi.foundation/openrsi-physics/) [3](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Funders**：The paper has no funding statement. The author contributions name AfterQuery as the review sponsor, which sponsored the expert review of dozens of problems.

Sources: [1](https://arxiv.org/html/2612.18501) [2](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：It measures whether long-horizon coding agents can advance open problems in physics and quantum information without human help, judged by programmatically verifiable progress when the best answer is unknown. The task types are proof, construction, optimization, counterexample, certified computation, formalization and other computation.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/abs/2612.18501) [3](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper says prior benchmarks cover software engineering, ML research and scientific reasoning, while recent open-problem benchmarks focus on mathematics, machine learning or theory. This benchmark is positioned to measure progress on physics open problems that a program can verify.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

## Construction

**Question sources**：Candidates come from the scientific literature, existing collections of open problems, and contributions from physicists. The paper says 48 candidate problems were excluded for limited significance, insufficient room for progress or unreliable verification. The task set includes classical problems such as the kissing number and the Thomson problem.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Author background**：The three problem authors are Bartłomiej Czech (an independent researcher) and Xiaoyan Fan and Huanhai Zhou (Hong Kong University of Science and Technology), who the paper says proposed or recommended specific problems. Benchmark authors used pilot agent runs to judge each problem's scope and to revise its wording.

Sources: [1](https://arxiv.org/html/2612.18501) [2](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Review process**：Domain experts review the scientific formulation of each problem. In total 43 domain experts took part, producing 95 formal review reports, and all 50 tasks received written expert feedback.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Quality control**：A domain-expert physicist ran adversarial verifier tests on all 50 tasks, using a regression suite of 1,482 cases, of which 1,066 are invalid or adversarial submissions. Trajectory audits check literature and tool use, adherence to constraints, verifier integrity and model identity, and runs that break the protocol are excluded.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Decontamination**：The paper's main text describes no dedicated decontamination procedure. Each task has a literature freeze date, after which sources may not be used, and audits check whether reported advances were independently established. The README says agents may use general web resources, but OpenRSI and Hugging Face benchmark resources are blocked.

Sources: [1](https://arxiv.org/html/2612.18501) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

## Data format

**Size**：The Full set has 50 tasks, of which 41 are open research problems and 9 are reproduction tasks, covering seven fields. The Lite subset has 20 tasks, with 10 easy and 10 medium. The Hugging Face card lists a size category below 1K, and the repository totals 201 MB.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) [3](https://github.com/OpenRSI-Foundation/openphysics-bench) [4](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Question types**：Task types are coded P for proof, C for construction, O for optimization, X for counterexample, K for certified computation, F for formalization and N for other computation.

Sources: [1](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Modalities**：The Hugging Face card lists the modality as text, and the paper describes no other modality. The tasks are mainly computational and formal, including Lean 4 formal proofs.

Sources: [1](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Languages**：English. The Hugging Face card lists the language as English.

Sources: [1](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Difficulty**：The Full set has tasks of mixed difficulty. The Lite subset has 10 easy and 10 medium tasks, selected by empirical difficulty to separate agent performance at lower evaluation cost. The paper describes no hard tier.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Public and hidden split**：Task packages, including the statements, agent files, hidden checker and judge, oracle baseline and answer keys, are obtained through an access request on Hugging Face and are not in the GitHub repository. Neither the paper nor the dataset card describes a formal hidden test split separate from the public part.

Sources: [1](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) [3](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

## Evaluation

**Metrics**：Each task scores 0 to 100 points, capped by milestones L0 to L4 at 10, 15, 20, 50 and 100 points respectively. A model's score is the mean over its runs rather than its best run, then the unweighted mean over the 50 Full tasks or the 20 Lite tasks, which gives a Full total and a Lite total.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Scoring**：A task's score is the smaller of its milestone cap and the score mapped from the verified quantity, where 0 means no gain over the baseline, 20 matches the published result, 100 reaches a goal set in advance, and values are linear in between; invalid submissions and valid results without a milestone score 0. The tasks ctl-bb360-v2 and p1-magic-distillation-v2 are scored by milestone only, at 0, 10, 20, 50 and 100 points for L0 to L4. The checkers are deterministic checkers or the Lean 4 proof checker, using exact algebra, interval arithmetic, numerical recomputation, SAT with LRAT proof checking and randomized identity tests. The official website says every score comes from running the problem's official checking program on a fresh copy of the model's final answer.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/html/2612.18501) [3](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [4](https://openrsi.foundation/openrsi-physics/) (accessed 2026-12-16)

**Prompt settings**：Models run in their native agent programs where available, including Codex CLI, Claude Code, Antigravity CLI and Grok Build, at each agent's highest reasoning setting, with web search and terminal access. Each run has a budget of six hours, eight CPU cores and 30 GB of memory, and each task's task.toml budget should stay unchanged. The paper says the full prompts are in Appendix C.

Sources: [1](https://arxiv.org/html/2612.18501) [2](https://arxiv.org/abs/2612.18501) [3](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Official scripts**：The official repository provides RSI-Harness (run with rsi-harness), the task fetching script scripts/fetch_tasks.py (which can fetch all tasks, the Lite subset or a single pinned task), and scripts/leaderboard_points.py, which averages verifier points and reproduces the published scores from run records. Submissions are rechecked with the original verifier in a clean environment, and the tasks use the Harbor package format.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Comparability note**：The v1 paper evaluates 20 model-harness configurations for 1,200 autonomous runs, with GPT-6.1 Sol and Hy4 run three times per task and the rest once. Each model uses its native program, the research reference is fixed before evaluation, and some tasks use task-specific anchors, with L2 below 20 points on 13 tasks. Lite reliability and ranking sensitivity are discussed in Appendix D.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Latest data version**：The latest is 1.0.3, released on 4 December 2026 and pinned to commit 31ff6a993a43. Version 1.0.3 updated four checkers, with no score changes across 96 runs.

Sources: [1](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Paper revisions**：Only version v1 is listed on arXiv. The abstract page gives a submission date of 11 December 2026, while the HTML version is dated 12 December 2026.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Saturation**：The v1 abstract says agents surpassed established baselines on 30 of the 41 open problems. The README, as of 13 December 2026, says that across all 1,250 runs GPT-6.3 Astra beat the published result on 31 problems (plus 10 reproductions) and reached L4 on 12 problems (plus 9 reproductions). The top Full 50 score is 54.5, on a scale that tops out at 100.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Contamination and disputes**：Version 1.0.1 restricted agents' web access during runs, and 1.0.2 restored general public web access while using a proxy to block benchmark resources. Several checker corrections were published on 3 and 4 December 2026, and the 4 December audit changed seven run scores. The v1 paper says all 1,200 research trajectories are released, while the dataset card records that full run trajectories moved behind access approval in version 1.0.1. The v1 paper's Table 1 gives literature cutoffs from 30 June to 26 November 2026, while the README gives freeze dates from 17 October to 12 November 2026, so the two do not match.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/html/2612.18501) [3](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [4](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://arxiv.org/html/2612.18501) [3](https://github.com/OpenRSI-Foundation/openphysics-bench) [4](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) [5](https://openrsi.foundation/openrsi-physics/) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：The snapshot date is 13 December 2026, as stated in the README leaderboard heading.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Official board**：https://openrsi.foundation/openrsi-physics/#leaderboard, the leaderboard section of the OpenRSI-Physics website. When fetched, the page still showed “Loading benchmark data”, so the table could not be read directly.

Sources: [1](https://openrsi.foundation/openrsi-physics/) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) [3](https://openrsi.foundation/openrsi-physics/) [4](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Results snapshot**：In the README table (as of 13 December 2026, top 13 of 21 models), the Full 50 and Lite 20 scores are: GPT-6.3 Astra (Codex CLI 0.177.3, persistent) 54.5 and 64.8; GPT-6.2 Astra (Codex CLI, max) 50.9 and 63.2; GPT-6.2 Sol (Codex CLI, max) 46.8 and 59.7; Fable 5.2 (Claude Code, max) 45.9 and 57.5; Opus 5.5 (Claude Code, max) 42.0 and 53.3; GPT-6.1 Sol (Codex CLI, max) 41.8 and 52.8; Gemini 4 Neon (Antigravity CLI, xhigh) 41.4 and 58.4; GPT-6.1 Terra (Codex CLI, max) 38.6 and 49.5; Sonnet 5.5 (Claude Code, max) 37.0 and 45.3; Gemini 4 Carbon (Antigravity CLI, high) 35.2 and 49.6; Gemini 4 Hydrogen (Antigravity CLI, xhigh) 31.8 and 41.5; Kimi K3.1 Pro (Claude Code, max) 27.1 and 33.9; MiniMax M4 (Claude Code, max) 26.6 and 33.3.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Coverage note**：The README table lists only the top 13 of 21 models, and its full table adds costs, per-field scores, 95% ranges and links to gated run logs. The v1 paper reports 20 model-harness configurations and 1,200 runs, while the README badge shows 21 models and 1,250 runs.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) [2](https://arxiv.org/abs/2612.18501) [3](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

## Contact

**Public email**：The project support email is openphysics.support@gmail.com, as listed on the official website. The paper's correspondence author is Yixiong Chen, at ychen646@jh.edu, as listed in the HTML version of the paper.

Sources: [1](https://openrsi.foundation/openrsi-physics/) [2](https://arxiv.org/html/2612.18501) (accessed 2026-12-16)

**Code discussion**：Problems are reported through a “Challenge a problem” issue in the code repository, for ambiguous statements, wrong record lines, faulty checkers or unfair scoring, with sensitive details sent through a private channel the team arranges. A maintainer checks every challenge, and confirmed challenges are credited on the Contributors page. New problems should go to Physics Commons, not to this benchmark.

Sources: [1](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://openrsi.foundation/openrsi-physics/) [2](https://github.com/OpenRSI-Foundation/openphysics-bench) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://openrsi.foundation/openrsi-physics/) (accessed 2026-12-16)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.18501

Sources: [1](https://arxiv.org/pdf/2612.18501) [2](https://arxiv.org/abs/2612.18501) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

**Other documents**：The HTML version of the paper is at https://arxiv.org/html/2612.18501v1, the TeX source at https://arxiv.org/src/2612.18501, and the DOI is https://doi.org/10.48550/arXiv.2612.18501. The Hugging Face dataset card also links a run log dataset at https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-trajectories-main, whose access status the card does not state.

Sources: [1](https://arxiv.org/abs/2612.18501) [2](https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-bench) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 47 fields from the official release pages.
