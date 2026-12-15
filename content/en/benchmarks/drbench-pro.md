# DRBench Pro

Uses knowledge trees to measure how much relevant knowledge a deep-research agent's report covers, scoring breadth and depth separately.

## Basic information

**Short name**：DRBench Pro

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Full name**：DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Version**：The code version is 0.3.0. The bundled dataset is labelled drbenchpro-144-v1-release-schema-v1.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Paper version**：The arXiv paper has only version 1 (arXiv:2611.34852v1, category cs.CL), and the arXiv page lists no later versions.

Sources: [1](https://arxiv.org/abs/2611.34852) [2](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Release date**：The arXiv v1 of the paper was submitted on 25 November 2026. Neither the project page nor the Hugging Face dataset card gives an official dataset release date.

Sources: [1](https://arxiv.org/abs/2611.34852) [2](https://zjureal.com/DRBenchPro/) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Tags**：Agent; Deep research

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**License**：The paper is released under CC BY 4.0. The code, scripts, configurations, prompt templates and website source use the MIT License, with the copyright notice Copyright (c) 2026 REAL Lab. The benchmark data uses CC BY-SA 4.0, and paper figures and result assets fall outside these grants.

Sources: [1](https://arxiv.org/abs/2611.34852) [2](https://github.com/ZJU-REAL/DRBenchPro) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Paper or report**：https://arxiv.org/abs/2611.34852

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Code**：The official code repository is https://github.com/ZJU-REAL/DRBenchPro. It contains the drbenchpro command line tool, data verification, evaluation, and configuration for the local research framework.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Dataset**：The dataset is hosted on Hugging Face at https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro. The repository's data/benchmark directory also bundles queries.jsonl and cases.jsonl. The runtime image for the local research framework is hosted in the Hugging Face dataset https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro-runtime.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://zjureal.com/DRBenchPro/) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Homepage**：The project homepage is https://zjureal.com/DRBenchPro/, maintained by REAL Lab. The page includes paper information, the leaderboard and analysis, and a roughly two-minute overview video.

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://github.com/ZJU-REAL/DRBenchPro) [3](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Paper title**：DRBench Pro: A Knowledge-Centric Benchmark for Professional Deep Research Agents

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：The paper and project page do not name an initiator separately. The project page and code repository are published by REAL Lab, and the author affiliations are Zhejiang University and Tencent.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Partners**：The paper does not list partner institutions separately and gives only the author affiliations, Zhejiang University and Tencent.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Authors**：The paper has 8 authors: Han Huang, Yuchen Yan, Xingyu Wu, Yijun Li, Chao Deng, Jie Liu, Jin Ma and Yongliang Shen. Han Huang and Yuchen Yan contributed equally, and Yongliang Shen is the corresponding author. Han Huang, Yuchen Yan, Yijun Li and Yongliang Shen are affiliated with Zhejiang University, Chao Deng, Jie Liu and Jin Ma with Tencent, and Xingyu Wu with both.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Maintainer**：The copyright of the code repository and project website belongs to REAL Lab. The corresponding author, Yongliang Shen, is the public contact listed on the project page.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://zjureal.com/DRBenchPro/) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：The benchmark measures the knowledge coverage of deep research reports along two axes: breadth, meaning how many research directions a report covers, and depth, meaning how far it explores along chains of related knowledge. The paper makes structured knowledge coverage the primary evaluation target rather than general report quality.

Sources: [1](https://arxiv.org/abs/2611.34852) [2](https://arxiv.org/html/2611.34852) [3](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Gap in prior benchmarks**：The paper argues that factuality checks cannot penalize knowledge a report leaves out, and that existing benchmarks offer no dedicated, knowledge-centric check of how many research directions a report covers and how far it goes into each. Reliance on expert reference answers and manual rubrics makes scaling across domains difficult, and flat aggregation cannot tell whether a report covers more directions or digs deeper into selected ones. Earlier tree and DAG methods do not treat structured coverage as the primary target, and their weights are fixed in advance.

Sources: [1](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

## Construction

**Question sources**：The questions come from the English Wikipedia snapshot enwiki-20260701-v1 and cover the 24 topic categories of WebOrganizer, with two root entities per category, 48 in total, and 3 cases per root entity. Each local knowledge tree has about 1.5K nodes, and Claude Opus 4.8 produced the subgraphs, research queries and rubrics, selecting the neighbors and branches itself. Each rubric comes from one retained edge and uses only page summaries, anchor sentences, paragraphs and backlink context.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Author background**：Queries, subgraphs and rubrics are produced by an automated pipeline built on Claude Opus 4.8, and the main text does not describe the background of any human question writer. Three experts independently rated each report's breadth, depth and overall quality on a 1 to 10 scale, and the main text gives no background for them.

Sources: [1](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Review process**：Manual review covered all 144 queries on three criteria: research value and public answerability were both rated Good for all 144, and query-domain match was rated Good for 141 and Medium for 3. The paper started from 720 cases and reduced them to 144, keeping two root entities per domain. Report-level consistency was checked on 72 reports from six agents across 12 cases, scored by three experts on a 1 to 10 scale. Rubric-level consistency was checked on 3,695 human-reviewed judgments from 12 reports.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Quality control**：The judge model is Gemini 2.5 Pro, with binary Macro-F1 of 0.893 on 3,695 human-reviewed judgments from 12 reports, while DeepSeek V4 Pro scored 0.865 and Qwen 3.8 Max scored 0.840. Measured by Kendall tau-b against the mean ratings of three experts over 72 reports, agreement is 0.751 for overall coverage (Spearman rho 0.833), 0.508 for flat coverage, 0.696 for breadth and 0.727 for depth. A sensitivity check over 120 agent pairs under eight parameter perturbations gives Spearman correlations of at least 0.997 for breadth and 0.976 for depth, with at most 2 practical reversals. When 10 cases are rebuilt with Kimi K2.6, Claude Opus 5 still has the highest mean overall score, although its advantage narrows.

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Decontamination**：The leakage check sampled 24 cases (one per domain) and compared 7,385 query-entity pairs. After excluding 34 overlaps on generic terms, it confirmed 8 leaks, or 0.108%, none of them at hop 1. The local research framework uses a fixed Wikipedia snapshot to remove temporal drift in the retrieval corpus. The paper does not describe decontamination of model training data.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

## Data format

**Size**：The benchmark has 144 research cases across 24 domains, 6 cases per domain, drawn from 48 root entities with 3 cases per root. It has 44,102 rubrics, with 236 to 310 per case (mean 306.3), 10 research directions per case, and a maximum hop depth of 3. By hop distance there are 1,440 rubrics at hop 1 (3.27%), 7,184 at hop 2 (16.29%) and 35,478 at hop 3 (80.45%). The Hugging Face card lists two files, queries.jsonl and cases.jsonl, each with 144 rows in the test split, totalling 19.1 MB.

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://arxiv.org/html/2611.34852) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Question types**：The input is one open-ended research query framed around the broader themes of a root entity, and the query does not list the hidden entities. The output is a long-form research report. Each rubric receives one of three verdicts, Satisfied, Partially Satisfied or Not Satisfied, and only Satisfied counts as covered.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Modalities**：Text only. Queries are text and reports are text. In the local framework, agents use Search and Open tools over the Wikipedia snapshot, and the paper mentions no other modality.

Sources: [1](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Languages**：The Hugging Face dataset card lists English as the language. The paper does not separately state the language of queries and reports, and its knowledge source is the English Wikipedia snapshot.

Sources: [1](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) [2](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Difficulty**：The paper gives no difficulty labels and no calibration procedure. It describes the structure only through hop depth and branching: each case reaches up to 3 hops across 10 research directions, and 80.45% of rubrics sit at hop 3.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Public and hidden split**：The paper does not describe a public and hidden split of the benchmark itself. For the evaluated agents the reference tree and rubrics are hidden, since they receive only the query. The Hugging Face card publishes queries.jsonl and cases.jsonl, both in the test split. cases.jsonl contains evaluator references but not the full source-page evidence archives, and the card does not describe the test split as hidden.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

## Evaluation

**Metrics**：The metrics are Breadth, Depth and Overall Coverage. Overall Coverage is the geometric mean of each case's breadth and depth, Sc = sqrt(Bc × Dc), and each metric is averaged over the 144 cases and reported as a percentage.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://zjureal.com/DRBenchPro/) [3](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Scoring**：Each rubric is judged by the judge model Gemini 2.5 Pro as Satisfied, Partially Satisfied or Not Satisfied, and only Satisfied scores 1, while the other two score 0. Breadth is computed recursively over the knowledge tree as B(v) = β × x(v) + (1 − β) × mean of the children's B, where x(v) is the 0 or 1 result of the node's rubric and β = 0.60; case breadth is the mean of the branch scores of the 10 research directions. Depth is computed recursively as D(v) = α × x(v) + (1 − α) × RankAgg(children's D) × [η + (1 − η) × x(v)], with α = 0.25, η = 0.75, and a rank decay parameter ρ = 0.50 used in the rank-decayed aggregation that gives case depth. Overall Coverage is Sc = sqrt(Bc × Dc), the geometric mean of case breadth and case depth.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://arxiv.org/html/2611.34852) [3](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Prompt settings**：The evaluated systems fall into three groups: deep research systems (o3 Deep Research, Perplexity Sonar Deep Research and Qwen Deep Research), native search models (Claude Opus 5, Grok 4.5, GPT-5.6 Sol, Gemini 3.1 Pro Preview, Sonar Reasoning Pro and Qwen3.8 Max), and backbone models under the local research framework (Qwen3.8 Max, MiniMax M3, GLM 5.2, DeepSeek V4 Flash, DeepSeek V4 Pro, Qwen3.7 Plus and Gemma 4 31B), 16 configurations in total. Agents receive only the research query, and the reference tree and rubrics stay hidden from them. The local framework turns off provider-native search and uses only Search and Open tools over the fixed Wikipedia snapshot, with a fixed workflow and budget. A supplementary small-sample run uses LangChain Open Deep Research with DeepSeek V4 Flash, the exact budget and full configuration are in Appendix F, and collection dates are in Appendix G.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://github.com/ZJU-REAL/DRBenchPro) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Official scripts**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Comparability note**：The Hugging Face card warns that using a different judge model can change the scores, and the paper uses Gemini 2.5 Pro as judge. The local research framework turns off provider-native search and uses only Search and Open tools over the fixed Wikipedia snapshot enwiki-20260701-v1, so its retrieval conditions differ from the other two groups.

Sources: [1](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) [2](https://arxiv.org/html/2611.34852) [3](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Latest data version**：The bundled dataset is labelled drbenchpro-144-v1-release-schema-v1 and is built on the Wikipedia snapshot enwiki-20260701-v1. Neither the project page nor the Hugging Face card lists a newer dataset version.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://zjureal.com/DRBenchPro/) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Paper revisions**：The arXiv page lists only version 1, submitted on 25 November 2026, with no later revisions.

Sources: [1](https://arxiv.org/abs/2611.34852) [2](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

**Saturation**：The best system reported is Claude Opus 5 at 57.04% overall coverage, and the paper states that substantial room for improvement remains even among frontier agents.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Contamination and disputes**：The query leakage rate is 0.108%, with 8 confirmed leaks among 7,385 comparisons, as described in the decontamination field. The GitHub Issues page shows 0 open issues, and a search for terms such as data errors, contamination, leakage and leaderboard disputes returns no results.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://github.com/ZJU-REAL/DRBenchPro/issues) (accessed 2026-12-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://github.com/ZJU-REAL/DRBenchPro) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Official board**：The official leaderboard and analysis are on the project page at https://zjureal.com/DRBenchPro/, and the GitHub README also points there.

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Third-party board**：Not disclosed

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Results snapshot**：Table 2 of the paper gives the average coverage of 16 systems across 144 cases, in percentages, with each group of three numbers in the order overall, breadth, depth. Deep research systems: o3 Deep Research 49.45, 45.77, 54.32; Perplexity Sonar Deep Research 46.06, 40.00, 54.08; Qwen Deep Research 35.16, 29.33, 43.37. Native search models: Claude Opus 5 57.04, 53.09, 61.91; Grok 4.5 50.98, 49.06, 53.69; GPT-5.6 Sol 47.80, 43.13, 53.96; Gemini 3.1 Pro Preview 45.50, 42.65, 49.44; Sonar Reasoning Pro 44.76, 40.86, 50.24; Qwen3.8 Max 36.53, 31.08, 44.09. Backbone models under the local research framework: Qwen3.8 Max 47.94, 46.62, 50.37; MiniMax M3 45.34, 44.34, 47.55; GLM 5.2 45.34, 44.61, 47.09; DeepSeek V4 Flash 42.63, 41.42, 45.04; DeepSeek V4 Pro 39.22, 36.96, 43.03; Qwen3.7 Plus 36.10, 35.37, 37.94; Gemma 4 31B 32.00, 30.43, 34.82.

Sources: [1](https://arxiv.org/html/2611.34852) [2](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

**Coverage note**：The results cover 16 agent configurations: 3 deep research systems, 6 native search models and 7 backbone models under the local research framework, with each metric averaged over the 144 cases in percentages. The project page says Claude Opus 5 ranks first on all three metrics and leads in 23 of the 24 domains, while o3 Deep Research leads in Literature. The project page gives domain results averaged across agents, with the highest at Software Development 53.69%, Science & Technology 52.36% and Health 50.10%, and the lowest at Food & Dining 35.45% and Industrial 28.58%. The project page's case study on Lew Grade gives Perplexity Sonar Deep Research overall, breadth and depth of 38.83, 27.33 and 55.19, and Grok 4.5 of 40.31, 54.48 and 29.82.

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://arxiv.org/html/2611.34852) (accessed 2026-12-16)

## Contact

**Public email**：The GitHub README gives hanhuang@zju.edu.cn as the contact address. The project page and the Hugging Face card list syl@zju.edu.cn for the corresponding author, Yongliang Shen.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://zjureal.com/DRBenchPro/) [3](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) (accessed 2026-12-16)

**Code discussion**：Code discussion takes place on GitHub Issues at https://github.com/ZJU-REAL/DRBenchPro/issues, which showed no open issues when checked.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro/issues) [2](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Official social accounts**：Not disclosed

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

**Privacy policy**：Not disclosed

Sources: [1](https://zjureal.com/DRBenchPro/) [2](https://github.com/ZJU-REAL/DRBenchPro) (accessed 2026-12-16)

## Original files

**Paper PDF**：The paper PDF is at https://arxiv.org/pdf/2611.34852, corresponding to arXiv version 1.

Sources: [1](https://arxiv.org/pdf/2611.34852) [2](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.34852) (accessed 2026-12-16)

**Other documents**：The code repository also includes LICENSE, DATA_LICENSE, CODE_LICENSE, licenses/CC-BY-SA-4.0.txt and data/WIKIPEDIA_SOURCES.txt, and the data manifest is data/registry.json. A runtime image dataset, DRBenchPro-runtime, is on Hugging Face. The project page offers a roughly two-minute overview video.

Sources: [1](https://github.com/ZJU-REAL/DRBenchPro) [2](https://huggingface.co/datasets/zhuiluozhiji/DRBenchPro) [3](https://zjureal.com/DRBenchPro/) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 44 fields from the official release pages.
