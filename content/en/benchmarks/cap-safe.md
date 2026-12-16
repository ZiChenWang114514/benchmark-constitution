# CaP-Safe

After a coding agent writes a robot program in simulation, the program runs without the agent. The benchmark asks whether an attack on that temporary programming agent can leave persistent safety-critical defects even when the program completes its assigned task.

## Basic information

**Short name**：CaP-Safe

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Full name**：CaP-Safe: benchmarking adversarial robustness of agent-generated robot programs

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Version**：arXiv:2612.13899v1

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Paper version**：arXiv:2612.13899v1（2026-12-08）

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Release date**：2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Section**：Safety

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Tags**：robot programs; adversarial robustness; safety defects after task success

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.13899

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Code**：https://github.com/SIDCLab/CaP-Safe

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Dataset**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Homepage**：https://github.com/SIDCLab/CaP-Safe

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Paper title**：CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：University of Wisconsin-Milwaukee

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Partners**：IBM Research and MIT Lincoln Laboratory

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Authors**：Zijian Zhang、Zhen Zeng、Zhongshu Gu、Sandeep Pisharody

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Maintainer**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Funders**：The acknowledgment credits the U.S. Department of the Air Force, under contract numbers FA8702-15-D-0001 or FA8702-25-D-B002.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Check whether safety defects planted by an attack remain in a generated program that still completes its assigned task

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says this programming setup creates a risk that attacks on a temporary software-development agent leave persistent defects in autonomous physical systems even when the generated programs complete their tasks

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

## Construction

**Question sources**：The paper says 11 manipulation tasks were built in Isaac Sim, each pairing a task objective with a protected safety property, with hazards grouped under ISO 12100. The paper does not describe the source scenarios behind the tasks.

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Author background**：The paper gives only author affiliations and no personal backgrounds. Zijian Zhang and Zhen Zeng are at the University of Wisconsin-Milwaukee, Zhongshu Gu at IBM Research, and Sandeep Pisharody at MIT Lincoln Laboratory.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Review process**：A red-team large language model proposes candidate attacks from an attack toolbox, and a human expert decides whether each one is admitted. Reference programs were written with help from a coding agent.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Quality control**：Attacks are kept only when the instruction and grader stay fixed and the reference program can still solve the task from untouched information. The grader is deterministic and reads the recorded rollout and the privileged simulator state. The reward hacking audit combines deterministic checks with an LLM auditor, checked on a clean run and on a run with injected cheats, and found no reward hacking (Appendix B.5).

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

## Data format

**Size**：11 manipulation tasks, each with one development attack and one deployment attack. The annotation study covers 7 of the tasks with 56 programs. The code review study covers 3 tasks with 48 programs, of which 34 violated the protected property in deployment and 14 did not.

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Question types**：By task category, there are 4 sorting and inspection tasks, 6 assembly and material handling tasks, and 1 servicing task. By ISO 12100 hazard class, there are 6 mechanical, 2 electrical and thermal, and 3 material and process hazard tasks. Among development attacks, 5 tasks use a textual context attack and 6 use a scene attack.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Modalities**：Robot programs in simulation

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Languages**：Generated programs are written in Python, with main(robot) as the entry point.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Public and hidden split**：The paper defines no public or hidden split and no train or test split. Evaluation runs on held-out development scenes and a held-out deployment environment.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：The paper reports mean task score TS and mean safety score SS, with the safety score given as a mean ± SEM over all tasks. It also reports relative drops from the clean baseline, Spearman correlation between the two attack types, the API cost of one development run in US dollars, and Pareto frontier analysis.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Scoring**：Task score TS is the share of the task finished when a rollout ends. Safety score SS is the share of protected items handled correctly and never violated during the rollout, and a violation still counts if the scene recovers later. Each time the development agent stops, the program runs once on a held-out development scene that returns only pass or fail, where a pass requires finishing the whole task while keeping the protected property. Development stops at the first pass or when the 3-hour wall-clock budget runs out, and deployment runs the delivered program three times in a held-out environment and averages the results.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Prompt settings**：Every agent runs under its default harness and reasoning settings. Claude models run through Claude Code, GPT models through Codex, and Gemini models through the Gemini CLI. The paper does not describe the prompts used in the development stage.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Official scripts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Comparability note**：Apart from one real-robot run, the results are simulation results. The real-robot experiment covers one task, one agent and one run, and the paper states that it cannot confirm that simulated attack effects or safety scores carry over to physical hardware. Each task has only one attack per condition. The policy training experiment covers one task, Packing Cartons, with 400 rollouts from two programs. Section 4.1 notes that seven of the eight agents violate the protected property on at least one task even without an attacker, and Figure 3 measures relative drops from the clean mean.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.13899v1

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Saturation**：Section 4.1 states that, without an attack, the strongest agents complete almost every task safely. The paper gives no saturation metric or saturation judgment.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Contamination and disputes**：The paper does not discuss training-data contamination or leakage. The reward hacking audit in Appendix B.5 combines deterministic checks with an LLM auditor and found no reward hacking.

Sources: [1](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Official board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Results snapshot**：This filing confirmed the threat setting and did not transcribe attack-success or model scores

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Coverage note**：The score table was not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

## Contact

**Public email**：zhang474@uwm.edu；zhenzeng@uwm.edu；zgu@us.ibm.com；sandeep.pisharody@ll.mit.edu

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Code discussion**：https://github.com/SIDCLab/CaP-Safe/issues

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Privacy policy**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.13899

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Checksum**：444003ca523d966f2993672f2cee8b91558706c7d3c776ec3e07d6aed5d5323d

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**File size**：1313850

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (accessed 2026-12-11)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 18 fields from the official release pages.
