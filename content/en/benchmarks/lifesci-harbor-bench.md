# LifeSci-Harbor-Bench

A life-science open-research task set on Hugging Face. Dataset info and the archive both count 503 tasks, while the card also says 500. Task directories contain instruction.md and verifier scripts, but lack the standard Harbor task.toml, Dockerfile and solution/.

## Basic information

**Short name**：LifeSci-Harbor-Bench

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Full name**：LifeSci-Harbor-Bench: open research tasks for agentic life science

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Version**：The dataset card uses both 500 and 503 as the task count. The Hugging Face dataset info and the archive downloaded for this filing both count 503 tasks.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Paper version**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Release date**：The Hugging Face dataset was created on 2026-09-06, and the last recorded modification is 2026-09-14. The dataset card does not give a separate paper date.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Section**：Biology and medicine

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Tags**：life science；aging and healthspan；agent evaluation；dry-lab research

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**License**：The dataset card states the MIT License.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Openness**：Partly open

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Paper or report**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Code**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Dataset**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Homepage**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Paper title**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Origin and maintenance

**Initiators**：The Hugging Face dataset author account is mondaycake. The dataset card does not name an institution.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Partners**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Authors**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Maintainer**：mondaycake

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Funders**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Design goals

**Capabilities tested**：The dataset evaluates coding agents on long-horizon open research in real, computationally checkable dry-lab life science, with emphasis on aging, longevity and healthspan. The card says scoring looks at research quality, methodological rigor and reproducibility, rather than whether one number is correct.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Gap in prior benchmarks**：The card says existing scientific-agent benchmarks either ask for a single analysis on real data with fuzzy ground truth, or use synthetic data with known answers that invite reward hacking. This dataset instead uses open research on real data and scores process quality.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Construction

**Question sources**：The card says every task is drawn from real scientific literature, clinical trials and public databases, and cites DOI, PMID and NCT identifiers. Those sources were not checked task by task in this filing.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Author background**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Review process**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Quality control**：The card describes a v4.0 verifier with deterministic checks, a rubric, claim verification, hallucination detection, cognitive traps and anti-hacking layers, plus an optional language-model judge. An inspected verify.py in the archive calls itself a v4.0 five-layer anti-hacking verifier.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Decontamination**：The card says each task includes 2 to 3 distractor datasets marked do-not-use, and that sources were checked with no fabricated sources. The inspected instruction.md files do not contain a harbor-canary string.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

## Data format

**Size**：Hugging Face dataset info states 503 rows in the train split. The downloaded archive contains 503 instruction.md files in 30 domain directories. The card text often says 500 tasks, the key-numbers table says 503, and the citation block again says 500.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Question types**：Open-ended dry-lab research tasks. An agent reads instruction.md, obtains data from the data notes, submits research artifacts, and is scored by tests/verify.py.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Modalities**：Task instructions are text and point to literature, clinical-trial records and public databases. The omics or structure data differ by task; the card does not give one modality list.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Languages**：The inspected task instructions and the dataset card are in English.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Difficulty**：The card states an average estimated effort of 140 hours, with a v4.0 range of 100 to 200 hours. Inspected tasks give an advanced or expert difficulty tier and estimated tool-call counts.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Public and hidden split**：Instructions, reference pipeline skeletons and verifier scripts for 503 tasks are public in the archive. The card says that from v3.0 each task has 4 undisclosed verification invariants. Task directories in the archive provide environment/DATA_SOURCES.md rather than a full bundled copy of the raw data.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

## Evaluation

**Metrics**：The card reports a reward from 0 to 1 and per-layer scores. Critical-failure rules cap the total score at 0.3 when deliverables are incomplete, no executable code is present, or hallucination is detected.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Scoring**：The card lists deterministic checks at 30%, a fine-grained rubric at 25%, claim verification at 15%, hallucination detection at 15%, cognitive traps at 10% and iteration at 5%, with a language-model judge blended in when an API key is present. Anti-hacking layers can zero or suppress the reward. Without a key, only deterministic scoring is used.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Prompt settings**：The card's agent example allows up to 15,000 tool-call steps. It states a work-sandbox timeout of 80 to 200 hours and a 30-minute verify sandbox with the network off. These are run notes on the card, not a published model-leaderboard setting.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Official scripts**：The card calls the task structure Harbor format and gives verify.py plus an E2B-compatible runner. In the archive downloaded for this filing, all 503 tasks have instruction.md, environment/DATA_SOURCES.md, reference/pipeline.py and verifier files under tests/, but there is no task.toml, no environment/Dockerfile, no solution/ directory, and the inspected files have no harbor-canary string. It is therefore not recorded as a verified standard Harbor task package, and no schema version is stated.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Comparability note**：The card is internally inconsistent on task count, domain count and verifier-layer count: some sections say 500 tasks, 29 domains, and 6 plus 5 layers, while the key-numbers table says 503 tasks and 30 domains. Until a formal model board exists, self-described scores from this dataset should not be compared with other benchmarks.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

## Current status

**Checked on**：2027-01-01

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Latest data version**：Hugging Face records the last modification as 2026-09-14, commit 47c52f6fa8501277616c75bd22337f409d23ec0c. The card calls itself v4.0.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Paper revisions**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Saturation**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Contamination and disputes**：The card contradicts itself on task count, domain count and version narrative. The task packages lack standard Harbor configuration files. Several arXiv identifiers cited on the card were not opened as separate paper pages in this filing.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**Related benchmarks**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Leaderboard snapshot

**Snapshot date**：2027-01-01

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Official board**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Third-party board**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Results snapshot**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Coverage note**：The dataset card and dataset API that were opened do not give model evaluation scores or an official leaderboard.

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Contact

**Public email**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Code discussion**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Official social accounts**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Privacy policy**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Checksum**：Unverified

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (accessed 2027-01-01)

**File size**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Folder**：Not disclosed

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

**Other documents**：[{"title": "LifeSci-Harbor-Bench dataset card", "url": "https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench"}, {"title": "Hugging Face dataset API", "url": "https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench"}]

Sources: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (accessed 2027-01-01)

## Changelog

2027-01-01: Initial filing.
