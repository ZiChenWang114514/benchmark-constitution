# Humanity's First Exam

Google DeepMind tests model reliability with simple everyday questions; a question counts as solved only if all of its variants are answered correctly.

## Basic information

**Short name**：Humanity's First Exam

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Full name**：Humanity's First Exam (HFE)

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Paper version**：The arXiv paper is at version v1, the only version, submitted on 29 November 2026.

Sources: [1](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

**Release date**：2026-11-24

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Section**：Multimodal

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Tags**：Multimodal; Reasoning; Reliability

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**License**：The paper is released under CC BY 4.0. The paper states that the public subset on Kaggle is also released under CC BY 4.0.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Paper or report**：arXiv paper page at https://arxiv.org/abs/2611.39374 , with DOI 10.48550/arXiv.2611.39374.

Sources: [1](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Dataset**：The public subset is on Kaggle at https://www.kaggle.com/datasets/deepmind/hfe-public . The other 432 prompts are kept as a private holdout and are not released.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://www.kaggle.com/datasets/deepmind/hfe-public) (accessed 2026-12-16)

**Homepage**：https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Paper title**：Humanity's First Exam: Measuring the Reliability Floor of LLMs

Sources: [1](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：Google DeepMind

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Partners**：Kaggle hosts the public leaderboard and the public subset, and the paper's acknowledgments thank Kaggle for supporting community task submissions.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Authors**：Nine authors in total: Oran Kelly, Anastasios Kementsietsidis, Chrysovalantis Anastasiou, Alex Yakubovich, Beat Weichsler, Natalie Ha, Ryan Burnell, Samuel Albanie, and Orhan Firat. According to the paper header, Oran Kelly, Anastasios Kementsietsidis, Chrysovalantis Anastasiou, Ryan Burnell, Samuel Albanie, and Orhan Firat are at Google DeepMind, Alex Yakubovich and Natalie Ha are at Google Cloud, and Beat Weichsler is at Google Research.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Maintainer**：The paper's authors are at Google DeepMind, and the blog announcement is also published under Google DeepMind. The public leaderboard and dataset are hosted on Kaggle. Neither the paper nor the blog names a separate maintainer.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：HFE tests whether frontier models can consistently solve elementary tasks that most humans can complete, meaning whether they get every variant of a task right every time. The paper groups its 20 foundational subcategories into four macro categories: Math and Algorithmic with 40 families, Reasoning and Language with 18 families, Spatial and Positional with 27 families, and Vision with 51 families.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper argues that evaluations reporting only peak capability hide reliability problems. It shows that the top five models reach 96% to 98% on pass@1, while their average family pass^4, which requires every rollout across a family's four prompts to be correct, is only 85.8%, and it therefore argues that evaluations should measure reliability and not just peak capability.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

## Construction

**Question sources**：The taxonomy started from posts widely shared on X and Reddit after frontier model releases. The exploratory pilot set has 500 prompts drawn from social media, public lists of model failures, and elementary-level reasoning exams. The blog also mentions a three-week Kaggle competition running through 15 December, and invites the community to submit everyday questions that current models still get wrong.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Author background**：The paper says the authors wrote new seed prompts for each subcategory, and it does not describe each author's professional background. The blog post is by Oran Kelly, a Research Scientist at Google DeepMind.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Review process**：Each seed must test a single sub-ability and cause at least one failure in a five-model calibration panel (Gemini 3.1 Flash-Lite, Gemini 3.1 Pro, Claude Opus 4.7, Claude Sonnet 4.6, and GPT-5.5), and it receives three binary tags for simplicity, relatability, and shock value. A variant is kept only if it causes at least one failure in a seven-model panel, which the paper says adds Gemini 3.5 Flash and Claude Opus 4.8 to the initial five-model panel. In human review, at least three of four raters must solve each seed, and no rater may be an author of the task or have reviewed it before.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Quality control**：The quality audit removed families with ambiguous prompts, autorater problems, or variants that do not faithfully match their seed, leaving 136 families, and the step-by-step counts are in Table 2 of the paper. Single-rater accuracy across the 544 prompts is 90.8 percent (494 answered correctly). The acknowledgments say Gemini was used for coding, dataset auditing, data analysis, and drafting and editing.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Decontamination**：The paper describes the seed prompts as new and unleaked, and says that releasing a public subset helps mitigate benchmark contamination. It does not describe any overlap check against training data.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

## Data format

**Size**：There are 544 prompts in 136 families of four, each made of one seed and three variants. The public subset has 112 prompts from 28 complete families, and the private holdout has 432 prompts from 108 families. The paper draws 6 rollouts per prompt, giving 3,264 rollouts per model.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Question types**：The prompts are organized into 20 subcategories: Algorithmic and Symbolic Execution; Causal and Counterfactual Reasoning; Commonsense and Physical Reasoning; Constraint Satisfaction; General Arithmetic and Calculation; Generalization and Pattern Recognition; Logical Deduction; Mathematical and Quantitative Reasoning; Positional Tracking; Sequence Manipulation; Sorting and Ordering; Spatial and Topological Reasoning; Negative Fact Verification; Pragmatic Reasoning; Color Identification; Object Counting; Text and Symbol Recognition; Arrows, Pointers, or Indicators; Graph and Chart Understanding; and Spatial Reasoning. Each prompt is judged either correct or incorrect.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Modalities**：Prompts are either text only or text with an image. 316 prompts (79 families) include an image, and 228 prompts (57 families) are text only. The paper says most images were generated with Gemini and that image generation tasks were not included.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Difficulty**：Difficulty is defined by human solvability: the prompts are elementary tasks that most people can complete. Across the 544 prompts, single-rater accuracy is 90.8%, and the median per-rater solve time is 1.0 minute on both the Vision and the Spatial and Positional seeds. The blog calls the prompts elementary and gives no difficulty ratings.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Public and hidden split**：The public subset is stratified by difficulty within each subcategory and takes about 20 percent of the seed prompts with the highest discriminability (28 seeds in total) together with their variants, giving 112 prompts from 28 complete families, released on Kaggle under CC BY 4.0. The remaining 432 prompts from 108 families form a private holdout that is not released. The paper fits a two-parameter logistic item response model to 84,864 outcomes (544 prompts times 26 configurations times 6 rollouts) and reports a Spearman rank correlation of 0.97 between the public subset and the full set.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://www.kaggle.com/datasets/deepmind/hfe-public) (accessed 2026-12-16)

## Evaluation

**Metrics**：The primary floor metric is family pass^4, the probability that all 16 rollouts in a family (4 per prompt across its 4 prompts) are correct. The main metric is the Family Reliability Gap, which is family pass@4 minus family pass^4 and measures how often a model that can solve a family fails to solve it reliably. The paper also defines pass@k as the probability that at least one of k draws is correct and pass^k as the probability that all k draws are correct, with 6 rollouts per prompt.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Scoring**：Grading uses Gemini 3.1 Pro as a deterministic autorater at temperature 0, which returns a binary Yes or No verdict. Reasoning traces and control tokens are removed before grading, and empty outputs score 0. Failed generations also score 0, and refusals count as failures in the paper's primary score.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Prompt settings**：Models are evaluated zero-shot in a single turn, with no system prompt and no external tools. Images are passed as raw, uncropped bytes. Each prompt gets 6 rollouts, decoding parameters such as temperature and top-p use each provider's default values, and reasoning effort levels are listed in Table 4 and Table A1 of the paper.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Official scripts**：The paper releases the prompt data and the leaderboard, but it does not say where evaluation code or grading scripts are released, and the blog lists no separate code repository. The appendix gives the verbatim grading prompt template used by the autorater.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Comparability note**：The autorater, Gemini 3.1 Pro, is also one of the evaluated models, and the paper acknowledges the risk of same-provider bias. The limitations section says that seeds and variants were adversarially filtered to elicit at least one failure. Models were run at different reasoning-effort levels, so cross-model comparisons should check the settings the paper reports.

Sources: [1](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Paper revisions**：The arXiv listing has only one version, v1, with no revisions.

Sources: [1](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

**Saturation**：Single-attempt scores are near the ceiling: the top five models reach 96% to 98% on pass@1 and 100% on family pass@4. On the stricter family pass^4, the top five average 85.8%, with a range from 80.5% to 92.4%. The paper says visual perception errors make up 73% of wrong answers (72% under a second judge), and that extra test-time reasoning helps less on vision than on text and symbolic tasks.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Contamination and disputes**：The paper reports no contamination test results against training data. The third-party board BenchLM gives different values from the paper's main table, for example 90.7% for GPT-6.2 Astra on BenchLM against 92.4% in the paper, and its page says the two rank closely but do not match.

Sources: [1](https://benchlm.ai/benchmarks/humanitys-first-exam) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Official board**：The official leaderboard is hosted on Kaggle at https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard .

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) [3](https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard) (accessed 2026-12-16)

**Third-party board**：The third-party board is BenchLM at https://benchlm.ai/benchmarks/humanitys-first-exam . The page lists family pass^4 scores with 95% intervals for 16 models, and notes that these values are for display only and do not enter its overall rankings.

Sources: [1](https://benchlm.ai/benchmarks/humanitys-first-exam) (accessed 2026-12-16)

**Results snapshot**：The paper's main table, which uses each model's highest reasoning-effort setting, gives family pass^4 for 18 models. The top three are GPT-6.2 Astra at 92.4%, GPT-6.2 Sol at 86.9%, and Gemini 4 Neon at 85.8%, and the lowest is Gemini 3.5 Flash-Lite at 18.6%. The Family Reliability Gap reported across these 18 models ranges from 7.6 to 80.1 points.

Sources: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Coverage note**：The paper's main table covers 18 models, and appendix Table A1 lists more models, including reference models and different reasoning-effort configurations. The third-party board BenchLM covers 16 models.

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://benchlm.ai/benchmarks/humanitys-first-exam) (accessed 2026-12-16)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) (accessed 2026-12-16)

## Original files

**Paper PDF**：arXiv PDF：https://arxiv.org/pdf/2611.39374

Sources: [1](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (accessed 2026-12-16)

**Other documents**：The blog post also links a PDF labeled as a technical report at https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf . The arXiv page also provides an HTML version, the TeX source, and a DOI.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/abs/2611.39374) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 44 fields from the official release pages.
