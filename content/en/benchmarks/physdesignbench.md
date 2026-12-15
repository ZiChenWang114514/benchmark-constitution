# PhysDesignBench

Tests whether agents can turn an engineering specification into a working physical device design, scored on physical validity and performance under limited time and simulation budgets.

## Basic information

**Short name**：PhysDesignBench

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Full name**：PhysDesignBench: Can AI Agents Perform Real-World Physics Engineering Design?

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Version**：The current release is 0.1.0-pilot.1, a pilot release. The run page says this release currently contains one reimplementation task, the SWG beamsplitter.

Sources: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (accessed 2026-12-16)

**Paper version**：arXiv lists only version v1, submitted on 29 November 2026, with no v2 or later version.

Sources: [1](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Release date**：2026-11-29

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Tags**：Physics; Engineering design; Scientific agents

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**License**：The framework and task implementations are released under the Apache License 2.0, with the copyright line 'Copyright 2026 PhysDesignBench contributors'. Third-party components keep their own licenses, for example Harbor at vendor/harbor/LICENSE. The paper itself is licensed under CC BY 4.0.

Sources: [1](https://github.com/Physics-Automation/physdesignbench) [2](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2611.40007

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Code**：The official code repository is https://github.com/Physics-Automation/physdesignbench, which contains the evaluation framework, task implementations and release notes.

Sources: [1](https://github.com/Physics-Automation/physdesignbench) [2](https://physdesignbench.com/run) (accessed 2026-12-16)

**Dataset**：The official site gives no separate dataset download link and no Hugging Face dataset card. Available tasks are listed in the tasks directory of the GitHub repository, and release notes are in the releases directory. The official pages say task packages are still being published.

Sources: [1](https://physdesignbench.com/run) [2](https://physdesignbench.com/tasks) [3](https://github.com/Physics-Automation/physdesignbench) [4](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (accessed 2026-12-16)

**Homepage**：https://physdesignbench.com/

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Paper title**：PhysDesignBench: Can AI Agents Perform Real-World Physics Engineering Design?

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：Unverified

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

**Partners**：The team page says the team brings together researchers from EPFL, ETH Zurich, the Tübingen AI Center and the University of Pennsylvania, who develop the benchmark, contribute engineering tasks and review its scientific validity. The paper's acknowledgements say Flexcompute provided part of the simulation credits.

Sources: [1](https://physdesignbench.com/team) [2](https://arxiv.org/html/2611.40007v1) (accessed 2026-12-16)

**Authors**：There are eight authors, in paper order: Ali Momeni, Babak Rahmani, Jiahui Wang, Amir Jafargholi, David Norris, Matthias Bethge, Nader Engheta and Romain Fleury. The paper notes that Ali Momeni and Babak Rahmani contributed equally.

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/team) (accessed 2026-12-16)

**Maintainer**：The official pages do not name a separate maintainer. The team page lists Ali Momeni and Babak Rahmani as core contributors, Romain Fleury, David Norris and Nader Engheta as advisers, Amir Jafargholi, Jiahui Wang and Mohammadreza Farhadinia as task contributors, and Amir Jafargholi and Jiahui Wang as scientific reviewers.

Sources: [1](https://physdesignbench.com/team) [2](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

**Funders**：The paper's acknowledgements say that author B.R. received funding from the European Union's Horizon Europe programme under the Marie Skłodowska-Curie Actions, Grant Agreement No. 101151549. The paper also says Flexcompute provided part of the simulation credits.

Sources: [1](https://arxiv.org/html/2611.40007v1) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests whether agents can turn an engineering specification into a working physical design, using engineering software and simulators while handling physical constraints and interpreting simulation feedback. The listed capabilities are open-ended design, reimplementation of published devices, and multiphysics evaluation across optical, electrical and thermal domains. The paper says 14 of the 16 Design tasks involve coupled optical, electrical and thermal processes, while the Reimplementation tasks mainly evaluate individual components electromagnetically. Design spaces range from a few geometric parameters to 6000 binary nanohole sites.

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper says prior benchmarks each cover scientific analysis, reimplementation or engineering design, but evaluating general-purpose agents on complete physics-based workflows remains difficult (Section 1 and Table 2). It argues that physics-based design differs from conventional coding tasks because agents must handle physical constraints and interpret simulation feedback.

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) (accessed 2026-12-16)

## Construction

**Question sources**：The paper lists no source papers for the Design tasks. Each Reimplementation task is anchored to a published device, and Appendix C.1 Table 4 gives its source: Halir et al. (2016), Fraser et al. (2024), He et al. (2020), Qiao et al. (2025, for two tasks), Parra et al. (2024), Di Croce et al. (2026), Chen et al. (2023), Wu et al. (2024) and Hu et al. (2023).

Sources: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/tasks) (accessed 2026-12-16)

**Author background**：The paper says the tasks were written by domain experts, each with a specification, a starter design and a simulation-based evaluator. The paper and the website give no personal background for the task writers. The team page lists Amir Jafargholi, Jiahui Wang and Mohammadreza Farhadinia as task contributors but does not say which institution each belongs to.

Sources: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/team) (accessed 2026-12-16)

**Review process**：A new task is first proposed as a GitHub proposal, which maintainers review to agree on scope, evaluation requirements and budget before implementation starts. The finished task package and evaluation results are submitted as a pull request, and maintainers and domain experts review the physical assumptions, evaluator, reference design and reproducibility. The scientific reviewers are Amir Jafargholi and Jiahui Wang. Accepted tasks may be considered for a future release and are credited by name on the website and in the paper.

Sources: [1](https://physdesignbench.com/contribute) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

**Quality control**：The paper says only tasks with a verified reference solution and a working evaluator are included, and experts test each evaluator on valid submissions and deliberately invalid ones. All Design tasks undergo design-rule checking (DRC), 15 of them with an open-source foundry rule deck. The paper also describes layout-versus-schematic (LVS) checks, operating-limit gates and numerical validity checks, with about 50 checks for circuit tasks. The contribution guide requires a reference design that passes all validity checks and an evaluation that is reproducible and independent of the agent's own assessment.

Sources: [1](https://arxiv.org/html/2611.40007v1) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/contribute) (accessed 2026-12-16)

**Decontamination**：The paper acknowledges that publicly releasing the tasks and evaluation code creates a risk of benchmark contamination. The mitigations it lists are expanding the task set, revising the benchmark periodically and exploring private evaluation sets. The paper does not describe a specific decontamination procedure.

Sources: [1](https://arxiv.org/html/2611.40007) (accessed 2026-12-16)

## Data format

**Size**：The paper and the GitHub README give 26 tasks: 16 Design and 10 Reimplementation. The task catalogue and leaderboard also list 4 RF preview tasks, for 30 in total. The RF preview tasks carry no difficulty label, and the leaderboard says their official qualification is still pending.

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://github.com/Physics-Automation/physdesignbench) [3](https://physdesignbench.com/tasks) [4](https://physdesignbench.com/leaderboard) (accessed 2026-12-16)

**Question types**：The 26 tasks counted in the paper are 16 Design tasks and 10 Reimplementation tasks. Design tasks ask for open-ended design under physical constraints and engineering targets, and Reimplementation tasks ask the agent to reproduce and optimize published devices. Four RF preview tasks are listed separately. Paper Figure 4 groups the 26 tasks by optics topic: wavelength filtering 6, beam splitters 3, waveguides 3, and diffraction gratings, modulators, optical switching, optical vector-matrix systems, polarization-selective devices, quantum information processing and spectrometers 2 each.

Sources: [1](https://arxiv.org/html/2611.40007) [2](https://arxiv.org/abs/2611.40007) [3](https://physdesignbench.com/tasks) (accessed 2026-12-16)

**Modalities**：Inputs are text specifications, published papers for the Reimplementation tasks, starter Python code and design files. Outputs are executable Python designs and design files, which are graded by simulation. RF tasks use Ansys HFSS and the α-Si/Si3N4 grating task uses FDTD, and the run guide also mentions Tidy3D and PhotonForge tasks. The task catalogue does not give a list of modalities.

Sources: [1](https://physdesignbench.com/tasks) [2](https://physdesignbench.com/run) [3](https://arxiv.org/html/2611.40007) (accessed 2026-12-16)

**Languages**：Not disclosed

Sources: [1](https://physdesignbench.com/tasks) [2](https://physdesignbench.com/) [3](https://github.com/Physics-Automation/physdesignbench) [4](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Difficulty**：The task catalogue labels 26 tasks with four difficulty levels: Easy 7, Medium 7, Hard 6 and Expert 6. The four RF preview tasks have no label. The paper says the difficulty groups reflect relative agent performance, and the catalogue does not state criteria for each level.

Sources: [1](https://physdesignbench.com/tasks) [2](https://arxiv.org/html/2611.40007v1) (accessed 2026-12-16)

**Public and hidden split**：The paper says the tasks and evaluation code are released publicly, which carries a contamination risk. Neither the paper nor the website describes a hidden or private test split. The authors plan to expand the task set, revise the benchmark periodically and explore private evaluation sets.

Sources: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

## Evaluation

**Metrics**：The paper defines three metrics. The valid submission rate (VSR) is the share of final submissions that run and pass all validity constraints. The engineering pass rate (EPR) is the share of valid submissions that meet at least 95% of each performance target (q = 0.95). The mean normalized score (MNS) is the average of the per-task normalized scores. The homepage describes EPR as the share of tasks whose final design meets all selected targets, and says MNS has a 95% confidence interval. The leaderboard shows EPR and MNS only and has no VSR column.

Sources: [1](https://arxiv.org/html/2611.40007v1) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/) [4](https://physdesignbench.com/leaderboard) (accessed 2026-12-16)

**Scoring**：Each task's normalized score S lies between 0 and 1, and higher is better. Design tasks use S = 1/(1+J/J_scale), where J_scale is a fixed engineering scale. Reimplementation tasks use S = 1/(1+J/J_baseline) with the published device as baseline, so S = 0.5 matches the original paper, while RF preview tasks use S = 1/(1+J) and invalid submissions score zero. Final submissions are rebuilt in a separate container and graded there, and agents may test intermediate designs but cannot modify the evaluator, with no probe used up by final grading.

Sources: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/leaderboard) [3](https://physdesignbench.com/) (accessed 2026-12-16)

**Prompt settings**：The paper says models use their default reasoning settings unless stated otherwise. The extended budget is given in two settings: 2 hours with 40 probes, and 4 hours with 60 probes. The paper covers four agent frameworks, Codex CLI, Claude Code, mini-SWE-agent and Muse Code, across 11 model and agent combinations. The official run page only explains how to choose an agent and a model, and it does not state other prompt or agent settings or numeric time and probe budgets.

Sources: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/run) (accessed 2026-12-16)

**Official scripts**：The official evaluation framework is Harbor, run with uv run harbor run together with an agent and a model identifier. The repository script scripts.release pins the images listed in releases/0.1.0-pilot.1/image-manifest.json and builds the task package. Each trial saves result.json, agent logs, verifier outputs and submitted artifacts under the jobs directory.

Sources: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench) [3](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Comparability note**：The paper says most configurations were run once per task, so small ranking differences should be read with caution. Three repeated runs of Sonnet 5.5 gave a mean of 0.316 ±0.011, with a task-level intraclass correlation (ICC) of 0.93. The reported inference costs exclude simulation and infrastructure costs.

Sources: [1](https://arxiv.org/html/2611.40007v1) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (accessed 2026-12-16)

**Latest data version**：The GitHub releases directory contains only 0.1.0-pilot.1, which the run page calls the current release. The repository has no formal releases or tags.

Sources: [1](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) [2](https://physdesignbench.com/run) [3](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

**Paper revisions**：The arXiv page lists only version v1, submitted on 29 November 2026, with no v2 or later revision. The page lists no journal or conference publication.

Sources: [1](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Saturation**：The paper and website pages I checked do not discuss whether the benchmark is saturated. The highest reported mean normalized score is 47.4%, and the highest engineering pass rate is 19.2%. The website says that few designs meet the engineering targets.

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/) [4](https://physdesignbench.com/leaderboard) (accessed 2026-12-16)

**Contamination and disputes**：The paper acknowledges a contamination risk from publicly releasing the tasks and evaluation code. The leaderboard says the official qualification of the RF preview tasks is still pending.

Sources: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/leaderboard) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) [3](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Official board**：The official leaderboard is at https://physdesignbench.com/leaderboard.

Sources: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Results snapshot**：The Design leaderboard (16 tasks) ranks 11 model and agent combinations by mean normalized score (%), highest first: GPT-6 Astra / Codex 47.43 ±9.03; Opus 5.5 / Claude Code 39.72 ±8.81; GPT-6.1 Sol / Codex 39.52 ±9.44; Fable 5.1 / Claude Code 33.45 ±8.45; Sonnet 5.5 (high) / Claude Code 32.10 ±8.53; Gemini 4 Argon / mini-SWE-agent 25.18 ±9.04; Muse Wonder (high) / Muse Code 24.17 ±8.91; GPT-5.6 Sol / Codex 23.31 ±8.08; Kimi K3.1 Pro / Claude Code 22.22 ±8.07; GLM 5.3 Flash (max) / mini-SWE-agent 15.08 ±7.40; GLM 5.3 Flash (high) / Claude Code 12.54 ±6.25. The engineering pass rate is 19.2% for the top three, 15.4% for places 4 to 8, 11.5% for Kimi K3.1 Pro, and 7.7% for the two GLM configurations. For the Reimplementation tasks the page gives only the number of tasks, out of 10, at or above the published baseline; the maximum is 3, reached by GPT-6 Astra, Opus 5.5, GPT-6.1 Sol and Muse Wonder (high).

Sources: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) [3](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Coverage note**：The leaderboard gives scores for the 16 Design tasks. For the 10 Reimplementation tasks it gives only the number of tasks at or above the baseline, with no numeric table. It also lists 4 RF preview tasks, whose official qualification is pending. The plots show only published runs, and invalid runs score zero. Sonnet 5.5 mini-SWE-agent, GPT-6.1 Sol mini-SWE-agent, GPT-6.1 Sol (xhigh) and Opus 5.5 (xhigh) appear only in the plots and are not in the main table. The page does not define the ± values, and the homepage describes them as 95% confidence intervals.

Sources: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (accessed 2026-12-16)

## Contact

**Public email**：The team page lists these contact emails: Babak Rahmani, rahmani.b91@gmail.com; Ali Momeni, amomeni@eth.ch.

Sources: [1](https://physdesignbench.com/team) (accessed 2026-12-16)

**Code discussion**：Questions, task proposals and code discussion go through the GitHub repository's issues and pull requests. Task proposals use the task-proposal.yml issue template, and the contribution guide is at docs/contributing/README.md in the repository.

Sources: [1](https://physdesignbench.com/contribute) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://physdesignbench.com/) [2](https://physdesignbench.com/contribute) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://physdesignbench.com/privacy) [2](https://physdesignbench.com/) [3](https://physdesignbench.com/contribute) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is at https://arxiv.org/pdf/2611.40007.

Sources: [1](https://arxiv.org/abs/2611.40007) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (accessed 2026-12-16)

**Other documents**：The repository also has the simulation setup guide at docs/simulation-setup.md, the contribution guide at docs/contributing/README.md, and the release notes directory releases/0.1.0-pilot.1, which contains the image-manifest.json image list. The website also provides a BibTeX citation.

Sources: [1](https://physdesignbench.com/run) [2](https://physdesignbench.com/contribute) [3](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) [4](https://physdesignbench.com/) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 44 fields from the official release pages.
