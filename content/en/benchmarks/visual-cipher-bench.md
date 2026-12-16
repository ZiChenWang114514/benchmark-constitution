# Visual Cipher Bench

A long-horizon visual reasoning benchmark for agents: 40 original image puzzles whose rules and clues live only in the images, 60 minutes each, graded by exact match. The paper reports GPT-6 Astra (max) as the best of 29 configurations at only 26.7%, with five of eight models below 1%.

## Basic information

**Short name**：Visual Cipher Bench

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Full name**：Visual Cipher Bench: Benchmarking LLM Agents on Long-Horizon Visual Reasoning

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Version**：arXiv:2611.16861v1; 40 original puzzles, 67 images

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Paper version**：arXiv:2611.16861v1 (first submitted 2026-11-12)

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Release date**：2026-11-12

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Tags**：visual reasoning; long-horizon reasoning; agents; puzzles

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.16861

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Code**：Official code repository linked from the project homepage: https://github.com/Einsia/Visual-Cipher-Bench

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://github.com/Einsia/Visual-Cipher-Bench) [3](https://raw.githubusercontent.com/Einsia/Visual-Cipher-Bench/main/README.md) (accessed 2026-11-19)

**Dataset**：The tasks and images are published in the official code repository: https://github.com/Einsia/Visual-Cipher-Bench (the README states that the benchmark contains 40 original visual puzzles and 67 images, under tasks/)

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://raw.githubusercontent.com/Einsia/Visual-Cipher-Bench/main/README.md) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-19)

**Homepage**：https://lab.einsia.ai/visual-cipher-bench

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Paper title**：Visual Cipher Bench: Benchmarking LLM Agents on Long-Horizon Visual Reasoning

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Navers Lab, Einsia.AI and Tsinghua University

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Partners**：The official project page lists Navers Lab, Einsia.AI and Tsinghua University as partners. The paper prints the same three names as its author affiliations.

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

**Authors**：Deyao Hong, Jiayi Jiang, Yuchun Chen, Yixuan Shi, Wenyi Li, Zheng Jiang, Chengxing Xie, Mingyu Su, Qingle Liu, Mingju Gao, Yizhe Chi, Youjie Zheng, Calvin Xiao, Kaisen Yang, Huan-ang Gao (15 authors)

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Maintainer**：The official files do not name an individual maintainer. The code repository is owned by the GitHub organization Einsia, and the project page footer credits Navers lab. The contribution rules require explicit maintainer review for changes to puzzle images, instructions, answers, time limits or runner versions.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/CONTRIBUTING.md) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16861) [2](https://lab.einsia.ai/visual-cipher-bench) [3](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether agents can cycle between visual inspection and hypothesis testing over long horizons: propose rules, check them against global visual constraints and decode the answer from static images.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that language-model agents show long-horizon reasoning on coding and terminal benchmarks such as SWE-Bench Pro and Terminal-Bench, but whether this carries over to visual reasoning is unclear; without external verification an agent may stop after a locally valid step or commit early to a flawed rule.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

## Construction

**Question sources**：All puzzles are original; every rule and clue is embedded only in static images, with no intermediate feedback during solving.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

**Review process**：Human experts reviewed every puzzle to confirm a sound solution path, sufficient visual evidence and a unique answer; hidden walkthroughs and reference solvers ensure solvability and enable process auditing.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Quality control**：Each puzzle comes with a complete solution, including a walkthrough and a reference solver. The reference solver reproduces the reference answer from the puzzle images alone, and an oracle agent passes the grader on all 40 tasks. The contribution rules require evidence that the image, walkthrough, reference solver and expected answer agree, plus an oracle check, for any change to a task.

Sources: [1](https://arxiv.org/html/2611.16861) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/CONTRIBUTING.md) [3](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16861) [2](https://github.com/Einsia/Visual-Cipher-Bench) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-12-15)

## Data format

**Size**：40 puzzles (67 images) in four categories of 10: spatial manipulation and simulation, logical constraints and planning, rule induction, and knowledge-based decoding

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Question types**：One to three puzzle images per task with a single final answer

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Modalities**：Images and text, with tools for image processing in an offline coding sandbox

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Languages**：The submission instruction is in English. Reference answers are 4 to 30 characters long: 28 are English words or phrases, and 12 include digit strings or letter codes. The paper notes that some puzzles may refer to outside conventions such as Morse code and Braille.

Sources: [1](https://arxiv.org/html/2611.16861) [2](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-12-15)

**Difficulty**：The paper does not grade puzzles by difficulty level. Each attempt has a 60 minute time limit. The paper says the benchmark is far from saturated: the best configuration scores 26.7%, and five of the eight models score below 1% in their best configuration. Pooled over all runs, rule induction accuracy is only 0.6%.

Sources: [1](https://arxiv.org/html/2611.16861) [2](https://arxiv.org/abs/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-12-15)

**Public and hidden split**：The official materials do not describe a public and hidden split. The GitHub repository's tasks/ folder contains all 40 tasks, and each task folder holds the images, task configuration, reference solution and verifier. The reference solutions and verifiers must stay outside the evaluated agent's filesystem.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

## Evaluation

**Metrics**：Mean accuracy: each model and reasoning-effort configuration runs three times on all 40 tasks, averaged over 120 attempts

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Scoring**：Strict exact match on the final answer; 60 minutes per puzzle.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Prompt settings**：The standard instruction asks the agent to solve the puzzle from the images in /app/images/ and write the final answer to /work/answer.txt, and text given only in conversation does not count as a submission. Agents receive no feedback on correctness while they solve. In a hint experiment on a ten-task subset, a mechanism hint naming the core update rule raised accuracy from 12.2% to 51.1%, a representation-only hint gave 16.7%, and both hints together gave 57.8%. The hints give no intermediate states or answers.

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/docs/SETUP.md) [3](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

**Official scripts**：The official repository provides scripts/build_base_image.sh, which builds the base image and checks the hashes of the pinned agent binaries. Evaluation runs on Harbor v0.24.0, and each task ships with a deterministic verifier. An oracle run executes the bundled reference solution and passes it to the verifier without calling a model API. The image pins Codex 0.163.0 and Claude Code 2.1.296.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/docs/SETUP.md) [3](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

**Comparability note**：The paper has no separate comparability statement, but the official setup guide gives a related warning. Timing from amd64 emulation on ARM hosts is not comparable to the reported experiment, and the 60 minute agent execution limit should stay unchanged. In the paper, GPT family models run through Codex CLI and the other models run through Claude Code CLI. The contribution rules also require a statement on whether existing results stay comparable after changes to tasks, answers, time limits or runner versions.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/docs/SETUP.md) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/CONTRIBUTING.md) [3](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://lab.einsia.ai/visual-cipher-bench) [3](https://arxiv.org/abs/2611.16861) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-12 14:33:46 UTC.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Saturation**：Far from saturated: the strongest configuration reaches only 26.7%, and five of eight models score below 1% at their best.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Contamination and disputes**：The paper reports that on a ten-task subset spanning all four categories, a single non-spoiler mechanism hint lifts accuracy from 7.8% to 55.6% and cuts timeouts from 51 to 18.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://lab.einsia.ai/visual-cipher-bench) [3](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Official board**：The official leaderboard is a section of the official project page at https://lab.einsia.ai/visual-cipher-bench/#leaderboard. The project page does not link to any external leaderboard site.

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://lab.einsia.ai/visual-cipher-bench) [3](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

**Results snapshot**：Author-run across eight models and 29 reasoning-effort configurations (Claude Opus 5.5, Claude Sonnet 5.5, GPT-6.1 Sol, GPT-6 Astra, GPT-6 Luna, DeepSeek V4.1 Flash, Qwen 3.8 Max, Kimi K3.1 Pro). GPT-6 Astra (max) is highest at 26.7%. Pooled by category, spatial manipulation and simulation reaches 22.8% and rule induction only 0.6%.

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Coverage note**：The leaderboard covers the eight models tested in the paper, with 29 reasoning-effort configurations in total. Each configuration runs independently three times on all 40 tasks, for 3480 graded runs in total. The figure caption on the project page says it shows the best reported configuration for each model.

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://arxiv.org/html/2611.16861) (accessed 2026-12-15)

## Contact

**Public email**：Contact email listed in the paper: nana@einsia.ai

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Code discussion**：CONTRIBUTING.md asks that anyone who wants to change a puzzle or its grading first open an issue with the task ID, the observed behavior and a minimal reproduction. Discussions that contain answers or solving mechanisms must be labeled as spoilers. The file does not describe any other question process or contact channel.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/CONTRIBUTING.md) [2](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://arxiv.org/abs/2611.16861) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://lab.einsia.ai/visual-cipher-bench) [2](https://github.com/Einsia/Visual-Cipher-Bench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.16861

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Checksum**：ab27d860e82b2ab8f09f242bda065862962210160b89237f25d400640ae21e19

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**File size**：1554439

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16861) [2](https://arxiv.org/pdf/2611.16861) [3](https://lab.einsia.ai/visual-cipher-bench) (accessed 2026-11-16)

**Other documents**：The official repository also has docs/SETUP.md, a setup and run guide, tasks/README.md, an index of the tasks, and CONTRIBUTING.md, which sets the contribution and change rules. It also includes SCHEMA.md with checksums, NOTICE and THIRD_PARTY_NOTICES.md for third-party material, and docs/EVALUATION.md, which defines how scores are aggregated.

Sources: [1](https://github.com/Einsia/Visual-Cipher-Bench) [2](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/CONTRIBUTING.md) [3](https://github.com/Einsia/Visual-Cipher-Bench/blob/main/docs/SETUP.md) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-11-19: Added official code repository URL; 2026-11-19: Added official location of the task and image data; 2026-12-15: Filled 21 fields from the official release pages.
