# Co-Design Bench

Coding tasks distilled from real developer sessions; agents must edit interfaces or repositories to meet multimodal user requests, and are checked on whether the whole job is delivered.

## Basic information

**Short name**：Co-Design Bench

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Full name**：Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Paper version**：The current arXiv version is v2, submitted on 2 December 2026.

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Release date**：Version 1 of the paper was submitted to arXiv on 26 October 2026. The pages give no separate release date for the dataset or the leaderboard.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://codesignbench.github.io/) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Section**：Code

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Tags**：Code; Coding agents; Multimodal

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**License**：The arXiv page lists CC BY-NC-SA 4.0 for the paper. The GitHub repository, the Hugging Face dataset card and the project page do not state a license for the benchmark data or code.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [4](https://codesignbench.github.io/) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2610.35138

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Code**：The project page links the code and evaluation repository at https://github.com/Wiselnn570/Co-Design-Bench, which it describes as 'Code & evaluation'.

Sources: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Dataset**：The Hugging Face dataset page is at https://huggingface.co/datasets/Wiselnn/Co-Design-Bench. It holds only the public subset of 96 ME tasks and 521 acceptance criteria, with no RE tasks. The GitHub README says the dataset archives are distributed separately from the code repository.

Sources: [1](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [2](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Homepage**：The project page is https://codesignbench.github.io/. The arXiv abstract page, the GitHub README and the Hugging Face dataset card all point to it, and it hosts the full evaluation and an interactive leaderboard.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) [4](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Paper title**：Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The paper does not name an initiator separately. Author affiliations include Fudan University, Alibaba Group, Zhejiang University, The Chinese University of Hong Kong, Shanghai Jiao Tong University and Nanyang Technological University; the corresponding authors are Dahua Lin, Hang Zhang and Shuai Bai.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Partners**：The paper lists only the author affiliations: Fudan University, Alibaba Token Hub (Alibaba Group), Zhejiang University, The Chinese University of Hong Kong, Shanghai Jiao Tong University and Nanyang Technological University. It does not describe how these institutions divided the work.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) (accessed 2026-12-16)

**Authors**：The paper has 16 authors: Xilin Wei, Shengyuan Ding, Xinyu Fang, Tiancheng Gu, Yuchi Wang, Zhixun Li, Ziyu Liu, Yuhang Zang, Weixiang Yu, Cheng Lu, Chonggao Sun, Tong Zhou, Dahua Lin, Hang Zhang, Shuai Bai and Dayiheng Liu. Xilin Wei, Shengyuan Ding and Xinyu Fang contributed equally, and Dahua Lin, Hang Zhang and Shuai Bai are the corresponding authors.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark measures whether a coding agent can revise a runnable existing application to meet a real user request. In Multimodal Editing (ME), the request may include an image, audio, video or document attachment. In Repository Editing (RE), changes must span components, routes, state and data flow, and 171 of the 173 starting apps are React projects. The paper groups capabilities into 3 dimensions, 9 categories and 30 capabilities, with the dimensions named Grounded Understanding, UI Transformation and Functional Implementation.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper says most existing revision benchmarks rely on synthetic or predefined edits: DesignBench draws edits from V0 and Vue0 version histories, MT-Web2Code corrupts reference pages to create repairs, and WebCompass uses predefined edit operations. Screenshot-to-code benchmarks such as Design2Code and WebSight-Test score reconstruction against reference pages, and none of them in Table 1 uses session-derived edits. The authors also say few works derive tasks from real coding sessions, where hard cases surface. Preference arenas such as Chatbot Arena and WebDev Arena record only a preference between two outputs, not which requirement was missed. MiniAppBench evaluates single self-contained HTML apps generated from text prompts, and SWE-bench Multimodal and SWE-Lancer draw on GitHub issues and freelance requests. The benchmark pairs runnable baselines with session-derived multimodal and repository revision requests, and it reports both criterion satisfaction and full-task completion.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

## Construction

**Question sources**：The questions come from real user coding sessions. The corpus has 39,325 query records from 26,314 sessions, of which 25,373 are frontend application sessions. Near-duplicates with tokenized Jaccard similarity above 0.80 are removed, leaving 37,463 candidates, and candidates that need private APIs, authenticated backends or proprietary SDKs are excluded.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Author background**：Experts write the hidden acceptance criteria, and in Repository Editing they also refine the requests. The paper describes these experts only as frontend experts and gives no further background information.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Review process**：Runnable pre-edit apps must pass dependency, build, container-launch and Playwright rendering checks, and cases that cannot be recovered are excluded; environment-blocked, non-actionable and non-editing requests are filtered out. Candidates are ranked by structural difficulty, verifiability and historical failure signals, and each session keeps at most three eligible queries. Experts check the consolidated request and write the hidden criteria. ME checks attachment decodability, target-region annotations and criterion verifiability, and RE also checks route reachability.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Quality control**：The judge was checked against reference labels on 100 tasks, 50 ME and 50 RE, that frontend experts verified. Judging alone reached 64.69% overall agreement with a linear-weighted kappa of 0.518, and adding the refutation step gave 66.04% and 0.538. Three independent runs of the same judge gave pairwise Pearson correlations of 0.92 to 0.96 on output-level strict scores. A further check on 32 tasks (12 ME, 20 RE) compared Claude Opus 4.8, GPT-6 Astra and Gemini 3.1 Pro as judges.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Decontamination**：The paper does not describe a check against model training data. The deduplication step only removes near-duplicates inside the benchmark (tokenized Jaccard similarity above 0.80), which is not decontamination.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

## Data format

**Size**：The full evaluation set has 273 tasks, 100 ME and 173 RE, with 2,331 hidden acceptance criteria. ME tasks have 553 criteria (mean 5.5, median 6, maximum 11), and RE tasks have 1,778 criteria (mean 10.3, median 8, maximum 46). The public Hugging Face subset contains only 96 ME tasks and 521 criteria.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Question types**：The benchmark has two tracks. Of the 100 ME tasks, 79 start from a single page and 21 from a bundled app, and 80 tasks have attachments. Of the 173 RE tasks, 142 include captures, averaging 5.1 per task. RE edit types are structure (151 tasks), style (133), interactive (131) and content (112), and 96% of tasks combine several edit types.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Modalities**：Requests may include image, audio, video or document attachments. ME attachment labels are audio 32, video 27, image 24 and document 17, with 80 tasks carrying attachments and a mean of 1.35 additional attachments per task. RE tasks include captures. The public subset's primary attachments are audio 32, video 24, document 16 and image 4, with 20 tasks having none.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Languages**：Neither the paper nor its arXiv abstract states a language. The request text shown in the Hugging Face data viewer is in both Chinese and English.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Difficulty**：Tasks are ranked by structural difficulty, verifiability and historical failure signals, where failure signals include repeated user reformulations and rollbacks. The ranking score is r(q) = d(q) + v(q) + f(q), with d from 0 to 5, v from 0 to 3 and f from 0 to 2, and each session keeps at most three candidates with r above 1.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Public and hidden split**：Acceptance criteria and evaluation artifacts stay hidden. Solver packages contain the task description and working copy, while evaluator packages also keep the rubrics. The Hugging Face public subset is a single test split with 96 ME tasks (tasks configuration) and 521 criteria (rubrics configuration), with no RE tasks. Figure 1 of the paper refers to 'public ME tasks', but the paper does not define the rule for the public and hidden split.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [3](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

## Evaluation

**Metrics**：Three metrics are computed per task. Strict Completion R_t is the number of Pass verdicts divided by the number of criteria n_t. Graded Completion G_t is the points earned divided by the maximum points, where Pass scores 1, Partial scores 0.5 and Fail scores 0. Full-Pass Rate is the share of tasks with R_t equal to 1, failed evaluations score zero, and task means are equal-weighted on a 0 to 100 scale.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Scoring**：The scoring follows a judge-then-refute protocol. A fixed agentic evaluator labels each criterion Pass, Partial or Fail from source diffs, rendered pages and Playwright traces, and a separate LLM verifier challenges Pass and Partial verdicts for stubs, hardcoding, unreachable features and requirement mismatches. Visual claims need successful renders and screenshots, interaction claims need browser-action logs, and violations abort evaluation before aggregation. Claude Opus 4.8 serves as both the primary judge and the refuter.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Prompt settings**：All models run in a shared Claude Code harness at low reasoning effort, with at most 120 turns and a three-hour wall-clock limit per task, where timeouts count as infrastructure failures. The input is the request, its attachments and a clean copy of the starting app, and the criteria stay hidden. Only the final workspace is scored, so behavior that is later removed earns no credit. Appendix H refers to cross-harness comparisons with Claude Code, OpenAI Codex CLI and OpenCode.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Official scripts**：The official repository provides a cdb command-line tool, installed with python -m pip install -e . and listed with cdb list. A bundled example lets cdb score run on example files without a model or download, and the full pipeline is cdb prepare, cdb judge and cdb score, where the reference judge requires an authenticated Claude CLI, Node.js, Playwright and Chromium. The reference runner supports static front-end apps and npm builds, and the README notes that reproducing the paper also requires the full infrastructure and evidence audits.

Sources: [1](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Comparability note**：The paper says its comparisons of modality and edit breadth describe the task mix and are not controlled effects, and that the two tracks differ in requests, starting apps and criteria types. Some RE criteria require selectors or class names that do not appear in the request, automated evaluation can still contain judgment errors, and human reference labels cover only 100 tasks. Appendix K's questionnaire is an LLM-simulated pilot generated by GPT-6 Astra, which the paper says cannot establish actual human preferences.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Paper revisions**：The paper has two arXiv versions. Version 1 was submitted on 26 October 2026 at 10:10:21 UTC (3,846 KB), and version 2 on 2 December 2026 at 08:45:35 UTC (3,741 KB), which is the current version. The pages read for this entry do not list the changes between the two versions.

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Saturation**：The best reported results are 69.9% Strict Completion and 26.4% Full-Pass Rate, and the paper presents the gap between criterion-level completion and full-task acceptance as a central finding. Mean full-pass rates across the ten endpoints are 23.5% on ME and 9.5% on RE. The pages do not directly discuss saturation.

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Contamination and disputes**：The paper does not describe a check against model training data. The issues it reports include that the judge model, Claude Opus 4.8, is also one of the ten evaluated endpoints, and that the failure-type labels were produced by GPT-6 Astra, an evaluated model, without human verification or blinding. The authors say self-preference cannot be separated from other explanations with this sample, and the labels predate revised definitions for logic errors and build breaks and were not revisited.

Sources: [1](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Official board**：The official leaderboard is in the leaderboard section of the project page at https://codesignbench.github.io/#leaderboard, which the GitHub README and the Hugging Face dataset card both point to.

Sources: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (accessed 2026-12-16)

**Results snapshot**：The paper's main table on 273 tasks gives Strict Completion, Graded Completion and Full-Pass Rate in %: GPT-6 Astra 69.9, 75.3 and 26.4; Claude Opus 5 66.1, 71.9 and 18.3; Qwen3.8-Max 65.3, 71.6 and 16.5; Qwen3.8-27B 64.4, 70.9 and 15.0; Kimi K3 62.9, 69.5 and 15.8; GPT-5.6 Sol 61.1, 67.9 and 14.3; Claude Opus 4.8 58.1, 64.9 and 10.3; GLM-5.3-Flash 57.3, 63.9 and 10.6; GLM-5.2 56.7, 63.7 and 9.5; Grok 4.6 55.8, 61.9 and 9.5. The GitHub README table gives 51.1, 58.0 and 6.6 for Grok 4.6, which differs from the paper. The project page reports the Spearman rank correlation between ME and RE strict completion as 0.818, while the paper text gives 0.78.

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Coverage note**：The leaderboard covers ten model endpoints, each evaluated on all 273 tasks (100 ME and 173 RE). The endpoints are GPT-6 Astra, Claude Opus 5, Qwen3.8-Max (0902), Qwen3.8-27B, Kimi K3, GPT-5.6 Sol, Claude Opus 4.8, GLM-5.3-Flash, GLM-5.2 and Grok 4.6. The public Hugging Face subset contains only ME tasks, with no RE tasks.

Sources: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Code discussion**：The GitHub repository has an Issues page. Neither the page nor the README says how to file an issue or contact the maintainers.

Sources: [1](https://github.com/Wiselnn570/Co-Design-Bench) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is at https://arxiv.org/pdf/2610.35138.

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2610.35138) (accessed 2026-12-16)

**Other documents**：The GitHub repository also contains docs/Co-Design-Bench.pdf, a bundled PDF of the paper, docs/dataset.md (dataset documentation), data/case_ids_me96.txt (case IDs of the public ME subset), data/public_release_manifest.json (release manifest) and CITATION.cff (citation metadata). The project page also serves data/site-data.json, which holds leaderboard, chart, task and run data.

Sources: [1](https://github.com/Wiselnn570/Co-Design-Bench) [2](https://codesignbench.github.io/) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 45 fields from the official release pages; 2026-12-16: Filled 2 fields from the official release pages.
