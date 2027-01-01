# MolDiscoveryBench

100 tasks reconstruct decisions from published discovery campaigns across six R&D areas. A verifier checks each submission against held-back measurements, and a pass requires every criterion. Under the common protocol the strongest system passed 31 of 100.

## Basic information

**Short name**：MolDiscoveryBench

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Full name**：MolDiscoveryBench: Can AI Agents Make Drug Discovery Decisions from Real Experimental Data?

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Version**：The paper and the project page both report 100 molecular-discovery tasks; the public full package covers 10 retired tasks.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Paper version**：arXiv:2612.43443v1, submitted 2026-12-27.

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Release date**：2026-12-27

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Tags**：Medicinal chemistry; Drug discovery; Molecular discovery decisions; Agent evaluation; Experimental measurements

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**License**：The arXiv page marks the paper as CC BY 4.0. The Hugging Face dataset card says the ten public tasks are released under CC BY 4.0; the experimental records behind each task keep their own licences, listed in that task's SOURCES.md.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Openness**：Partly open

Sources: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Paper or report**：https://arxiv.org/abs/2612.43443

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Code**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) [4](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Dataset**：https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench

Sources: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Homepage**：https://scienceintelligence.org/bio

Sources: [1](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Paper title**：MolDiscoveryBench: Can AI Agents Make Drug Discovery Decisions from Real Experimental Data?

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

## Origin and maintenance

**Initiators**：Science Intelligence; Embedding Labs

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Partners**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Authors**：Robert Wang (Science Intelligence) and Hejia Geng (Embedding Labs); the paper marks equal contribution. Correspondence is to Hejia Geng at hejia@embedding.studio.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Maintainer**：Science Intelligence; Embedding Labs

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

## Design goals

**Capabilities tested**：Measures whether a language-model agent can meet nomination, numerical prediction and ranking requirements together in one submission. The paper says the 100 tasks cover six R&D areas and five primary capabilities; the formal names and per-capability counts of those five capabilities are not fully listed in the text that was read.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Gap in prior benchmarks**：The paper says molecular-prediction benchmarks quantify individual properties, while a decision evaluation also needs to specify what the team knew, which evidence it could still obtain, and which requirements had to hold for the same answer. Looking at each criterion separately would treat joint success on one task as the same as meeting different criteria on different tasks.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

## Construction

**Question sources**：Each task reconstructs a decision from a published discovery campaign: it releases the evidence available at that point and holds back later measurements. An appendix table links each task version to its experimental source, readout and split. The impact statement says the tasks use published or licensed experimental data.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Author background**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Review process**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Quality control**：An offline verifier checks the submission against hidden references. All 100 tasks set the verifier environment_mode to separate: scoring runs in its own image after the agent container has stopped, with networking disabled. The verifier's reference data is not mounted into the agent's environment.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Decontamination**：External network access from the agent container is restricted to a CONNECT proxy that allows only model API hosts, to block direct lookup of published measurements. The paper says containment cannot exclude pretraining exposure, and that many held-out measurements are public. A split on experiment date alone does not establish that the model has never seen the answer.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

## Data format

**Size**：100 tasks. Counts by area: antibody therapeutics 24, small molecules 22, peptide therapeutics 21, protein therapeutics and targets 14, enzyme engineering 11, antibody-drug conjugates 8.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Question types**：The agent submits a candidate list, a ranking, per-molecule predictions, or a request for the next round of measurements within a budget. A pass requires the same submission to meet every threshold.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Modalities**：Structured files; Sequences; Three-dimensional structures; Molecular graphs

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Languages**：English

Sources: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Difficulty**：The paper says the frozen difficulty bands are 76 frontier, 19 hard, 5 medium and 0 easy tasks, derived from three calibration rollouts under the thresholds frozen at publication. Re-grading moves the derived band on 13 tasks; the published label is kept for provenance.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Public and hidden split**：The project page says ten tasks are released in full, while the other ninety publish only the statement and keep full inputs and verifiers closed. Hugging Face says these ten tasks are retired from scoring because their answers are in the repository, and that scores on them are not MolDiscoveryBench results.

Sources: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

## Evaluation

**Metrics**：Strict pass rate: an attempt passes only when every stated criterion holds. The project page also reports a Science Intelligence Index centred at 1000; the paper's headline result remains the strict pass rate.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Scoring**：The pass rate averages binary rewards over attempts. A timeout counts as a pass if the agent has already submitted a passing answer; otherwise it is separated from a completed miss. The verifier runs in a separate container. Continuous scores retain the distance to each threshold without changing the binary pass.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Prompt settings**：Under the common protocol, nine systems get one attempt per task at twice the task's declared time limit; 81 tasks declare a limit of at most one hour. All nine use the same per-task CPU and memory limits without GPUs. GPT-6.2 Sol is reported separately with three attempts per task at the original declared limit, and is not interchangeable with the common protocol.

Sources: [1](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Official scripts**：Hugging Face publishes the tests/ verifiers for the ten public tasks. The project page says the verifiers for the other ninety tasks are not released. No separate official GitHub evaluation repository was found.

Sources: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://scienceintelligence.org/bio) [3](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Comparability note**：GPT-6.2 Sol used a different protocol and cannot be compared directly with the nine single-attempt systems. The ten public tasks are retired and are not a random sample. One attempt per task under the common protocol cannot establish repeatability.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://scienceintelligence.org/bio) (accessed 2027-01-01)

## Current status

**Checked on**：2027-01-01

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) [4](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Latest data version**：Paper v1 corresponds to 100 tasks. The public data are the ten full task packages on Hugging Face; full inputs and verifiers for the other ninety tasks are not released.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Paper revisions**：arXiv lists only v1, submitted 2026-12-27.

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Saturation**：Under the common protocol the strongest system, GPT-6.3 Astra, passed 31 of 100 tasks. The nine systems together passed 55 distinct tasks; on the other 45 every system scored zero. The paper does not declare saturation.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

**Contamination and disputes**：The paper says published data may omit failed experiments, and containment cannot exclude pretraining exposure. One provider replaced the build behind its endpoint during the study; the leaderboard row for DeepSeek V4.1 Flash is the build deepseek-v4-1-flash-261017. The answers to the ten public tasks have been released, so those tasks can no longer be used for scoring.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Related benchmarks**：The paper, project page and dataset card that were read do not report a derivative benchmark.

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

## Leaderboard snapshot

**Snapshot date**：2027-01-01 (paper and project page accessed; experiment run dates are those in the paper)

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Official board**：https://scienceintelligence.org/bio

Sources: [1](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Results snapshot**：[{"rank": 1, "model": "GPT-6.3 Astra", "score": 31, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Codex", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 2, "model": "Muse Wonder", "score": 19, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Muse Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 3, "model": "Claude Sonnet 5.5", "score": 13, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "DeepSeek V4.1 Flash", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "Gemini 4 Carbon", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "Gemini 4 Neon", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 7, "model": "Kimi K3.1 Pro", "score": 11, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 8, "model": "Gemini 4 Hydrogen", "score": 10, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 9, "model": "GLM-5.4", "score": 3, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": null, "model": "GPT-6.2 Sol", "score": 53, "unit": "/300", "metric": "strict pass", "track": "separate protocol / 3 attempts / original time limit", "harness": "Codex (mixed)", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1；通过率 0.177"}]

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

**Coverage note**：The nine common-protocol systems each made 100 attempts. GPT-6.2 Sol made 300 attempts and passed 53, a pass rate of 0.177, listed separately. Early GPT-6 Astra calibration on six tasks is excluded from the leaderboard. The project-page Science Intelligence Index is a separate rating and does not replace the strict pass rate.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (accessed 2027-01-01)

## Contact

**Public email**：The paper's correspondence email is hejia@embedding.studio.

Sources: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Code discussion**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Official social accounts**：Unverified

Sources: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

**Privacy policy**：Unverified

Sources: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (accessed 2027-01-01)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.43443

Sources: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Checksum**：18e77c5c389b080d82d7a0f1fe8356329f1ab8a16dfb02323c238e68e2cd645f

Sources: [1](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**File size**：3006357

Sources: [1](https://arxiv.org/pdf/2612.43443) (accessed 2027-01-01)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.43443) (accessed 2027-01-01)

**Other documents**：[{"title": "MolDiscoveryBench project page", "url": "https://scienceintelligence.org/bio"}, {"title": "MolDiscoveryBench ten public tasks", "url": "https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench"}, {"title": "arXiv HTML", "url": "https://arxiv.org/html/2612.43443"}]

Sources: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://arxiv.org/html/2612.43443) (accessed 2027-01-01)

## Changelog

2027-01-01: Initial filing.
