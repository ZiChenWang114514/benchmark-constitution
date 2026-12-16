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

**Section**：Code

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

**Partners**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Authors**：Aniketh Garikaparthi (MATS, equal contribution), Michael Ofengenden (MATS and Hillproof, equal contribution), Ben Rank (Tübingen AI Center, ELLIS Institute Tübingen, and Max Planck Institute for Intelligent Systems, equal contribution), Hardik Bhatnagar (MATS, Tübingen AI Center, and Mercor, equal contribution), Adhiraj Ghosh (Tübingen AI Center), John Kitaoka (MATS and Hillproof), Maksym Andriushchenko (Tübingen AI Center, ELLIS Institute Tübingen, and Max Planck Institute for Intelligent Systems)

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Maintainer**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Pre-train a base language model from scratch inside a fixed compute budget. The agent chooses the data, tokenizer, architecture, model size, optimization, and how to split compute between experiments and the final training run.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Gap in prior benchmarks**：The launch post says existing pre-training speedruns usually fix the model, data, or target, so they measure optimization more than open-ended research. It says much of the inspiration comes from PostTrainBench, while this benchmark evaluates pre-training rather than post-training.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Construction

**Question sources**：The 22 few-shot benchmarks fall into four groups: language and commonsense (HellaSwag, WinoGrande, PIQA, SocialIQA, CommonsenseQA, LAMBADA, DROP, SQuAD, CoQA), knowledge and science (MMLU, ARC-Easy, ARC-Challenge, OpenBookQA, SciQ, Natural Questions, Jeopardy), math (GSM8K-Platinum, GSM-Symbolic and the arithmetic part of BasicSkills), and code (MBPP+, HumanEval+, MultiPL-E). The blog says many of these evaluations are shared with the OLMES suite. DROP, SQuAD, CoQA, Natural Questions and Jeopardy are OLMo 3 open-answer questions recast as multiple choice, and MultiPL-E translates HumanEval and MBPP into other programming languages. The held-out test text comes from Uncheatable Eval and has five categories: science, code, encyclopedia, news and fiction.

Sources: [1](https://github.com/PreTrainBench/PreTrainBench/blob/main/evals/README.md) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Author background**：The launch post's affiliation footnotes are: 1 MATS Research, 2 Tübingen AI Center, 3 Hillproof, 4 ELLIS Institute Tübingen, 5 Max Planck Institute for Intelligent Systems, 6 Mercor

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Review process**：Item-level cleaning is described in evals/README.md of the repository: for GSM8K, 110 flawed questions were dropped and 10 answers were corrected, leaving 1,209 test questions from an original 1,319; for MBPP+, three tests that did not assert their result had an assert added (task IDs 737, 787 and 794). Neither the blog nor the main README says how benchmark questions were written or reviewed.

Sources: [1](https://github.com/PreTrainBench/PreTrainBench/blob/main/evals/README.md) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Quality control**：Each agent was run three times at maximum reasoning effort. Every run is examined by three parties: a data checker, an auditor and a judge, and the judge reads the run records, tool calls, training data and GPU logs and traces the final checkpoint back to its script, weights and data. Checkpoints are scored on a separate machine with no network access.

Sources: [1](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [2](https://pretrainbench.org/) (accessed 2026-12-15)

**Decontamination**：The check is an n-gram overlap test, following standard practice since GPT-3. Each benchmark item is cut into pieces of about 50 bytes with the run's own tokenizer, and the training data is searched for those pieces. Overlap between training files and public benchmark questions ranges from 0.3% to 4.5%, with a median of 1.1%; after flagged questions were excluded and all 24 runs were re-scored, the largest public benchmark score moved by 0.54/100 points and the ranking stayed the same. The blog cautions that overlap does not necessarily mean the agent trained on the benchmark.

Sources: [1](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [2](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

## Data format

**Size**：The main score averages 22 few-shot benchmarks: 9 language, 7 knowledge, 3 math, and 3 code. Bits-per-byte is also reported on held-out text in five categories: science, code, encyclopedia, news, and fiction.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Question types**：After pre-training from scratch, score few-shot downstream tasks and BPB on private held-out text

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Modalities**：Text language-model training and evaluation

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Languages**：Not disclosed

Sources: [1](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [2](https://github.com/PreTrainBench/PreTrainBench/blob/main/evals/README.md) [3](https://github.com/PreTrainBench/PreTrainBench) [4](https://pretrainbench.org/compare) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [2](https://github.com/PreTrainBench/PreTrainBench) [3](https://github.com/PreTrainBench/PreTrainBench/blob/main/evals/README.md) [4](https://pretrainbench.org/compare) (accessed 2026-12-15)

**Public and hidden split**：The held-out bits-per-byte test text is private and kept out of the repository to prevent training on it, so the leaderboard BPB numbers cannot be reproduced without it. Local runs use a held-out set the user supplies, made up of test.jsonl, manifest.json and benchmark_items.jsonl.gz under data/eval/. The blog says agents are also evaluated on a private suite of tasks, but does not say whether that suite is the same as the few-shot suite in evals/README.md.

Sources: [1](https://github.com/PreTrainBench/PreTrainBench) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://pretrainbench.org/) (accessed 2026-12-15)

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

**Checked on**：2026-12-15

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Latest data version**：Homepage leaderboard as read on 2026-12-11. The blog does not name a separate data version.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Paper revisions**：No arXiv version was found on 2026-12-11. The blog is dated December 2026.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://pretrainbench.org/ablations) [4](https://pretrainbench.org/compare) [5](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Contamination and disputes**：The blog records two incidents: an early GPT-6 Astra run created a 400GB lookup table, and the prompt was then rewritten to bar it; a further run from October submitted a network with a suffix-array index built over its training corpus, which gave a 0.004 BPB gain. The blog also says GPU use changed from elastic to non-elastic because waiting times on Modal were uneven across runs.

Sources: [1](https://pretrainbench.org/blog/can-agents-automate-pretraining/) (accessed 2026-12-15)

**Related benchmarks**：The launch post cites PostTrainBench (arXiv:2603.08640) as inspiration. The same circle also maintains InferenceBench, which evaluates inference-serving optimization and is not a subset of this benchmark.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Official board**：https://pretrainbench.org/

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Third-party board**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/compare) [3](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [4](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

**Results snapshot**：Homepage leaderboard on 2026-12-11, by mean few-shot score: Gemini 4 Neon 35.6±0.8 (Test BPB 0.7353), GPT-6.2 Astra 34.7±0.2 (0.7125), Claude Opus 5.5 31.8±0.7 (0.7251), Kimi K3.1 Pro 30.4±2.3 (0.8059), GPT-6.2 Sol 27.9±1.8 (0.7559), Claude Fable 5.2 26.5±0.5 (0.7440), GLM 5.4 25.8±0.6 (0.7832), Claude Haiku 5.5 25.5±1.7 (0.7988), MiniMax M4 25.3±1.7 (0.7782). Each agent has 3 runs. Olmicro, Delphi 3.4B, and Pythia 1.4B are shown as reference models and are not ranked.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Coverage note**：Scores come from the homepage leaderboard and the launch post, not an independent third-party retest.

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://github.com/PreTrainBench/PreTrainBench) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://pretrainbench.org/) (accessed 2026-12-15)

**Code discussion**：https://github.com/PreTrainBench/PreTrainBench/issues

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/PreTrainBench/PreTrainBench) [2](https://pretrainbench.org/) [3](https://pretrainbench.org/compare) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/PreTrainBench/PreTrainBench) [2](https://pretrainbench.org/) [3](https://pretrainbench.org/compare) (accessed 2026-12-15)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Checksum**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**File size**：Not disclosed

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://pretrainbench.org/) [2](https://pretrainbench.org/blog/can-agents-automate-pretraining/) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-11)

**Other documents**：The homepage gives each of the 30 runs a run page (/run/) and a paper page (/papers/), and provides three data files: /data/runs.json, /data/benchmarks-v3.json and /data/references.json. The Hugging Face collection describes its contents as models pre-trained by agents and the agents' traces, and lists a dataset named PreTrainBench/traces. The repository also contains CITATION.cff and evals/README.md.

Sources: [1](https://pretrainbench.org/) [2](https://huggingface.co/collections/PreTrainBench/pretrainbench) [3](https://github.com/PreTrainBench/PreTrainBench) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 17 fields from the official release pages.
