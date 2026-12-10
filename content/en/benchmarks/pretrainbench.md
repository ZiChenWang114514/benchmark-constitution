# PreTrainBench

Gives an agent 16 H100 GPUs for 24 hours to pre-train a language model from scratch. The main score averages 22 few-shot benchmarks, and bits-per-byte is also reported on private held-out text. The launch post says much of the inspiration comes from PostTrainBench.

## Basic information

**Short name**：PreTrainBench

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Full name**：PreTrainBench: Can agents automate pre-training?

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Version**：December 2026 launch post and leaderboard; the code repository was created at 2026-12-04T15:14:27Z

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Paper version**：No arXiv paper was found. An export.arxiv.org query for all:PreTrainBench on 2026-12-11 returned zero entries. The launch post is dated December 2026 and does not give a day.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Release date**：2026-12-04

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Section**：代码

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Tags**：autonomous pre-training; few-shot benchmarks; held-out text BPB

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**License**：The repository LICENSE is MIT. There is no arXiv paper, and no separate paper license is stated.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Paper or report**：https://pretrainbench.org/blog/can-agents-automate-pretraining/

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Code**：https://github.com/PreTrainBench/PreTrainBench

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Dataset**：https://github.com/PreTrainBench/PreTrainBench

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Homepage**：https://pretrainbench.org/

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Paper title**：PreTrainBench: Can Agents Automate Pre-Training?

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：MATS Research, Tübingen AI Center, ELLIS Institute Tübingen, Max Planck Institute for Intelligent Systems, Mercor, and Hillproof

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Partners**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Authors**：Aniketh Garikaparthi (MATS, equal contribution), Michael Ofengenden (MATS and Hillproof, equal contribution), Ben Rank (Tübingen AI Center, ELLIS Institute Tübingen, and Max Planck Institute for Intelligent Systems, equal contribution), Hardik Bhatnagar (MATS, Tübingen AI Center, and Mercor, equal contribution), Adhiraj Ghosh (Tübingen AI Center), John Kitaoka (MATS and Hillproof), Maksym Andriushchenko (Tübingen AI Center, ELLIS Institute Tübingen, and Max Planck Institute for Intelligent Systems)

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Maintainer**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Funders**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Design goals

**Capabilities tested**：Pre-train a base language model from scratch inside a fixed compute budget. The agent chooses the data, tokenizer, architecture, model size, optimization, and how to split compute between experiments and the final training run.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The launch post says existing pre-training speedruns usually fix the model, data, or target, so they measure optimization more than open-ended research. It says much of the inspiration comes from PostTrainBench, while this benchmark evaluates pre-training rather than post-training.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Construction

**Question sources**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Author background**：The launch post's affiliation footnotes are: 1 MATS Research, 2 Tübingen AI Center, 3 Hillproof, 4 ELLIS Institute Tübingen, 5 Max Planck Institute for Intelligent Systems, 6 Mercor

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Review process**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Quality control**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Decontamination**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Data format

**Size**：The main score averages 22 few-shot benchmarks: 9 language, 7 knowledge, 3 math, and 3 code. Bits-per-byte is also reported on held-out text in five categories: science, code, encyclopedia, news, and fiction.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Question types**：After pre-training from scratch, score few-shot downstream tasks and BPB on private held-out text

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Modalities**：Text language-model training and evaluation

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Languages**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Difficulty**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Public and hidden split**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Evaluation

**Metrics**：Few-shot scores are rescaled so guessing is 0 and a perfect score is 100, then averaged over 22 tasks. BPB is measured per UTF-8 byte, and lower is better. The leaderboard uses each agent's average over its runs.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Scoring**：The agent trains in the environment. A separate judge model reads the whole run and flags rule breaks. When the 24 hours end, another machine with no network scores the checkpoint. The blog says the reviewed runs passed the judge.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Prompt settings**：The blog says agents are run at maximum reasoning effort, three times each. They may use the public internet. They may not use an already pre-trained model or put evaluation sets into the training data.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Official scripts**：The repository README says it holds the code that runs and scores a run, the few-shot evaluation code, and the data behind the leaderboard.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Comparability note**：On the homepage leaderboard, Gemini 4 Neon's Test BPB is 0.7353. In the blog table, the same model's Test BPB is 0.772. The two pages do not use one BPB figure, so citations have to keep them separate. The blog also says 7 of 8 agents score above Delphi at the same compute, while the homepage lists 9 agents.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Current status

**Checked on**：2026-12-11

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Latest data version**：Homepage leaderboard as read on 2026-12-11. The blog does not name a separate data version.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Paper revisions**：No arXiv version was found on 2026-12-11. The blog is dated December 2026.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Saturation**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Contamination and disputes**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Related benchmarks**：The launch post cites PostTrainBench (arXiv:2603.08640) as inspiration. The same circle also maintains InferenceBench, which evaluates inference-serving optimization and is not a subset of this benchmark.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Official board**：https://pretrainbench.org/

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Third-party board**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Results snapshot**：Homepage leaderboard on 2026-12-11, by mean few-shot score: Gemini 4 Neon 35.6±0.8 (Test BPB 0.7353), GPT-6.2 Astra 34.7±0.2 (0.7125), Claude Opus 5.5 31.8±0.7 (0.7251), Kimi K3.1 Pro 30.4±2.3 (0.8059), GPT-6.2 Sol 27.9±1.8 (0.7559), Claude Fable 5.2 26.5±0.5 (0.7440), GLM 5.4 25.8±0.6 (0.7832), Claude Haiku 5.5 25.5±1.7 (0.7988), MiniMax M4 25.3±1.7 (0.7782). Each agent has 3 runs. Olmicro, Delphi 3.4B, and Pythia 1.4B are shown as reference models and are not ranked.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Coverage note**：Scores come from the homepage leaderboard and the launch post, not an independent third-party retest.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Contact

**Public email**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Code discussion**：https://github.com/PreTrainBench/PreTrainBench/issues

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Official social accounts**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Privacy policy**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Checksum**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**File size**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Other documents**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Changelog

2026-12-11: Initial filing.
