# MKA

A knowledge-work benchmark from Google DeepMind and Artificial Analysis in which agents must read complex files such as drawings and clinical images to complete professional tasks across industries.

## Basic information

**Short name**：MKA

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Full name**：Multimodal Knowledge Agent (MKA) benchmark

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Version**：Not disclosed

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://arxiv.org/abs/2611.25228) [3](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [4](https://artificialanalysis.ai/evaluations/mka) [5](https://artificialanalysis.ai/methodology/intelligence-benchmarking) (accessed 2026-12-16)

**Paper version**：arXiv version 1 (v1), submitted November 18, 2026. Only this version is listed.

Sources: [1](https://arxiv.org/abs/2611.25228) (accessed 2026-12-16)

**Release date**：The Google DeepMind blog post is dated November 10, 2026.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Section**：Agent

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Tags**：Agent; Multimodal; Knowledge work

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**License**：The public dataset on Hugging Face is labeled Apache-2.0, and the arXiv paper is under CC BY 4.0. No license is stated for the 200-task private set.

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [2](https://arxiv.org/abs/2611.25228) (accessed 2026-12-16)

**Paper or report**：arXiv abstract page https://arxiv.org/abs/2611.25228, and the Google technical report PDF that the blog links to as its technical report: https://storage.googleapis.com/deepmind-media/papers/mka_tech_paper.pdf.

Sources: [1](https://arxiv.org/abs/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Code**：The paper and blog give no code repository for MKA. The open-source agent framework Stirrup from Artificial Analysis is at https://github.com/ArtificialAnalysis/Stirrup under the MIT license, and the evaluation page links to it.

Sources: [1](https://github.com/ArtificialAnalysis/Stirrup) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Dataset**：The 10 public tasks are at https://huggingface.co/datasets/google/multimodal-knowledge-agent. The 200-task private set is not available for download and is run by Artificial Analysis.

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [3](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Homepage**：https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Paper title**：MKA: Evaluating Multimodal Knowledge Agents on end-to-end professional tasks

Sources: [1](https://arxiv.org/abs/2611.25228) (accessed 2026-12-16)

## Origin and maintenance

**Initiators**：Google DeepMind；Artificial Analysis

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Partners**：Artificial Analysis. The blog says the benchmark was developed with it, and it independently runs the 200-task private set and hosts the public leaderboard.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Authors**：31 authors in total, in this order: Anima Singh, Suhas Yogin, Weicheng Kuo, Ivor Rendulic, Ivan Jurin, Antoine Yang, Oran Kelly, Rohan Doshi, Hammad Ayyubi, Ioana Bica, Sergi Caelles, Matthew Conniff, Dan Graur, Anastasija Ilić, Ahmet Iscen, Chao Jia, Tomasz Kępa, Chunyuan Li, Noah Ó Donnaile, Filip Pavetic, Goran Petrovic, Khalid Salama, Zhicheng Wang, Polina Zablotskaia, Yiqian Zhang, Ming Zhao, Benjamin Caine, Mario Lučić, Melvin Johnson, Radu Soricut, Jean-Baptiste Alayrac. Anima Singh, Suhas Yogin and Weicheng Kuo are co-first authors, and Jean-Baptiste Alayrac is the last author. The blog is bylined by Rohan Doshi and Ben Caine.

Sources: [1](https://arxiv.org/abs/2611.25228) [2](https://arxiv.org/pdf/2611.25228) [3](https://arxiv.org/html/2611.25228) [4](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Maintainer**：The public dataset is hosted under the google account on Hugging Face. Artificial Analysis runs the 200-task private set and maintains the public leaderboard.

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [2](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

## Design goals

**Capabilities tested**：Tests whether agents can handle professional knowledge work that depends on visual understanding. Tasks combine information from visually dense files such as CAD blueprints, engineering schematics, radiographs, charts and maps, then produce a standalone deliverable. The paper uses Climb criteria for the harder part of the work and Regression criteria for baseline competence.

Sources: [1](https://arxiv.org/abs/2611.25228) [2](https://arxiv.org/html/2611.25228) [3](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Gap in prior benchmarks**：The blog says most knowledge-work benchmarks can be answered from text alone, with no need to view images or page layouts. The paper adds that removing the image-viewing tool lowers Gemini 4 Carbon's Climb-WSR on MKA by 5.94 points, while the same ablation changes nothing on GDPval.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

## Construction

**Question sources**：Tasks are written and verified by vetted domain professionals. For each task, experts assemble the input files, produce a reference deliverable and write the rubric. The blog describes each task as a multi-step professional project with a realistic prompt, a set of input files and an expert-written rubric.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Author background**：Tasks are written by vetted domain professionals, and the paper says each author has at least five years of professional experience.

Sources: [1](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Review process**：A second expert with the same professional profile reviews each task for realism and accuracy.

Sources: [1](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Quality control**：99.6% of criteria include an expert justification for the reference answer. A human study covered 50 tasks in 9 verticals, with three domain experts judging blind to model identity. Human and autorater agreed on 96.2% of judgments, with weighted Cohen's kappa of 0.911. Total autorater error is 3.8%, made up of 2.4% false passes and 1.4% false fails.

Sources: [1](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Decontamination**：The paper says two disjoint task sets allow independent evaluation and guard against contamination, but it describes no specific decontamination method. The blog says Artificial Analysis keeps the 200 private tasks so they cannot leak into training data.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

## Data format

**Size**：The private evaluation set has 200 tasks across 10 sectors, 20 per sector. A public MKA-Showcase of 10 tasks, one per sector, is also released. Tasks average 71.4 rubric criteria (14,284 in total, ranging from 20 to 150 per task), and each task has 2 to 45 input files, 1,459 in total.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://huggingface.co/datasets/google/multimodal-knowledge-agent) (accessed 2026-12-16)

**Question types**：Each task is a multi-step professional project with a realistic prompt, a set of input files and an expert-written rubric. 176 tasks (88.0%) require a standalone deliverable file. Deliverable type shares are PDF 22.5%, DOCX 21.0%, PPTX 17.0%, XLSX 16.0%, plain text 15.0%, images or charts 4.5% and HTML web apps 4.0%.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Modalities**：Input files are mostly documents and visual material: PDF 43.0%, images and scans 22.9%, spreadsheets 10.9%, Word documents 10.2%, geospatial, text and JSON 6.0%, slides 3.5%, and CSV or TSV 3.4%. The Hugging Face dataset card lists the modalities as Document, Geospatial and Image.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://huggingface.co/datasets/google/multimodal-knowledge-agent) (accessed 2026-12-16)

**Languages**：The Hugging Face dataset card lists English as the language. The paper and blog do not state languages separately.

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [2](https://arxiv.org/html/2611.25228) [3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Difficulty**：The official sources give no formal difficulty rating. Each task takes a seasoned professional three to eight hours. The paper's Climb criteria are those that prior models fail, while Regression criteria check baseline competence.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://arxiv.org/html/2611.25228) [3](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Public and hidden split**：The 200 tasks form a private evaluation set, kept and run by Artificial Analysis and not available for public download. A separate public set, MKA-Showcase, has 10 tasks, one per sector, including prompts, input files and rubrics, hosted on Hugging Face.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [3](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [4](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

## Evaluation

**Metrics**：The headline metric is Climb-WSR, the weighted satisfaction rate on criteria that prior models fail. Per task, WSR is the weight of satisfied criteria divided by the weight of all criteria, and Climb-WSR and Regression-WSR are means over tasks. The split uses a fixed panel of four prior models, and the paper also reports Overall WSR plus tokens, turns, runtime and list-price API cost.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Scoring**：Each task has an expert rubric averaging 71.4 criteria, weighted with integers from 1 to 5, with 94.5% primary and 5.5% secondary criteria, and dependencies are not used in scoring. GPT-6 Luna (medium) acts as an agentic judge in a sandbox, reading the submitted files and final response but not the task inputs, without web access, and marks each criterion satisfied or not. A run with neither submitted files nor a final response gets zero. The blog says scoring is weighted 75% to factual accuracy and 25% to visual design, and judge costs are excluded from reported costs.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [4](https://artificialanalysis.ai/methodology/intelligence-benchmarking) (accessed 2026-12-16)

**Prompt settings**：Every model runs in the same Stirrup v0.2.1 harness with identical tools, sandbox and turn limit, once per task. Runs allow up to 250 turns, a 1M-token context, an 8-hour wall-clock limit, and compaction at 70% of context. Tools are code execution (300 s timeout), web search (180 s), image viewing and finish, in a Debian container with Python 3.13, 4 vCPUs and internet access.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Official scripts**：The officially linked open-source item is the Stirrup framework from Artificial Analysis, at https://github.com/ArtificialAnalysis/Stirrup. The paper and evaluation page give no public location for the MKA grading code.

Sources: [1](https://github.com/ArtificialAnalysis/Stirrup) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Comparability note**：Only Artificial Analysis runs the 200-task private set, so outside parties cannot reproduce the full results. Leaderboard values are whole percentages, while the paper table gives two decimals. Results depend on reasoning settings such as Max and Xhigh and on the fixed judge GPT-6 Luna (medium), so these should be reported with each score. The blog says the benchmark was developed with Artificial Analysis and that Google models, such as Gemini 4 Carbon, appear in the results.

Sources: [1](https://artificialanalysis.ai/evaluations/mka) [2](https://arxiv.org/html/2611.25228) [3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [4](https://artificialanalysis.ai/methodology/intelligence-benchmarking) (accessed 2026-12-16)

## Current status

**Checked on**：2026-12-16

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://arxiv.org/abs/2611.25228) [3](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [4](https://artificialanalysis.ai/evaluations/mka) [5](https://artificialanalysis.ai/methodology/intelligence-benchmarking) (accessed 2026-12-16)

**Latest data version**：Not disclosed

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [2](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Paper revisions**：arXiv lists only version 1, submitted November 18, 2026, with no later revisions.

Sources: [1](https://arxiv.org/abs/2611.25228) (accessed 2026-12-16)

**Saturation**：The abstract says the strongest models score below 57% on Climb-WSR, which the authors present as room for improvement in multimodal agents. The paper's four-model table ranges from 50.24% to 56.56%.

Sources: [1](https://arxiv.org/abs/2611.25228) [2](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Contamination and disputes**：Neither the paper nor the official pages report a contamination or dispute event. The paper reports total autorater error of 3.8%, comprising 2.4% false passes and 1.4% false fails.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [3](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [4](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Related benchmarks**：No derivative benchmark is listed on the official pages. The 10-task MKA-Showcase is the public part of the same benchmark, alongside the 200-task private set.

Sources: [1](https://arxiv.org/html/2611.25228) [2](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Official board**：https://artificialanalysis.ai/evaluations/mka. Artificial Analysis runs all evaluations on this page independently, and the page links to its methodology.

Sources: [1](https://artificialanalysis.ai/evaluations/mka) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Third-party board**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Results snapshot**：The Artificial Analysis page, which shows whole percentages, has Claude Fable 5.2 (Max, default fallback) highest at 57% Climb-WSR, followed by Gemini 4 Neon (Xhigh) at 56% and GPT-6.3 Astra (Max) at 56%. The paper table, with two decimals, gives Claude Fable 5.2 at 56.56%, Gemini 4 Carbon at 54.34%, Claude Opus 5.5 at 53.01% and GPT-6 Astra at 50.24%.

Sources: [1](https://artificialanalysis.ai/evaluations/mka) [2](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

**Coverage note**：The Artificial Analysis charts cover 24 of 27 models. The paper's results table lists only four models, so the two sets differ.

Sources: [1](https://artificialanalysis.ai/evaluations/mka) [2](https://arxiv.org/html/2611.25228) (accessed 2026-12-16)

## Contact

**Public email**：The official pages give no dedicated email for this benchmark. The Artificial Analysis contact page lists only the media inquiry address media@artificialanalysis.ai and a contact form.

Sources: [1](https://artificialanalysis.ai/contact) [2](https://artificialanalysis.ai/evaluations/mka) [3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Code discussion**：MKA has no separate code repository. Discussion of the evaluation framework can take place in the Issues of the Stirrup repository, where Issues are enabled, at https://github.com/ArtificialAnalysis/Stirrup.

Sources: [1](https://github.com/ArtificialAnalysis/Stirrup) (accessed 2026-12-16)

**Official social accounts**：The benchmark has no separate social account. Its operator, Artificial Analysis, uses X (x.com/ArtificialAnlys), LinkedIn, YouTube, Rednote and Discord.

Sources: [1](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

**Privacy policy**：The blog's newsletter sign-up notice links to Google's privacy policy at policies.google.com/privacy. The footer of the Artificial Analysis evaluation page links to its privacy policy at artificialanalysis.ai/privacy-policy.

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) [2](https://artificialanalysis.ai/evaluations/mka) (accessed 2026-12-16)

## Original files

**Paper PDF**：arXiv paper PDF: https://arxiv.org/pdf/2611.25228. Google technical report PDF, as linked from the blog: https://storage.googleapis.com/deepmind-media/papers/mka_tech_paper.pdf.

Sources: [1](https://arxiv.org/pdf/2611.25228) [2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Checksum**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**File size**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Folder**：Unverified

Sources: [1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/multimodal-knowledge-agent-benchmark/) (accessed 2026-12-16)

**Other documents**：The Hugging Face dataset repository has a tasks/ folder and a README.md, about 1.01 GB in total. Each task folder holds metadata.json, rubrics.json and an input/ directory. The Artificial Analysis methodology page has an MKA summary row listing 200 questions, one repeat, tool use and a private set.

Sources: [1](https://huggingface.co/datasets/google/multimodal-knowledge-agent/tree/main) [2](https://huggingface.co/datasets/google/multimodal-knowledge-agent) [3](https://artificialanalysis.ai/methodology/intelligence-benchmarking) (accessed 2026-12-16)

## Changelog

2026-12-16: Initial filing; 2026-12-16: Filled 45 fields from the official release pages.
