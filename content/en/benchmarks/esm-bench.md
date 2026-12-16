# ESM-Bench

An agent benchmark for Earth system model code edits, with a v5 corpus of 60 developer-commit tasks from Noah-MP, CLM5, SUMMA, ParFlow, MOM6 and VIC, testing whether patches can keep interfaces and respect physical assumptions. All 60 reference diffs apply to their supplied starting files, but this version reports no comparable model scores and does not distribute the data or code with the paper.

## Basic information

**Short name**：ESM-Bench

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Full name**：ESM-Bench: A Benchmark for Evaluating Whether AI Agents Understand Earth System Model Physics and Code

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Version**：arXiv:2611.28477v1; v5 corpus of 60 tasks

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Paper version**：arXiv:2611.28477v1（2026-11-21）

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Release date**：2026-11-21

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Tags**：Earth system model code; Physics-consistent patches; Agent software engineering

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**License**：The paper is posted on arXiv under CC BY-NC-SA 4.0; no data or code license is stated for this version

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.28477

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Code**：The appendix states that the v5 task records, fixtures and reproduction scripts are retained by the authors and are not distributed with this version, and that no public code or dataset deposit is claimed

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Dataset**：The appendix states that the v5 task records are retained by the authors and are not distributed with this version, and that no public dataset deposit is claimed

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Homepage**：The paper gives no project homepage. The author's personal site has a project page with the same name at https://koutian.is-a.dev/portfolio/esm-bench/, but it describes a 243-task version that does not match the 60-task corpus of arXiv v1.

Sources: [1](https://arxiv.org/html/2611.28477) [2](https://koutian.is-a.dev/portfolio/esm-bench/) (accessed 2026-12-15)

**Paper title**：ESM-Bench: A Benchmark for Evaluating Whether AI Agents Understand Earth System Model Physics and Code

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：The University of Texas at Austin

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Partners**：The paper lists no partner institution beyond the University of Texas at Austin, which is the affiliation of all authors. The acknowledgments say that simulations ran on supercomputers at the NCAR Computational and Information Systems Laboratory (CISL) and the Texas Advanced Computing Center (TACC).

Sources: [1](https://arxiv.org/html/2611.28477) (accessed 2026-12-15)

**Authors**：Koutian Wu (corresponding author), Yuxuan Cao, Gengchen Mai, Zeping Liu

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Maintainer**：The paper names no maintainer. The corresponding author is Koutian Wu, and the Zenodo preprint record lists Koutian Wu as project leader and states that the new version will be maintained on arXiv.

Sources: [1](https://arxiv.org/html/2611.28477) [2](https://zenodo.org/records/19802836) (accessed 2026-12-15)

**Funders**：NSF NCAR/CISL Allocation Project UTAA0012; some simulations were run on NCAR CISL and TACC systems

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Design goals

**Capabilities tested**：Tests whether coding agents that edit Earth system model code can preserve both software interfaces and the physical assumptions encoded in them, across physics-based bug fixes, process-representation modifications, parameterization-scheme selections and parameter-optimization source edits

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper notes that software-engineering and scientific-programming benchmarks already exist, but few target reviewable patches for production Earth system model Fortran and C code, and textual similarity to a reference patch cannot by itself certify scientific correctness

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Construction

**Question sources**：Sixty tasks are taken from developer-commit histories of six public repositories: Noah-MP, CLM5, SUMMA, ParFlow, MOM6 and VIC, with ten tasks per repository; each record includes the source commit, parent hash, scientific objective, a reference unified diff and the complete supplied parent files

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Author background**：The authors are at The University of Texas at Austin

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Review process**：The records identify deepseek-v4-pro as the metadata generator and openai-codex-cli-0.136.0 as the metadata validator; these fields document automated preparation and do not establish expert approval. A retained spot-check list selects six tasks for domain review, but the audited snapshot contains no completed v5 expert-label dataset from which agreement or annotation error rates can be estimated

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Quality control**：All 60 reference diffs apply to their supplied starting files; the authors define an eight-item patch-review rubric and audit five archived patch fixtures against local checkers; five tasks include local physical-contract tools

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Decontamination**：All task records derive from public repository histories; the paper does not describe a separate decontamination procedure against model pretraining corpora

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Data format

**Size**：The v5 corpus has 60 tasks from 60 distinct source commits: 17 physics-based bug fixes, 16 process-representation modifications, 13 parameterization-scheme selections and 14 parameter-optimization tasks; each task has three stored prompt variants; five have local physical contracts; reference diffs contain 5 to 497 added plus deleted lines (median 90); tasks supply 1 to 10 source files (median 2)

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Question types**：Code-edit tasks that require a complete unified diff given the relevant parent-commit files, with three prompt tiers; scoring concerns whether a patch applies, rubric review and optional local physical checks

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Modalities**：Source-code text and unified diffs

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Languages**：English prompts; the code is primarily Fortran and C

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Difficulty**：Retained tier labels classify 49 tasks as modifications and 11 as implementations; these labels have not been calibrated against expert-rated difficulty

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Public and hidden split**：Task records are not distributed with this version; corpus statistics include the flagged VIC-PO-001 record, and are counts of released task records rather than expert-certified tasks

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Evaluation

**Metrics**：Whether the reference patch applies to the supplied starting files; an eight-item patch-review rubric; local physical-contract checks on five tasks; the paper stresses that these checks do not substitute for one another

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Scoring**：The framework distinguishes whether a patch applies, whether it appears scientifically appropriate under review, and whether it satisfies an executable or static task-specific check; this preprint does not report a complete scored model comparison

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Prompt settings**：Every task stores three prompts under level_1, level_2 and level_3, called P1, P2 and P3 by the evaluation interface; the direct-prompt runner appends the complete supplied source files and requests a complete unified diff, with later tiers adding routine or line-location hints and more reference-derived code context

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Official scripts**：The paper states that the audit and local-check scripts are retained by the authors and are not distributed with this version

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Comparability note**：A complete v5 comparison would need traceable solver outputs, calibrated expert review, matched prompt conditions and broader executable coverage; this preprint reports no complete solver comparison and does not measure full-model execution

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2611.28477) [2](https://koutian.is-a.dev/portfolio/esm-bench/) (accessed 2026-12-15)

**Latest data version**：The v5 corpus described in the paper

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-21

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Saturation**：Not saturated: the paper states that complete expert validation, comparative agent performance and full-model execution remain unmeasured on v5

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Contamination and disputes**：The paper reports that the VIC-PO-001 reference assignment overwrites the intended vegetation-specific albedo and flags that task as unsuitable for correctness scoring; none of five archived fixture diffs applies to its supplied starting files, yet three text-pattern checkers return a pass; a ParFlow expression replay disagrees with the reference slopes, and a MOM6 pattern check detects an omitted update

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.28477) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Official board**：The paper provides no leaderboard and states that this version reports no comparable model or agent performance. The author's personal site has an ESM leaderboard page at https://koutian.is-a.dev/esm-leaderboard/, with a snapshot dated April 25, 2026, organized into Track A for file localization and Track B for physics-aware patch synthesis. The track design differs from this paper version, and the page does not say how the two relate.

Sources: [1](https://arxiv.org/html/2611.28477) [2](https://koutian.is-a.dev/esm-leaderboard/) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/html/2611.28477) (accessed 2026-12-15)

**Results snapshot**：The paper reports an artifact audit in which all 60 reference diffs apply to their supplied starting files. In a replay of five archived fixtures, none of the five fixture diffs applies to its supplied starting files, yet three text-pattern checkers return a pass. This version does not report comparable model or agent performance numbers

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Coverage note**：The results are the authors' audits of the corpus and evaluation tools, not a model ranking; historical model-run aggregates are excluded because the underlying solver and judge artifacts are not in the release

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

## Contact

**Public email**：Corresponding-author email listed in the paper: ktwu@utexas.edu

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.28477) [2](https://github.com/ktwu01) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://koutian.is-a.dev/portfolio/esm-bench/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.28477) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.28477

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Checksum**：70e44322fcbd4c383045533efcb7a68762b26d1066860a7ce7d040f234caa3e9

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**File size**：333859

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/pdf/2611.28477) (accessed 2026-11-25)

**Other documents**：Besides the PDF, the arXiv page links an experimental HTML version at https://arxiv.org/html/2611.28477v1, a TeX source archive at https://arxiv.org/src/2611.28477, and a DOI page at https://doi.org/10.48550/arXiv.2611.28477. The Zenodo preprint record has one more PDF, ESM-BENCH v2.pdf (329.5 kB), which the record marks as identical to the arXiv paper. The snapshot files, checking scripts and task records mentioned in the appendices are retained by the authors and not distributed with this version.

Sources: [1](https://arxiv.org/abs/2611.28477) [2](https://arxiv.org/html/2611.28477) [3](https://zenodo.org/records/19802836) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 10 fields from the official release pages.
