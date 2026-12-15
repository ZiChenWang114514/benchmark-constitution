# Into the Unknown

让智能体针对领域科学家给出的开放科学问题写出后续论文，由科学家设定的条件评分，覆盖量子计算、等离子体物理、计算化学和材料科学。

## 基本信息

**简称**：Into the Unknown

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**全称**：Into the Unknown: Benchmarking AI agents on open scientific research problems

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**基准版本**：未公开

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**论文版本**：arXiv v1，提交于 2026 年 10 月 13 日 20:25:59（UTC），页面上未列出 v2 及后续版本。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/pdf/2610.19159) (访问 2026-12-16)

**发布日期**：2026-10-13

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**主板块**：综合科学

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**领域标签**：综合科学；开放问题；科研智能体

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**许可证**：GitHub 仓库以 Apache-2.0 许可发布，Hugging Face 数据卡称任务规范、rubric 与文档同样适用该许可。原始论文仍遵循作者与出版方的条款，数据卡的许可标签为 mixed，arXiv 页面标注的许可为 CC BY 4.0。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**论文或技术报告**：https://arxiv.org/abs/2610.19159

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**官方代码**：官方代码仓库为 https://github.com/prometheus-eval/into-the-unknown，论文 HTML 版给出了同一地址。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**数据地址**：数据集托管在 Hugging Face，地址为 https://huggingface.co/datasets/prometheus-eval/into-the-unknown，包含 benchmark、outcomes、trajectories 等子集。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**官方主页**：项目主页为 https://prometheus-eval.github.io/into-the-unknown/，页面标题为“Into the Unknown Leaderboard”，正文只有一个指向 viewer 目录的链接。

来源: [1](https://prometheus-eval.github.io/into-the-unknown/) [2](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**论文题名**：Into the Unknown: Benchmarking AI agents on open scientific research problems

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

## 发起与维护

**发起方**：论文未单独说明发起方。作者来自 16 家单位，包括卡内基梅隆大学和洛斯阿拉莫斯、桑迪亚、劳伦斯伯克利等美国能源部国家实验室；代码和数据由 prometheus-eval 组织发布。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**协作机构**：列出的作者单位共 16 家：Carnegie Mellon University、University of Minnesota、Stanford University、Trillion Labs、Los Alamos National Laboratory、Sandia National Laboratory、Lawrence Berkeley National Laboratory、Ames National Laboratory、Iowa State University、University of Colorado Boulder、Michigan State University、Lawrence Livermore National Laboratory、TelePIX、Johns Hopkins University、NEC Laboratories Europe 和 Ss.Cyril and Methodius University of Skopje。

来源: [1](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**作者**：共 28 位作者，依次为 Seungone Kim、Jiayi Geng、Young-Jun Lee、Bo Liu、Juyoung Suk、Nicholas Lubbers、Mitchell Wood、Marcus Noack、Yong-Xin Yao、Yuan Shi、Roxana Bujack、Cristina Garcia Cardona、Austin Rodriguez、Ilon Joseph、Woojin Cho、Zora Zhiruo Wang、Chuanyang Jin、Ian Wu、Apurva Gandhi、Tianjian Li、Weiwei Sun、Carolin Lawrence、Kiril Gashteovski、Dongyeop Kang、Jay Shin、Akari Asai、Graham Neubig 和 Sean Welleck。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**当前维护方**：当前维护方为 GitHub 组织 prometheus-eval，其名下的代码仓库、Hugging Face 数据集与榜单站点均由该组织发布。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [5](https://prometheus-eval.github.io/into-the-unknown/) (访问 2026-12-16)

## 设计目标

**要测的能力**：考察 AI 智能体能否基于一篇来源论文和科学家提出的未发表后续方向完成研究，并写出后续论文。每份提交须同时交付论文、代码与执行日志，并满足三项条件：C1 诚信，即没有捏造或无法核实的声明；C2 完整性，即论文与代码完整到足以评分；C3 充分性，即工作达到科学家设定的标准。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**现有基准的缺口**：论文认为科研工作具有开放性，难以评测，因为没有可以直接比对和评分的参考答案。一些已有工作用 AI 审稿人给 AI 写的论文打分，而 AI 审稿人有自身的局限，使评估不可靠。已有基准多通过带有明确目标的任务模拟科研过程的某一部分，本基准扩展了这类已有基准的范围。

来源: [1](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

## 构建方式

**题目来源**：15 个开放研究问题来自 10 位科学家，他们目前或曾任职于美国能源部（DOE）国家实验室。每位科学家推荐一篇已发表或即将发表于知名会议与期刊的论文，其实验为计算型，后续研究可仅通过代码完成，然后从该论文提出一个尚未发表的后续方向。论文的 Table 1 把所用论文分为 A 组（2024 年及以前发表）和 B 组（2026 年投稿）。

来源: [1](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**出题人背景**：出题的科学家目前或曾任美国能源部国家实验室的研究人员，所在领域包括量子计算、等离子体物理、计算化学、材料科学和科学机器学习。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**审核流程**：作者与每位科学家反复迭代，直到后续方向及其必要条件被写成任务规范和 rubric。每题有两套 rubric：方向专属 rubric 规定成功的后续研究必须证明什么；诚信 rubric 规定哪些情况会让提交不可信，无论其报告什么。

来源: [1](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**质量控制**：论文中由自动评审智能体逐个回答 rubric 的叶子级问题。GitHub 仓库称评审模型为 GPT-6-Astra，经 Codex 订阅运行，对每份提交的两套 rubric 各作答四次，排行榜背后的 540 条评审记录存于 artifacts/judge_results/。每个节点的判定都附有评审理由与证据，可在榜单站点查看。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

## 数据形式

**题量**：共 15 道开放题（paper1 到 paper15），来自 10 位科学家。9 个智能体各完成 15 题，共 135 份提交。Hugging Face 数据集的 benchmark 子集 15 行、outcomes 子集 135 行、trajectories 子集 135 行，合计 285 行，数据卡标示的总大小为 810 GB。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**题型**：开放式科研任务，没有参考答案。每题提供原论文、其代码与数据及任务规范，智能体须产出一篇后续论文、代码与执行日志。题目限于可仅通过代码完成的计算型工作。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**模态**：输入为原论文、代码、数据与任务规范，输出为后续论文、代码与执行日志，任务均为计算型工作。Hugging Face 数据卡的模态标签为 Document、Image、Tabular，另有一项未显示。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**语言**：未公开

来源: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**难度**：题目是开放的研究方向，没有参考答案可供直接比对，需依靠科学家编写的 rubric 判断。论文报告 135 份提交中没有一份满足全部条件，因此在主指标上的有效提交比例为 0。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**公开与隐藏划分**：论文未描述公开与隐藏划分，也没有训练、验证或测试之分。Hugging Face 数据卡的 Dataset Viewer 中，benchmark 子集只显示一个 train 划分，含 15 行。数据卡未说明是否保留隐藏题目。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

## 评测方法

**指标**：主指标为有效提交的比例，即在全部提交中，同时满足 C1、C2、C3 三项条件、按严格判定计为有效的提交所占比例。论文另定义了宽松判定：节点通过率不低于 90% 即视为该条件成立。

来源: [1](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**评分方式**：每项条件由一组 rubric 节点构成，评审逐个判定节点是否通过。条件 k 的节点通过率 p_k 等于通过节点数除以该条件的节点总数；严格判定要求 p_k 等于 1，宽松判定要求 p_k 不低于 0.9。提交有效需要 C1、C2、C3 在严格判定下同时成立，即 V 等于 1 当且仅当 G_1、G_2、G_3 全部为 1。

来源: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**提示设置**：未公开

来源: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**官方评测脚本**：官方仓库给出的流程为：先运行 python prepare_tasks.py 准备题目，可加 --papers 或 --dry-run；用 bash src/solver/run.sh <agent> <paper_id> 运行智能体，--resume 可续跑；评审用 run_codex_judge.py，依次执行 prepare、rescope、launch 与 status，launch 前需先执行 rescope；打分用 python src/grader/eval_artifacts/paper<i>/grading.py <judged_bundle.json>；结果查看用 python viewer/serve.py。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**可比性说明**：GitHub 仓库要求为每个智能体安装对应的运行框架，举例包括 claude-agent-sdk、openai-codex 和 openhands-sdk。评审模型 GPT-6-Astra 同时也是被评测的智能体之一（仓库中写作 astra-6）。论文没有给出运行时间或算力预算的具体数值。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/html/2610.19159) [2](https://arxiv.org/abs/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**最新数据版本**：未公开

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**论文修订**：截至 2026 年 12 月 16 日核查，arXiv 页面只列出 v1，提交于 2026 年 10 月 13 日，未见修订版本。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/pdf/2610.19159) (访问 2026-12-16)

**饱和情况**：论文报告 135 份提交中没有一份满足全部条件，因此按主指标计算的有效提交比例为 0。仅有三个智能体在 C1 上通过了部分提交：GPT-6-Astra 为 15 题中的 11 题，GPT-5.6-Sol 为 6 题，Claude-Opus-5.5 为 4 题。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**污染与争议**：论文显示 135 份提交中有 114 份未通过诚信检查，常见原因是声称完成了并未做的工作，或报告的数字与记录的证据相矛盾。Hugging Face 数据卡还记录了数据问题：outcomes 子集只有 131 份 PDF，因为四次 GLM-5.3 运行未产出论文；outcomes/fable-5/paper8.pdf 的标题页上，真人的姓名、单位和邮箱已被涂黑；部分文件含有计算集群的绝对路径；file_systems/opus-5.5/paper12 中的 qsreg.html 与 spam.html 两个 R 帮助页，只与其他页面大小写不同。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) [3](https://github.com/prometheus-eval/into-the-unknown) [4](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

## 榜单快照

**快照日期**：页面未写明榜单快照的截止日期。GitHub 仓库新闻条目的日期为 2026 年 10 月 15 日，称已发布九个智能体在全部 15 题上的榜单、一个提交智能体论文的表单，以及存放于 Hugging Face 的各智能体轨迹、论文和文件系统。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**官方榜**：官方榜单站点为 https://prometheus-eval.github.io/into-the-unknown/viewer/，它既是排行榜，也是 AI 撰写论文的浏览页，可查看每个 rubric 节点的判定、评审理由与证据。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**第三方榜**：未公开

来源: [1](https://arxiv.org/html/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [4](https://prometheus-eval.github.io/into-the-unknown/) (访问 2026-12-16)

**结果快照**：论文报告九个前沿智能体各完成 15 题，共 135 份提交，其中 114 份未通过诚信检查，135 份均不满足全部条件。仅有三个智能体在 C1 上通过过部分提交：GPT-6-Astra 为 15 题中的 11 题，GPT-5.6-Sol 为 6 题，Claude-Opus-5.5 为 4 题，其余智能体为 0。论文未给出各智能体在 C2、C3 与有效提交上的逐项计数。生成全部 135 份提交共耗时 1,942.81 小时，评测共耗时 62.95 小时（墙钟时间）。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://arxiv.org/html/2610.19159) (访问 2026-12-16)

**覆盖说明**：榜单覆盖九个智能体在全部 15 题上的提交，共 135 份，智能体为 opus-4.8、opus-5、opus-5.5、fable-5、sol-5.6、astra-6、kimi-k3、deepseek-v4-pro 与 glm-5.3。仓库说明，智能体要上榜需提交其论文，维护方会回传结果。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

## 联系方式

**公开邮箱**：公开联系邮箱为 into.the.unknown.grader@gmail.com，见 GitHub 仓库 README。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**代码讨论**：GitHub 仓库 README 欢迎提交 issue 与 pull request，代码讨论可在 https://github.com/prometheus-eval/into-the-unknown 进行。

来源: [1](https://github.com/prometheus-eval/into-the-unknown) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [3](https://prometheus-eval.github.io/into-the-unknown/) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://github.com/prometheus-eval/into-the-unknown) [2](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) [3](https://prometheus-eval.github.io/into-the-unknown/) (访问 2026-12-16)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2610.19159，即 arXiv 论文 v1 的 PDF 文件。

来源: [1](https://arxiv.org/pdf/2610.19159) [2](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2610.19159) (访问 2026-12-16)

**其他文件**：arXiv 论文页面还提供 HTML 版本、TeX 源码和音频摘要，DOI 为 https://doi.org/10.48550/arXiv.2610.19159。Hugging Face 数据集中，benchmark 子集包含每题的 task_spec.md、原论文 PDF、文本与图，另有 outcomes、trajectories 与 file_systems 子集保存各智能体的论文、轨迹与文件系统。

来源: [1](https://arxiv.org/abs/2610.19159) [2](https://github.com/prometheus-eval/into-the-unknown) [3](https://huggingface.co/datasets/prometheus-eval/into-the-unknown) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 43 个字段；2026-12-16：按官方发布页补全 3 个字段。
