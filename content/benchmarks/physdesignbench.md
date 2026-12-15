# PhysDesignBench

测智能体能不能把工程指标变成真正可用的物理器件设计，在有限的时间和仿真预算下按物理有效性和性能评分。

## 基本信息

**简称**：PhysDesignBench

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**全称**：PhysDesignBench: Can AI Agents Perform Real-World Physics Engineering Design?

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**基准版本**：当前发布版本为 0.1.0-pilot.1，属于试发布版。运行页面称该版本目前包含一道复现题，即 SWG 分束器题。

来源: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (访问 2026-12-16)

**论文版本**：arXiv 只列出 v1 版本，提交于 2026 年 11 月 29 日，未见 v2 或后续版本。

来源: [1](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**发布日期**：2026-11-29

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**主板块**：物理

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**领域标签**：物理；工程设计；科学智能体

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**许可证**：框架与任务实现以 Apache License 2.0 发布，GitHub 仓库的版权声明为“Copyright 2026 PhysDesignBench contributors”。第三方组件保留各自许可，例如 Harbor 的许可证位于 vendor/harbor/LICENSE。论文本身以 CC BY 4.0 许可发布。

来源: [1](https://github.com/Physics-Automation/physdesignbench) [2](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**论文或技术报告**：https://arxiv.org/abs/2611.40007

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**官方代码**：官方代码仓库为 https://github.com/Physics-Automation/physdesignbench，包含评测框架、任务实现与发布说明。

来源: [1](https://github.com/Physics-Automation/physdesignbench) [2](https://physdesignbench.com/run) (访问 2026-12-16)

**数据地址**：官网未提供独立的数据集下载地址，也未列出 Hugging Face 数据卡。可用任务列在 GitHub 仓库的 tasks 目录中，发布说明位于 releases 目录；官方称任务包仍在陆续发布。

来源: [1](https://physdesignbench.com/run) [2](https://physdesignbench.com/tasks) [3](https://github.com/Physics-Automation/physdesignbench) [4](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (访问 2026-12-16)

**官方主页**：https://physdesignbench.com/

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**论文题名**：PhysDesignBench: Can AI Agents Perform Real-World Physics Engineering Design?

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

## 发起与维护

**发起方**：待核实

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

**协作机构**：团队页称，研究团队汇集了来自 EPFL、ETH Zurich、Tübingen AI Center 与宾夕法尼亚大学（UPenn）的研究人员，他们共同开发基准、贡献工程任务并审核科学有效性。论文致谢称，Flexcompute 提供了部分仿真算力。

来源: [1](https://physdesignbench.com/team) [2](https://arxiv.org/html/2611.40007v1) (访问 2026-12-16)

**作者**：共 8 位作者，按论文顺序为 Ali Momeni、Babak Rahmani、Jiahui Wang、Amir Jafargholi、David Norris、Matthias Bethge、Nader Engheta 与 Romain Fleury。论文注明 Ali Momeni 与 Babak Rahmani 同等贡献。

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/team) (访问 2026-12-16)

**当前维护方**：官方页面未单独指定维护方。团队页列出的核心贡献者为 Ali Momeni 与 Babak Rahmani；顾问为 Romain Fleury、David Norris 与 Nader Engheta；任务贡献者为 Amir Jafargholi、Jiahui Wang 与 Mohammadreza Farhadinia；科学审阅者为 Amir Jafargholi 与 Jiahui Wang。

来源: [1](https://physdesignbench.com/team) [2](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

**资助方**：论文致谢称，作者 B.R. 获得欧盟地平线欧洲（Horizon Europe）计划下 Marie Skłodowska-Curie Actions 的资助，资助协议号为 101151549。论文另称 Flexcompute 提供了部分仿真算力。

来源: [1](https://arxiv.org/html/2611.40007v1) (访问 2026-12-16)

## 设计目标

**要测的能力**：测试智能体能否把工程规格转化为可工作的物理设计，使用工程软件与仿真器完成设计，并处理物理约束、解读仿真反馈。论文列出的能力包括开放式设计、复现已发表器件，以及光学、电学与热学的多物理场评测。论文称 16 道设计题中有 14 道涉及光学、电学与热学的耦合过程，复现题则主要评测单个元件的电磁性能。设计空间从少数几何参数到 6000 个二元纳米孔位点不等。

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) (访问 2026-12-16)

**现有基准的缺口**：论文认为，已有基准各自覆盖科学分析、器件复现或工程设计中的一类，而让通用智能体完成完整的基于物理的工作流仍然困难（论文第 1 节与表 2）。论文指出，物理工程设计需要处理物理约束并解读仿真反馈，这与常规编程任务不同。

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) (访问 2026-12-16)

## 构建方式

**题目来源**：设计题在论文中未列出来源文献。复现题以已发表器件为依据，论文附录 C.1 的表 4 为每道复现题列出来源，包括 Halir 等（2016）、Fraser 等（2024）、He 等（2020）、Qiao 等（2025，用于两道题）、Parra 等（2024）、Di Croce 等（2026）、Chen 等（2023）、Wu 等（2024）与 Hu 等（2023）。

来源: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/tasks) (访问 2026-12-16)

**出题人背景**：论文称题目由领域专家撰写，每题包含规格、起始设计与仿真评测器。论文与官网未给出出题人的个人背景。官网团队页列出任务贡献者为 Amir Jafargholi、Jiahui Wang 与 Mohammadreza Farhadinia，但未说明各人的所属机构。

来源: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/team) (访问 2026-12-16)

**审核流程**：新题先由维护者审阅提案，就范围、评测要求和预算达成一致后才开始实现。完成后的任务包与评测结果以拉取请求提交，由维护者与领域专家审核物理假设、评测器、参考设计与可复现性。科学审阅者为 Amir Jafargholi 与 Jiahui Wang。被接受的任务可能纳入未来的正式发布，并在官网与论文中署名致谢。

来源: [1](https://physdesignbench.com/contribute) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

**质量控制**：论文规定，只有参考解已验证且评测器可用的任务才会纳入基准，专家会用有效提交与故意设计的无效提交测试评测器。全部设计题都做设计规则检查（DRC），其中 15 题使用开源代工厂规则库；论文还描述了版图与原理图一致性检查（LVS）、工作范围闸门与数值有效性检查，电路类任务约有 50 项检查。官网贡献指南要求每题附带通过全部有效性检查的参考设计，且评测须可复现、不依赖智能体的自我评估。

来源: [1](https://arxiv.org/html/2611.40007v1) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/contribute) (访问 2026-12-16)

**去污染**：论文承认，公开发布任务与评测代码存在基准污染风险。论文列出的应对包括扩充任务集、定期修订基准，并探索私有评测集，但未描述具体的去污染流程。

来源: [1](https://arxiv.org/html/2611.40007) (访问 2026-12-16)

## 数据形式

**题量**：论文与 GitHub 仓库称共 26 题，其中设计题 16 道、复现题 10 道。官网任务页与排行榜另列出 4 道射频（RF）预览题，合计 30 题。RF 预览题无难度标注，排行榜称其正式资格认定仍待定。

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://github.com/Physics-Automation/physdesignbench) [3](https://physdesignbench.com/tasks) [4](https://physdesignbench.com/leaderboard) (访问 2026-12-16)

**题型**：论文统计的 26 题分为设计题 16 道与复现题 10 道。设计题要求在物理约束与工程目标下进行开放式设计；复现题要求复现并优化已发表器件。另有 4 道射频（RF）预览题。论文图 4 按光学主题统计：波长滤波 6 题，分束器与波导各 3 题，衍射光栅、调制器、光开关、光矢量矩阵系统、偏振选择器件、量子信息处理与光谱仪各 2 题。

来源: [1](https://arxiv.org/html/2611.40007) [2](https://arxiv.org/abs/2611.40007) [3](https://physdesignbench.com/tasks) (访问 2026-12-16)

**模态**：输入包括文字规格、已发表论文（仅复现题）、起始 Python 代码和设计文件。输出为可执行的 Python 设计代码与设计文件，并通过仿真评测。RF 题使用 Ansys HFSS 仿真，α-Si/Si3N4 光栅题使用 FDTD，官网运行页面还提到 Tidy3D 与 PhotonForge 任务。官网任务页未列出模态清单。

来源: [1](https://physdesignbench.com/tasks) [2](https://physdesignbench.com/run) [3](https://arxiv.org/html/2611.40007) (访问 2026-12-16)

**语言**：未公开

来源: [1](https://physdesignbench.com/tasks) [2](https://physdesignbench.com/) [3](https://github.com/Physics-Automation/physdesignbench) [4](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**难度**：任务页为 26 道题标注四档难度：易 7 道、中 7 道、难 6 道、专家 6 道，RF 预览题无难度标注。论文称难度分组反映的是相对智能体表现，任务页未说明各档的判定标准。

来源: [1](https://physdesignbench.com/tasks) [2](https://arxiv.org/html/2611.40007v1) (访问 2026-12-16)

**公开与隐藏划分**：论文称任务与评测代码均已公开发布，存在污染风险。论文与官网均未描述隐藏测试划分。作者计划扩充任务集、定期修订基准，并探索私有评测集。

来源: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

## 评测方法

**指标**：论文定义三项指标。有效提交率（VSR）是最终提交可运行且通过全部有效性约束的比例；工程通过率（EPR）是有效提交满足每项性能目标至少 95% 的比例（q 取 0.95）；平均归一化分（MNS）是各题归一化分的平均值。官网主页把 EPR 描述为满足所选全部目标的任务占比，并称 MNS 附有 95% 置信区间；排行榜只显示 EPR 与 MNS，未列出 VSR。

来源: [1](https://arxiv.org/html/2611.40007v1) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/) [4](https://physdesignbench.com/leaderboard) (访问 2026-12-16)

**评分方式**：每题归一化分 S 介于 0 与 1 之间，越高越好。设计题使用 S = 1/(1+J/J_scale)，J_scale 为固定的工程尺度；复现题以已发表器件的指标为基线，使用 S = 1/(1+J/J_baseline)，因此 S 等于 0.5 即达到原文水平。射频预览题使用 S = 1/(1+J)，无效提交计 0 分。最终提交在独立容器中重新构建后评测；智能体可以测试中间设计但不能修改评测器，最终评分不消耗探针次数。

来源: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/leaderboard) [3](https://physdesignbench.com/) (访问 2026-12-16)

**提示设置**：论文称，模型默认使用其默认推理设置，除非另有说明。论文给出的扩展预算为 2 小时加 40 次探针与 4 小时加 60 次探针两档。论文涉及 Codex CLI、Claude Code、mini-SWE-agent 与 Muse Code 四类智能体框架，共 11 个模型与智能体组合。官方运行页面只说明了智能体与模型的选择，未说明其他提示或智能体设置，也未给出时间与探针预算的数值。

来源: [1](https://arxiv.org/html/2611.40007v1) [2](https://physdesignbench.com/run) (访问 2026-12-16)

**官方评测脚本**：官方评测框架为 Harbor，运行命令为 uv run harbor run，并需指定智能体与模型标识。仓库中的 scripts.release 脚本按 releases/0.1.0-pilot.1/image-manifest.json 固定镜像并生成任务包。每次试验的结果保存在 jobs 目录，包含 result.json、智能体日志、验证器输出与提交物。

来源: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench) [3](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**可比性说明**：论文称，多数配置每题只运行一次，因此细小的排名差异需谨慎看待。论文报告 Sonnet 5.5 重复运行三次，平均为 0.316 ±0.011，任务级组内相关系数（ICC）为 0.93。推理成本不含仿真与基础设施开销。

来源: [1](https://arxiv.org/html/2611.40007v1) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://physdesignbench.com/run) [2](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) (访问 2026-12-16)

**最新数据版本**：GitHub 仓库的发布目录中只有 0.1.0-pilot.1 一个版本，官方运行页面称其为当前发布版。仓库没有正式的 Release 或标签。

来源: [1](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) [2](https://physdesignbench.com/run) [3](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

**论文修订**：arXiv 页面只列出 v1 版本，提交于 2026 年 11 月 29 日，未列出 v2 或后续修订。页面也未列出期刊或会议出版信息。

来源: [1](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**饱和情况**：已查看的论文与官网页面未讨论该基准是否饱和。报告的最高平均归一化分为 47.4%，最高工程通过率为 19.2%。官网称只有少数设计达到了工程目标。

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://arxiv.org/html/2611.40007) [3](https://physdesignbench.com/) [4](https://physdesignbench.com/leaderboard) (访问 2026-12-16)

**污染与争议**：论文承认，公开发布任务与评测代码会带来污染风险。排行榜称 RF 预览题的正式资格认定仍待定。

来源: [1](https://arxiv.org/html/2611.40007) [2](https://physdesignbench.com/leaderboard) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) [3](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

## 榜单快照

**快照日期**：未公开

来源: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (访问 2026-12-16)

**官方榜**：官方排行榜位于 https://physdesignbench.com/leaderboard。

来源: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (访问 2026-12-16)

**第三方榜**：未公开

来源: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (访问 2026-12-16)

**结果快照**：设计题排行榜（16 题）按平均归一化分（%）降序排列，共 11 个模型与智能体组合：GPT-6 Astra / Codex 47.43 ±9.03；Opus 5.5 / Claude Code 39.72 ±8.81；GPT-6.1 Sol / Codex 39.52 ±9.44；Fable 5.1 / Claude Code 33.45 ±8.45；Sonnet 5.5 (high) / Claude Code 32.10 ±8.53；Gemini 4 Argon / mini-SWE-agent 25.18 ±9.04；Muse Wonder (high) / Muse Code 24.17 ±8.91；GPT-5.6 Sol / Codex 23.31 ±8.08；Kimi K3.1 Pro / Claude Code 22.22 ±8.07；GLM 5.3 Flash (max) / mini-SWE-agent 15.08 ±7.40；GLM 5.3 Flash (high) / Claude Code 12.54 ±6.25。工程通过率第一名为 19.2%（前三名取得），第 4 至 8 名为 15.4%，Kimi K3.1 Pro 为 11.5%，两个 GLM 配置为 7.7%。复现题只给出各配置达到或超过已发表基线的题数（满分 10 题），最高为 3 题，由 GPT-6 Astra、Opus 5.5、GPT-6.1 Sol 与 Muse Wonder (high) 取得。

来源: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) [3](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**覆盖说明**：排行榜给出设计题 16 道的分数；复现题只给出达到或超过基线的题数，没有数值分表。另列 4 道射频（RF）预览题，官网称其正式资格认定仍待定。图中只绘制已公布的运行，无效运行计 0 分；Sonnet 5.5 mini-SWE-agent、GPT-6.1 Sol mini-SWE-agent、GPT-6.1 Sol (xhigh) 与 Opus 5.5 (xhigh) 只出现在图中，未列入主表。排行榜未定义 ± 值，官网主页称其为 95% 置信区间。

来源: [1](https://physdesignbench.com/leaderboard) [2](https://physdesignbench.com/) (访问 2026-12-16)

## 联系方式

**公开邮箱**：团队页公布的联系邮箱为：Babak Rahmani，rahmani.b91@gmail.com；Ali Momeni，amomeni@eth.ch。

来源: [1](https://physdesignbench.com/team) (访问 2026-12-16)

**代码讨论**：问题、任务提案与代码讨论通过 GitHub 仓库的议题（issues）与拉取请求（pull requests）进行。任务提案使用 task-proposal.yml 议题模板，贡献指南位于仓库的 docs/contributing/README.md。

来源: [1](https://physdesignbench.com/contribute) [2](https://physdesignbench.com/team) [3](https://github.com/Physics-Automation/physdesignbench) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://physdesignbench.com/) [2](https://physdesignbench.com/contribute) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://physdesignbench.com/privacy) [2](https://physdesignbench.com/) [3](https://physdesignbench.com/contribute) (访问 2026-12-16)

## 原始文件

**论文PDF**：论文 PDF 地址为 https://arxiv.org/pdf/2611.40007。

来源: [1](https://arxiv.org/abs/2611.40007) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.40007) [2](https://physdesignbench.com/) (访问 2026-12-16)

**其他文件**：官方仓库中另有仿真环境配置文档 docs/simulation-setup.md、贡献指南 docs/contributing/README.md，以及发布说明目录 releases/0.1.0-pilot.1（含 image-manifest.json 镜像清单）。官网另提供 BibTeX 引用格式。

来源: [1](https://physdesignbench.com/run) [2](https://physdesignbench.com/contribute) [3](https://github.com/Physics-Automation/physdesignbench/tree/main/releases) [4](https://physdesignbench.com/) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 44 个字段。
