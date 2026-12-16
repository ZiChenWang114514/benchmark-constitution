# NIBench

A neuroimaging agent benchmark with 56 workflow tasks across seven tool ecosystems, skill distillation and transfer experiments, and judgment of 36 published claims from raw ADNI data. The paper reports Claude Opus 5.5 at 0.994 correctness with an analysis protocol and 0.949 without one.

## Basic information

**Short name**：NIBench

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Full name**：NIBench: benchmarking autonomous AI agents for execution, skill evolution and scientific judgment in neuroimaging

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Version**：arXiv:2611.15831v1; 56 workflow tasks and 36 scientific claims

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Paper version**：arXiv:2611.15831v1 (first submitted 2026-11-11)

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Release date**：2026-11-11

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Tags**：neuroimaging; scientific agents; skill distillation; scientific judgment

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.15831

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Paper title**：NIBench: benchmarking autonomous AI agents for execution, skill evolution and scientific judgment in neuroimaging

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：University of Southern California (Stevens Neuroimaging and Informatics Institute at the Keck School of Medicine; Viterbi School of Engineering)

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Partners**：Among the authors, the tenth, Junhan Zhao, is affiliated with the Department of Pediatrics at the University of Chicago, the Department of Biomedical Informatics at Harvard Medical School, and the Comprehensive Cancer Center at UChicago Medicine. The acknowledgements thank the contributors of the IXI dataset, the OpenNeuro datasets ds000114 and ds002898, and the UPENN-GBM collection, which was accessed through the National Cancer Institute Imaging Data Commons.

Sources: [1](https://arxiv.org/html/2611.15831) [2](https://arxiv.org/html/2611.15831v1) (accessed 2026-12-15)

**Authors**：Lujia Zhong, Yihao Xia, Jianwei Zhang, Shuo Huang, Xinyu Nie, Mingyang Xia, Zhiwei Deng, Jiaxin Yue, Xinkai Wang, Junhan Zhao, Yonggang Shi (11 authors)

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Funders**：US National Institutes of Health; the acknowledgements list grants R01EB022744, R01AG077578, R01AG064584, S10OD032285, U19AG078109 and P30AG066530. Evaluation data come from the Alzheimer's Disease Neuroimaging Initiative (ADNI) database

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Design goals

**Capabilities tested**：Whether autonomous agents can execute and reconstruct neuroimaging workflows on real data and tools, distil execution experience into reusable and transferable skills, and reach evidence-supported scientific conclusions from raw cohort data.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that prior work covers scientific question answering and tool-based automation but gives limited evidence on workflow reconstruction, acquisition of procedural expertise and evidence-based scientific judgment; in neuroimaging, plausible outputs can hide errors that change conclusions.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Construction

**Question sources**：Workflow tasks span seven tool ecosystems covering structural, diffusion and functional MRI, PET and multimodal analyses. The judgment component uses 36 claims from three published Alzheimer's disease studies (longitudinal cognitive change, tau-deposition trajectories and disease progression), analysed from unfiltered ADNI tables.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Review process**：Reference outputs for the workflow tasks are generated from recorded commands in fixed software environments, then checked against the graders and regenerated before the suite is frozen. Operations without reproducible references were removed or given tolerances. Experts reviewed the numerical results of a reference analysis, including sensitivity analyses, and labelled each scientific claim as supported, contradicted or undetermined with a justification that cites those numbers; the paper does not name the experts.

Sources: [1](https://arxiv.org/html/2611.15831) [2](https://arxiv.org/html/2611.15831v1) (accessed 2026-12-15)

**Quality control**：Each workflow task is evaluated with and without an analysis protocol. Inputs are checked for image and diffusion-gradient problems and for answer leakage.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Decontamination**：Leakage controls restrict distiller inputs and reject skills containing benchmark-specific identifiers or private artifacts. The paper notes that correct answers without analysis may reflect prior knowledge or inference from claim wording, and that this control does not establish memorization.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Data format

**Size**：56 workflow tasks (16 single-tool operations, 23 multistep pipelines, 5 group analyses, 12 tasks with problematic inputs such as corrupted images and zeroed diffusion-gradient vectors); 36 scientific claims

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Question types**：Multi-step interactive analysis tasks, skill distillation and transfer experiments, data-grounded claim judgment

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Modalities**：Neuroimaging data (MRI, PET), tables, text and code

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Difficulty**：The paper gives no overall difficulty rating or difficulty score. The paper analyzes tasks in four tiers, atomic, pipeline, group and adversarial, and the number of tasks is given in the size field. The paper cautions that group analysis refers to a different analytical scope, not a uniform rise in computational difficulty.

Sources: [1](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Public and hidden split**：Skill evolution distils skills from trajectories on 28 tasks and evaluates them on those tasks and on 28 held-out tasks, plus cross-model transfer.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Evaluation

**Metrics**：Workflow correctness (mean task score over 56 tasks, with partial credit); change in correctness on acquisition and held-out tasks after distillation; judgments on scientific claims

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Scoring**：Scored against per-task reference standards with partial credit; all models run in a shared agent framework.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Prompt settings**：The paper uses two conditions: when an analysis plan is supplied, agents receive procedural instructions that specify the tools, processing steps and parameter settings; when no plan is supplied, the objective, inputs and outputs stay the same and agents fall back on standard tool defaults for unspecified choices. Agents read a skill catalogue first and then choose which skills to open, and an ablation without the catalogue still provides the tools. Agents are instructed not to access the network. The paper does not include the prompt text.

Sources: [1](https://arxiv.org/html/2611.15831) [2](https://arxiv.org/html/2611.15831v1) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Comparability note**：The paper notes that all models were evaluated inside one shared agent framework, so their performance may change under other configurations. The workflow suite relies on fixed reference outputs, which can mark down scientifically defensible alternatives. Most comparisons come from a single run per condition. The scientific judgment part assesses only two models, its claims from three studies all come from one heavily studied cohort, and the reference conclusions rest on expert assessment.

Sources: [1](https://arxiv.org/html/2611.15831) [2](https://arxiv.org/html/2611.15831v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-11 18:44:56 UTC.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Saturation**：Near saturation when the protocol is supplied: Claude Opus 5.5 fully solves 55 of 56 tasks. Without the protocol the gap widens and the best open-weight score is 0.658.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Contamination and disputes**：The paper reports that agents reproduce their own numerical results yet sometimes reach conclusions inconsistent with expert answers, and access to data does not always improve judgment. Distilled skills did not uniformly beat the expert-written library.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Results snapshot**：All author-run, 19 models (11 closed-weight, 8 open-weight). Claude Opus 5.5 is highest in both conditions: 0.994 with the protocol and 0.949 without. With the protocol, closed-weight models range 0.935 to 0.994 and open-weight 0.497 to 0.845; without it, 0.810 to 0.949 and 0.125 to 0.658. Best open-weight scores: qwen3.5:122b-a10b (0.845, protocol given) and qwen3.5:27b (0.658, protocol withheld).

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Coverage note**：Figures come from the paper text and Figure 2; skill evolution covers five models only.

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

## Contact

**Public email**：Corresponding author Yonggang Shi: yshi@loni.usc.edu (as listed in the paper)

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/html/2611.15831) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.15831

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Checksum**：85cf28bdc41a7de20d76f88d52cd3b091b459c10a91f71b6bd7d9abe57b918c8

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**File size**：1424366

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.15831) [2](https://arxiv.org/pdf/2611.15831) (accessed 2026-11-16)

**Other documents**：Besides the PDF, the abstract page lists an HTML version at https://arxiv.org/html/2611.15831v1 and the TeX source at https://arxiv.org/src/2611.15831. The abstract page gives the DOI as https://doi.org/10.48550/arXiv.2611.15831 and lists no supplementary material or data files.

Sources: [1](https://arxiv.org/abs/2611.15831) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 20 fields from the official release pages.
