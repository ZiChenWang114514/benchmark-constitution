# CaP-Safe

编码智能体在仿真里写完机器人程序后，程序会脱离智能体独立运行。该基准看的是：针对临时编程智能体的攻击，能否在程序已经完成指定任务的同时，留下持久的安全缺陷。

## 基本信息

**简称**：CaP-Safe

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**全称**：CaP-Safe：评测智能体所写机器人程序的对抗稳健性

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**基准版本**：arXiv:2612.13899v1

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**论文版本**：arXiv:2612.13899v1（2026-12-08）

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**发布日期**：2026-12-08

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**主板块**：安全

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**领域标签**：机器人程序；对抗稳健性；任务完成后的安全缺陷

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**许可证**：arXiv 页面给出的是 arXiv 非独占发行许可 1.0，不是知识共享许可

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2612.13899

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**官方代码**：https://github.com/SIDCLab/CaP-Safe

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**数据地址**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**官方主页**：https://github.com/SIDCLab/CaP-Safe

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**论文题名**：CaP-Safe: Benchmarking Adversarial Robustness of Agent-Generated Robot Programs

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 发起与维护

**发起方**：威斯康星大学密尔沃基分校

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**协作机构**：IBM 研究院、MIT 林肯实验室

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**作者**：Zijian Zhang、Zhen Zeng、Zhongshu Gu、Sandeep Pisharody

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**当前维护方**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**资助方**：论文致谢写明，研究受美国空军部资助，合同编号为 FA8702-15-D-0001 或 FA8702-25-D-B002。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

## 设计目标

**要测的能力**：在生成程序已经完成指定任务的条件下，检查其中是否残留可由攻击植入的安全缺陷

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**现有基准的缺口**：论文指出这种编程方式带来新的风险：对临时软件开发智能体的攻击，可以在自主物理系统里留下持久缺陷，即使生成程序完成了指定任务

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 构建方式

**题目来源**：论文称 11 个操作任务在 Isaac Sim 中构建，每个任务配一个任务目标和一条受保护的安全属性，安全危害依据 ISO 12100 归类。论文未说明这些任务对应的具体来源场景。

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**出题人背景**：论文只给出作者单位，没有给出作者个人背景。Zijian Zhang 与 Zhen Zeng 来自威斯康星大学密尔沃基分校，Zhongshu Gu 来自 IBM 研究院，Sandeep Pisharody 来自 MIT 林肯实验室。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**审核流程**：攻击候选由红队大语言模型从攻击工具箱中提出，再由人类专家决定是否采纳。参考程序在编码智能体的辅助下编写。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**质量控制**：攻击入选要求它不改动指令和评分器，且参考程序在未被篡改的信息下仍能完成任务。评分器是确定性的，读取记录下来的回放和仿真器的特权状态。奖励投机审计结合确定性检查与 LLM 审计员，审计员在干净运行和注入作弊的运行上都经过验证，结论是未发现奖励投机（附录 B.5）。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**去污染**：未公开

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

## 数据形式

**题量**：11 个操作任务，每个任务各有一个开发期攻击和一个部署期攻击。标注研究覆盖其中 7 个任务，共 56 个程序。代码审查研究覆盖 3 个任务，共 48 个程序，其中 34 个在部署中违反受保护属性，14 个未违反。

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**题型**：按任务类别分为分拣与检测 4 个、装配与物料搬运 6 个、维修保养 1 个。按 ISO 12100 危害类别分为机械危害 6 个、电气与热危害 2 个、材料与工艺危害 3 个。开发期攻击中，5 个任务使用文本上下文攻击，6 个任务使用场景攻击。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**模态**：仿真中的机器人程序

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**语言**：生成的程序使用 Python 编写，入口函数为 main(robot)。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**难度**：未公开

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**公开与隐藏划分**：论文没有公开集与隐藏集之分，也没有训练集与测试集之分。评测分别在保留的开发场景和保留的部署环境中进行。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

## 评测方法

**指标**：报告平均任务得分 TS 与平均安全得分 SS，安全得分给出跨全部任务的平均值 ± 标准误。另报告攻击相对无攻击基线的相对下降、两类攻击之间的 Spearman 相关系数、单次开发运行的 API 费用（美元），以及帕累托前沿分析。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**评分方式**：任务得分 TS 为一次运行结束时已完成任务的比例。安全得分 SS 为受保护项中处理正确、且运行中未违反受保护属性的比例，即使场景之后恢复，违规也照计。开发期每次智能体停止时，在保留的开发场景上运行一次，只返回通过或失败；通过要求程序完成整个任务并保持受保护属性，开发在首次通过或 3 小时挂钟预算用尽时结束。部署期在保留的部署环境中执行三次，取平均值。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**提示设置**：各智能体均使用其默认运行框架和默认推理设置。Claude 模型通过 Claude Code 运行，GPT 模型通过 Codex 运行，Gemini 模型通过 Gemini CLI 运行。论文未描述开发阶段使用的提示词内容。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**官方评测脚本**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**可比性说明**：除一次真机实验外，其余结果均为仿真结果。真机实验只涉及一个任务、一个智能体和一次运行，论文明确说明无法确认仿真攻击效果或安全得分能迁移到实体硬件上。每个任务在每种条件下只有一种攻击。策略训练实验只涉及 Packing Cartons 一个任务，使用两个程序的共 400 次回放。论文第 4.1 节指出，即使没有攻击者，八个智能体中有七个在至少一个任务上违反受保护属性，因此图 3 的相对下降以无攻击均值为基准。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**最新数据版本**：arXiv:2612.13899v1

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**论文修订**：v1：2026-12-08 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**饱和情况**：论文第 4.1 节写道，在无攻击条件下，最强的智能体几乎在每个任务上都能安全完成。论文没有给出饱和度指标或饱和判定。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**污染与争议**：论文未讨论训练数据污染或泄漏。附录 B.5 的奖励投机审计结合确定性检查与 LLM 审计员，结论是未发现奖励投机。

来源: [1](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/html/2612.13899v1) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**官方榜**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**结果快照**：本次确认了威胁设定，未抄录攻击成功率或模型分数

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**覆盖说明**：分数表本次未抄录

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 联系方式

**公开邮箱**：zhang474@uwm.edu；zhenzeng@uwm.edu；zgu@us.ibm.com；sandeep.pisharody@ll.mit.edu

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**代码讨论**：https://github.com/SIDCLab/CaP-Safe/issues

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**官方社交账号**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**隐私政策**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.13899

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**文件校验**：444003ca523d966f2993672f2cee8b91558706c7d3c776ec3e07d6aed5d5323d

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**文件大小**：1313850

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**其他文件**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 变更记录

2026-12-11：初次收录；2026-12-15：按官方发布页补全 18 个字段。
