# LifeVal

OpenAI's everyday-tasks benchmark, which measures whether models can actually get real-life errands done rather than only know the answers.

## Basic information

**Short name**：LifeVal

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Full name**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://openai.com/index/lifeval) [3](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Paper version**：The paper has a single arXiv version, v1, submitted on 4 November 2026.

Sources: [1](https://arxiv.org/abs/2611.06687) (accessed 2026-12-16)

**Release date**：2026-11-02

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Section**：Agent

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Tags**：Agent; Everyday tasks

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**License**：The paper is listed on arXiv under CC BY 4.0. The paper gives no license statement for the task data, scoring rubrics or leaderboard data.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Paper or report**：The paper is an arXiv preprint. Its abstract page is https://arxiv.org/abs/2611.06687 and its HTML full text is https://arxiv.org/html/2611.06687v1. The Read the paper link on the OpenAI page points to the abstract page.

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/abs/2611.06687) [3](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Code**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) [3](https://github.com/openai/lifeval) (accessed 2026-12-16)

**Dataset**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) [3](https://huggingface.co/datasets/openai/lifeval) (accessed 2026-12-16)

**Homepage**：https://openai.com/index/lifeval

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Paper title**：LifeVal: Evaluating AI Model Performance on Personalized Agentic Consumer Tasks

Sources: [1](https://arxiv.org/abs/2611.06687) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：OpenAI

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Authors**：The paper has 10 authors: Jenny Yang, Elizabeth Proehl, Anjan Bharadwaj, Emily Fan, Charlotte Cole, James Kim, Noam Brown, Phoebe Thacker, Amelia Glaese and Tejal Patwardhan. All of them are listed with OpenAI as their affiliation.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Maintainer**：The paper and the OpenAI page are both published under OpenAI, and all paper authors are affiliated with OpenAI. Neither the paper nor the page names a separate maintainer.

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark tests whether models can complete personalized, agentic everyday consumer tasks. These tasks can involve web browsing, computer use, file handling and account actions, and they depend on the user's chat history, memories, reference files and personal context. The OpenAI page says the evaluation has been used over the past year to track and drive progress on everyday tasks.

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/abs/2611.06687) [3](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper argues that usage data cannot show newer capabilities that users have not yet adopted, or tasks that users never think to request. It contrasts personalization evaluations such as PrefEval and Persona2Web, which rely on synthetic long conversations or synthetic user profiles. It notes that PersonalWAB combines real shopping histories with generated user profiles.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

## Construction

**Question sources**：The activity categories come from two time-use studies: the American Time Use Survey (2024, sample of 7,700) and the Multinational Time Use Study (2020, sample of 8,782). The willingness-to-pay survey was completed by 3,837 respondents, and 1,826 were retained after screening, while the OpenAI page gives 3,995 respondents, which does not match the paper. Expert writers based the tasks on real ChatGPT conversations, memories, reference files and personal context, and personal information was replaced with synthetic data.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) [3](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Author background**：Task writers are experts who must meet an experience threshold. This includes personally completing the task several times and following the results in real life for more than a year. Writers came from existing generalist pools, with targeted outreach for niche categories. The paper does not describe the writers' professional backgrounds.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Review process**：Each task went through at least three rounds of human review: peer review, lead review and final sign-off. The authors personally reviewed every proposed task and ran live training sessions and office hours. Lead reviewers checked whether each task was difficult enough for the evaluation.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Quality control**：Besides human review, the benchmark uses model-assisted quality control. One model attempts each task, and another model groups the failures and proposes fixes, which humans must approve. The grader was also checked against people: 17 trainers graded one GPT-5.5 rollout for each of 30 tasks. The mean human grade was 83.61%, the mean GPT-5.6 grade was 84.20%, and the Pearson correlation between the two was 0.864.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

## Data format

**Size**：Section 4 says 169 tasks were created and used to evaluate five models: GPT-5.2, GPT-5.4, GPT-5.5, GPT-5.6 and GPT-6 Astra. Appendix A.2 sets a collection target of 702 tasks, which the paper says represents more than 1.7 trillion US dollars in annual willingness to pay for US consumers. Tasks are spread across 148 activity categories, with each category's share of the target of 800 tasks rounded down. The paper gives no per-category counts and does not explain how the 169 and 702 figures relate.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Question types**：Each item is a multi-step, personalized agentic task with its own rubric, run in reinforcement learning environments. The tasks involve browsing, computer use, files, account actions and connectors. The OpenAI page gives examples such as enrolling a child in kindergarten after a move and arranging volunteers before a flood. The paper does not sort the tasks into formal question types.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) [3](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Modalities**：The paper does not describe the tasks by modality. The OpenAI page refers to browser use, computer use and connector tasks.

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Languages**：The paper does not state the language of the tasks. The willingness-to-pay survey was conducted in English and centered on the United States.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Difficulty**：The paper defines no difficulty tiers and gives no counts by difficulty. The only difficulty check is the lead review, which asks whether a task is hard enough. The OpenAI page says the latest models score very highly on many tasks.

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

## Evaluation

**Metrics**：The main metric is the mean reward for each model setting, which averages the rubric-based reward across samples. The failure rate is the average of one minus reward. The 95 percent confidence intervals come from bootstrap resampling of the automated grader scores. The personalization ablations in Appendix B report win rates, and the paper does not define how they are computed.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Scoring**：Two automated graders are used, and both are based on GPT-5.6. The main grader scores each rubric item independently, using only the supplied evidence. If hacking is detected, meaning the model accessed internal RLE APIs, the sample receives a score of 0. The main grader is GPT-5.6 Sol with xhigh reasoning.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Prompt settings**：Each rollout has an 8-hour timeout. The paper compares models under different reasoning effort settings, but the text does not list the levels. The full prompts are not published.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) [3](https://github.com/openai/lifeval) (accessed 2026-12-16)

**Comparability note**：The paper lists several limitations. ATUS data ends in 2021, so newer tasks may be missing. The willingness-to-pay survey is US centered and was conducted in English. Its willingness-to-pay figures are self-reported and serve only as a proxy. Web caches can change across runs, which can affect scores on browsing-dependent tasks. The paper includes no statement about releasing data or code.

Sources: [1](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://openai.com/index/lifeval) [3](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Paper revisions**：As of the 16 December 2026 check, arXiv lists only version v1, which was submitted on 4 November 2026.

Sources: [1](https://arxiv.org/abs/2611.06687) (accessed 2026-12-16)

**Saturation**：The OpenAI page says the latest models score very highly on many LifeVal tasks. It shows five example tasks with scores of 93.1%, 98.0%, 100%, 96.3% and 90.4%, but it does not define the metric behind these percentages or give an overall saturation judgment.

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Contamination and disputes**：The paper has no decontamination statement and does not release the task set, so the tasks cannot be checked against training data from outside. The paper's other stated limitations are listed under the comparability note.

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：The results snapshot comes from the third-party pages BenchLM and llm-stats, and both show a last-updated date of 15 December 2026.

Sources: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) (accessed 2026-12-16)

**Official board**：Not disclosed

Sources: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Third-party board**：There are two third-party leaderboards: BenchLM at https://benchlm.ai/benchmarks/lifeval and llm-stats at https://llm-stats.com/benchmarks/lifeval. Both pages attribute their scores to OpenAI, and neither is an official leaderboard.

Sources: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) (accessed 2026-12-16)

**Results snapshot**：The BenchLM page lists seven results, all attributed to OpenAI: GPT-6.2 Astra 86.1 percent, GPT-6.2 Sol 83.8 percent, GPT-6 Astra 80.6 percent (the page notes xhigh reasoning and cites the launch blog), GPT-5.6 Sol 80.0 percent (the page maps the chart label GPT-5.6 to Sol), GPT-5.5 77.4 percent, GPT-5.4 73.0 percent and GPT-5.2 49.3 percent. The llm-stats page lists only GPT-6.2 Astra at 0.861 and GPT-6.2 Sol at 0.838, marked self-reported and unverified. The per-model numbers in the paper appear only in figures, not in the text.

Sources: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) [3](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

**Coverage note**：The paper evaluates five models, GPT-5.2, GPT-5.4, GPT-5.5, GPT-5.6 and GPT-6 Astra, and does not include the GPT-6.2 models that appear on the third-party pages. BenchLM lists seven models and llm-stats lists two, so their coverage differs. The paper's per-model numbers appear only in figures, and the text has no full results table.

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://benchlm.ai/benchmarks/lifeval) [3](https://llm-stats.com/benchmarks/lifeval) (accessed 2026-12-16)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Code discussion**：Not disclosed

Sources: [1](https://github.com/openai/lifeval) [2](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Official social accounts**：LifeVal has no separate social account. The footer of the OpenAI page links to OpenAI's general accounts: X at https://x.com/OpenAI, YouTube at https://www.youtube.com/OpenAI, LinkedIn at https://www.linkedin.com/company/openai, the GitHub organization page at https://github.com/openai, Instagram at https://www.instagram.com/openai/, TikTok at https://www.tiktok.com/@openai and Discord at https://discord.gg/openai.

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Privacy policy**：LifeVal has no separate privacy policy. The OpenAI page footer links to OpenAI's general privacy policy at https://openai.com/policies/privacy-policy/. The version I opened is the Korea regional version, titled Korea privacy policy, last updated on 10 September 2026, and it does not mention research evaluations or benchmarks.

Sources: [1](https://openai.com/index/lifeval) [2](https://openai.com/policies/privacy-policy) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is at https://arxiv.org/pdf/2611.06687, linked from the arXiv abstract page.

Sources: [1](https://arxiv.org/abs/2611.06687) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://openai.com/index/lifeval) (accessed 2026-12-16)

**Other documents**：arXiv also hosts the same paper as HTML full text at https://arxiv.org/html/2611.06687v1, a TeX source at https://arxiv.org/src/2611.06687 and an audio summary page at https://arxiv.org/audio/2611.06687. The paper offers no data, leaderboard or other attachments.

Sources: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 46 fields from the official release pages.
