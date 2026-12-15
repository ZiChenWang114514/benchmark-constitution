# RoboEscape

Chained escape-room puzzles in Isaac Sim for a mobile manipulator that must discover clues and prerequisites during execution and then act on them. Failures are split between a planner that chose the wrong subgoal and an executor that could not carry out the right one.

## Basic information

**Short name**：RoboEscape

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Full name**：RoboEscape: a physical escape-room benchmark for diagnosing dual-system vision-language-action models

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Version**：arXiv:2612.14646v1

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Paper version**：arXiv:2612.14646v1（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Section**：机器人与具身

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Tags**：escape-room puzzles; mobile manipulation; planner versus executor

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.14646

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Paper title**：RoboEscape: A Physical Escape-Room Benchmark for Diagnosing Dual-System VLAs

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Partners**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Authors**：Nine authors, in the order the paper lists them: Sungwoong Kim, Donghoon Kang, Jaemin Lee, Sangjun Park, Minhyeok Oh, Hoseok Lee, Jongmin Park, Taeheon Kim and Youngjae Yu.

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Diagnose planner failures and executor failures separately in physical escape rooms whose prerequisites must be found during execution

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says end-to-end success does not separate a planner that chose the wrong subgoal from a policy that could not execute the right one

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

## Construction

**Question sources**：The paper says RED automates scene generation with agents. It describes two approaches: a vanilla agent with a skill, where GPT-6 Astra at XHigh reasoning effort writes the whole scene from the skill, and SceneSmith, which generates the room and furniture before a skill-guided agent places the puzzle objects and clues. When writing a puzzle graph, the agent takes a target difficulty-axis profile and a target platform as input.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Review process**：A generated scene joins the benchmark only after it passes three checks: the scene contract check, a teleoperation solvability check, and a check that random interaction within the budget fails to solve it.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Quality control**：Startup validation rejects any scene that violates the scene contract. The contract requires that a manipulable object or physical task surface use the same geometry for rendering and collision. A startup probe moves a task body, compares its pose in PhysX and in Fabric, restores it, and rejects the scene if the two differ by more than 2 mm.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Data format

**Size**：Appendix E lists 22 scenarios with their puzzles, which total 78 puzzles when counted entry by entry; the paper gives no total. System 1 evaluation uses 11 puzzles, and each of 12 checkpoints runs 5 trials on each puzzle, giving 660 trials with 74 successes (11.2%). Appendix A.2 reports 385 valid System 2 trials, of which 21 ended in verified escapes (5.5%).

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Question types**：Chained escape-room puzzles in Isaac Sim, with robot-control actions rather than text commands

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Modalities**：Simulated mobile manipulation

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Languages**：The paper does not name a specific language. Training examples pair observations with a natural-language instruction, and System 2 manipulation requests are phrased in ordinary language.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Difficulty**：Difficulty is described by six human-rated axes, each scored on a 1 to 5 Likert scale with anchors at 1, 3 and 5. The axes are long-term memory, instruction vagueness, reasoning and planning, brute-force resistance, control sensitivity and environmental dynamics. Long-term memory is rated per scenario and the other axes per puzzle. Five operators who solved the scenarios by teleoperation have rated 14 scenarios, with two to five operators per scenario, and 20 survey raters took part by watching a video clip of each puzzle without having played the tasks.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Evaluation

**Metrics**：The primary metric is success, meaning the share of evaluated puzzles or scenarios that meet the verified completion condition. Progress is the share of task-defined subgoals completed, with each subgoal counted at most once. Axis-specific success rates are reported alongside full-scenario success. System 1 reports puzzle success under reference planning and assisted positioning, and System 2 reports verified escapes and progress results.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Scoring**：A puzzle or scenario counts as a success once it meets the verified completion condition. Progress is computed over the subgoals the task defines, and a repeated subgoal is counted only once so that repeated actions do not inflate the score. Both success and progress are measured within a time and action budget shared by all experimental conditions.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Prompt settings**：The System 2 prompt describes the robot's tools but not the puzzle's subtasks, their order or its state, so progress must be inferred from what the planner sees. The prompt withholds the action catalogue, the solution order and internal completion flags. Scenario trials aim to leave the room within 30 simulated minutes, and single-puzzle trials have a 10-minute simulated budget. Both conditions use medium reasoning effort for participants, and the Game Master runs at high reasoning effort.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Comparability note**：Section 5.2 says the planner results use one trial per scenario and are indicative only, while the Table 7 caption reports five valid trials per planner and scenario, so the two statements do not match. Section 6 notes that the difficulty axes rest on human judgment from a limited pool of raters.

Sources: [1](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.14646v1

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Contamination and disputes**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Results snapshot**：This filing read the abstract's description of the diagnosis setup and did not transcribe model scores

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Coverage note**：The score table was not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.14646

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Checksum**：7ee955003f3498ef21284f94cf89d4cb614a064b08e777e5820cfadca6ddd88f

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**File size**：15784545

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/pdf/2612.14646) (accessed 2026-12-11)

**Other documents**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.14646) [2](https://arxiv.org/html/2612.14646v1) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 30 fields from the official release pages.
