# PaperBenchX

Reproduction of key experiments from papers across electromagnetics, photonics, chemistry, materials, biology, and robotics.

## Basic information

**Short name**：PaperBenchX

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Full name**：PaperBenchX: Can AI Reproduce Science Across Disciplines?

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Version**：arXiv:2610.39744, submitted on 29 Oct 2026

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Paper version**：First arXiv version, submitted on 29 Oct 2026

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Release date**：2026-10-29

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Section**：General science

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Tags**：论文复现；科学计算

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**License**：MIT (code repository)

Sources: [1](https://github.com/UniPat-AI/PaperBenchX) (accessed 2026-11-10)

**Paper or report**：https://arxiv.org/abs/2610.39744

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Code**：https://github.com/UniPat-AI/PaperBenchX

Sources: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (accessed 2026-11-08)

**Dataset**：https://github.com/UniPat-AI/PaperBenchX

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Homepage**：https://arxiv.org/abs/2610.39744

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Paper title**：PaperBenchX: Can AI Reproduce Science Across Disciplines?

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Origin and maintenance

**Initiators**：The paper’s listed affiliations include UniPat AI and Peking University.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Partners**：The paper lists two affiliations, UniPat AI and Peking University. Of the 17 authors, 14 are affiliated with UniPat AI, and the advisors Baobao Chang, Lin Chang and Jianjun Wu are affiliated with Peking University. No other partner institution is named.

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Authors**：Ruoyu Wu; Zengji Tu; Aolong Sun; Tianyi Ma; Junren Li; Xinbo Xu; Li Fu; Ziyan Zhang; Pinrui Huang; Xiaochen Wang; Chengda Wu; Yutao Zhou; Jianjun Wu; Lin Chang; Baobao Chang; Liang Chen; Kuan Li

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Turn a key experiment from a paper into a runnable workflow, then support the original scientific claim with evidence regenerated in a clean replay.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Gap in prior benchmarks**：The paper says existing reproduction benchmarks focus mainly on AI and machine learning, where software stacks are relatively homogeneous. Cross-disciplinary reproduction also requires operating the scientific software of each field.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Construction

**Question sources**：93 expert-constructed tasks, each centered on a verifiable scientific claim from a published paper.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Author background**：Each task is built by a domain expert who selects a paper claim, fixes its scope and completes the build. The paper says that construction and validation required more than 1,000 hours of doctoral-level expert work. The paper does not describe the experts' degrees, titles or other credentials.

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Review process**：Construction has two stages. In the first, a domain expert selects a paper claim, sets the scope, provisions the environment, writes the public task specification and implements a private reference workflow. In the second, the expert writes the scoring rubric, reruns the reference workflow in a clean container and calibrates scoring on successful, partial and invalid workflows. Two independent domain experts then review scientific scope, fairness, reproducibility, evidence requirements and scoring, and tasks that fail are rebuilt or sent back to rubric construction, with only fully passing tasks frozen.

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Quality control**：Submitted workflows are replayed from scratch in a clean environment, and only regenerated evidence is scored against expert criteria.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Decontamination**：Apart from the representative tasks that are released, the remaining tasks are kept as a hidden evaluation set to reduce test-set contamination.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Data format

**Size**：93 tasks, across 12 research areas and 10 scientific computing environments.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Question types**：An agent must reconstruct the experiment, run and diagnose it, and deliver a runnable workflow.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Modalities**：The paper, a task specification, and a domain-native scientific computing environment.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Difficulty**：The paper and project blog give no task-level difficulty levels. Domain difficulty is defined as 100 minus the cross-model mean partial score (Figure 5 of the paper). The 93 tasks contain 3,168 scorable criteria, with a median of 38 per task, and the median agent time limit is 7 hours.

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Public and hidden split**：The paper releases one representative task from each of twelve research areas. Nine include redistributable environments. Three rely on commercially licensed software and release the task specification and scoring details, not the software environment.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Evaluation

**Metrics**：Full reproduction uses a 90% threshold. Mean rubric scores are also reported.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Scoring**：Only evidence regenerated in a clean replay is scored. A merely plausible final answer is not accepted.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Prompt settings**：The paper compares 10 frontier agent configurations.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Official scripts**：https://github.com/UniPat-AI/PaperBenchX

Sources: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (accessed 2026-11-08)

**Comparability note**：Both the 14% in the abstract and the 13 tasks in the body come from the paper’s own experiments.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Latest data version**：The twelve-task public package described in the paper. The repository is UniPat-AI/PaperBenchX.

Sources: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (accessed 2026-11-08)

**Paper revisions**：Only the version submitted on 29 Oct 2026 was checked.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Contamination and disputes**：The paper and README state that, apart from the 12 public representative tasks, the other 81 tasks are kept as a hidden evaluation set with controlled access to reduce test-set contamination. Private reference workflows, reference artifacts and grading tolerances are withheld from agents, and the regression checks include prompt-injection cases. The three public tasks that depend on commercial software need a licensed installation, which the README names as HFSS. The README warns that results on the 12 demo tasks do not carry over to the 81 restricted tasks.

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-10-29

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Official board**：The official leaderboard is section 05 Leaderboard on https://unipat.ai/blog/PaperBenchX. It shows the full and partial scores of ten agent configurations on the 93 tasks, with stage and research-area views. The section has no separate page and its content loads dynamically.

Sources: [1](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Results snapshot**：The abstract says the best configuration fully reproduces only 14% of tasks under the 90% threshold, and mean rubric scores range from 27.53% to 59.08%.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Coverage note**：The figure comes from the paper’s own experiments, not from an independent live board.

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Contact

**Public email**：paperbenchx@unipat.ai, listed in the project blog Contributors section for further collaboration on PaperBenchX; contact@unipat.ai, shown in the site footer.

Sources: [1](https://unipat.ai/blog/PaperBenchX) [2](https://unipat.ai/) (accessed 2026-12-15)

**Code discussion**：https://github.com/UniPat-AI/PaperBenchX

Sources: [1](https://github.com/UniPat-AI/PaperBenchX) (accessed 2026-11-08)

**Official social accounts**：X account @UniPat_AI, at https://x.com/UniPat_AI.

Sources: [1](https://unipat.ai/) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://unipat.ai/) [2](https://unipat.ai/blog/PaperBenchX) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2610.39744

Sources: [1](https://arxiv.org/pdf/2610.39744) (accessed 2026-11-08)

**Checksum**：b3290184c24169a32b1439121cf800fca648bfde90a8422e34cba136defd1444

Sources: [1](https://arxiv.org/pdf/2610.39744) (accessed 2026-11-10)

**File size**：7384443

Sources: [1](https://arxiv.org/pdf/2610.39744) (accessed 2026-11-10)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

**Other documents**：https://github.com/UniPat-AI/PaperBenchX

Sources: [1](https://arxiv.org/abs/2610.39744) (accessed 2026-11-08)

## Changelog

2026-11-08: Latest review; 2026-12-15: Filled 15 fields from the official release pages.
