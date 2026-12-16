# DiagTrace

An interactive clinical decision benchmark built from PubMed Central case reports, with 510 cases across eight specialties and 225 used in the main evaluation. Given the final diagnosis, a model must request information from a source-grounded report agent under a fixed turn budget to reconstruct the documented diagnostic trajectory. Among four evaluated models, Claude Haiku 4.5 attains event-level recall of 0.665 and pairwise order accuracy of 0.690. Data and interaction traces are released on GitHub.

## Basic information

**Short name**：DiagTrace

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Full name**：DiagTrace: An Interactive Benchmark for Clinical Decision Making

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Version**：arXiv:2611.22009v1; 510 cases, with 225 in the main evaluation

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Paper version**：arXiv:2611.22009v1 (first submitted 2026-11-16)

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Release date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Section**：Biology and medicine

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Tags**：clinical decision making; interactive information seeking; diagnostic trajectories; case reports

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the Creative Commons Attribution 4.0 International license. The official data repository’s license is recorded as Other in repository metadata; the repository files are authoritative for the exact terms.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.22009

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Code**：https://github.com/Fanncg1229/DiagTrace-code

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Dataset**：https://github.com/Fanncg1229/Diagtrace

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://api.github.com/repos/Fanncg1229/Diagtrace) [3](https://github.com/Fanncg1229/Diagtrace) [4](https://github.com/Fanncg1229/DiagTrace-code) (accessed 2026-12-15)

**Paper title**：DiagTrace: An Interactive Benchmark for Clinical Decision Making

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：Weill Cornell Medicine, Cornell University, and Columbia University

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Partners**：The paper lists no partner institutions beyond the author affiliations. The acknowledgments mention only two people who helped with manual validation and funding from the US National Institutes of Health (NIH).

Sources: [1](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

**Authors**：Yufan Wang, Rui Yang, Yi Lin, Chunhua Weng, Yifan Peng (5 authors)

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Maintainer**：The owner of both the data repository and the code repository is the GitHub account Fanncg1229. The READMEs of both repositories and DATA_CARD.md list no maintainer or contact person.

Sources: [1](https://github.com/Fanncg1229/Diagtrace) [2](https://github.com/Fanncg1229/DiagTrace-code) [3](https://github.com/Fanncg1229/Diagtrace/blob/main/DATA_CARD.md) (accessed 2026-12-15)

**Funders**：Supported in part by the US National Institutes of Health under grants R01LM014306, R01LM014573 and UG3TR005954

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Design goals

**Capabilities tested**：Given the correct diagnosis, whether a model can actively request information over multiple turns and reconstruct a source-consistent diagnostic trajectory, rather than predicting a diagnosis from a fully observed static case.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper notes that medical question-answering and diagnostic-reasoning evaluations typically provide all patient information up front and focus on final diagnosis or dialogue quality, leaving incremental evidence acquisition under-evaluated.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Construction

**Question sources**：Each instance is built from a PubMed Central case report and includes an initial presentation, a source-ordered event bank, a clinical course and diagnostic references. The full set has 510 cases across eight specialties; event banks contain 11.59 source events on average.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Author background**：The paper does not describe the professional background of the people who built or annotated the questions. The acknowledgments name Ranxuan Li and Bicheng Chen as colleagues at Weill Cornell Medicine who helped with manual validation of the benchmark.

Sources: [1](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

**Review process**：Review combines an LLM audit with manual checking. In the LLM audit, GPT-4.1 mini took part in construction and quality auditing, and Gemini 2.5 Flash independently repeated the quality audit on 100 sampled cases. GPT-4.1 mini scored 0.982 for finding recall, 0.999 for event faithfulness and 0.988 for reasoning support, and Gemini 2.5 Flash scored 0.955, 0.997 and 0.992 respectively. The two audits agreed on 97.61% of event labels (1,143 of 1,171) and 98.30% of reasoning labels (520 of 529). For the manual part, two independent annotators checked 52 events. The paper was accepted to Findings of EACL 2027, and the acknowledgments thank the anonymous reviewers and the area chair for their feedback.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

**Quality control**：Source events must be grounded in the report text, with leakage controls. Two annotators reviewed 52 unique extracted events; the paper reports agreement on 48 labels (92.3%), Cohen’s κ of 0.874 and weighted κ of 0.925. On 20 events overlapping a GPT-4.1 mini audit, judgments agreed on 18/20 and 20/20 events.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Decontamination**：Diagnosis-revealing content is marked for protected handling. Interactive experiments use separately matched and full-scale interaction episodes. Because the clinician agent is given the final diagnosis, scores measure trajectory reconstruction rather than autonomous diagnosis.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Data format

**Size**：510 cases across eight specialties; the main experiment evaluates four models on 225 cases. A 16-case specialty-stratified fixed-checklist evaluation is also reported. Event banks average 11.59 source events.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Question types**：Multi-turn interactive information requests and diagnostic-trajectory reconstruction under a fixed turn budget

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Modalities**：Textual clinical findings from case reports; a substantial fraction of events are linked to article figures or captions

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Languages**：English (source case reports and benchmark resources)

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

**Public and hidden split**：The paper does not describe a hidden test set. Public data and interaction traces are in the GitHub repository, with camera-ready artifacts under camera_ready_release/.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Evaluation

**Metrics**：Clinical-course alignment (including LCS recall and pairwise order accuracy), interaction quality, turn efficiency and availability, and event-level recall.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Scoring**：The model’s request trajectory is compared with a source-derived reference. The appendix provides deterministic metrics and reproduction instructions.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Prompt settings**：Appendix A.6 gives the implementation details: each case is run once with no sampling of multiple trajectories, and the interaction budget is at most 15 clinician-agent turns. For Claude Haiku 4.5, Gemini 2.5 Flash and Kimi K2.5, temperature is set to 0 and maximum output to 4,096 tokens, while top-p, seed and reasoning effort stay at provider defaults. GPT-4.1 mini is called through Azure OpenAI in JSON mode, and the paper does not specify its decoding parameters. All API requests time out after 600 seconds, and transient connection and timeout failures are retried with the same prompts and configuration. Appendix A.8 gives the prompts for construction, auditing, the clinician agent, the report agent and the FVCU judge.

Sources: [1](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

**Official scripts**：https://github.com/Fanncg1229/DiagTrace-code

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Comparability note**：The models completed different numbers of cases: 502 for GPT-4.1 mini, 498 for Claude Haiku 4.5, 502 for Gemini 2.5 Flash and 225 for Kimi K2.5, so the main table compares only the 225-case subset that all four completed. The paper reports that absolute changes in the five principal metrics on the full case sets are at most 0.037, but notes that the full-case estimates are not strictly paired and that stability does not establish the subset is representative. GPT-4.1 mini also served as the report agent, and the paper does not say which report agent the other runs used. The 16-case checklist comparison is described as exploratory. Some summary and trajectory metrics in the original submission files are pre-correction values, so the camera-ready release should be used.

Sources: [1](https://arxiv.org/html/2611.22009v1) [2](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://api.github.com/repos/Fanncg1229/Diagtrace) [3](https://github.com/Fanncg1229/Diagtrace) [4](https://github.com/Fanncg1229/DiagTrace-code) (accessed 2026-12-15)

**Latest data version**：The authoritative data is the camera_ready_release/ directory, which supersedes the original submission-stage files, kept only for provenance. DATA_CARD.md does not state a version number or release history.

Sources: [1](https://github.com/Fanncg1229/Diagtrace) [2](https://github.com/Fanncg1229/Diagtrace/blob/main/DATA_CARD.md) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; the first submission date is 2026-11-16. The abs page states that the paper was accepted to Findings of EACL 2027.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Saturation**：Not saturated. The four models show trade-offs in coverage, ordering and turn use. Claude Haiku 4.5 has the highest event-level recall (0.665) and pairwise order accuracy (0.690).

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Contamination and disputes**：Source order follows the published article narrative rather than an adjudicated clinical timeline, and human auditing found article-order discrepancies that may affect order-sensitive metrics. Case reports are selective summaries. Construction and auditing rely in part on LLMs and may leave residual errors. The benchmark is for research evaluation only, not clinical decision support.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Related benchmarks**：Not disclosed

Sources: [1](https://github.com/Fanncg1229/Diagtrace/blob/main/DATA_CARD.md) [2](https://github.com/Fanncg1229/Diagtrace) [3](https://arxiv.org/html/2611.22009v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Official board**：Not disclosed

Sources: [1](https://github.com/Fanncg1229/Diagtrace) [2](https://arxiv.org/abs/2611.22009) [3](https://github.com/Fanncg1229/DiagTrace-code) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Results snapshot**：All author-run on four models: GPT-4.1 mini, Claude Haiku 4.5, Gemini 2.5 Flash and Kimi K2.5. Pairwise order accuracy is 0.646, 0.690, 0.654 and 0.601, respectively. Event-level recall is highest for Claude Haiku 4.5 (0.665), then Kimi K2.5 (0.661), Gemini 2.5 Flash (0.655) and GPT-4.1 mini (0.577). The paper reports that principal metrics changed by at most 0.037 in sensitivity analyses.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Coverage note**：Scale and protocol come from the abstract and methods; main results come from Tables 3–4 and the conclusion. Two-column layout can interleave appendix numbers, so quoted figures follow explicit prose statements.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.22009v1) [2](https://github.com/Fanncg1229/Diagtrace) [3](https://github.com/Fanncg1229/DiagTrace-code) [4](https://github.com/Fanncg1229/Diagtrace/blob/main/DATA_CARD.md) (accessed 2026-12-15)

**Code discussion**：Data repository issues: https://github.com/Fanncg1229/Diagtrace/issues. Code repository issues: https://github.com/Fanncg1229/DiagTrace-code/issues. Open issue counts recorded on 2026-11-19 were 0 for both.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/Fanncg1229/Diagtrace) [2](https://github.com/Fanncg1229/DiagTrace-code) [3](https://arxiv.org/abs/2611.22009) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/Fanncg1229/Diagtrace/blob/main/DATA_CARD.md) [2](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.22009

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Checksum**：e71d71c8356a9b7b588737e74397b3f22f65f07409627b6613ed36e1bb6fe943

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**File size**：421975

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

**Other documents**：Appendix A.7 states that the camera-ready release includes canonical event banks, matched and full-scale interaction episodes, evaluation manifests and fixed-checklist artifacts.

Sources: [1](https://arxiv.org/abs/2611.22009) [2](https://arxiv.org/pdf/2611.22009) [3](https://github.com/Fanncg1229/Diagtrace) (accessed 2026-11-19)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 14 fields from the official release pages.
