# CryoAnalysisBench

A cryo-EM benchmark from OpenAI and Ligo Biosciences in which agents start from raw data, reconstruct molecular structures and build atomic models.

## Basic information

**Short name**：CryoAnalysisBench

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Full name**：CryoAnalysisBench. Neither the preprint nor the homepage gives a longer full name.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Version**：Neither the preprint nor the homepage gives a version number. This record follows the first release of 2026-12-10.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Paper version**：The preprint PDF is dated 2026-12-10 on its title page. Its metadata shows it was created on 2026-12-10 and last modified on 2026-12-14.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Release date**：2026-12-10

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Section**：Biology and medicine

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Tags**：Biology and medicine; Cryo-EM; Structural biology; Scientific agents

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**License**：Not disclosed

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Paper or report**：The official page links https://cdn.openai.com/pdf/cryoanalysisbench.pdf as the preprint.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Code**：Not disclosed

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Dataset**：The task data is not public. The homepage links only the preprint, and BenchLM also states that OpenAI has not released the tasks.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [3](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Homepage**：https://openai.com/index/reconstructing-molecular-structures-with-ai

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Paper title**：CryoAnalysisBench

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：OpenAI；Ligo Biosciences

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Partners**：The official page says that Ligo Biosciences built the benchmark together with OpenAI. The page names no other partner organizations.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Authors**：Oliver Cort, Matthew Buckley, Emily Egerton-Warburton, Arda Göreci and Edward Harris (Ligo Biosciences); Masatoshi Uehara, Yu Tin Lin and Joy Jiao (OpenAI). The corresponding authors are Masatoshi Uehara and Joy Jiao, and a Ligo Biosciences research contact address is also listed.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Maintainer**：The official homepage is credited to OpenAI, and the page names no separate maintainer.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests four capabilities of an agent: reconstructing density maps from raw cryo-EM movies, building atomic models from a density map, improving local resolution, and the end-to-end workflow from movies to an atomic model.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Gap in prior benchmarks**：The preprint says that how well AI agents perform cryo-EM analysis had not yet been assessed. Individual single-particle analysis steps are automated in software such as RELION and cryoSPARC, but combining them into a complete pipeline still needs expert intervention and judgment, and fully processing one dataset can take an expert months.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

## Construction

**Question sources**：The tasks correspond to experimentally determined cryo-EM complexes. Grading uses an expert-produced structure as the reference, and reported map resolutions are compared with deposited values. The official page does not say which database the tasks came from.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Author background**：The research was led by Oliver Cort and Matthew Buckley at Ligo Biosciences, in close partnership with Yu Tin Lin and Masatoshi Uehara at OpenAI. The acknowledgments thank Andrew Borst of the Institute for Protein Design, University of Washington, for guidance throughout the project.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Review process**：The preprint does not describe a human review process for the tasks. The reference for each task is the density map or atomic model that experts deposited in EMPIAR and EMDB.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Quality control**：Appendix A.1 says the complexes were chosen to represent the diversity of cryo-EM projects, and most have reference structures with reported resolutions of 2 to 4 Å, representative of existing reconstructions. Grading is deterministic: the agent output is first superimposed on the reference by rigid alignment and then scored on a suite of complementary metrics, with one fixed trusted reference map per task.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Decontamination**：The preprint does not discuss data contamination. The reference structures come from public EMPIAR and EMDB entries. Agents run without network access, and the reference data used for grading is kept outside the agent environment, except where it is explicitly provided as a task input.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

## Data format

**Size**：There are 100 tasks: 50 map reconstruction, 30 model building from a density map, 10 full workflows from raw movies to an atomic model, and 10 local resolution improvement.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Question types**：There are four task types: map reconstruction, atomic model building from a density map, the full workflow from movies to an atomic model, and local resolution improvement. Each task has a “Given” description of its inputs and a “Returns” description of its outputs.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Modalities**：Raw microscope movies, three-dimensional density maps, protein sequences and atomic models.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Languages**：English. The task instructions and the preprint are in English.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Difficulty**：Difficulty varies with complex size, symmetry and conformational heterogeneity. Complexes range in mass from 40 kDa to 3.4 MDa, plus one entire adenovirus particle, and the benchmark spans every class of point-group symmetry. By symmetry, there are 49 C1 tasks, 30 Cn tasks (C2 to C11), 6 Dn tasks (D2 to D7), 7 T, O and I tasks and 8 helical tasks. By complex type, there are 40 membrane proteins, 8 filaments, 6 protein cages, 4 viruses, 4 ribosomes and 38 other complexes.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Public and hidden split**：The tasks have not been released, and neither the preprint nor the homepage defines public and hidden splits.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [3](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

## Evaluation

**Metrics**：Map quality is measured by the corrected half-map resolution at FSC 0.143. Model quality is measured by Cα lDDT, where a value of at least 0.85 counts as a match, and by the MolProbity score and steric clash counts. A reward score shown as a percentage is also reported, and the page gives no formula for it.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Scoring**：Agent outputs are compared with an expert-produced structure and graded on the metrics listed above. The official page reports that, across three standard specimens, the corrected half-map resolutions of GPT-6.2 Astra fell within 0.1 Å of the deposited values, and that more than 80% of complexes reached a Cα lDDT of at least 0.85. The page does not give a formula for the reward score.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Prompt settings**：Each task provides an instruction, data and scientific tools. The agent works autonomously in an isolated container with no internet access. The results shown on the page were produced in the standard Codex harness, with no internet access and no specialized tools, and they also compare runs with and without RELION installed.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Official scripts**：Not disclosed

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Comparability note**：The homepage gives no separate comparability warning. It says only that the listed results come from the standard Codex harness, without internet access and without specialized tools.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Latest data version**：The first release of 2026-12-10. No update was found when this record was checked.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Paper revisions**：There is only the preprint PDF of 2026-12-10. Its metadata shows a last modification on 2026-12-14, and the homepage lists no revision history.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Saturation**：Not saturated. On map reconstruction without RELION, the mean reward is 0.47 for GPT-6.2 Astra and 0.40 for GPT-6.2 Sol. In over 60% of the tasks, the map Astra submits shows little to no resemblance to the reference, and every sample below 100 kDa has a reward under 0.5.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Contamination and disputes**：The preprint notes that agents often optimize the FSC between their own half maps without producing an interpretable structure, and often keep particles from junk classes in the final reconstruction; complexes with substantial heterogeneity have not been tested yet. BenchLM notes that the tasks are not public, so third parties cannot reproduce the scores.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [2](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Related benchmarks**：No derived benchmark or adaptation was found when this record was checked.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：2026-12-15, the last update date shown on the BenchLM page.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Official board**：There is no official leaderboard. The homepage and the preprint report results for GPT-6.2 Astra and GPT-6.2 Sol only in charts.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Third-party board**：BenchLM third-party aggregation page: https://benchlm.ai/benchmarks/cryo-analysis-bench.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

**Results snapshot**：The BenchLM page lists results that OpenAI reported: GPT-6.2 Astra at 47% and GPT-6.2 Sol at 40%, both measured as mean reward on the 50 map reconstruction tasks without RELION. On the 30 model-building tasks, Astra scored 0.76 without Coot and 0.90 with Coot, and Sol scored 0.44 without Coot. The page does not state the reasoning effort. The official page also reports resolution and Cα lDDT results, described under the scoring field.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) [2](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Coverage note**：BenchLM states that OpenAI has not released the tasks, so the scores are shown for display only and are excluded from its weighted rankings. Every score on the page was reported by OpenAI, and BenchLM did not run its own evaluation.

Sources: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (accessed 2026-12-16)

## Contact

**Public email**：Corresponding addresses on page 1 of the preprint: research@ligo.bio, masatoshiuehara@openai.com, yjiao@openai.com.

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Official social accounts**：The homepage footer lists OpenAI's general social accounts, namely X, YouTube, LinkedIn, GitHub, Instagram, TikTok and Discord. The page has no account specific to this benchmark.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Privacy policy**：The homepage footer links to OpenAI's general site privacy policy. The page lists no privacy policy specific to this benchmark.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Original files

**Paper PDF**：The “Read the preprint” link on the official page points to https://cdn.openai.com/pdf/cryoanalysisbench.pdf.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

**Checksum**：0eb07bc4402b116321e074af930ff6686bc90fed0afff5d8a0ab84e7110cce3c

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**File size**：187216563

Sources: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (accessed 2026-12-16)

**Folder**：{}

Sources: [1](urn:benchmark-constitution:record) (accessed 2026-12-16)

**Other documents**：The homepage links only to the preprint PDF, and no other downloadable files appear.

Sources: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 16 fields from the official release pages; 2026-12-16: Filled 5 fields from the official release pages.
