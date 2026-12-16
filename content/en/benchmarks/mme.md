# MME

A broad evaluation of perception and cognition in multimodal large language models, with hand-written instruction-answer pairs.

## Basic information

**Short name**：MME

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Full name**：MME: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Version**：arXiv:2306.13394 v5，2025-10-24

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Paper version**：v5, 2025-10-24; v1 submitted 2023-06-23

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Release date**：2023-06-23

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Tags**：multimodal; perception; cognition

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**License**：The official paper, GitHub repository and project page state no license for the benchmark data or code. The license link on the paper page points to the arXiv non-exclusive distribution license v1.0. The project page says the website itself is under CC BY-SA 4.0 and gives no license for the benchmark data or code. The Hugging Face mirror card is tagged apache-2.0 and was uploaded by the user darkyarding.

Sources: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [4](https://huggingface.co/datasets/darkyarding/MME) (accessed 2026-12-15)

**Paper or report**：https://arxiv.org/abs/2306.13394

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Code**：https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Dataset**：The README on the Evaluation branch of the official GitHub repository links the data download to MME_Benchmark_release_version.zip in the Hugging Face dataset darkyarding/MME. That dataset was uploaded by the user darkyarding, and its card shows one default subset with a test split of 2374 rows. The Dataset entry on the project page points to the data section of the same GitHub repository.

Sources: [1](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://huggingface.co/datasets/darkyarding/MME) [4](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Homepage**：The official project page is https://mme-benchmark.github.io/home_page.html. The page is titled MME, is credited to the MME Team, hosts a leaderboard, and links to the GitHub code repository and its data section. Its paper link points to arXiv:2306.13549, which is A Survey on Multimodal Large Language Models and not the benchmark paper arXiv:2306.13394.

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://arxiv.org/abs/2306.13549) (accessed 2026-12-15)

**Paper title**：MME: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

## Origin and maintenance

**Initiators**：Not disclosed

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Partners**：The author affiliations listed in the paper are Nanjing University (State Key Laboratory for Novel Software Technology and School of Intelligence Science and Technology), Tencent Youtu Lab, Xiamen University, and CASIA, which is marked only under Ran He. The pages do not describe collaboration between these institutions separately.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Authors**：Chaoyou Fu、Peixian Chen、Yunhang Shen、Yulei Qin、Mengdan Zhang、Xu Lin、Jinrui Yang、Xiawu Zheng、Ke Li、Xing Sun、Yunsheng Wu、Rongrong Ji、Caifeng Shan、Ran He

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Maintainer**：The project page is credited to the MME Team and links to the GitHub repository, whose owner account is BradyFU. The paper marks Chaoyou Fu as Project Leader. The pages do not state the organization or identity of the maintainer.

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Funders**：The paper's funding statement lists the National Natural Science Foundation of China (grants 62506158 and 62441234), the Fundamental Research Funds for the Central Universities, the AI & AI for Science Project of Nanjing University (No. 2024300529), and the CCF-Tencent Rhino-Bird Open Research Fund.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Perception and cognition in multimodal large language models.

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Gap in prior benchmarks**：The paper argues that traditional multimodal datasets may not reflect the emergent abilities of MLLMs, and that since training sets are no longer unified, it is hard to confirm that a model has not trained on the test data. Open-ended evaluations are either not public or small, with one cited example of only 50 images. Benchmarks that target a single aspect, such as object hallucination, cannot provide a comprehensive evaluation. Scoring open-ended answers with GPT or by hand risks inaccuracy and subjectivity.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

## Construction

**Question sources**：All instruction-answer pairs were manually designed, and for public datasets only the images were used, not their original annotations. The four coarse-grained subtasks (existence, count, position and color) use images from COCO. The fine-grained images come from public datasets including MovieNet, DeepArt, the visual arts retrieval work by Mao et al., Places and Google Landmarks v2, but the paper does not map them to individual subtasks, and the celebrity dataset is not named. The 20 OCR images are taken from a paper on curved scene text detection by Liu et al. (2019). Commonsense reasoning images were photographed manually or generated by diffusion models, and the numerical calculation, text translation and code reasoning images were photographed manually.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Author background**：Not disclosed

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Review process**：Not disclosed

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Quality control**：The paper does not describe any review or verification process. The control measures it mentions are that instructions and answers are manually designed with only images reused from public datasets, that the OCR subtask uses only relatively simple samples, and that celebrity questions draw a red box around a person whose face is clearly visible.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Decontamination**：The paper says all instruction-answer pairs were written by hand to avoid leakage from public datasets.

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

## Data format

**Size**：14 subtasks

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Question types**：Each image is paired with two yes/no questions, one with the answer yes and one with the answer no, and each instruction is a short question followed by 'Please answer yes or no.' The four coarse-grained subtasks (existence, count, position and color) each have 30 images and 60 instruction-answer pairs. OCR has 20 images and 40 pairs, commonsense reasoning has 70 images and 140 pairs, and numerical calculation, text translation and code reasoning each have 20 images and 40 pairs. Poster has 147 images, celebrity 170, scene 200, landmark 200 and artwork 200, and the text gives only these image counts, with no pair counts for these five subtasks. Of the 14 subtasks, 10 are perception and 4 are cognition.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Modalities**：Inputs are an image and a text instruction, and answers are text. The Hugging Face mirror card also lists the modalities as image and text.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://huggingface.co/datasets/darkyarding/MME) (accessed 2026-12-15)

**Languages**：The instructions and examples are in English, and each instruction ends with the fixed suffix 'Please answer yes or no.' The paper's text does not explicitly state the instruction language. The text translation subtask asks for Chinese text in images to be translated into English.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Difficulty**：The paper says it deliberately uses simple items: the OCR subtask keeps only relatively simple samples, numerical calculation items such as addition and multiplication are described as relatively easy, and text translation and code reasoning are described as basic. It expects commonsense items to be solvable in a zero-shot setting and defines no formal difficulty levels.

Sources: [1](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

**Public and hidden split**：The paper says the data are released at its project page, which links to the GitHub repository. The paper does not mention a hidden test set or a public and hidden split. The Hugging Face mirror card uploaded by the user darkyarding shows only a test split of the default subset, with 2374 rows.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://huggingface.co/datasets/darkyarding/MME) (accessed 2026-12-15)

## Evaluation

**Metrics**：The benchmark uses two metrics, Accuracy and Accuracy+. Accuracy is counted per question, and Accuracy+ counts an image only when both of its questions are answered correctly. Each subtask score is the sum of Accuracy and Accuracy+, with a maximum of 200; the 10 perception subtasks total 2000 and the 4 cognition subtasks total 800. Random guessing gives baselines of 50% and 25%.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (accessed 2026-12-15)

**Scoring**：Each question is judged correct or incorrect by its yes or no answer. The official evaluation script takes the answer from the beginning of each generated response rather than the whole response. The README update log records a change to the answer-extraction method in June 2023.

Sources: [1](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (accessed 2026-12-15)

**Prompt settings**：Each question consists of a short question followed by 'Please answer yes or no.' The paper says the uniform short instructions are meant to allow fair comparison without prompt engineering. Models are tested zero-shot.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Official scripts**：The tools directory of the Evaluation branch of the official GitHub repository provides the evaluation tool archive tools/eval_tool.zip. The README update log records that an automated evaluation script was released in June 2023.

Sources: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

**Comparability note**：The paper and the project page give no separate comparability note and only stress that the uniform short instructions support fair comparison. The two pages differ on the number of models: the paper's text says 30 models were evaluated, while the project page says over 50. The README records a change to the answer-extraction method in June 2023, and records that GPT-4V scored zero on the celebrity subtask because it refused to answer those questions.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [4](https://huggingface.co/datasets/darkyarding/MME) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [3](https://huggingface.co/datasets/darkyarding/MME) [4](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Paper revisions**：The arXiv record lists five versions: v1 was submitted on June 23, 2023, v2 on July 2, 2023, v3 on December 6, 2023, v4 on March 17, 2024, and v5 on October 24, 2025. The page does not describe the changes in each version. The comments field reads 'NeurIPS DB 2025 Spotlight'.

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Saturation**：The paper's abstract says the evaluated models show substantial room for improvement. The pages give no saturation assessment.

Sources: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Contamination and disputes**：On contamination, the paper says the instructions and answers were written by hand and only images come from public datasets. It also states that even if a model has seen COCO images, the hand-written pairs are not in its training set. On recorded issues, the README notes that GPT-4V refuses to answer questions involving individuals, so it received a zero score on the celebrity subtask.

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

**Related benchmarks**：The related-projects entries on the project page are Video-MME (https://github.com/BradyFU/Video-MME) and the Awesome-MLLM repository. The page does not say that either is a derivative of MME.

Sources: [1](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

**Official board**：The official leaderboard is in the leaderboard section of the project page https://mme-benchmark.github.io/home_page.html, which lists the overall, perception, cognition and per-subtask scores. The README of the Evaluation branch of the GitHub repository also has per-subtask leaderboard tables: https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation.

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Results snapshot**：The paper evaluates 30 multimodal large language models.

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Coverage note**：The project page leaderboard shows entries such as Qwen-VL-Max, TeleMM and MiniCPM-V 2.6, and the page states neither the total number of entries nor a leaderboard date. The README separates the results of available models from the Unavailable Version, which points to the Evaluation-PrivateModel branch and covers private models. The paper's text says 30 models were evaluated, while the project page says over 50.

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://arxiv.org/html/2306.13394) (accessed 2026-12-15)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (accessed 2026-12-15)

**Code discussion**：The GitHub repository page has an Issues tab, which showed a count of 48 when checked. Neither the README nor the project page says that MME questions should be filed there.

Sources: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [3](https://mme-benchmark.github.io/home_page.html) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2306.13394

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2306.13394) (accessed 2026-12-15)

**Other documents**：The evaluation tool archive tools/eval_tool.zip, the BibTeX citation file images/bib_mme.txt, and the dataset diagram, leaderboard diagram and results chart in the images directory.

Sources: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (accessed 2026-12-15)

## Changelog

2026-12-15: Initial filing; 2026-12-15: Filled 35 fields from the official release pages.
