# AgentReconArena

Evaluates vision-language agents that produce structured 3D scenes on real ScanNet++ captures. Scores cover geometry, object matching, layout, visual fidelity, and physical stability, with human and model studies alongside.

## Basic information

**Short name**：AgentReconArena

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Full name**：AgentReconArena: benchmarking vision-language agents on structured 3D reconstruction

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Version**：arXiv:2612.15179v1

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Paper version**：arXiv:2612.15179v1（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Tags**：structured 3D reconstruction; ScanNet++; editable objects

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.15179

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Code**：Not disclosed

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Dataset**：The data is hosted on Hugging Face at https://huggingface.co/datasets/lihcxr/AgentReconArena. Access requires accepting the terms of use first.

Sources: [1](https://huggingface.co/datasets/lihcxr/AgentReconArena) [2](https://agentreconarena.github.io/paper/) (accessed 2026-12-15)

**Homepage**：The project page is https://agentreconarena.github.io/ , and it links to the paper page at agentreconarena.github.io/paper/.

Sources: [1](https://agentreconarena.github.io/) [2](https://agentreconarena.github.io/paper/) (accessed 2026-12-15)

**Paper title**：AgentReconArena: Benchmarking VLM Agents on 3D Reconstruction

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) (accessed 2026-12-15)

**Partners**：The paper does not list partner institutions separately. The author affiliations are Technical University of Munich, AUDI AG and University of Virginia.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Authors**：Six authors in total: Haoxuan Li (Technical University of Munich), Ziya Erkoç (Technical University of Munich), Sebastian Schwarz (AUDI AG), Lei Li (University of Virginia), Angela Dai (Technical University of Munich) and Matthias Nießner (Technical University of Munich).

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/submit/) [3](https://huggingface.co/datasets/lihcxr/AgentReconArena) (accessed 2026-12-15)

**Funders**：The work was funded by AUDI AG. It was also supported by ERC Starting Grant SpatialSem (101076253) and ERC Consolidator Grant Gen3D (101171131).

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Produce structured scenes of separate, editable objects rather than a point cloud or radiance field. Scores cover geometry, object matching, layout, visual fidelity, and physical stability

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper targets agentic structured 3D reconstruction rather than scoring only point clouds or radiance fields

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

## Construction

**Question sources**：Real ScanNet++ captures

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Review process**：Segmentation masks are first generated as CropFormer candidates and matched to 3D instances, then checked and edited by human annotators in a web viewer. Physical roles are proposed by a vision-language model and then reviewed by annotators.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Quality control**：The paper tests metric sensitivity with controlled edits (move, hide, distort) (Appendix A.2.2). Spearman correlations between metric scores and pairwise Elo are 0.96 for the overall score with human judgments and 0.97 with vision-language-model judgments, and 0.97 to 1.00 for the sub-scores (Table A.3). Agreement of the overall score with human judgments is 83.4%, and with vision-language-model judgments 91.4% (Table A.4). The human study had 32 participants and 715 comparisons; the vision-language-model study used GPT-6 Astra and Claude Opus 5.5, with 8,400 comparisons.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Decontamination**：The paper does not describe decontamination steps or checks for training-data leakage. The dataset page requires accepting the terms of use before access and states that the data is not used to train or tune methods.

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (accessed 2026-12-15)

## Data format

**Size**：There are 20 real ScanNet++ scenes, five in each of four categories: single-room simple, single-room complex, multi-room simple and multi-room complex. Eight of these scenes (two per category) are used for the harness study. Eight synthetic Physicl scenes serve as validation. Real scenes average 117 objects (range 29 to 179).

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (accessed 2026-12-15)

**Question types**：A single task: reconstruct a real indoor scene from posed photos as an editable Blender (.blend) file. The deliverable must include room structure, named objects with grouped parts, and materials and lights.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Modalities**：Real indoor scans and structured 3D scenes

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Languages**：The paper does not state a language for the benchmark. The agent task prompt is in English (Figure A.4).

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Difficulty**：The paper states that the real scenes are clearly more challenging than the synthetic ones (Appendix A.1.3). Complex scenes contain many small, cluttered objects. Real scenes average 117 objects, against 75 for the synthetic scenes.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Public and hidden split**：The dataset card describes scene_01 to scene_20 as the hidden test split of the arena, and access requires accepting the terms of use. The paper also says an arena for private scenes that accepts competition submissions will be released. The project page marks the arena as “coming soon,” and the submission guide marks submission as “coming soon.”

Sources: [1](https://huggingface.co/datasets/lihcxr/AgentReconArena) [2](https://arxiv.org/html/2612.15179v1) [3](https://agentreconarena.github.io/paper/) [4](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

## Evaluation

**Metrics**：The benchmark has five metrics: geometry, object matching, layout, visual fidelity and physical stability, and the overall score is their equal-weight mean. The paper complements the perceptual metrics with pairwise comparisons by human and vision-language-model judges, aggregated with Bradley–Terry Elo. The submission guide says tokens, price and time are computed from the run log.

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/html/2612.15179v1) [3](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Scoring**：The overall score is the equal-weight mean of the five sub-scores. The geometry score is the F-score at a 5 cm threshold (harmonic mean of precision and recall), computed on points sampled at 10⁴ per square metre and restricted to the observable region. In object matching, a part is assigned to an object when its match score ρ is at least 0.4, and scores are normalized with κ = 7; layout and visual fidelity use cosine similarity of DINOv3 ViT-L/16 features on a 28×42 patch grid and on the class token, respectively, with negative values set to zero. Physical stability simulates each object alone in MuJoCo for 10 seconds, counts an object as stable if its centroid moves less than 5 cm, and takes the stable fraction, which is 0 when no object is matched.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Prompt settings**：The default harness is one agent with the task prompt, a shell and Blender. The runtime uses Codex CLI 0.154.0, Blender 5.2.2 and Blender MCP 1.8.3 reduced to five tools, with a 272k-token context window that compacts at 245k tokens. Each configuration runs once per scene until the agent delivers its scene, with no time or token limit. Closed models are tested at several thinking levels, and open-weight models at their highest level.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Official scripts**：The official evaluation code is not yet public, and the project page marks the code repository as “coming soon.” The Hugging Face dataset includes make_workspace.py, convert_log.py and requirements.txt. make_workspace.py builds an agent workspace containing start.blend, and convert_log.py converts Codex CLI and Claude Code logs into the log.jsonl submission format and checks the log. The dataset card’s file list includes no scoring script.

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) [3](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Comparability note**：Non-agentic Gaussian outputs have neither object instances nor rigid bodies, so object matching, physical stability and the overall score are undefined for them (Appendix A.3.4). Physical stability is computed only over matched objects, so object matching strongly affects it (Appendix A.2.3). For a single run, the standard deviation is largest for geometry and physical stability (Appendix A.4.2).

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.15179v1

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Contamination and disputes**：The paper does not discuss data contamination. Its limitations section states that the benchmark does not yet annotate or score articulation, deformation, materials and lighting for real scenes.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

**Related benchmarks**：The paper lists no derivative benchmarks. It says the authors plan to extend the benchmark with real-scene articulation, deformation, materials and lighting.

Sources: [1](https://arxiv.org/html/2612.15179v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) (accessed 2026-12-15)

**Results snapshot**：The paper says scoring covers five complementary aspects and adds human and vision-language studies. Model scores were not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Coverage note**：The score table was not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) [3](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

**Privacy policy**：No separate privacy policy is given in the paper or the project pages. The submission guide states that logs are used for nothing other than evaluation, and the dataset card states that people in the photos are blurred, metadata is removed, and the ScanNet++ Terms of Use also apply.

Sources: [1](https://agentreconarena.github.io/submit/) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.15179

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Checksum**：a628495c159d86b6663cbc56bbd59bf5874186e13437321b89c6956fea5c348c

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**File size**：29792276

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (accessed 2026-12-11)

**Other documents**：The project page links to a video at youtu.be/Q_nzKeIPUIc, and the submission guide is at agentreconarena.github.io/submit/. The paper is also available as HTML at arxiv.org/html/2612.15179v1, as TeX source at arxiv.org/src/2612.15179, and with DOI 10.48550/arXiv.2612.15179.

Sources: [1](https://arxiv.org/abs/2612.15179) [2](https://agentreconarena.github.io/paper/) [3](https://agentreconarena.github.io/submit/) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-15: Filled 32 fields from the official release pages.
