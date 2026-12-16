# MineralExp

A benchmark for LLM agents that design geochemical experiments in real-world mineral exploration. It is built from published ore-deposit literature and expert review, with 277 cases and 1,572 reference experimental plans organized by five mineral-system processes and 19 scientific-task categories. The paper evaluates four open-source agent harnesses, each paired with seven frontier models (28 configurations). Overall recall ranges from 70.76% to 91.56%, but the highest overall F1 is only 63.84%, for GPT-6.1 Sol with OpenCode. Code and a project page are public.

## Basic information

**Short name**：MineralExp

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Full name**：MineralExp: Benchmarking LLM Agents for Experimental Design in Real-World Mineral Exploration

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Version**：arXiv:2611.17931v1; 277 cases, 1,572 reference experimental plans and 19 task categories

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Paper version**：arXiv:2611.17931v1 (first submitted 2026-11-13)

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Release date**：2026-11-13

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Tags**：mineral exploration; geochemical experimental design; scientific agents; mineral systems

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. No LICENSE file was found in the GitHub repository on 2026-11-19.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.17931

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Code**：https://github.com/wangbing1416/MineralExp

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Dataset**：https://github.com/wangbing1416/MineralExp

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Homepage**：https://wangbing1416.github.io/projects/mineralexp

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Paper title**：MineralExp: Benchmarking LLM Agents for Experimental Design in Real-World Mineral Exploration

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：College of Computer Science and Technology and the Key Laboratory of Symbolic Computation and Knowledge Engineering of the Ministry of Education, Jilin University; and the State Key Laboratory of Geological Processes and Mineral Resources, School of Earth Science and Resources, and Frontiers Science Center for Deep-time Digital Earth, China University of Geosciences (Beijing)

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-12-15)

**Authors**：Bing Wang, Mingyang Wang, Yuanhang Mi, Yue Xu, Kaibo Su, Li'ang Xiao, Chunguo Wu, Changchun Li, Ximing Li, Kun-Feng Qiu, Bo Yang (11 authors; Bing Wang and Mingyang Wang are co-first authors; corresponding authors Changchun Li and Ximing Li)

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Maintainer**：The repository maintainer is the GitHub user wangbing1416. The README gives no contact email or other contact details and shows only a repository report link.

Sources: [1](https://github.com/wangbing1416/MineralExp) (accessed 2026-12-15)

**Funders**：New Generation Artificial Intelligence National Science and Technology Major Project (2026ZD0126104)

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Design goals

**Capabilities tested**：Given a geological hypothesis and initial context, whether an agent can select relevant scientific tasks and generate concrete experimental plans before costly laboratory work, scored with multi-label classification metrics and an LLM-as-a-judge evidence-coverage metric.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper argues that LLM agents increasingly automate downstream geoscientific data analysis, but upstream geochemical experimental design—deciding which experiments to run before laboratory work—remains unevaluated. The same hypothesis can support diverse valid protocols, and open-ended plans are hard to represent as a single reference answer.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Construction

**Question sources**：Cases are constructed from published ore-deposit literature and verified by domain experts. A taxonomy maps experiments onto five mineral-system processes (source, transport, deposition, modification, preservation) and 19 scientific-task categories, yielding deterministic multi-label targets while allowing methodological diversity. Construction started from 353 candidate studies and excluded 54 incomplete records.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Author background**：The paper says the cases were built from published ore-deposit literature and reviewed by experts in economic geology and geochemistry. The paper does not state how many experts or annotators took part.

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp) (accessed 2026-12-15)

**Review process**：Large language models first drafted structured records, which humans then checked, and automated schema validation checked completeness, label consistency and source traceability. Domain experts independently reviewed the candidate cases, rebuilt the inputs and checked the mapping between plans and tasks, and the maintainer confirmed on 2026-10-27 that the dataset had been reviewed by experts. The repository provides no signed review report and no inter-annotator agreement statistics. The README records that O05 of G19-0161 was relabeled from S1 to M1 after expert feedback, that 76 cases were excluded (54 with incomplete inputs and 22 out of scope), that 1,572 of 1,928 extracted plans were kept as reference plans, and that the full archive of 353 papers stays local.

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://raw.githubusercontent.com/wangbing1416/MineralExp/main/data/summary.json) (accessed 2026-12-15)

**Quality control**：Reference annotations are expert-reviewed and must be supported by the source text. The project page states that the public explorer shows references for inspection, while evaluation requests contain only the three input fields, the shared taxonomy and output instructions, not publication metadata or reference answers.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Decontamination**：Evaluation inputs omit publication metadata and reference answers. The documentation stresses that scores measure agreement with expert-reviewed reference task categories, not experimental necessity, scientific validity or budget, and that valid alternatives may be absent from a source paper.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Data format

**Size**：277 cases, 1,572 reference experimental plans and 19 scientific-task categories. Table 1 gives process-level positive-case counts, including 160 for source, 170 for transport and 146 for deposition; cases may span multiple processes.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Question types**：Open-ended experimental-plan generation, scored as multi-label classification over 19 task categories, plus an evidence-coverage judge

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Modalities**：Textual geological hypotheses, context and conditions from the literature; outputs are task categories and concrete experimental plans

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Languages**：The project page offers Chinese and English interfaces. The paper does not give a single-language breakdown of evaluation text; the released data are authoritative.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Difficulty**：The paper says current agents generally show high recall but low precision, and over-proposing experiments is the main failure mode. Overall recall ranges from 70.76% to 91.56%, but the best overall F1 is only 63.84%, and DeepSeek-V4.1-Flash predicts nearly 10 experiments per case with precision of about 32%. The preservation process (46 cases) is hard for models that over-propose, and macro-F1 is consistently below micro-F1. Strict coverage ranges from 22.65% to 36.83%, and partial coverage from 83.59% to 93.51%.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://arxiv.org/html/2611.17931) (accessed 2026-12-15)

**Public and hidden split**：Data and code are released on GitHub, and the project page provides a case explorer and a JSONL download. The paper does not describe a hidden test split.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Evaluation

**Metrics**：Micro-averaged precision, recall and F1, macro-F1, and exact-set or subset accuracy, plus an LLM-as-a-judge evidence-coverage metric. Every process uses all 277 rows and projects only that process’s label columns.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Scoring**：Four open-source agent harnesses are each paired with seven frontier LLMs, for 28 configurations. Official notes emphasize that predicting four of ten reference labels yields 40% recall, 100% precision and 0 exact-set accuracy, which must not be described as 40% accuracy.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Prompt settings**：Agents receive the hypothesis, initial information and available conditions, but no source metadata or ground-truth labels. The shared instruction asks for one decision for each of the 19 classes, at least one experiment for each selected class with seven fields (name, design, why_needed, expected_evidence, supports_hypothesis_if, weakens_hypothesis_if and limitations), and no default selection of every class. Each framework keeps its native execution mechanism and follows a common output schema. Biomni uses sampling temperature 0.7 and a completion budget of 8,192 to 32,768 tokens, and ChemToolAgent runs up to 40 iterations per case with up to two format-repair retries. The paper gives no temperature or turn limits for OpenCode, OpenHands or the other models. GPT models use reasoning_effort=medium, DeepSeek, Claude and Qwen3.8-27B use thinking mode, and the maximum completion budget for other models is 65,536 tokens. The judge is gpt-6-luna with reasoning_effort=medium and a maximum completion of 12,000 tokens, and the coverage judge does not know which model produced each candidate and scores 1, 0.5 or 0.

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-12-15)

**Official scripts**：https://github.com/wangbing1416/MineralExp

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Comparability note**：The judge model gpt-6-luna is also one of the seven evaluated models, although the coverage judge does not know which model produced each candidate. Temperature, token budgets and iteration limits differ across frameworks, and Table 4 covers only two models and four frameworks, while Figure 3 covers four models on OpenCode only. The fixed-label macro F1 includes S4, which has no positive cases, so a perfect prediction scores 18/19 overall; the official notes also report a macro F1 over supported labels only, and the two should not be mixed. The only saved run, gpt-6.1-sol on case G19-0002, covers one case and is neither a full-benchmark score nor a leaderboard result.

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp/blob/main/docs/EVALUATION.md) [3](https://wangbing1416.github.io/projects/mineralexp) [4](https://github.com/wangbing1416/MineralExp) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-12-15)

**Latest data version**：The release_version in the repository's data/summary.json is 0.2.0, with the state github_submission_candidate_not_uploaded, 277 evaluable samples (previously 276) and the newly admitted case ID G19-0161. The repository has a single commit dated 2026-11-02 with the message Add files via upload, lists no releases or tags, and the paper has only arXiv v1.

Sources: [1](https://raw.githubusercontent.com/wangbing1416/MineralExp/main/data/summary.json) [2](https://github.com/wangbing1416/MineralExp/commits/main) [3](https://arxiv.org/abs/2611.17931) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; the first submission date is 2026-11-13.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Saturation**：Not saturated. Overall recall ranges from 70.76% to 91.56% across 28 configurations, but the highest overall F1 is only 63.84%. Agents generally have high recall and low precision, proposing more experiments than needed to test the hypothesis.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Contamination and disputes**：Reference annotations do not establish a unique or necessary-and-sufficient experimental plan. The label distribution is long-tailed. The repository had no license file on the access date.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Official board**：Not disclosed

Sources: [1](https://github.com/wangbing1416/MineralExp) [2](https://wangbing1416.github.io/projects/mineralexp) [3](https://github.com/wangbing1416/MineralExp/blob/main/docs/EVALUATION.md) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://github.com/wangbing1416/MineralExp) [2](https://wangbing1416.github.io/projects/mineralexp) [3](https://github.com/wangbing1416/MineralExp/blob/main/docs/EVALUATION.md) (accessed 2026-12-15)

**Results snapshot**：All author-run on four open-source harnesses and seven models. The highest overall F1 is 63.84% for GPT-6.1 Sol with OpenCode; Claude Sonnet 5.5 scores 60.42% on OpenCode. These flagship reasoning models lead F1 on all four harnesses, for example 60.73% and 60.51% on another harness. Overall recall ranges from 70.76% to 91.56%.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Coverage note**：Scale comes from the abstract and Table 1; headline scores come from the results narrative. The full 28-configuration table is not copied into this snapshot. Some process-level counts were read from a two-column table; deposition is 146, and other counts are quoted only where clearly readable.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Contact

**Public email**：wangbing1416@gmail.com、Huysmanwang@qq.com、miyh26@mails.jlu.edu.cn、yuexu26@mails.jlu.edu.cn、sukb26@mails.jlu.edu.cn、xiaola26@mails.jlu.edu.cn、wucg@jlu.edu.cn、changchunli93@gmail.com、liximing86@gmail.com、kunfengqiu@qq.com、ybo@jlu.edu.cn

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Code discussion**：https://github.com/wangbing1416/MineralExp/issues; repository metadata recorded 0 open issues on 2026-11-19.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Official social accounts**：Not disclosed

Sources: [1](https://wangbing1416.github.io/projects/mineralexp) [2](https://github.com/wangbing1416/MineralExp) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.17931

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Checksum**：9a1d35e451194720dbab0eef6560858a5ba3f9a8022023723e8d64e2b26e8a9b

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**File size**：2420454

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

**Other documents**：The project page provides a case explorer, taxonomy notes, a JSONL download and an independent gpt-6.1-sol walkthrough.

Sources: [1](https://arxiv.org/abs/2611.17931) [2](https://github.com/wangbing1416/MineralExp) [3](https://wangbing1416.github.io/projects/mineralexp) (accessed 2026-11-19)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 13 fields from the official release pages.
