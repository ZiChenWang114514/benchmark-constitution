# EJBench

An engineering-judgement benchmark built from a conjugate heat-transfer design campaign for battery cold plates. It asks whether a model can predict behavior at new conditions from a few stored results and decide on a design, without running simulation software. The test split has 272 tasks, of which a fixed 228 enter the official score. Among ten frontier models, GPT-6 Astra leads with a macro score of 0.710; reinforcement learning raises Qwen3.5-9B from 0.071 to 0.106. Train, validation and test splits, the evaluation harness and a leaderboard are released on Hugging Face.

## Basic information

**Short name**：EJBench

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Full name**：EJBench: an Engineering Judgement Benchmark Built from a Conjugate Heat Transfer Design Campaign

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Version**：EJBench v0.1 (Hugging Face git tag v0.1); 272 test tasks, of which 228 are scored

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Paper version**：arXiv:2611.21707v1 (first submitted 2026-11-16); dataset release tag v0.1

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Release date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Section**：Physics

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Tags**：engineering judgement; conjugate heat transfer; battery thermal management; computational fluid dynamics

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license. The Hugging Face dataset is licensed CC BY-NC 4.0.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.21707

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Code**：https://huggingface.co/datasets/GradientDynamics/EJBench

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Dataset**：https://huggingface.co/datasets/GradientDynamics/EJBench

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Homepage**：https://huggingface.co/datasets/GradientDynamics/EJBench

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Paper title**：Bookkeeping Is Not Judgement: EJBench, an Engineering Judgement Benchmark Built from a Conjugate Heat Transfer Design Campaign

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：Gradient Dynamics, London, and AESC, London

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) [3](https://gradient-dynamics.com) (accessed 2026-12-15)

**Authors**：James Sadler, Rotimi Alabi, Kotub Uddin (3 authors; corresponding author James Sadler)

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Maintainer**：The dataset belongs to the Gradient Dynamics organization (Hugging Face namespace GradientDynamics). The dataset card lists that organization as author in the citation and names no individual maintainer. The organization page lists one team member, James Sadler.

Sources: [1](https://huggingface.co/datasets/GradientDynamics/EJBench) [2](https://huggingface.co/GradientDynamics) (accessed 2026-12-15)

**Funders**：The dataset documentation in the paper states that EJBench was created and funded by Gradient Dynamics

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Design goals

**Capabilities tested**：Whether a model can predict how a design behaves at new conditions from a few earlier results and decide on it, including matching unlabelled test results to operating points, choosing which stored runs to reveal before sign-off, and ranking new duties by peak cell temperature.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper argues that many engineering benchmarks come from textbooks or exams, or test whether an agent can operate simulation or CAD software, and that runnable is not the same as correct judgement. EJBench is software-agnostic and asks what an engineer would conclude without rerunning a simulation.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Construction

**Question sources**：Tasks come from a conjugate heat-transfer design campaign for battery cold plates. Every answer is taken from a converged simulation that passes mass, flow-rate and energy-balance checks, not from an LLM judge. Splits are by geometry: a design and all its operating points sit in one split.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Author background**：The paper gives no author biographies. James Sadler and Rotimi Alabi are affiliated with Gradient Dynamics in London, and Kotub Uddin with AESC in London. Section 3 says the ground-truth data came from the company's own design and simulation software.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://arxiv.org/html/2611.21707) (accessed 2026-12-15)

**Review process**：Generation gates require each task to be solvable by a reference method that uses only the prompt, to defeat quick shortcuts, and to stay balanced across outcomes and task families, and evidence tasks are checked at generation. A simulation must converge and pass mass, flow-rate and energy-balance checks, and runs that fail are excluded rather than repaired. An independent OpenFOAM comparison covers 25 cases, and no error exceeds its task tolerance, while shortcut audits use measured best-constant and random baselines. Splits are made by geometry, and a private set detects contamination. The paper does not mention review of questions by human experts.

Sources: [1](https://arxiv.org/html/2611.21707) (accessed 2026-12-15)

**Quality control**：A run becomes an answer only if it converges and passes mass, flow-rate and energy-balance checks. Test designs were unpublished before this release. The scored-task list and its SHA-256 hash ship with the release. Official scores include a 95% percentile bootstrap interval from 1,000 resamples.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Decontamination**：Splits are by geometry, and no design or run is shared across splits. Test designs were not published before this release. Train and validation use easier training formats from the appendix, so their scores do not measure benchmark performance.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Data format

**Size**：EJBench v0.1: 1,281 train tasks, 133 validation tasks and 272 test tasks. The official score uses a fixed 228 of the test tasks; the other 44, all campaign tasks, are released but not scored. Train and validation will be rebuilt as more simulations finish; test is frozen for this version.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Question types**：Three task families: matching unlabelled test results to operating points, choosing which stored runs to reveal before signing off a design, and ranking new duties by peak cell temperature

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Modalities**：Text prompts, stored run and design records, and simulation outputs as tables or images; multi-step tasks can retrieve hidden runs through a tool

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Difficulty**：The paper reports that the ten frontier models' macro scores range from 0.36 to 0.71, with GPT-6 Astra highest at 0.710, and that no model is close to the ceiling. Of the 228 scored tasks, 24 are solved by none of the ten models, and 21 are solved by all of them. Envelope tasks are the easiest family for every model. The dataset card says the difficulty field is not set in v0.1.

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-12-15)

**Public and hidden split**：The test split is the official frozen benchmark. Train and validation are for fine-tuning and come from designs outside the evaluation splits. A score over all 272 test tasks is not the official benchmark score.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Evaluation

**Metrics**：Macro score on the 228 scored test tasks (macro mean over three families), with family scores and 95% bootstrap intervals. Each task scores 1 only if every part of the answer is right, otherwise 0.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Scoring**：Binary per-task scoring with part-level records for error analysis. The headline is the macro mean over the three families. The evaluation harness and leaderboard are released with the dataset.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Prompt settings**：The system prompt begins with “You are an experienced thermal engineer.” (Appendix B). Single-turn tasks ask for a JSON object with specified fields, and the harness parses the last JSON object in the reply. Evidence tasks run a multi-turn loop with one JSON tool call per reply: get_run_result reveals stored runs up to three times, submit ends the answer, and at most eight turns are allowed. API models answer each task once at high reasoning effort, with a reply limit of 128,000 tokens (131,072 for DeepSeek V4.1 Flash and Muse Spark 1.3). Qwen3.5-9B is self-hosted with thinking on, temperature 0.6, top-p 0.95, top-k 20 and a 65,536-token limit, answers each task four times, and scores replies cut off at the limit as 0.

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-12-15)

**Official scripts**：https://huggingface.co/datasets/GradientDynamics/EJBench (release includes eval/ and leaderboard/)

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Comparability note**：Each run records its reasoning effort, whether thinking was on, and the task-set hash, so scores on different task sets are never mixed. The leaderboard uses a fixed set of 228 scored tasks, and a score over all 272 tasks is not the benchmark score; an entry must answer every scored task with the released harness and report its settings. Reasoning effort means different things for different providers, and the 95% intervals cover task choice rather than run-to-run variation. Train and validation use easier formats and are not comparable to test, and the Qwen rows are means of four runs.

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) [3](https://gradient-dynamics.com) (accessed 2026-12-15)

**Latest data version**：v0.1 (test frozen; train and validation may be rebuilt)

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Paper revisions**：Only arXiv v1 is available; the first submission date is 2026-11-16. The dataset card uses pretty_name “EJBench v0.1 cold plate” and git tag v0.1.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Saturation**：Not saturated. Ten frontier models span 0.36 to 0.71 in macro score, with GPT-6 Astra at 0.710. The paper states that models report almost the same confidence on tasks they get wrong as on tasks they get right.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Contamination and disputes**：Train and validation will be rebuilt and must not be mixed with the frozen test split. Scoring all 272 test tasks is not the official benchmark score. The dataset uses a non-commercial license.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Related benchmarks**：The paper calls v0.1 the first suite of the benchmark. The train and validation splits may be rebuilt as more simulations finish, and the dataset also provides a combined train_val.csv file for fine-tuning. The Qwen3.5-9B model post-trained with LoRA and reinforcement learning on the training split is a model, not a benchmark. A private held-out set built the same way is not released, and any new test draws would be published as new versions.

Sources: [1](https://arxiv.org/html/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Official board**：https://huggingface.co/datasets/GradientDynamics/EJBench

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Results snapshot**：All author-run. Ten frontier models range from 0.36 to 0.71; GPT-6 Astra leads at 0.710 with interval [0.651, 0.773]. Open-weight Qwen3.5-9B scores 0.071, rising to 0.106 on the held-out test split after LoRA and reinforcement learning. Per-task cost is reported from about $0.007 (GPT-6 Luna) to $0.73 (GPT-6 Astra).

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Coverage note**：Split sizes come from Table 1, scoring rules from Section 3.3, and model scores from the abstract and Table 3. Full per-model rows from Table 3 are not all copied into this snapshot.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Contact

**Public email**：james.sadler@gradient-dynamics.com、rotimi.alabi@gradient-dynamics.com、kotub.uddin@envision-energy.com

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Code discussion**：The dataset card links no GitHub repository or issue tracker, and the evaluation code ships in the dataset repository. Discussion takes place on the Discussions tab of the Hugging Face dataset page, which currently shows only a generic welcome placeholder with no EJBench threads.

Sources: [1](https://huggingface.co/datasets/GradientDynamics/EJBench) [2](https://huggingface.co/datasets/GradientDynamics/EJBench/discussions) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) [3](https://huggingface.co/GradientDynamics) [4](https://gradient-dynamics.com) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://huggingface.co/datasets/GradientDynamics/EJBench) [2](https://huggingface.co/GradientDynamics) [3](https://gradient-dynamics.com) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.21707

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Checksum**：472a39bcab2df492a3f15687282fb4c90d1ca4c5e3fb024414ce25a23f0abcbf

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**File size**：3088285

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

**Other documents**：The dataset release includes train.csv, test.csv, train_val.csv, metadata/test_freeze.json, leaderboard files and evaluation code.

Sources: [1](https://arxiv.org/abs/2611.21707) [2](https://huggingface.co/datasets/GradientDynamics/EJBench) (accessed 2026-11-19)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 11 fields from the official release pages.
