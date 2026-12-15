# MultiVerse

Tests whether agents can use tools to carry out delegated user tasks in a sandbox that simulates 35 common apps, and compares how different harnesses change the results.

## Basic information

**Short name**：MultiVerse

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Full name**：MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Version**：The paper text and project page read so far give no benchmark version number.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

**Paper version**：The arXiv page lists only v1, submitted on November 27, 2026.

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Release date**：The paper was submitted to arXiv on November 27, 2026 (v1). No separate release date for the benchmark code or data is stated.

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Tags**：Agent; Tool use; Agent harnesses

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**License**：The arXiv page labels the paper as CC BY 4.0. The paper text does not state a license for the benchmark data or evaluation code.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2611.37957

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Code**：The paper says it releases the benchmark and evaluation code, but gives no repository address. The project page mentions viewing the source code of the simulated services and shows no repository link.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) [3](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Dataset**：No separate dataset download address is given. The project page offers a browser for the validation tasks, with gold trajectories, evaluation criteria, and each model's result and trajectory on every task. The hidden test set is not released publicly.

Sources: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Homepage**：https://multiverse-benchmark.com

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Paper title**：MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The paper does not separately name an initiator. Author affiliations include Google DeepMind, Google, MLCommons, UCL and Tel Aviv University.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Partners**：The text says an engineering team at one vendor built the services, and a QC team of about 60 members at a second vendor checked the tasks. The text does not name these vendors. The acknowledgments name Pillar AI, Turing and Mercor.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Authors**：There are 28 authors in total, in this order: Sohee Yang, Selcuk Gun, Nora Kassner, Rafael Mosquera-Gómez, Minsuk Chang, Yennie Jun, Yuan Shangguan, Julie Liu, Idan Heimlich Shtacher, Michele Bevilacqua, Yang Song, Abhijit Rao, Sun Jae Lee, Eric Zhu, Chenmei Li, Palak Jain, Abhirut Gupta, Jifan Zhu, Shashi Narayan, Stephan Lee, Prateek Kolhar, Anirudha Rayasam, Xiaowei Li, Kurt Bollacker, Peter Mattson, Mor Geva, Max Bartolo and Sebastian Riedel.

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Maintainer**：The paper says the hidden test set and a model-submission leaderboard will be maintained by a nonprofit organization specializing in AI benchmarking. The paper does not name the organization. The project page does not state a maintainer.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Funders**：The acknowledgments thank Google, via Slav Petrov, for supporting the work. The text does not list funders separately.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests how agents handle complex, multi-service tasks that are often incomplete or constrained. It covers whether an agent asks the user clarifying questions when needed, whether it follows instructions that change normal tool use, and how models behave when reached through end-user harnesses, which the paper names as Hermes and OpenClaw. The paper also stresses separating agent failures from infrastructure, harness, simulator and verifier errors.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper starts from the observation that users increasingly hand agents complex, multi-service tasks that are often incomplete or constrained. Users also reach models through end-user harnesses, which change model behavior. The project page says MultiVerse is compared with other agent benchmarks across eleven design dimensions, but the comparison itself is not given in the text read.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

## Construction

**Question sources**：The services and tools are built from API or implementation documentation: 35 real-world services and 809 tools, implemented by an engineering team at one vendor with the help of coding agents. About 300 annotators, selected through quality control after training, wrote the tasks. Each task samples two to seven services and specifies the initial service state, which an LLM generated and verified.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Author background**：The text says about 300 annotators were selected through quality control after training. It does not describe their professional backgrounds.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Review process**：Each task needed a successful gold solution, and a randomly chosen reference model had to fail on it without annotator guidance. The annotation vendor ran three QC passes, combining automated and human checks, on task validity, verifier correctness and their consistency. A second, independent vendor checked every delivered task by comparing multiple model attempts.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Quality control**：The service implementations pass 33K unit tests, all passing, covering 88% of executable statements. A QC team of about 60 members at the second vendor took part in checks, and the authors also checked subsets. Reviewers found no guideline violations in 97 of 100 audited user simulator conversations. On 200 audited trajectories, agreement with human review was 97.5% for DB-diff, 92% for the final response and 100% for the instruction verifier.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Decontamination**：Test set development and access are restricted to the lead author and the vendors, and the paper says the vendors have no access to foundation model training. The hidden test set is kept out of public release.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

## Data format

**Size**：The benchmark has 796 tasks, 396 in the validation split and 400 in the hidden test split. Validation has 100 ST, 97 IF, 100 MT and 99 MTIF tasks, and the hidden test split has 100 tasks per setting. The benchmark covers 35 services and 809 tools.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Question types**：The four settings are single-turn execution (ST), instruction following (IF), multi-turn clarification (MT) and multi-turn with instructions (MTIF). Each task has an initial service state, a natural-language query, optional developer or user instructions, and one gold solution. Gold solutions have a median of 17 tool calls. Instruction constraints fall into nine categories.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Modalities**：Tasks are completed through tool calls to simulated services. The paper also provides a desktop GUI for inspecting runs.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Difficulty**：Tasks are meant to be solvable but challenging for strong reference models. In experiments, 394 of the 396 validation tasks (99.5%) were solved at least once. Validation tasks expose a median of 148.5 candidate tools (maximum 324) across a median of six services (maximum nine).

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Public and hidden split**：The 396 validation tasks are public and can be browsed on the project page. The 400 hidden test tasks are not public, and the paper says a nonprofit organization will maintain them.

Sources: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

## Evaluation

**Metrics**：The main metric is the mean success rate. Instruction compliance is scored separately from task completion. Headline averages weight the four settings equally, and confidence intervals come from a bootstrap with 10,000 replicates.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Scoring**：There are four kinds of verifier: deterministic assertion code, an LLM judge for the database diff (DB-diff), an LLM judge for the final response, and an LLM judge for instruction compliance. An attempt succeeds only if it passes every applicable verifier. The default judge is Gemini 3.1 Pro, which produces three separately generated judgments combined by majority vote.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Prompt settings**：Each setting uses a bare harness (a bare tool-calling loop) and four end-user harnesses: Hermes, OpenCode, OpenHands and OpenClaw. There are 12 models (9 proprietary and 3 open-weight, the latter accessed through OpenRouter), three runs per setting, and at most 320 model calls per attempt. The user simulator is Gemini 3.5 Flash, which answers from one user goal and hidden information items and is deliberately reticent. Transient provider, container and verifier failures are excluded from scoring and marked for retry.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Official scripts**：The paper says it releases the benchmark and the evaluation code for comparing models across harnesses, but the text gives no repository address. The project page says the source code of the simulated services can be viewed and lists no download address for evaluation scripts.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

**Comparability note**：The paper calls harness comparisons exploratory, because the harnesses still differ in their instructions to the model and in how they present and execute tool calls. The subsection titles in Appendix A list these limitations: fidelity of simulated services, tool defects, the narrow scope of the user simulator, strictness of assertion code, verdict-assisted human review, the choice of judge and simulator models, restricted capabilities of end-user harnesses, modifications to end-user harnesses, and task selection using reference models.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

**Latest data version**：The paper and project page text read so far give no dataset version number. The project page mentions viewing changes between benchmark releases, but the text does not list specific versions.

Sources: [1](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

**Paper revisions**：The arXiv page lists only v1, submitted on November 27, 2026, with no v2 recorded.

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Saturation**：The text read so far contains no dedicated judgment on saturation. The reported figures are that 394 of the 396 validation tasks were solved at least once, and the best model and harness pair reaches a 70.0% mean success rate.

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Contamination and disputes**：The text read so far records no contamination or dispute events. The paper states that the hidden test set is not released publicly and that access is limited to the lead author and the vendors.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (accessed 2026-12-16)

**Official board**：The deep-dive page links to "project page and leaderboard" at https://multiverse-benchmark.com, which is the homepage itself. The paper says a model-submission leaderboard will be maintained by a nonprofit organization, and the submission process is not described.

Sources: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Results snapshot**：The paper reports results for 12 models (9 proprietary, 3 open-weight) under the bare harness and four end-user harnesses. The best pair is GPT 6 Astra with OpenHands, at a 70.0% mean success rate, and the best open-weight result is Kimi K3 under OpenClaw, at 52.4%. In the multi-turn setting, 29.5% of attempts end without the agent consulting the user for information it needs. The paper says no harness is consistently best.

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

**Coverage note**：The coverage is 12 models, each run three times under the bare harness and four end-user harnesses, giving 71,280 scored attempts.

Sources: [1](https://arxiv.org/html/2611.37957v1) (accessed 2026-12-16)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://multiverse-benchmark.com) [2](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://multiverse-benchmark.com) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://multiverse-benchmark.com) (accessed 2026-12-16)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.37957

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

**Other documents**：HTML version (https://arxiv.org/html/2611.37957v1), TeX source (https://arxiv.org/src/2611.37957), DOI (https://doi.org/10.48550/arXiv.2611.37957) and audio summary (https://arxiv.org/audio/2611.37957).

Sources: [1](https://arxiv.org/abs/2611.37957) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 45 fields from the official release pages.
