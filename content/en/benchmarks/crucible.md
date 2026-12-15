# Crucible

Tests agents on using specialized chemistry software in executable research environments covering the full design, make, test and analyze cycle.

## Basic information

**Short name**：Crucible

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Full name**：Crucible: Evaluating LLM Agents in Executable Chemistry Research Environments

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

**Paper version**：The paper has a single arXiv version, v1, submitted on 25 November 2026 at 12:18:29 UTC.

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Release date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Section**：Chemistry

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Tags**：Chemistry; Scientific agents; Chemistry software

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**License**：The paper is published on arXiv under CC BY 4.0. The page does not state a license for the benchmark data or code.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2611.34254

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) [3](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) [3](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) [3](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Paper title**：Crucible: Evaluating LLM Agents in Executable Chemistry Research Environments

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Authors**：The paper lists seven authors: Yinjun Liu, Xinye Li, Ruisen Peng, Lang Gao, Zixiang Xu, Zirui Song and Xiuying Chen. Only Lang Gao (Mohamed bin Zayed University of Artificial Intelligence) and Zixiang Xu (University of Southern California) have affiliations that the page clearly ties to them. The page marks equal contribution, project leader and corresponding author, but does not clearly assign these marks to specific authors.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests whether LLM agents can complete real research tasks with specialized chemistry tools and correctly interpret the tool outputs. Its tasks cover the four stages of the design, make, test and analyze (DMTA) cycle, in six domains: DES (molecular design), SYN (synthesis planning), EXE (experimental execution), OPT (closed-loop optimization), SIM (simulation) and ANA (analytical characterization). Submitted results must also be chemically valid, and the paper reports that agents sometimes submit chemically invalid results even when their tools run without errors.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper notes that LLMs score well on chemistry knowledge benchmarks, which mostly test question answering and isolated tasks, while real chemical research needs specialized tools and correct reading of their outputs. The authors state that, to their knowledge, Crucible is the first benchmark to assess chemistry agents over all four DMTA stages.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Construction

**Question sources**：Tasks come from 18 published datasets. About 1.8 million source records went through a deterministic pipeline to yield the 1,078 test tasks. Dataset versions are fixed, and published reference answers are kept, with only format and unit conversions such as SMILES canonicalization.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

**Review process**：The paper does not describe human expert review of the tasks. Before release, automated checks confirm that files parse, that prompts do not reveal answers, and that the verifier gives full credit to reference answers. The LLM usage statement says the authors checked all text, code and results.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Quality control**：Records were dropped for missing fields, ambiguous references, or answers already present in the input, such as 52,940 ORD reactions with conflicting conditions and 24,536 reactions whose input already contained the answer molecule. Where several valid answers exist, a concrete example accepted by the verifier was required, and only 33 of the 50 MDArena candidates for SIM-4 had one. Candidates were stratified by difficulty measures such as heavy-atom count and reference route length, and sampling follows a fixed order derived from hashed identifiers, which makes selection reproducible.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Decontamination**：For SIM tasks, agent code runs in an offline sandbox, and reference answers are kept outside that sandbox so the agent cannot look them up. The development and test splits are disjoint.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Data format

**Size**：The test split has 1,078 tasks in 12 families: DES-1 163; SYN-1 100, SYN-2 150 and SYN-3 50; EXE-1 100; OPT-1 50; SIM-1 70, SIM-2 70, SIM-3 35 and SIM-4 20; ANA-1 150 and ANA-2 120. The development split has 125 tasks. The paper reports 1,232 tasks before compute-based pruning, which removed 154 tasks from SIM-1 to SIM-4 and DES-1.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Question types**：Tasks fall into six domains: DES (molecular design), SYN (synthesis planning), EXE (experimental execution), OPT (closed-loop optimization), SIM (simulation) and ANA (analytical characterization). Each task's output is a submitted artifact, such as a synthesis route, an experimental protocol or another result.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Modalities**：Inputs include natural-language goals, SMILES molecular representations and input files. Data types include NMR, IR and MS spectra, powder XRD patterns, chromatographic retention data and rate measurement data. Written experimental procedures and structured protocol outputs also appear.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Difficulty**：Difficulty is tiered within each task family using family-specific criteria, such as heavy-atom count, number of workup steps and search-space size, detailed in Table 6 of the paper. Tool-call budgets range from 10 to 100 calls. For SIM-1 to SIM-3, compute budgets are 5, 10 or 30 minutes for easy, medium and hard tasks respectively.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Public and hidden split**：The paper describes a development split of 125 tasks and a test split of 1,078 tasks, and the two are disjoint. It does not say whether the test split is hidden or how the benchmark will be released.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Evaluation

**Metrics**：Each task scores between 0 and 1. The paper reports an overall score and domain scores, both averaged over tasks, so each family is weighted by its task count. Token usage and average tool calls are also reported. Each model runs three times per task, the mean is reported, and the standard deviation is at most 0.015 for every model.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Scoring**：Most verifiers award 1 for a pass and 0 otherwise, and a task with no gradable submission scores 0. EXE-1 and SIM-4 allow partial credit, and OPT-1 uses a continuous score, (y − y_rand) / (y_max − y_rand), clipped to the range 0 to 1, where y is the best tested yield, y_max the best yield in the search space and y_rand the expected best yield of random search with the same budget; untested conditions score 0. SIM-1 needs an absolute error of at most 1.0 kcal/mol, SIM-2 needs 1.0 kcal/mol or every pKa within 1.0 unit, and SIM-3 allows 2.0 kcal/mol. SYN-2 needs all roles to match and temperature within ±10 °C, SYN-3 allows 10 percentage points, and ANA-1 needs the first InChIKey block to match; the verifiers are deterministic and task-specific rather than LLM judges.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Prompt settings**：Each model runs as one ReAct-style agent, with no separate planner, additional agents or self-reflection module, in reasoning mode with the developer-recommended decoding settings. Each task provides a goal, input files, domain tools and five general-purpose tools, with a tool-call budget of 10 to 100 calls. When the budget runs out, only the submission tool remains. The 75 domain tools are served through seven isolated MCP servers.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Comparability note**：The paper has no separate comparability statement. Its results come from the single-agent setup, the tool-call budgets of 10 to 100 calls and the compute time limits for SIM-1 to SIM-3, as described in the paper.

Sources: [1](https://arxiv.org/html/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

**Paper revisions**：The paper has only arXiv version v1, and no later revisions are listed.

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Contamination and disputes**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Results snapshot**：The overall score table lists 14 LLMs: GLM-5.3 0.545, DeepSeek-V4.1-Flash 0.540, GLM-5.3-Flash 0.531, DeepSeek-V4-Pro 0.527, MiMo-V2.6-Flash 0.509, Qwen3.8-Flash-Next 0.469, Hy3-295B-A21B 0.458, Gemma-4-31B 0.450, Gemma-4-26B-A4B 0.404, Qwen3.8-27B 0.401, GPT-oss-120b 0.389, Ling-3.0-Flash 0.380, GPT-oss-20b 0.306 and Nemotron-3.5-Lightning 0.302. Without tools, overall scores range from 0.129 (Gemma-4-26B-A4B) to 0.242 (GLM-5.3-Flash).

Sources: [1](https://arxiv.org/html/2611.34254v1) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

**Coverage note**：The paper evaluates 14 LLMs as agents and also reports overall scores without tools. Each model runs three times per task and the mean is reported, with a standard deviation of at most 0.015. The paper does not state when the models were evaluated.

Sources: [1](https://arxiv.org/html/2611.34254v1) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

## Contact

**Public email**：The author information block of the paper lists four email addresses: Yinjun.Liu@mbzuai.ac.ae, Zirui.Song@mbzuai.ac.ae, Xiuying.Chen@mbzuai.ac.ae and lixinxinye@gmail.com. The page does not clearly match each address to an author, so only the addresses are listed.

Sources: [1](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254v1) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is at https://arxiv.org/pdf/2611.34254.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/pdf/2611.34254) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34254) (accessed 2026-12-16)

**Other documents**：The arXiv page also offers an experimental HTML version, the TeX source, an audio summary and the DOI https://doi.org/10.48550/arXiv.2611.34254. It lists no supplementary data or evaluation scripts.

Sources: [1](https://arxiv.org/abs/2611.34254) [2](https://arxiv.org/html/2611.34254) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 43 fields from the official release pages; 2026-12-16: Filled 2 fields from the official release pages.
