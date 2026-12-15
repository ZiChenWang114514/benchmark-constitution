# HWRE-Bench

HWRE-Bench is a benchmark of agentic hardware reverse engineering: agents must recover information lost in the forward flow from a layout, netlist or protected model, and prove it with an executable deliverable the artefact itself cannot supply, including a copy-the-netlist control that must score zero. The paper reports a pilot of two agents on four seed tasks, with valid-run pass rates from 0.00 to 0.80, no change from keyless obfuscation, and provider safety filters stopping 16% of one agent's audit runs.

## Basic information

**Short name**：HWRE-Bench

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Full name**：HWRE-Bench, a benchmark of agentic hardware reverse engineering

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Version**：arXiv:2611.30422v1; pilot of four seed tasks, 16 conditions and 148 rollouts

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Paper version**：arXiv:2611.30422v1（2026-11-23）

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Release date**：2026-11-23

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Tags**：Hardware reverse engineering; Agent tool use; Layout and netlist understanding; Executable deliverables

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**License**：The paper is distributed on arXiv under CC BY 4.0; no license has been published for the data or the full benchmark

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Paper or report**：https://arxiv.org/abs/2611.30422

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Code**：The paper says the stage-label rules and extraction scripts are released for audit, and that stylistic regularities in procedurally generated designs will be audited before the full release, but it gives no public URL; no official code repository was found on 25 November 2026

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) [3](https://huggingface.co/datasets?search=HWRE-Bench) [4](https://github.com/search?q=HWRE-Bench&type=repositories) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

**Paper title**：HWRE-Bench: Can LLM Agents Understand Hardware They Did Not Design?

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

## Origin and maintenance

**Initiators**：State Key Lab of Processors, Institute of Computing Technology, Chinese Academy of Sciences, and the University of Chinese Academy of Sciences

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Partners**：School of Advanced Interdisciplinary Sciences (per the author affiliations)

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Authors**：Peilong Zhou, Cangyuan Li and Kaiyan Chang; corresponding author Ying Wang

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether language-model agents, given an implemented hardware artefact they did not design—such as a layout, a gate-level netlist or a protected simulation model—can recover information discarded by the forward flow and prove that understanding with an executable deliverable the artefact itself cannot supply. The planned benchmark spans five tracks (Extract, Abstract, Audit, Interoperate, Modify), four information-loss levels and white- versus black-box access. Every task has a mandatory copy-the-netlist control that must score zero.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Gap in prior benchmarks**：The paper argues that existing hardware agent benchmarks all run the design flow forward, and that reproducible artefacts and benchmarks for hardware reverse engineering are scarce; a task that only asks for RTL equivalent to the chip can be solved by mechanical layout-to-netlist extraction and transcription.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

## Construction

**Question sources**：The pilot uses four seed tasks under 16 conditions on original designs, covering three designs, including a crossbar and a sanitized 7 nm softmax accelerator. Information-loss levels include labeled, scrubbed, no cell functions, and anonymous cells or a black-box compiled model.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Author background**：The authors are from the State Key Lab of Processors at the Institute of Computing Technology, Chinese Academy of Sciences, and the University of Chinese Academy of Sciences; Peilong Zhou is also listed with the School of Advanced Interdisciplinary Sciences. The correspondence email is wangying2009@ict.ac.cn.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Review process**：The authors require every task to carry a copy-the-netlist control that must score zero, or the task should be rejected. Several tracks (Extract at L3, metal-only ECO, microcode recovery, parameterized families) are not yet instantiated.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Quality control**：A run is valid if the verifier produced a reward and the trial raised no exception; runs stopped by a provider safety filter, an agent or API crash, or a sandbox failure are invalid, reported but never counted as task failures. Stage labels come from rules over command text; the paper says the rules and extraction scripts are released for audit.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

## Data format

**Size**：The pilot comprises 148 rollouts from two agents on four seed tasks under 16 conditions, with 101 valid runs and about 4 to 10 valid runs per cell. The limitations section states that three designs are covered.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Question types**：Agentic hardware reverse-engineering tasks that require an executable deliverable proving understanding of an implemented artefact, plus a copy-the-netlist control that must fail.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Modalities**：Hardware design artefacts (layouts, netlists or protected models), terminal tool trajectories and executable deliverables

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Difficulty**：Valid-run pass rates range from 0.00 to 0.80; median runs last 21 to 194 minutes and 41 to 270 turns. The authors say equivalence-graded recovery is solved by transcription, and whether agents read the structure depended on task framing rather than necessity.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Public and hidden split**：The paper presents the work as a pilot whose full release is still forthcoming, and says procedurally generated designs will be audited for exploitable regularities before release. No public dataset split was found.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

## Evaluation

**Metrics**：Valid-run pass rate, turns, minutes, tokens and artefact reads, plus stage-annotated trajectories. Defect-repair tasks also have repair scores.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Scoring**：The verifier produces a reward; invalid runs are reported separately and are not counted as task failures. The copy-the-netlist control must score zero. The authors argue for deliverables beyond equivalence and for reporting run validity explicitly.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Prompt settings**：The two agents are GPT-6.1-sol at reasoning effort xhigh in the Codex CLI harness, and DeepSeek-flash at the highest effort the DeepSeek harness offers. Each slot is an independent run in a fresh sandbox with a task wall-clock limit. The agents ran in their native harnesses, so harness and model effects are confounded.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Official scripts**：The paper says the stage rules and extraction scripts are released for audit but gives no access URL; no official repository was found on 25 November 2026.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Comparability note**：The pilot is small and only large effects are detectable, which bounds the null results on obfuscation. Task revisions and provider channels changed between some batches, so the authors compare only conditions run under the same revision and channel. Several planned tracks are not yet instantiated, and analog layouts are out of scope. The two agents use different harnesses. The abstract reports 148 rollouts; the limitations section reports 101 valid runs.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) [3](https://huggingface.co/datasets?search=HWRE-Bench) [4](https://github.com/search?q=HWRE-Bench&type=repositories) (accessed 2026-12-15)

**Latest data version**：The pilot version described in paper v1; the status of a full release is unverified

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Paper revisions**：v1 submitted on 2026-11-23; the abstract comments describe the work as in progress

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Saturation**：Not saturated: valid-run pass rates range from 0.00 to 0.80; the authors argue that equivalence-graded recovery is already solved by transcription, and that Abstract and Interoperate tasks, which need knowledge of parameters or a programming model, carry more signal.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Contamination and disputes**：Provider safety filters stopped 16% of one agent's runs on the audit tasks; refusals and sandbox failures removed about a third of the slots. The authors warn that procedurally generated designs may carry stylistic regularities agents could exploit, and say this will be audited before release.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-25

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

**Results snapshot**：Reported as a pilot: agents built their own layout extractors and audited a sanitized layout as reliably as a netlist, at about 27% more turns. Keyless, equivalence-preserving obfuscation changed neither pass rates nor defect-repair scores. Provider safety filters stopped 16% of one agent's runs on the audit tasks. In a case study, Claude Opus 5.5 wrote, from GDSII alone and in under ten minutes, RTL that matched a sanitized 7 nm softmax accelerator cycle-exactly over more than 250,000 simulated cycles, but under HWRE-Bench rules that task would be rejected because a transcribed netlist also passes equivalence. Table 2 lists valid-run pass rates from 0.00 to 0.80 across conditions.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Coverage note**：All results are the authors' own pilot runs, covering only two agents, four seed tasks and the valid runs among 16 conditions.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

## Contact

**Public email**：Corresponding-author email listed in the paper: wangying2009@ict.ac.cn

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.30422v1) [2](https://github.com/search?q=HWRE-Bench&type=repositories) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.30422

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Checksum**：9e6b72372cbc56eb77a3ed0b5ad414ac4880eaa77cf1e12ebdc6dec24d5d2711

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**File size**：861341

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/pdf/2611.30422) (accessed 2026-11-25)

**Other documents**：No other public files of the benchmark itself were found beyond the paper. The paper states that the stage annotation rules and extraction scripts have been released for audit, but gives no access address. Appendix A holds the stage annotation rules and Appendix B holds the seed task details, both within the paper. The arXiv page also lists a TeX source and an audio summary for the paper.

Sources: [1](https://arxiv.org/abs/2611.30422) [2](https://arxiv.org/html/2611.30422v1) (accessed 2026-12-15)

## Changelog

2026-11-25: Initial filing; 2026-12-15: Filled 12 fields from the official release pages.
