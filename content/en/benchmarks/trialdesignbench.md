# TrialDesignBench

A benchmark for recommending statistical designs in clinical trials: 617 early-phase oncology dose-finding trials, each with an expert-validated reference design over 11 method classes, tested under five tiers of input information. The paper reports Claude Opus 5 highest at 0.955 class-wise accuracy in the richest configuration.

## Basic information

**Short name**：TrialDesignBench

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Full name**：TrialDesignBench: a benchmark for statistical design recommendation in clinical trials

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Version**：arXiv:2611.12640v1; 617 early-phase oncology dose-finding trials

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Paper version**：arXiv:2611.12640v1 (first submitted 2026-11-09)

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Release date**：2026-11-09

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Tags**：clinical trials; statistical design; oncology; dose finding

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.12640

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Code**：https://github.com/hanktang-research/TrialDesignBench

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Dataset**：The data is released in the data/ folder of the official GitHub repository. reference_standard.csv covers 617 trials, including the reference designs of 490 dose-finding trials, and structured_fields.csv lists the fields shown to models for the same 617 trials. Protocol excerpts are not redistributed and must be retrieved from ClinicalTrials.gov by each trial's NCT ID.

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Paper title**：TrialDesignBench: Benchmarking Language Models for Phase-I Trial Design Against Clinical Knowledge

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：University of Pennsylvania

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Partners**：The University of Texas MD Anderson Cancer Center

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Authors**：Yihan Hank Tang, Peng Yang, Jiayi Xin, Tianqi Shang, Xuyang Chen, Ying Yuan, Yi Lian, Qi Long (8 authors)

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Recommend a suitable statistical design method (such as BOIN, 3+3 or CRM) for early-phase oncology dose-finding trials from their clinical information, and test how information richness and expert design principles affect recommendations.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper presents it as the first benchmark for AI-assisted statistical design recommendation in clinical trials; the chosen design strongly affects assessment accuracy and the number of patients needed, and with it timelines, costs and success.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

## Construction

**Question sources**：The sampling frame is the AACT database of about 70,810 interventional trial records (fetched 2026-05-28); three levels of trial attributes are curated per trial.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Author background**：Reference designs were reviewed and validated by experienced trial methodologists and biostatisticians.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Review process**：Reference designs come from formalizing the expert design process as a decision tree that reflects FDA Project Optimus guidelines; node rules, especially late-onset determination, were calibrated on expert-labelled case sets, and experts re-verified the single-agent versus combination node for every trial.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Quality control**：The reference standard was reviewed and validated by experienced trial methodologists and biostatisticians, then calibrated against case sets labeled by these experts, and the paper reports no inter-rater agreement. Each configuration was run three times, with 95% bootstrap intervals computed over trials and runs. Malformed responses were re-requested up to two more times, and 19 of the 46,275 outputs stayed unusable and were scored as incorrect. Model versions were pinned, and every model received identical prompts.

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Decontamination**：The paper reports no dedicated contamination check. To limit leakage, the prompts in Appendix H tell models to answer from the information given and not to identify the trial or look up related materials. The adopted design, reported results and design-revealing registry fields are redacted, and trials carry anonymized case IDs. The repository notes that design-name masking is incomplete and misses some spelling variants.

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

## Data format

**Size**：617 early-phase oncology dose-finding trials with reference designs over 11 design method classes

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Question types**：Design method recommendation from trial information

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Modalities**：Text

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Difficulty**：The paper does not stratify difficulty. About 76% of the dose-finding trials in the reference standard fall in the BOIN class, and three other classes contain only one, one and four trials. The authors therefore state that balanced accuracy and macro-F1 are unstable and lead with class-wise accuracy.

Sources: [1](https://arxiv.org/html/2611.12640) (accessed 2026-12-15)

**Public and hidden split**：The paper describes no train and test split and no public and hidden split, and the 617 trials are used as one evaluation set. The reference standard file and the structured fields file are both released in the official repository, and the trial data come from the public AACT database.

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

## Evaluation

**Metrics**：Class-wise accuracy, class-wise balanced accuracy, macro-F1 and Cohen's kappa

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Scoring**：Model recommendations and reference designs are mapped to design method classes before comparison.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Prompt settings**：Five input configurations (A to E) progressively add trial information and are crossed with the expert design workflow; all share a system block with a role definition and an anti-lookup instruction.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Official scripts**：The official repository's code/ folder provides the evaluation and run code. code/score.py reads results/per_cell.csv and recomputes all paper tables without model access, in about a minute, using a fixed bootstrap seed. code/run.py calls the models and requires the protocol excerpts and Databricks Model Serving access, with 15,425 model calls per full run, and the paper reports the mean of three runs. The README also lists prompts.py, tree_walker.py, labels.py and models.py among the other modules.

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Comparability note**：The paper and repository list several limits on comparability: each trial has only one reference design, although many trials admit several acceptable methods. Scoring choices matter: tree walks that do not reach an endpoint count as wrong, which lowers gpt-oss scores in configurations D and E, and scoring the method the model names instead would raise them. The system prompt's output example names BOIN, Llama often copies the example's top-three list, and output-token caps differ by model and configuration. No decoding parameters are set, so outputs vary between runs, and the skewed label distribution makes balanced accuracy and macro-F1 unstable.

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/html/2611.12640) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

**Latest data version**：The latest version is v2.0, tagged on December 13, 2026, and it matches the revised manuscript; the earlier v1.0 is kept under the Git tag v1.0, which the page dates October 23, 2026. v2.0 grows the dose-finding set from 475 to 490 trials, gives 93 combination labels, sets the late-onset accrual cut-off to 3, and removes the separate 3+3 label in favor of BOIN for Class 1. Prompts now mask design names and registry identifiers, and the evaluation adds three runs per model and configuration, bootstrap intervals and a non-dose-finding detection task.

Sources: [1](https://github.com/hanktang-research/TrialDesignBench/tags) [2](https://github.com/hanktang-research/TrialDesignBench) [3](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-09 16:15:57 UTC.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Saturation**：The paper states that no model matches the reference standard, and the introduction describes a substantial performance gap. The conclusion says the benchmark still leaves clear headroom.

Sources: [1](https://arxiv.org/html/2611.12640) (accessed 2026-12-15)

**Contamination and disputes**：The limitations note that many trials admit several acceptable designs while the benchmark gives one reference design, mitigated by grouping design methods into classes.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

**Results snapshot**：Author-run on five models (Claude Opus 5, GPT-5, OpenAI o3, gpt-oss-120b, Llama 4 Maverick). In configuration E, with the richest information, Claude Opus 5 has the highest class-wise accuracy at 0.955. Ablations identify two bottlenecks: recovering unrecorded latent design information from source text (+0.22 class-wise balanced accuracy when supplied) and structured decision reasoning.

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Coverage note**：The paper is a 13-page poster at the NeurIPS 2026 Workshop on World Models for High-Stakes Health (WMHS).

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

## Contact

**Public email**：The correspondence footnote under the title lists three author emails: hanktang@engineering.upenn.edu for Yihan Hank Tang, yi.lian@pennmedicine.upenn.edu for Yi Lian, and qlong@pennmedicine.upenn.edu for Qi Long.

Sources: [1](https://arxiv.org/html/2611.12640) (accessed 2026-12-15)

**Code discussion**：Issues page of the official code repository: https://github.com/hanktang-research/TrialDesignBench/issues

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.12640

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Checksum**：81fe41d62552d0ba7c3792a9d6369ebc074bd5fdd0966acf9f5f2bac0f28cf8e

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**File size**：383277

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (accessed 2026-11-16)

**Other documents**：The repository also contains results/per_cell.csv, which has one row per model output and 46,275 rows in total (5 models, 5 configurations, 617 trials and 3 runs), and a prompts/ folder of prompt templates. It provides a BibTeX entry with the key tang2026trialdesignbench and marks the NeurIPS 2026 WMHS workshop paper as non-archival. arXiv also offers an HTML version and TeX source for the paper.

Sources: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 20 fields from the official release pages.
