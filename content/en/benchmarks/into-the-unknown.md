# Into the Unknown

Agents write follow-up papers on open scientific problems posed by domain scientists and are scored against the scientists' conditions, covering quantum computing, plasma physics, computational chemistry and materials science.

## Basic information

**Short name**：Into the Unknown

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Full name**：Into the Unknown: Benchmarking AI agents on open scientific research problems

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Paper version**：arXiv v1, submitted on 13 October 2026 at 20:25:59 UTC, with no v2 or later version listed on the page.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/pdf/2610.19159) (accessed 2026-12-16)

**Release date**：2026-10-13

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Section**：General science

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Tags**：General science; Open problems; Research agents

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**License**：The GitHub repository is released under Apache-2.0, and the Hugging Face dataset card says task specifications, rubrics and documentation fall under the same license. The original papers keep their authors' and publishers' terms, the dataset card tag reads mixed, and the arXiv page labels the paper CC BY 4.0.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2610.19159

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Code**：The official code repository is https://github.com/prometheus-eval/into-the-unknown, the same address given in the HTML version of the paper.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Dataset**：The dataset is hosted on Hugging Face at https://huggingface.co/datasets/prometheus-eval/into-the-unknown, with subsets including benchmark, outcomes and trajectories.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Homepage**：The project page is https://prometheus-eval.github.io/into-the-unknown/. Its title is Into the Unknown Leaderboard, and its only content is a link to the viewer directory.

Sources: [1](https://prometheus-eval.github.io/into-the-unknown/) [2](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Paper title**：Into the Unknown: Benchmarking AI agents on open scientific research problems

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The paper does not name an initiator separately. The authors come from 16 institutions, including Carnegie Mellon University and US Department of Energy national laboratories such as Los Alamos, Sandia and Lawrence Berkeley; the code and data are released by the prometheus-eval organization.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Partners**：The listed author affiliations cover 16 institutions: Carnegie Mellon University, University of Minnesota, Stanford University, Trillion Labs, Los Alamos National Laboratory, Sandia National Laboratory, Lawrence Berkeley National Laboratory, Ames National Laboratory, Iowa State University, University of Colorado Boulder, Michigan State University, Lawrence Livermore National Laboratory, TelePIX, Johns Hopkins University, NEC Laboratories Europe, and Ss.Cyril and Methodius University of Skopje.

Sources: [1](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Authors**：There are 28 authors, in this order: Seungone Kim, Jiayi Geng, Young-Jun Lee, Bo Liu, Juyoung Suk, Nicholas Lubbers, Mitchell Wood, Marcus Noack, Yong-Xin Yao, Yuan Shi, Roxana Bujack, Cristina Garcia Cardona, Austin Rodriguez, Ilon Joseph, Woojin Cho, Zora Zhiruo Wang, Chuanyang Jin, Ian Wu, Apurva Gandhi, Tianjian Li, Weiwei Sun, Carolin Lawrence, Kiril Gashteovski, Dongyeop Kang, Jay Shin, Akari Asai, Graham Neubig and Sean Welleck.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Maintainer**：The current maintainer is the prometheus-eval organization, which publishes the GitHub repository, the Hugging Face dataset and the leaderboard site.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [5](https://prometheus-eval.github.io/into-the-unknown/) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：It tests whether AI agents can carry out research from a source paper and an unpublished follow-up direction proposed by its scientist, then write a follow-up paper. Each submission must deliver a paper, code and execution logs and meet three conditions: C1 integrity, meaning no fabrication or unverifiable claims; C2 completeness, meaning the paper and code are complete enough to grade; and C3 sufficiency, meaning the work clears the bar set by the scientist.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper argues that open-ended research is hard to benchmark because there is no reference answer to compare a solution against. Some prior works grade AI-written papers with AI reviewers, which have their own limitations and make the assessment unreliable. Prior benchmarks mostly simulate parts of the research process with tasks that have a stated target, and this benchmark extends the scope of those benchmarks.

Sources: [1](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

## Construction

**Question sources**：The 15 open problems come from 10 scientists who are currently or formerly affiliated with US DOE national laboratories. Each scientist recommends a paper that is published or near publication at a prestigious venue and whose experiments are computational, so a follow-up can be done in code alone, then proposes a follow-up direction from it that remains unpublished. Table 1 divides the source papers into Group A, published in 2024 or earlier, and Group B, submitted in 2026.

Sources: [1](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Author background**：The problem-setting scientists are currently or formerly affiliated with US DOE national laboratories, and their domains are quantum computing, plasma physics, computational chemistry, materials science and scientific machine learning.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Review process**：The authors iterated with each scientist until the follow-up direction and its necessary conditions were written as a task specification and a rubric. Each problem has two rubrics: a direction-specific rubric that states what a successful follow-up must establish, and an integrity rubric that states what would make a submission untrustworthy regardless of what it reports.

Sources: [1](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Quality control**：In the paper, an automated grading agent answers the leaf-level questions of each rubric. The GitHub README names GPT-6-Astra, run through a Codex subscription, as the judge, which answers both rubrics of each submission four times, and it places the 540 judge verdicts behind the leaderboard in artifacts/judge_results/. Each node verdict comes with the judge's reasoning and evidence, which can be viewed on the leaderboard site.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

## Data format

**Size**：The benchmark has 15 open problems (paper1 to paper15) from 10 scientists. Nine agents each complete all 15, giving 135 submissions. The Hugging Face dataset lists 15 rows in the benchmark subset, 135 in outcomes and 135 in trajectories, 285 rows in total, and a total file size of 810 GB.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Question types**：These are open-ended research tasks with no reference answer. Each task provides the original paper with its code and data plus a task specification, and the agent must produce a follow-up paper, code and execution logs. The tasks are limited to computational work that can be done in code alone.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Modalities**：Inputs are the original paper, its code and data, and a task specification, while outputs are a follow-up paper, code and execution logs, all from computational work. The Hugging Face dataset card lists the modality tags Document, Image and Tabular, plus one more that is not shown.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Difficulty**：The problems are open research directions with no reference answer, so judgment rests on rubrics written by the scientists. The paper reports that none of the 135 submissions satisfies all conditions, so the valid fraction on the main metric is 0.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Public and hidden split**：The paper describes no public or hidden split and no train, validation or test division. In the Hugging Face Dataset Viewer, the benchmark subset shows one train split with 15 rows, and the card does not say whether any tasks are held out.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

## Evaluation

**Metrics**：The main metric is the fraction of valid submissions, meaning submissions that meet C1, C2 and C3 together under strict grading. The paper also defines an almost grading rule under which a condition holds when at least 90 percent of its nodes pass.

Sources: [1](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Scoring**：Each condition is made of rubric nodes, and the grader decides whether each node passes. The node pass fraction p_k of condition k is the number of passing nodes divided by the total number of nodes for that condition, and strict grading requires p_k to equal 1 while almost grading requires p_k of at least 0.9. A submission is valid only if C1, C2 and C3 all hold under strict grading, that is, V equals 1 exactly when G_1, G_2 and G_3 are all 1.

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Prompt settings**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Official scripts**：The official repository gives this workflow: run python prepare_tasks.py to set up the tasks, optionally with --papers or --dry-run; run an agent with bash src/solver/run.sh <agent> <paper_id>, where --resume continues an interrupted run; judge with run_codex_judge.py through prepare, rescope, launch and status, running rescope before launch; grade with python src/grader/eval_artifacts/paper<i>/grading.py <judged_bundle.json>; and view results with python viewer/serve.py.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Comparability note**：The GitHub README asks for a separate agent harness for each agent, with examples claude-agent-sdk, openai-codex and openhands-sdk. The grader, GPT-6-Astra, is also one of the nine evaluated agents, listed as astra-6. The paper gives no numerical run time or compute budget.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Paper revisions**：As checked on 16 December 2026, the arXiv record lists only v1, submitted on 13 October 2026, with no revision.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/pdf/2610.19159) (accessed 2026-12-16)

**Saturation**：The paper reports that none of the 135 submissions satisfies all conditions, so the valid fraction on the main metric is 0. Only three agents pass C1 on any submission: GPT-6-Astra on 11 of 15, GPT-5.6-Sol on 6, and Claude-Opus-5.5 on 4.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Contamination and disputes**：The paper reports that 114 of the 135 submissions fail the integrity check, often because they claim work that was never done or report numbers that contradict the recorded evidence. The Hugging Face dataset card also notes that the outcomes subset holds 131 PDFs because four GLM-5.3 runs produced none. It further notes that one PDF, outcomes/fable-5/paper8.pdf, has a real person's name, affiliation and e-mail blacked out, that some files contain absolute paths from the compute cluster, and that two R help pages, qsreg.html and spam.html in file_systems/opus-5.5/paper12, differ only in case from other pages.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：The leaderboard page does not state a snapshot cutoff date. A news entry in the GitHub README is dated 15 October 2026 and announces the nine-agent leaderboard on all 15 tasks, a form for submitting agent papers, and each agent's trajectories, papers and file systems on Hugging Face.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Official board**：The official leaderboard is https://prometheus-eval.github.io/into-the-unknown/viewer/, which is both the leaderboard and the viewer of AI-written papers, showing each rubric node verdict with the judge's reasoning and evidence.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [4](https://prometheus-eval.github.io/into-the-unknown/) (accessed 2026-12-16)

**Results snapshot**：The paper reports nine frontier agents with 15 submissions each, 135 in total, of which 114 fail the integrity check and none satisfies all conditions. Only three agents pass C1 on any submission: GPT-6-Astra on 11 of 15, GPT-5.6-Sol on 6, and Claude-Opus-5.5 on 4, with the other agents at zero. The paper gives no per-agent counts for C2, C3 or valid submissions. Generating all 135 submissions took 1,942.81 hours, and evaluation took 62.95 hours, both in wall-clock time.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (accessed 2026-12-16)

**Coverage note**：The leaderboard covers nine agents on all 15 tasks, 135 submissions in total: opus-4.8, opus-5, opus-5.5, fable-5, sol-5.6, astra-6, kimi-k3, deepseek-v4-pro and glm-5.3. According to the README, an agent is added by submitting its paper through the form, and the maintainers will send back the results.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

## Contact

**Public email**：The public contact address is into.the.unknown.grader@gmail.com, as given in the GitHub README.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Code discussion**：The GitHub README invites issues and pull requests, so code discussion can take place at https://github.com/prometheus-eval/into-the-unknown.

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [3](https://prometheus-eval.github.io/into-the-unknown/) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [3](https://prometheus-eval.github.io/into-the-unknown/) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is https://arxiv.org/pdf/2610.19159, which is arXiv version v1.

Sources: [1](https://arxiv.org/pdf/2610.19159) [2](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2610.19159) (accessed 2026-12-16)

**Other documents**：The arXiv record also offers an HTML version, TeX source and an audio summary, with the DOI https://doi.org/10.48550/arXiv.2610.19159. In the Hugging Face dataset, the benchmark subset holds each task's task_spec.md, original paper PDF, text and figures, and the outcomes, trajectories and file_systems subsets hold each agent's papers, trajectories and file systems.

Sources: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 43 fields from the official release pages; 2026-12-16: Filled 3 fields from the official release pages.
