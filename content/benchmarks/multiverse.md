# MultiVerse

在模拟 35 种常用应用的沙箱里测智能体调用工具、替用户办事的能力，同时比较不同外层框架对结果的影响。

## 基本信息

**简称**：MultiVerse

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**全称**：MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**基准版本**：所读的论文正文与项目主页文字中未给出基准版本号。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

**论文版本**：arXiv 页面只列出 v1，提交于 2026 年 11 月 27 日。

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**发布日期**：论文于 2026 年 11 月 27 日提交至 arXiv（v1）。基准代码与数据的单独发布日期未见说明。

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**领域标签**：Agent；工具调用；智能体框架

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**许可证**：arXiv 页面将论文标注为 CC BY 4.0。论文正文未说明基准数据与评测代码的许可证。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**论文或技术报告**：https://arxiv.org/abs/2611.37957

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**官方代码**：论文称发布基准与评测代码，但正文未给出代码仓库地址。项目主页的说明提到可以查看模拟服务的源代码，页面上没有仓库链接。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) [3](https://multiverse-benchmark.com) (访问 2026-12-16)

**数据地址**：未给出单独的数据下载地址。项目主页提供验证集任务的浏览入口，可查看金标准轨迹、评判标准，以及各模型在每个任务上的结果与轨迹。隐藏测试集不随基准公开。

来源: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**官方主页**：https://multiverse-benchmark.com

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com) (访问 2026-12-16)

**论文题名**：MultiVerse: A Trustworthy Tool-Use Benchmark for Real-World Task Delegation under Harnesses

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

## 发起与维护

**发起方**：论文未单独说明发起方。作者单位包括 Google DeepMind、Google、MLCommons、UCL 和 Tel Aviv University。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**协作机构**：正文称一家供应商的工程团队构建了服务，另有第二家供应商的约 60 人质检团队，但正文未点名这些供应商。致谢部分点名 Pillar AI、Turing 和 Mercor。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**作者**：共 28 位作者，依次为 Sohee Yang、Selcuk Gun、Nora Kassner、Rafael Mosquera-Gómez、Minsuk Chang、Yennie Jun、Yuan Shangguan、Julie Liu、Idan Heimlich Shtacher、Michele Bevilacqua、Yang Song、Abhijit Rao、Sun Jae Lee、Eric Zhu、Chenmei Li、Palak Jain、Abhirut Gupta、Jifan Zhu、Shashi Narayan、Stephan Lee、Prateek Kolhar、Anirudha Rayasam、Xiaowei Li、Kurt Bollacker、Peter Mattson、Mor Geva、Max Bartolo 和 Sebastian Riedel。

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**当前维护方**：论文称隐藏测试集和基于模型提交的榜单将由一家专门从事 AI 基准评测的非营利组织维护，论文未点名该组织。项目主页未说明维护方。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com) (访问 2026-12-16)

**资助方**：致谢部分感谢 Google（经 Slav Petrov）支持该工作，正文未单列资助方。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

## 设计目标

**要测的能力**：论文要测的是智能体在复杂、多服务且常有缺失或约束的任务中的表现，包括是否在需要时向用户提问、是否遵守会改变常规工具使用的行为指令，以及经终端用户 harness 访问时的表现（论文举例为 Hermes 和 OpenClaw）。论文还强调要把智能体失败与基础设施、harness、模拟器和验证器的错误区分开。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**现有基准的缺口**：论文的出发点是，用户越来越多地把复杂的多服务任务交给智能体，这些任务常不完整或有约束；用户还常通过终端用户 harness 使用模型，而 harness 会改变模型行为。项目主页的设计维度页面称，MultiVerse 与其他智能体基准做了比较，所读文字中未给出具体比较内容。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

## 构建方式

**题目来源**：服务与工具依据 API 或实现文档构建，共 35 个真实世界服务、809 个工具，由一家供应商的工程团队借助编程智能体实现。任务由约 300 名经过培训并通过质量控制筛选的标注员编写。每个任务选取两到七个服务并指定初始服务状态，初始状态由 LLM 生成并校验。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**出题人背景**：正文提到约 300 名标注员经培训后通过质量控制筛选，但未描述他们的专业背景。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**审核流程**：每个任务都需要有一个成功的金标准解答，且随机选取的一个参考模型在没有标注员指导时必须失败。标注供应商对任务做三轮结合自动与人工的质检，检查任务有效性、验证器正确性及二者的一致性。第二家独立供应商对每个交付任务做质检，方法是比较多个模型的尝试结果。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**质量控制**：服务实现通过 33K 个单元测试，全部通过，覆盖 88% 的可执行语句。第二家供应商约 60 人的质检团队参与质检，作者也对部分子集做了质检。在 100 段被审核的用户模拟器对话中，有 97 段未发现违反指引的情况。在 200 条被审核的轨迹上，人工审核与自动判定的一致率为：DB 差异 97.5%，最终回复 92%，指令遵循 100%。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**去污染**：测试集的开发与访问仅限主要作者（lead author）和供应商，论文称这些供应商不接触基础模型的训练。隐藏测试集不随基准公开。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

## 数据形式

**题量**：共 796 个任务，其中验证集 396 个、隐藏测试集 400 个。验证集中单轮执行（ST）100 个、指令遵循（IF）97 个、多轮澄清（MT）100 个、多轮加指令（MTIF）99 个；隐藏测试集每种设定各 100 个。基准包含 35 个服务、809 个工具。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**题型**：四种设定：单轮执行（ST）、指令遵循（IF）、多轮澄清（MT）和多轮加指令（MTIF）。每个任务包含初始服务状态、一条自然语言请求、可选的开发者或用户指令，以及一个金标准解答。金标准解答的工具调用中位数为 17 次。指令约束分为九类。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**模态**：任务通过对模拟服务的工具调用完成。论文另提供桌面图形界面，用于检查运行过程。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**语言**：未公开

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com) (访问 2026-12-16)

**难度**：任务设计要求对强参考模型可解但有一定难度。验证集 396 个任务中有 394 个（99.5%）在实验中至少被解出一次。验证集任务给出的候选工具中位数为 148.5 个（最多 324 个），涉及的服务中位数为 6 个（最多 9 个）。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**公开与隐藏划分**：验证集 396 个任务公开，可在项目主页浏览。隐藏测试集 400 个任务不公开，论文称将由一家非营利组织维护。

来源: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

## 评测方法

**指标**：主要指标为平均成功率（mean success rate）。任务完成与指令遵循分开计分。总体平均值对四个设定等权平均，置信区间用 bootstrap 方法计算，重复 10,000 次。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**评分方式**：共四类验证器：确定性的断言代码、数据库差异（DB-diff）的 LLM 评判、最终回复的 LLM 评判和指令遵循的 LLM 评判。一次尝试需要通过所有适用的验证器才算成功。默认评判模型为 Gemini 3.1 Pro，每次生成三份独立判断后多数投票。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**提示设置**：每组设置包括一个裸 harness（裸工具调用循环）和四个终端用户 harness：Hermes、OpenCode、OpenHands 和 OpenClaw。参评模型 12 个（专有 9 个，开放权重 3 个，后者通过 OpenRouter 调用），每组设置运行三次，每次尝试最多 320 次模型调用。用户模拟器为 Gemini 3.5 Flash，依据一个用户目标和隐藏信息项作答，并刻意保持寡言。瞬时的提供方、容器和验证器故障不计入评分，会被标记重试。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**官方评测脚本**：论文称发布基准与用于跨 harness 比较模型的评测代码，但正文未给出代码仓库地址。项目主页说明可以查看模拟服务的源代码，未列出评测脚本的下载地址。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

**可比性说明**：论文称 harness 之间的对比属于探索性质，因为各 harness 对模型的指令，以及工具调用的呈现与执行方式并不相同。附录 A 的小节标题列出以下局限：模拟服务的保真度、工具缺陷、用户模拟器范围较窄、断言代码的严格程度、以人工审核辅助判定、判断与模拟器模型的选择、终端用户 harness 能力受限、终端用户 harness 被修改，以及用参考模型筛选任务。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

**最新数据版本**：所读的论文和主页文字中未给出数据版本号。项目主页提到可以查看基准各次发布之间的变化，但页面文字未列出具体版本。

来源: [1](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

**论文修订**：arXiv 页面只列出 v1，提交于 2026 年 11 月 27 日，未见 v2 的记录。

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**饱和情况**：所读内容中未见关于饱和的专门判断。已报告的数据为：验证集 396 个任务中有 394 个至少被解出一次，表现最好的模型与 harness 组合平均成功率为 70.0%。

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**污染与争议**：所读内容中未见污染或争议事件的记录。论文说明隐藏测试集不随基准公开，访问仅限主要作者和供应商。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

## 榜单快照

**快照日期**：未公开

来源: [1](https://arxiv.org/html/2611.37957v1) [2](https://multiverse-benchmark.com/deep-dive.html) (访问 2026-12-16)

**官方榜**：项目主页 https://multiverse-benchmark.com 上的链接文字写作“项目主页和榜单”，指向主页本身。论文称模型提交式榜单将由非营利组织维护，提交流程未作说明。

来源: [1](https://multiverse-benchmark.com/deep-dive.html) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**结果快照**：论文报告 12 个模型（专有 9 个、开放权重 3 个）在裸 harness 及四个终端用户 harness 下的结果。表现最好的组合是 GPT 6 Astra 配 OpenHands，平均成功率 70.0%；最好的开放权重组合是 Kimi K3 配 OpenClaw，为 52.4%。多轮设定中，有 29.5% 的尝试在没有询问用户所需信息的情况下结束。论文称没有哪个 harness 始终最好。

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

**覆盖说明**：覆盖 12 个模型，每个模型在裸 harness 与四个终端用户 harness 下各运行三次，共计 71,280 次计分尝试。

来源: [1](https://arxiv.org/html/2611.37957v1) (访问 2026-12-16)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/abs/2611.37957) [2](https://multiverse-benchmark.com) (访问 2026-12-16)

**代码讨论**：未公开

来源: [1](https://multiverse-benchmark.com) [2](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://multiverse-benchmark.com) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://multiverse-benchmark.com) (访问 2026-12-16)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.37957

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

**其他文件**：论文 HTML 版（https://arxiv.org/html/2611.37957v1）、TeX 源码（https://arxiv.org/src/2611.37957）、DOI（https://doi.org/10.48550/arXiv.2611.37957）和音频摘要（https://arxiv.org/audio/2611.37957）。

来源: [1](https://arxiv.org/abs/2611.37957) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 45 个字段。
