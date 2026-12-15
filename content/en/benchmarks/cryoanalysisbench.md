# CryoAnalysisBench

A cryo-EM benchmark from OpenAI and Ligo Biosciences in which agents start from raw data, reconstruct molecular structures and build atomic models.

## Basic information

**Short name**：CryoAnalysisBench

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Full name**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Version**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Paper version**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Release date**：2026-12-10

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Section**：Biology and medicine

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Tags**：Biology and medicine; Cryo-EM; Structural biology; Scientific agents

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**License**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Paper or report**：The official page links https://cdn.openai.com/pdf/cryoanalysisbench.pdf as the preprint.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Code**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Dataset**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Homepage**：https://openai.com/index/reconstructing-molecular-structures-with-ai

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Paper title**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：OpenAI；Ligo Biosciences

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Partners**：The official page says that Ligo Biosciences built the benchmark together with OpenAI. The page names no other partner organizations.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Authors**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Maintainer**：The official homepage is credited to OpenAI, and the page names no separate maintainer.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Funders**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests four capabilities of an agent: reconstructing density maps from raw cryo-EM movies, building atomic models from a density map, improving local resolution, and the end-to-end workflow from movies to an atomic model.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Gap in prior benchmarks**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Construction

**Question sources**：The tasks correspond to experimentally determined cryo-EM complexes. Grading uses an expert-produced structure as the reference, and reported map resolutions are compared with deposited values. The official page does not say which database the tasks came from.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Author background**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Review process**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Quality control**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Decontamination**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Data format

**Size**：There are 100 tasks: 50 map reconstruction, 30 model building from a density map, 10 full workflows from raw movies to an atomic model, and 10 local resolution improvement.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Question types**：There are four task types: map reconstruction, atomic model building from a density map, the full workflow from movies to an atomic model, and local resolution improvement. Each task has a “Given” description of its inputs and a “Returns” description of its outputs.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Modalities**：Raw microscope movies, three-dimensional density maps, protein sequences and atomic models.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Languages**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Difficulty**：Difficulty varies with complex size, symmetry and conformational heterogeneity. Complexes range in mass from 40 kDa to 3.4 MDa, plus one entire adenovirus particle, and the benchmark spans every class of point-group symmetry. By symmetry, there are 49 C1 tasks, 30 Cn tasks (C2 to C11), 6 Dn tasks (D2 to D7), 7 T, O and I tasks and 8 helical tasks. By complex type, there are 40 membrane proteins, 8 filaments, 6 protein cages, 4 viruses, 4 ribosomes and 38 other complexes.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Public and hidden split**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Evaluation

**Metrics**：Map quality is measured by the corrected half-map resolution at FSC 0.143. Model quality is measured by Cα lDDT, where a value of at least 0.85 counts as a match, and by the MolProbity score and steric clash counts. A reward score shown as a percentage is also reported, and the page gives no formula for it.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Scoring**：Agent outputs are compared with an expert-produced structure and graded on the metrics listed above. The official page reports that, across three standard specimens, the corrected half-map resolutions of GPT-6.2 Astra fell within 0.1 Å of the deposited values, and that more than 80% of complexes reached a Cα lDDT of at least 0.85. The page does not give a formula for the reward score.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Prompt settings**：Each task provides an instruction, data and scientific tools. The agent works autonomously in an isolated container with no internet access. The results shown on the page were produced in the standard Codex harness, with no internet access and no specialized tools, and they also compare runs with and without RELION installed.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Official scripts**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Comparability note**：The homepage gives no separate comparability warning. It says only that the listed results come from the standard Codex harness, without internet access and without specialized tools.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Latest data version**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Paper revisions**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Saturation**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Contamination and disputes**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Related benchmarks**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：2026-12-15, the last update date shown on the BenchLM page.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Official board**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Third-party board**：BenchLM third-party aggregation page: https://benchlm.ai/benchmarks/cryo-analysis-bench.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Results snapshot**：The BenchLM page lists results that OpenAI reported: GPT-6.2 Astra at 47% and GPT-6.2 Sol at 40%, both measured as mean reward on the 50 map reconstruction tasks without RELION. On the 30 model-building tasks, Astra scored 0.76 without Coot and 0.90 with Coot, and Sol scored 0.44 without Coot. The page does not state the reasoning effort. The official page also reports resolution and Cα lDDT results, described under the scoring field.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) [2](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Coverage note**：BenchLM states that OpenAI has not released the tasks, so the scores are shown for display only and are excluded from its weighted rankings. Every score on the page was reported by OpenAI, and BenchLM did not run its own evaluation.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

## Contact

**Public email**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Code discussion**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Official social accounts**：The homepage footer lists OpenAI's general social accounts, namely X, YouTube, LinkedIn, GitHub, Instagram, TikTok and Discord. The page has no account specific to this benchmark.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Privacy policy**：The homepage footer links to OpenAI's general site privacy policy. The page lists no privacy policy specific to this benchmark.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Original files

**Paper PDF**：The “Read the preprint” link on the official page points to https://cdn.openai.com/pdf/cryoanalysisbench.pdf.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Other documents**：The homepage links only to the preprint PDF, and no other downloadable files appear.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 16 fields from the official release pages; 2026-12-16: Filled 5 fields from the official release pages.
