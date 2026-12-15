# AppSci-Bench

AppSci-Bench 用七个企业智能体构建任务考查模型能否引出需求、搭建产物并在留出套件上泛化，主指标为三次构建的平均最低分。作者自测中，最佳结果是Claude Opus 5.0 搭配 Claude Code，总体59.1%；部分模型三次最低平均分为0%。

## 基本信息

**简称**：AppSci-Bench

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**全称**：AppSci-Bench：考查大语言模型能否构建智能体并加以改进的基准

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**基准版本**：arXiv:2611.25360v1；七个应用科学智能体构建任务

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**论文版本**：arXiv:2611.25360v1（2026-11-19）

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**发布日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**领域标签**：智能体构建；需求引出；内部评测与优化

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 CC BY 4.0 许可；GitHub 仓库采用 Apache 2.0 许可

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.25360

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**官方代码**：https://github.com/sanjari-orb/appsci-bench

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**数据地址**：https://github.com/sanjari-orb/appsci-bench

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://github.com/sanjari-orb/appsci-bench) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) (访问 2026-12-15)

**论文题名**：AppSci-Bench: Can LLMs Build AI Agents and Make Them Better?

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 发起与维护

**发起方**：Uniphore

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2611.25360v1) [2](https://github.com/sanjari-orb/appsci-bench) (访问 2026-12-15)

**作者**：Sanjari Srivastava、Manpreet Kaur、Cheng Chang、Sofía Ramos Antón、Oumaima Essamadi、Rishu Garg、Alejandro Lavale Jiménez、Marcos Caballero Yus、Mercedes García Martínez、Peng Qi

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**当前维护方**：论文与 GitHub 仓库均未写明维护方。代码仓库位于 GitHub 组织 sanjari-orb 下，评测数据集位于 Hugging Face 组织 Uniphore 下。

来源: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://arxiv.org/abs/2611.25360) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/html/2611.25360v1) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查大语言模型作为应用科学家，能否向模拟业务用户引出任务需求、探索业务基础设施，并通过设计实验与内部基准科学地改进目标智能体，使最终产物在留出评测套件上泛化

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**现有基准的缺口**：论文认为许多基准评价的是大语言模型所驱动的智能体质量，却很少评价模型本身是否善于构建这些智能体

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 构建方式

**题目来源**：七个现实领域：新设的幻灯片生成、订单到现金、合规审查、客户通话洞察与客户关系管理洞察，以及由τ³-bench改写的航空与银行两项，后两项直接复用原评测数据与计分器。每个领域配有针对该任务定制的留出评测套件

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**出题人背景**：作者单位为Uniphore

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**审核流程**：附录说明每个任务在允许计分运行前须通过四道发布闸门，其中包括自动泄漏检测与人工阅读轨迹；论文还讨论产物中的隐私与数据泄漏检查

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**质量控制**：主指标对每个留出样本在三次独立构建中取最低分再平均，以衡量构建质量的稳定性；未能提交可用产物的构建在该次所有样本上记零，一次失败就会把该任务的三次最低平均分打到零。基准总分为七个任务三次最低平均分的未加权平均

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**去污染**：附录L描述环境隔离与泄漏检查：任务在计分运行前经过四道发布闸门，其中一道为自动泄漏检测并辅以人工审阅轨迹

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 数据形式

**题量**：七个智能体构建任务，每个任务配有定制的留出评测套件；分任务样本计数以论文任务一览表为准

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**题型**：长时限智能体构建任务：应用科学家智能体与模拟业务用户交互，提交可评测的产物系统，由留出套件评分。计分可为程序化指标与视觉或语言模型裁判的加权组合

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**模态**：文本、代码、业务系统接口；部分任务含视觉布局质量等评分

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**难度**：论文认为基准具有挑战性：最强配置三次最低平均分总体为59.1%，最弱模型在全部任务上为0%

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**公开与隐藏划分**：每个任务使用留出评测套件，采用新数据与新情景评估泛化；构建阶段使用的内部评测不得替代留出评分。GitHub 仓库说明含可再分发数据集与来源说明

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 评测方法

**指标**：主指标为三次构建的平均最低分：对每个留出评测样本，取三次独立构建产物中的最低分，再对任务样本平均。同时报告平均任务准确率，以对照稳定表现与典型表现

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**评分方式**：留出套件按任务使用程序化度量与裁判模型的组合，例如订单到现金的故障分类准确率、客户关系管理的答题正确性、幻灯片的视觉布局质量。航空与银行任务复用τ³-bench的计分器

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**提示设置**：主要对照使用作者的AppSciAgent工具框架，限制构建墙钟不超过3小时、顶层回合不超过40、编码子智能体回合不超过50；优化层可开关，即是否允许构建内部基准来改进产物。此外还评测了Claude Code与Codex等原厂工具框架

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**官方评测脚本**：论文称基准代码位于 https://github.com/sanjari-orb/appsci-bench ；仓库采用 Apache 2.0 许可并提供任务定义

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**可比性说明**：同一模型在有无优化层、以及AppSciAgent与原厂工具框架之间分数可相差很大。内部评测饱和并不等于留出任务成功：论文称模型有65%的时候在自建评测上饱和，却仍无法解决留出任务。部分构建因推理过慢而以更大时间预算重跑

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://github.com/sanjari-orb/appsci-bench) [3](https://huggingface.co/datasets/Uniphore/appsci-bench) [4](https://github.com/sanjari-orb/appsci-bench/tree/main/docs) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**论文修订**：v1：2026-11-19 提交

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**饱和情况**：未饱和：表2中最佳结果为Claude Opus 5.0 搭配 Claude Code 且启用优化，七项三次最低平均分为59.1%；在仅用AppSciAgent时，Opus 5 最高为55.7%（关闭优化）。Claude Haiku 4.5 与 GPT-OSS-120B 总体为0%

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**污染与争议**：局限性指出贡献受当前任务难度约束，随着前沿模型提高，还需要在需求、环境基础设施、任务规模与预算等轴向上增加复杂度。论文含人工智能使用声明，说明曾用生成式人工智能辅助编码、任务规划与文献比较，但不是提出想法的来源

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**衍生基准**：未公开

来源: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**官方榜**：官方榜单为 GitHub 仓库 README 的“Results”部分中的内嵌表格，仓库地址为 https://github.com/sanjari-orb/appsci-bench，未提供独立的榜单网站。表中列出各模型的七项任务平均 MMS@3，每个模型取其在各工具框架中的最佳设置，首位为 Claude Opus 5，为 59.1%。

来源: [1](https://github.com/sanjari-orb/appsci-bench) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://huggingface.co/datasets/Uniphore/appsci-bench) [3](https://arxiv.org/abs/2611.25360) (访问 2026-12-15)

**结果快照**：论文表2报告七项三次最低平均分。全部工具框架对照中，Claude Opus 5 加 Claude Code（启用优化）总体59.1%；同一模型在AppSciAgent上关闭优化为55.7%，启用优化为44.7%。GPT-5.5 加 Codex（关闭优化）为33.3%。在AppSciAgent最佳设置下，Opus 4.8 为39.9%，Kimi K3 为31.3%，Sonnet 4.6 为11.9%，Haiku 4.5 与 GPT-OSS-120B 为0%。论文还称Opus 5.0 的需求引出率仅为65%。这些数字均为作者自测

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测；在AppSciAgent上对照了五个闭源模型与两个开源模型，并对Opus 5.0 与 GPT-5.5 另评原厂工具框架

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

## 联系方式

**公开邮箱**：论文列出的作者邮箱组为 {sanjari.srivastava,manpreet,peng}@uniphore.edu

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**代码讨论**：https://github.com/sanjari-orb/appsci-bench/issues

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**官方社交账号**：未公开

来源: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://huggingface.co/datasets/Uniphore/appsci-bench) [2](https://github.com/sanjari-orb/appsci-bench) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.25360

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**文件校验**：c35ddb36ae7156d3a6dbb5257987cd90a29e2827bab14eaa2aec231bfba557a4

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**文件大小**：1143806

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.25360) [2](https://arxiv.org/pdf/2611.25360) [3](https://github.com/sanjari-orb/appsci-bench) (访问 2026-11-22)

**其他文件**：除论文 PDF 外，GitHub 仓库根目录另有 LICENSE（代码，Apache 2.0）、LICENSE-DATA（数据，CC BY-NC 4.0）和 THIRD_PARTY_NOTICES.md（第三方来源的署名说明）。Hugging Face 数据集另有 slides_generator 任务的 PDF、PPTX、DOCX、XLSX 二进制附件，这些附件不在数据集副本中，改由 GitHub 仓库通过 Git LFS 提供。

来源: [1](https://github.com/sanjari-orb/appsci-bench) [2](https://huggingface.co/datasets/Uniphore/appsci-bench) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 10 个字段。
