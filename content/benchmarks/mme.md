# MME

多模态大模型的感知与认知综合评测，指令与答案为人工设计。

## 基本信息

**简称**：MME

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**全称**：MME: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**基准版本**：arXiv:2306.13394 v5，2025-10-24

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**论文版本**：v5，2025-10-24；v1 于 2023-06-23 提交

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**发布日期**：2023-06-23

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**主板块**：多模态

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**领域标签**：多模态；感知；认知

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**许可证**：官方论文、GitHub 仓库与项目页面均未声明基准数据或代码的许可证。论文页面的许可入口指向 arXiv 非独占分发许可 v1.0。项目页面称网站本身采用 CC BY-SA 4.0，并未说明基准数据或代码的许可。Hugging Face 镜像数据卡标注为 apache-2.0，上传者为用户 darkyarding。

来源: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [4](https://huggingface.co/datasets/darkyarding/MME) (访问 2026-12-15)

**论文或技术报告**：https://arxiv.org/abs/2306.13394

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**官方代码**：https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**数据地址**：GitHub 仓库 Evaluation 分支的 README 把数据下载链接指向 Hugging Face 上 darkyarding/MME 数据集中的 MME_Benchmark_release_version.zip。该数据集由用户 darkyarding 上传，数据卡显示 default 子集下有一个 test 划分，共 2374 行。项目页面的 Dataset 入口指向同一 GitHub 仓库的数据部分。

来源: [1](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://huggingface.co/datasets/darkyarding/MME) [4](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**官方主页**：官方项目页面为 https://mme-benchmark.github.io/home_page.html。页面标题为 MME，署名 MME Team，设有排行榜，并链接到 GitHub 代码仓库与数据部分。页面中的论文链接指向 arXiv:2306.13549，该编号对应的是 A Survey on Multimodal Large Language Models，与本基准论文 arXiv:2306.13394 不是同一篇。

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://arxiv.org/abs/2306.13549) (访问 2026-12-15)

**论文题名**：MME: A Comprehensive Evaluation Benchmark for Multimodal Large Language Models

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

## 发起与维护

**发起方**：未公开

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**协作机构**：论文署名的作者单位包括南京大学（软件新技术国家重点实验室、智能科学与技术学院）、腾讯优图实验室（Tencent Youtu Lab）、厦门大学，以及 CASIA（仅标注在 Ran He 名下）。页面未单独说明各机构之间的协作关系。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**作者**：Chaoyou Fu、Peixian Chen、Yunhang Shen、Yulei Qin、Mengdan Zhang、Xu Lin、Jinrui Yang、Xiawu Zheng、Ke Li、Xing Sun、Yunsheng Wu、Rongrong Ji、Caifeng Shan、Ran He

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**当前维护方**：项目页面署名 MME Team 并链接到 GitHub 仓库，该仓库的拥有者账号为 BradyFU。论文将 Chaoyou Fu 标注为 Project Leader。页面未写明维护方的机构或身份。

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**资助方**：论文资助声明列出：国家自然科学基金（项目编号 62506158 与 62441234）、中央高校基本科研业务费专项资金、南京大学 AI 与 AI for Science 项目（编号 2024300529），以及 CCF-Tencent Rhino-Bird Open Research Fund。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

## 设计目标

**要测的能力**：多模态大模型的感知与认知能力。

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**现有基准的缺口**：论文指出，传统多模态数据集未必能反映多模态大模型的涌现能力，且训练集已不再统一，难以确认模型是否训练过测试数据。开放式评测要么不公开，要么规模很小，文中举例的数据仅 50 张图。只针对单一方面的基准（如物体幻觉）无法做全面评测。用 GPT 或人工给开放式回答打分则有不准确和主观的问题。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

## 构建方式

**题目来源**：所有指令与答案对均为人工设计，公开数据集只取图像，不沿用其原始标注。粗粒度的存在性、计数、位置和颜色四个子任务的图像来自 COCO。细粒度子任务的图像取自 MovieNet、DeepArt、Mao 等人的视觉艺术检索工作、Places 与 Google Landmarks v2 等公开数据集，论文未逐一对应到各子任务，名人子任务的数据集也未写明。OCR 的 20 张图取自 Liu 等人（2019）关于弯曲场景文字检测的论文；常识推理的图像为人工拍摄或扩散模型生成，数值计算、文本翻译和代码推理的图像为人工拍摄。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**出题人背景**：未公开

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**审核流程**：未公开

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**质量控制**：论文没有描述审核或校验流程。文中提到的控制措施包括：指令与答案手工设计、公开数据集只取图像；OCR 子任务只选相对简单的样本；名人题在面部清晰可见的人物上画红框。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**去污染**：论文称指令与答案均为人工设计，以避免直接使用公开数据集造成泄漏。

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

## 数据形式

**题量**：14 个子任务

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**题型**：每张图配两道是非题，标准答案分别为 yes 与 no，指令为一句简短问题加“Please answer yes or no.”。粗粒度的存在性、计数、位置、颜色四个子任务各 30 张图、60 个指令答案对；OCR 20 张图、40 个指令答案对；常识推理 70 张图、140 个指令答案对；数值计算、文本翻译、代码推理各 20 张图、40 个指令答案对。海报 147 张图、名人 170 张图、场景 200 张图、地标 200 张图、艺术品 200 张图，正文只给出图片数，未给出这五个子任务的指令答案对数。14 个子任务中，感知 10 个，认知 4 个。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**模态**：输入为图像与文字指令，回答为文字。Hugging Face 镜像数据卡同样标注模态为图像与文本。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://huggingface.co/datasets/darkyarding/MME) (访问 2026-12-15)

**语言**：指令与示例均为英文，指令后缀统一为“Please answer yes or no.”。论文正文未明确声明指令语言。文本翻译子任务要求把图中的中文文字译为英文。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**难度**：论文称刻意选用简单样本：OCR 只选相对简单的样本，数值计算（如加法和乘法）被描述为相对简单，文本翻译与代码推理被描述为基础题。论文预期常识推理题可在零样本设置下完成，并未定义正式的难度等级。

来源: [1](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

**公开与隐藏划分**：论文称数据发布于其项目页面，该页面链接到 GitHub 仓库；论文中未提及隐藏测试集或公开与隐藏划分。由用户 darkyarding 上传的 Hugging Face 镜像数据卡只显示 default 子集的 test 划分，共 2374 行。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://huggingface.co/datasets/darkyarding/MME) (访问 2026-12-15)

## 评测方法

**指标**：使用 Accuracy 与 Accuracy+ 两个指标。Accuracy 按单个问题统计，Accuracy+ 只在同一张图的两道题都答对时才计入。每个子任务分数为两者之和，满分 200；感知 10 个子任务合计满分 2000，认知 4 个子任务合计满分 800。随机猜测的基线分别为 50% 与 25%。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (访问 2026-12-15)

**评分方式**：每个问题按 yes 或 no 判定对错。官方评测脚本取生成回答开头的答案参与判断，而不是整段回答。README 的更新记录显示，2023 年 6 月答案抽取方式有过改动。

来源: [1](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (访问 2026-12-15)

**提示设置**：每个问题由一句简短问题加“Please answer yes or no.”组成。论文称统一的简短指令旨在不依赖提示工程的前提下公平比较各模型。模型以零样本方式测试。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**官方评测脚本**：官方 GitHub 仓库 Evaluation 分支的 tools 目录提供评测工具压缩包 tools/eval_tool.zip。README 的更新记录显示，2023 年 6 月发布了自动评测脚本。

来源: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

**可比性说明**：论文与项目页面未给出单独的可比性说明，只强调统一的简短指令有助于公平比较。两处对模型数量的表述不同：论文正文称评测了 30 个模型，项目页面称 50 多个。README 记录 2023 年 6 月改动过答案抽取方式，并记录 GPT-4V 因拒答名人题在名人子任务中记为零分。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [4](https://huggingface.co/datasets/darkyarding/MME) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [3](https://huggingface.co/datasets/darkyarding/MME) [4](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**论文修订**：arXiv 版本记录共五个版本：v1 于 2023 年 6 月 23 日提交，v2 于 2023 年 7 月 2 日，v3 于 2023 年 12 月 6 日，v4 于 2024 年 3 月 17 日，v5 于 2025 年 10 月 24 日。页面未说明各版本的改动内容。备注字段写有“NeurIPS DB 2025 Spotlight”。

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**饱和情况**：论文摘要称，被评测的模型表现显示仍有较大提升空间。页面未给出关于基准饱和的判断。

来源: [1](https://arxiv.org/abs/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**污染与争议**：污染方面，论文称指令与答案均为人工编写，公开数据集只取图像。论文还称，即使模型见过 COCO 图像，人工编写的指令答案对也不在其训练集中。问题记录方面，README 记录 GPT-4V 因拒答涉及个人的问题，在名人子任务中记为零分。

来源: [1](https://arxiv.org/html/2306.13394) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

**衍生基准**：项目页面的相关项目栏列出 Video-MME（链接为 https://github.com/BradyFU/Video-MME）与 Awesome-MLLM 仓库。页面未说明这些项目是 MME 的衍生版本。

来源: [1](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

## 榜单快照

**快照日期**：未公开

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

**官方榜**：官方榜单位于项目页面 https://mme-benchmark.github.io/home_page.html 的排行榜部分，列出总分、感知、认知及各子任务分数。GitHub 仓库 Evaluation 分支的 README 也有按子任务划分的榜单表格：https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation。

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**结果快照**：论文评测了 30 个多模态大模型。

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**覆盖说明**：项目页面榜单中可见的条目包括 Qwen-VL-Max、TeleMM、MiniCPM-V 2.6 等，页面未写明条目总数和榜单日期。README 将可用模型的结果与 Unavailable Version 分开，后者指向 Evaluation-PrivateModel 分支，涉及私有模型。论文正文称评测了 30 个模型，项目页面则称 50 多个。

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [3](https://arxiv.org/html/2306.13394) (访问 2026-12-15)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2306.13394) [2](https://mme-benchmark.github.io/home_page.html) [3](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (访问 2026-12-15)

**代码讨论**：GitHub 仓库页面设有 Issues 标签，抓取时计数为 48。README 与项目页面均未说明 MME 相关问题应在该处提交。

来源: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) [3](https://mme-benchmark.github.io/home_page.html) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://mme-benchmark.github.io/home_page.html) [2](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2306.13394

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2306.13394) (访问 2026-12-15)

**其他文件**：评测工具压缩包 tools/eval_tool.zip，BibTeX 引用文件 images/bib_mme.txt，另有 images 目录下的数据集示意图、榜单示意图与结果图。

来源: [1](https://github.com/BradyFU/Awesome-Multimodal-Large-Language-Models/tree/Evaluation) [2](https://raw.githubusercontent.com/BradyFU/Awesome-Multimodal-Large-Language-Models/Evaluation/README.md) (访问 2026-12-15)

## 变更记录

2026-12-15：初次收录；2026-12-15：按官方发布页补全 35 个字段。
