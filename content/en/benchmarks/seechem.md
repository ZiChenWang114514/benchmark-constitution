# SeeChem

Checks whether vision-language models can identify spatial relations, apply chemical rules, and integrate them, using the same 3D molecules. Across 320 molecular parents there are 1,580 spatial-relation questions, 2,241 rule-application questions, and 1,600 integrated-reasoning questions. The paper evaluates 13 vision-language models.

## Basic information

**Short name**：SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Full name**：SeeChem: a diagnostic benchmark for 3D chemical reasoning in vision-language models

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Version**：arXiv:2612.14655v1

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper version**：arXiv:2612.14655v1（2026-12-09）

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Release date**：2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Section**：Chemistry

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Tags**：3D molecules; stereochemistry; conformation and reaction geometry

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.14655

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Code**：https://github.com/seechem/SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) [4](https://github.com/seechem/SeeChem) [5](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [6](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) (accessed 2026-12-11)

**Dataset**：https://huggingface.co/datasets/AI4Chem-Research/SeeChem

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) [4](https://github.com/seechem/SeeChem) [5](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [6](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) (accessed 2026-12-11)

**Homepage**：https://seechem.github.io/

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper title**：SeeChem: A Diagnostic Benchmark for 3D Chemical Reasoning in Vision-Language Models

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Sun Yat-sen University

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Partners**：Shandong Normal University, Nanyang Technological University, University of Oxford, Huawei Technologies, Peng Cheng Laboratory

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Authors**：Mingxian Li, Kun Xiang, and Xiao Dong (equal contribution; Xiao Dong is a corresponding author), Haoyuan Li, Zhen-Hua Zhao, Jingbin Tan, Terry Jingchen Zhang, Haiyang Hu, Yangle Fang, Kunkun Liu, Changzheng Zhang, Dandan Tu (corresponding), Xiaodan Liang (corresponding)

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Maintainer**：The official pages do not name a maintaining person or team. The dataset is hosted under the Hugging Face organization AI4Chem-Research, and the code and evaluation data are published under the GitHub account seechem.

Sources: [1](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [2](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [3](https://github.com/seechem/SeeChem) [4](https://seechem.github.io/) (accessed 2026-12-15)

**Funders**：The paper's acknowledgments list the following support: the National Key Research and Development Program of China (2024YFE0203100), the Scientific Research Innovation Capability Support Project for Young Faculty (No. ZYGXQNJSKYCXNLZCXM-I28), the National Natural Science Foundation of China under Grant No. 62476293, the Shenzhen Science and Technology Program (Grant No. QNXMA20250701093544048), the Major Key Projects of PCL (PCL2025A12-2), and the General Embodied AI Center of Sun Yat-sen University.

Sources: [1](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Three stages on shared molecular instances: spatial-relation identification, chemical-rule application, and integrated chemical reasoning, covering stereochemistry (CIP priority and Re/Si faces) and conformation and reaction geometry (torsional preferences, E2 antiperiplanar geometry, Bürgi–Dunitz attack geometry)

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper says existing chemistry benchmarks mainly cover molecular graphs, 2D structures, spectroscopy, and experimental procedures, leaving 3D molecular reasoning underexplored

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Construction

**Question sources**：Each molecular parent anchors paired questions that share structure and geometric context

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Author background**：Affiliations include Sun Yat-sen University, Shandong Normal University, Nanyang Technological University, the University of Oxford, Huawei, and Peng Cheng Laboratory

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Review process**：A panel of 20 chemistry graduate students reviewed 5,436 candidate questions and removed 15 of them (6 for viewpoint, 6 for wording, 3 for labeling), keeping 5,421. The paper has been accepted to the AAAI 2027 Main Technical Track.

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://arxiv.org/abs/2612.14655) (accessed 2026-12-15)

**Quality control**：Parent-level screening checks include a valid RDKit object, canonical representation, at least one 3D conformer, local-site screening, visual-separability scoring, and within-task canonical SMILES deduplication, and task-specific validators recompute stereochemistry, dihedrals and attack angles, with ambiguous or inconsistent items excluded. Rendering checks confirm that atoms are visible and spatially distinguishable, using distances, bond orientations and dihedrals. Release checks cover unique IDs, alignment between payload and metadata, content checksums, and the exclusion of parent groups that lack Stage 3 items.

Sources: [1](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

**Decontamination**：The paper does not describe any contamination check against model training data or any decontamination step. The molecules come from the public databases GEOM-Drugs and PubChem3D, and the only deduplication described is canonical SMILES deduplication within each task.

Sources: [1](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

## Data format

**Size**：320 molecular parents; 1,580 spatial-relation questions, 2,241 chemical-rule questions, and 1,600 integrated-reasoning questions

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Question types**：Three-stage diagnostic questions: spatial relations, chemical rules, and integrated chemical reasoning

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Modalities**：3D molecular visual input and text

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Languages**：The Hugging Face dataset card lists the language as English (en), and the prompts given in the paper are in English. The homepage offers a Simplified Chinese interface, which concerns the documentation and not the question language. The paper does not separately state its language coverage.

Sources: [1](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [2](https://arxiv.org/html/2612.14655v1) [3](https://seechem.github.io/) (accessed 2026-12-15)

**Difficulty**：The paper does not grade or calibrate difficulty, and its three stages are diagnostic layers rather than difficulty levels. As a reference point, the paper gives a human baseline from 20 chemistry graduate students, with at least 3 students answering each item and majority vote used, giving 95.19%, 92.59% and 85.38% for Stages 1, 2 and 3, and a Fleiss kappa of 0.82. The Hugging Face dataset viewer shows a level column whose previewed rows all equal 1, and the dataset card does not describe difficulty.

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) (accessed 2026-12-15)

**Public and hidden split**：The paper describes one set of 5,421 questions, the dataset card provides three test splits named stage1, stage2 and stage3, and neither describes a public or hidden split. The homepage states that the dataset and code links require access from the project owners during release preparation, and the README says the Hugging Face dataset and the GitHub release need repository access.

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [3](https://github.com/seechem/SeeChem) [4](https://seechem.github.io/) (accessed 2026-12-15)

## Evaluation

**Metrics**：The main metric is strict accuracy, meaning overall accuracy across all 5,421 questions, broken down by task and by stage. The homepage calls the Table 2 scores, such as 25.60% for Qwen3-VL-32B, overall strict accuracy, and uniform guessing gives a chance level of 25% on the 2,509 four-choice questions. Section 4.1 of the paper requires every required field to match the reference, while Table 12 also lists field-level accuracy for structured JSON answers.

Sources: [1](https://seechem.github.io/) [2](https://arxiv.org/html/2612.14655v1) [3](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Scoring**：A response is scored correct when it satisfies the required output format and agrees with the reference on each required field. The scorer uses the metadata file as its evaluation set and counts questions with no prediction as missing, while a failed API call counts as incorrect and contributes zero correct fields. The paper reports format violations in 0.76% of nonempty GPT-5.5 responses and 3.58% of nonempty Qwen3-VL-32B responses, and does not say how missing answers are handled.

Sources: [1](https://github.com/seechem/SeeChem) [2](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

**Prompt settings**：The multiple-choice instruction asks the model to choose the correct answer from A, B, C and D, and requires a single JSON object such as {"answer": "A"} with no explanation, Markdown or text outside the JSON. The JSON schemas for structured questions appear only as an image (Figure 4) in the paper, so their exact text is not reproduced there, and inference is zero-shot with temperature 0.0, top-p 1.0, sampling disabled, no chemical tools and no demonstrations. The API runner sends the original prompt and the ordered images as data URLs to a vision-capable OpenAI-compatible /chat/completions endpoint. The paper does not state a maximum output length, while the repository's smoke example command sets the cap on newly generated tokens to 512.

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Official scripts**：The repository's evaluation directory provides the scorer and optional inference runners. evaluation/quickstart.py is a quick check that needs Python 3.10 or later and no model download or API key, and its expected result is 2 correct, 2 parseable and 1 inference failure. The local inference runner is evaluation/inference/run_vlm_seechem_eval.py for an external checkpoint, the API runner is evaluation/inference/run_api_seechem_eval.py, and the scorer is evaluation/scoring/score_mixed_outputs.py. The data/build directory contains dataset preparation scripts, and rerunning the API runner skips successful records and retries failed ones.

Sources: [1](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Comparability note**：According to the README, reproducing historical API scores needs the provider's original deployment and request settings. Sections 4.2 and 5 of the paper use the name GPT-6-Sol, while Table 2 uses GPT-5.5, so the naming is inconsistent.

Sources: [1](https://github.com/seechem/SeeChem) [2](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [2](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [3](https://github.com/seechem/SeeChem) [4](https://seechem.github.io/) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.14655v1

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-09

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Saturation**：The paper makes no saturation claim. The paper notes that no model exceeds 40% average accuracy, and human majority-vote accuracy is above 85% in all three stages (figures are in the difficulty field).

Sources: [1](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

**Contamination and disputes**：The paper does not describe any check for contamination against model training data. The dataset card states that this copy keeps known inconsistencies between some frozen prompts and output schemas, and that licensing and redistribution review for the combined dataset is still pending. The GitHub README states that a release audit flagged 17 mismatches between prompts and output schemas. In addition, the paper's input comparison uses only 699 Stage 2 questions and 480 Stage 3 questions, and the paired 95% intervals in the viewpoint test include zero.

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [3](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://seechem.github.io/) [2](https://github.com/seechem/SeeChem) [3](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://seechem.github.io/) [2](https://github.com/seechem/SeeChem) [3](https://arxiv.org/html/2612.14655v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://seechem.github.io/) [2](https://github.com/seechem/SeeChem) [3](https://arxiv.org/abs/2612.14655) (accessed 2026-12-15)

**Results snapshot**：The paper evaluates 13 vision-language models (2 closed-source and 11 open-source) and describes fragmented 3D molecular reasoning. Individual model scores were not transcribed cell by cell in this filing

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Coverage note**：Results are the authors' evaluation of 13 vision-language models, not an independently maintained public leaderboard

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2612.14655v1) [2](https://seechem.github.io/) [3](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Code discussion**：https://github.com/seechem/SeeChem/issues

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) [4](https://github.com/seechem/SeeChem) [5](https://huggingface.co/datasets/AI4Chem-Research/SeeChem) [6](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) (accessed 2026-12-11)

**Official social accounts**：Not disclosed

Sources: [1](https://seechem.github.io/) [2](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://seechem.github.io/) [2](https://github.com/seechem/SeeChem) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.14655

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Checksum**：c92a8739312f7bf2a26ac5a3c3496b08c87e9974dd7d266a35a5e1991267837d

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**File size**：4270346

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.14655) [2](https://arxiv.org/pdf/2612.14655) [3](https://seechem.github.io/) (accessed 2026-12-11)

**Other documents**：Besides the paper PDF, the official files include release_meta.json, which the dataset card cites for source and Parquet hash information; the GitHub evaluation data release, which contains eval.jsonl, scoring.json, 380 PNG images and a checksum manifest; and a construction and composition figure on the homepage, in SVG and PDF formats. The repository's examples/smoke directory holds a small set of questions, images and example outputs.

Sources: [1](https://huggingface.co/datasets/AI4Chem-Research/SeeChem/blob/main/README.md) [2](https://github.com/seechem/SeeChem/releases/tag/evaluation-data) [3](https://github.com/seechem/SeeChem) [4](https://seechem.github.io/) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-11: Added the GitHub and Hugging Face dataset URLs from the official homepage.; 2026-12-15: Filled 22 fields from the official release pages.
