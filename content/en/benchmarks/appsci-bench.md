# AppSci-Bench

AppSci-Bench uses seven enterprise agent-building tasks to test whether models can elicit requirements, build an artifact and generalise on a held-out suite, with mean-minimum score across three builds as the primary metric. In the authors' runs, the best result is Claude Opus 5.0 with Claude Code at 59.1% overall; some models score 0%.

## Basic information

**Short name**：AppSci-Bench

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Full name**：AppSci-Bench: a benchmark of whether LLMs can build AI agents and make them better

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Version**：arXiv:2611.25360v1; seven applied-scientist agent-building tasks

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Paper version**：arXiv:2611.25360v1（2026-11-19）

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Release date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Tags**：Agent building; Requirement elicitation; Internal evaluation and optimisation

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under CC BY 4.0; the GitHub repository uses the Apache 2.0 license

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.25360

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Code**：https://github.com/sanjari-orb/appsci-bench

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Dataset**：https://github.com/sanjari-orb/appsci-bench

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://github.com/sanjari-orb/appsci-bench) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) (accessed 2026-12-15)

**Paper title**：AppSci-Bench: Can LLMs Build AI Agents and Make Them Better?

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：Uniphore

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.25360v1) [2](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-12-15)

**Authors**：Sanjari Srivastava、Manpreet Kaur、Cheng Chang、Sofía Ramos Antón、Oumaima Essamadi、Rishu Garg、Alejandro Lavale Jiménez、Marcos Caballero Yus、Mercedes García Martínez、Peng Qi

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Maintainer**：Neither the paper nor the GitHub repository names a maintainer. The code repository sits under the GitHub organization sanjari-orb, and the evaluation dataset sits under the Hugging Face organization Uniphore.

Sources: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://arxiv.org/abs/2611.25360) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/html/2611.25360v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether a large language model acting as an applied scientist can elicit task requirements from a simulated business user, explore the business infrastructure, and scientifically improve a target agent by designing experiments and internal benchmarks, so that the final artifact generalises on a held-out evaluation suite

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that many benchmarks assess the quality of LLM-powered agents, but few assess how good the models themselves are at building those agents

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Construction

**Question sources**：Seven realistic domains: five new ones, Slides Generation, Order-to-Cash, Compliance Review, Customer Call Insights and CRM Insights, and two recast from τ³-bench, Airline and Banking, which reuse the original evaluation datasets and scorers. Each domain has a held-out evaluation suite customised for that task

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Author background**：The authors are affiliated with Uniphore

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Review process**：An appendix states that every task must pass a four-gate release train, including automated leakage detection and a human reading of the trace, before scored runs are allowed; the paper also discusses privacy and data-leakage checks in the artifact

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Quality control**：The primary metric takes, for each held-out sample, the lowest score across three independent builds and then averages, so as to measure consistent build quality; a build that fails to deliver a usable artifact scores zero on every sample in that trial, and a single failed build drives the task's mean-minimum score at 3 to zero. The benchmark score is the unweighted mean of that metric over the seven tasks

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Decontamination**：Appendix L describes environment isolation and a leakage check: tasks pass through a four-gate release train before any scored run, including an automated leakage detector plus a human reading of the trace

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Data format

**Size**：Seven agent-building tasks, each with a customised held-out evaluation suite; per-task sample counts follow the paper's task overview table

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Question types**：Long-horizon agent-building tasks: an applied-scientist agent interacts with a simulated business user, submits an evaluable artifact system, and is scored on a held-out suite. Scoring can be a weighted mix of programmatic metrics and vision or language-model judges

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Modalities**：Text, code and business-system interfaces; some tasks also score visual layout quality

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Difficulty**：The paper presents the benchmark as challenging: the strongest configuration reaches 59.1% mean-minimum score at 3 overall, and the weakest models score 0% on every task

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Public and hidden split**：Each task uses a held-out evaluation suite with new data and scenarios to assess generalisation; internal evaluations built during the build must not replace held-out scoring. The GitHub repository describes redistributable datasets and source provenance

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Evaluation

**Metrics**：The primary metric is mean minimum score across three builds: for each held-out evaluation sample, take the lowest score among three independently built artifacts, then average over the task's samples. Mean task accuracy is also reported, to contrast reliable performance with typical performance

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Scoring**：Held-out suites combine programmatic metrics and model judges as appropriate to the task, for example fault-classification accuracy for Order-to-Cash, answer correctness for CRM, and visual layout quality for Slides. The Airline and Banking tasks reuse the τ³-bench scorers

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Prompt settings**：The main comparison uses the authors' AppSciAgent harness, with a build wall-clock limit of at most 3 hours, at most 40 top-level turns and 50 coding-subagent turns; an optimisation layer that lets the agent build an internal benchmark can be turned on or off. Claude Code and Codex native harnesses are also evaluated

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Official scripts**：The paper says the benchmark code is at https://github.com/sanjari-orb/appsci-bench ; the repository uses the Apache 2.0 license and provides task definitions

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Comparability note**：The same model can score very differently with the optimisation layer on or off, and in AppSciAgent versus a native coding harness. Saturating an internal evaluation does not mean success on the held-out task: the paper says models saturate their own evaluation 65% of the time yet still fail the held-out task. Some builds were rerun with larger time budgets because of slow inference

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://github.com/sanjari-orb/appsci-bench) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-19

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Saturation**：Not saturated: in Table 2 the best result is Claude Opus 5.0 with Claude Code and optimisation on, at 59.1% overall mean-minimum score at 3; in AppSciAgent alone, Opus 5 reaches at most 55.7% with optimisation off. Claude Haiku 4.5 and GPT-OSS-120B score 0% overall

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Contamination and disputes**：The limitations section notes that the contribution is bounded by current task difficulty and that further complexity may be needed in requirements, infrastructure, scale and budget as frontier models improve. The paper includes an AI-use statement: generative AI assisted coding, task planning and literature comparison, but was not the source of the idea

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Related benchmarks**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Official board**：The official leaderboard is an inline table in the Results section of the GitHub README at https://github.com/sanjari-orb/appsci-bench. No separate leaderboard website is provided. The table lists each model's mean MMS@3 over the 7 tasks, using its best setting across harnesses, and the top entry is Claude Opus 5 at 59.1%.

Sources: [1](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://huggingface.co/datasets/Uniphore/appsci-bench) [3](https://arxiv.org/abs/2611.25360) (accessed 2026-12-15)

**Results snapshot**：Table 2 in the paper reports mean-minimum score at 3 on seven tasks. In the all-harness comparison, Claude Opus 5 with Claude Code and optimisation on scores 59.1% overall; the same model scores 55.7% in AppSciAgent with optimisation off and 44.7% with it on. GPT-5.5 with Codex and optimisation off scores 33.3%. Under each model's best AppSciAgent setting, Opus 4.8 scores 39.9%, Kimi K3 31.3%, Sonnet 4.6 11.9%, and Haiku 4.5 and GPT-OSS-120B 0%. The paper also says Opus 5.0 elicits requirements only 65% of the time. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Coverage note**：All results are the authors' own runs; five closed-source and two open-source models are compared in AppSciAgent, and Opus 5.0 and GPT-5.5 are also run in their native coding harnesses

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

## Contact

**Public email**：The paper lists the author email group {sanjari.srivastava,manpreet,peng}@uniphore.edu

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Code discussion**：https://github.com/sanjari-orb/appsci-bench/issues

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Official social accounts**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.25360

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Checksum**：c35ddb36ae7156d3a6dbb5257987cd90a29e2827bab14eaa2aec231bfba557a4

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**File size**：1143806

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (accessed 2026-11-22)

**Other documents**：Besides the paper PDF, the GitHub repository root contains LICENSE (code, Apache 2.0), LICENSE-DATA (data, CC BY-NC 4.0) and THIRD_PARTY_NOTICES.md (attributions for third-party sources). The slides_generator task also has binary attachments (PDF, PPTX, DOCX, XLSX) that are not in the Hugging Face copy of the dataset and are instead provided through Git LFS in the GitHub repository.

Sources: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://huggingface.co/datasets/Uniphore/appsci-bench) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 10 fields from the official release pages.
