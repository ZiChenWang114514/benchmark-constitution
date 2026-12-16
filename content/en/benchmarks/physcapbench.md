# PhysCapBench

A physically grounded video-captioning benchmark with 500 clips in each of three domains (third-person scenes, egocentric manipulation, multi-view handheld-gripper demonstrations), human-verified structured physical annotations, and LLM-judge scoring on seven physical dimensions. The paper reports Physis top among 11 third-person strategies at 74.07.

## Basic information

**Short name**：PhysCapBench

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Full name**：PhysCapBench: A Cross-Domain Benchmark for Physically Grounded Video Captioning

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Version**：arXiv:2611.16424v1 technical report; 500 videos or demonstrations in each of three domains

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Paper version**：arXiv:2611.16424v1 (first submitted 2026-11-12)

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Release date**：2026-11-12

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Tags**：video captioning; physical world understanding; embodied manipulation; world-model data

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under the arXiv non-exclusive distribution license. Data and code licenses follow the official repository.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.16424

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Code**：The official code repository is hfwang2001/PhysCapBench on GitHub. It contains the evaluation scripts and the leaderboard documentation.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Dataset**：The dataset is hosted on Hugging Face at https://huggingface.co/datasets/hfwang01/PhysCapBench.

Sources: [1](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

**Homepage**：https://hfwang2001.github.io/physcapbench-site/

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Paper title**：PhysCapBench: A Cross-Domain Benchmark for Physically Grounded Video Captioning

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Beijing Academy of Artificial Intelligence

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Partners**：Peking University, Tsinghua University, Beihang University, Physis

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Authors**：Haofeng Wang, Pengcheng Wen, Ruiqi Li, Yuhao Zhang, Tiange Zhang, Boren Zheng, Xuanyi Liu, Siyu Tao, Danni Yu, Gan Lin, Haocheng Tang, Tianzizhe Guo, Mingyuan Su, Boyuan Chen, Zhongyuan Wang (15 authors)

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Maintainer**：The code repository and the dataset page do not name a maintainer, and the README lists no individual maintainers. The code repository is owned by the GitHub account hfwang2001, and the dataset is published under the Hugging Face account hfwang01.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) [2](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

## Design goals

**Capabilities tested**：Evaluates whether video captions record physical information such as object motion, interactions and state evolution accurately and completely, as supervision for world-model pretraining and manipulation policies.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper argues that existing caption evaluation rarely focuses on physical content or covers third-person scenes, egocentric human manipulation and multi-view handheld-gripper demonstrations together, and presents itself as the first unified physical-caption benchmark across the three. A separate Physis-Lang work also uses the name PhysCapBench; they are different benchmarks.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

## Construction

**Question sources**：Third-person videos cover 8 primary physical categories and 16 scene categories; egocentric videos come from EgoDex, covering 118 tasks (four or five videos each) and 15 scenario groups with RGB and hand tracking, about 2.21 hours; the third domain is multi-view handheld-gripper demonstrations.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Author background**：The paper says seven professional data annotators performed the annotation and cross-checked each other's work. It does not describe the annotators' professional backgrounds.

Sources: [1](https://arxiv.org/html/2611.16424) (accessed 2026-12-15)

**Review process**：An evidence-grounded pipeline: domain-specific observations feed structured annotations of entities, events, states and relations, followed by human verification and cross-checking to produce human-verified physical references.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Quality control**：Annotation starts from automated draft generation and then goes through human verification. Seven annotators cross-checked each other's work, and all final annotations were checked manually against the source videos. Checks cover structure (entity and event references, frame ranges, timeline consistency) and human review of actors and state transitions, and the review decisions and field-level uncertainty flags are kept. The paper does not report inter-annotator agreement.

Sources: [1](https://arxiv.org/html/2611.16424) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16424) [2](https://github.com/hfwang2001/PhysCapBench) [3](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

## Data format

**Size**：500 videos or demonstrations in each of three domains, 1,500 in total

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Question types**：Open-ended video caption generation

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Modalities**：Video (single or synchronized multi-view) and text

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Languages**：English and Chinese. Third-person reference captions are in English, egocentric reference fields are bilingual, and handheld gripper data keeps its source-language fields.

Sources: [1](https://huggingface.co/datasets/hfwang01/PhysCapBench) [2](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Difficulty**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16424) [2](https://github.com/hfwang2001/PhysCapBench) [3](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

**Public and hidden split**：The official dataset card lists one split, named test, with 1.5k rows, which covers all 1,500 sequences. The README describes a single release of 1,500 sequences and does not mention a public or hidden partition.

Sources: [1](https://huggingface.co/datasets/hfwang01/PhysCapBench) [2](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

## Evaluation

**Metrics**：0 to 100 scores on seven physical evaluation dimensions, averaged into a caption score

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Scoring**：Reference-based: Doubao Seed 2.1 Pro serves as text judge (temperature zero, thinking disabled), giving each dimension an integer score and a short rationale against the reference caption and dimension annotations.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Prompt settings**：Captioning models receive only the videos, without reference annotations, and each video needs one non-empty caption submitted in JSONL format. The bundled generation example samples eight uniform frames per video, and the README says it is not an official captioning baseline; the README does not reproduce the judge prompt. The judge is doubao-seed-2-1-pro-260628 on the Ark endpoint, run at temperature zero with thinking disabled, and it receives the candidate caption, the per-dimension references and physical-dimension definitions, and returns an integer from 0 to 100 with a brief rationale for each applicable dimension. Extra details absent from the reference get neither credit nor penalty unless they contradict it.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) [2](https://arxiv.org/html/2611.16424) (accessed 2026-12-15)

**Official scripts**：The official evaluation code is in the GitHub repository hfwang2001/PhysCapBench, with bench.py as the entry point and the commands download, validate, template, generate, and score. It requires Python 3.10 or later, with dependencies in requirements.lock.txt, and FFmpeg is optional for the generation example. Scoring writes scores.jsonl, summary.json, per-sample receipts, and run.lock.json, and the default judge is doubao-seed-2-1-pro-260628; the README requires that any other model or endpoint be reported as an alternative evaluator.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Comparability note**：The README states that the released evaluator uses revised references and seven-dimension numeric aggregation, and that the historical tables in the report are not results for this revised release. The dataset card likewise warns that the historical paper tables should not be treated as scores under this exact release. The leaderboard page also says its scores are not a rerun under this protocol, and any alternative judge model or endpoint must be reported as an alternative evaluator.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) [2](https://huggingface.co/datasets/hfwang01/PhysCapBench) [3](https://hfwang2001.github.io/PhysCapBench/) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Latest data version**：The README pins the data to revision 4b1872201558c6fb5e231f5be2b843ed16b2e105.

Sources: [1](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-12 07:33:09 UTC.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16424) [2](https://github.com/hfwang2001/PhysCapBench) [3](https://huggingface.co/datasets/hfwang01/PhysCapBench) [4](https://hfwang2001.github.io/PhysCapBench/) (accessed 2026-12-15)

**Contamination and disputes**：Scoring relies on a single LLM judge. The top-scoring Physis strategy shares its name with one of the author affiliations (Physis), which matters when reading the ranking.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.16424) [2](https://github.com/hfwang2001/PhysCapBench) [3](https://huggingface.co/datasets/hfwang01/PhysCapBench) [4](https://hfwang2001.github.io/PhysCapBench/) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Official board**：The official leaderboard is at https://hfwang2001.github.io/PhysCapBench/, the address that both the README and the leaderboard page point to. The page offers a results.json file and a document describing the evaluation scope.

Sources: [1](https://hfwang2001.github.io/PhysCapBench/) [2](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://hfwang2001.github.io/PhysCapBench/) [2](https://github.com/hfwang2001/PhysCapBench) [3](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

**Results snapshot**：Author-run. Among 11 captioning strategies in the third-person domain, Physis scores highest at 74.07, LingBot Temporal 72.91 and Meta 54.32; Physis leads five of the seven dimensions. The authors also test downstream utility through video reconstruction and manipulation-policy fine-tuning.

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Coverage note**：The leaderboard currently lists 7 egocentric captioning strategies and 11 third-person captioning strategies. The handheld gripper tab reads “Data ready. Results to come.”, and the technical report publishes no caption-strategy leaderboard for that domain. The results are report-version figures that the page says are not a rerun under the revised protocol, and no snapshot date is shown.

Sources: [1](https://hfwang2001.github.io/PhysCapBench/) [2](https://github.com/hfwang2001/PhysCapBench) (accessed 2026-12-15)

## Contact

**Public email**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Code discussion**：Code discussion takes place in the GitHub repository's Issues, which showed 0 open issues at the time of access. The page gives no guidance for filing an issue, and the “New issue” button leads to a sign-in page. The dataset page has one discussion.

Sources: [1](https://github.com/hfwang2001/PhysCapBench/issues) [2](https://huggingface.co/datasets/hfwang01/PhysCapBench) (accessed 2026-12-15)

**Official social accounts**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Privacy policy**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.16424

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Checksum**：65b0952157fc7e81d37d38ba18042b5c03ea39f6fdce9e22bbeec806e634f4cb

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**File size**：23321878

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

**Other documents**：The paper's first page links the website, code and Hugging Face; project page: https://hfwang2001.github.io/physcapbench-site/

Sources: [1](https://arxiv.org/abs/2611.16424) [2](https://arxiv.org/pdf/2611.16424) [3](https://hfwang2001.github.io/physcapbench-site/) (accessed 2026-11-16)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 19 fields from the official release pages.
