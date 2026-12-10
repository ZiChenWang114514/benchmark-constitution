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

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 设计目标

**要测的能力**：在生成程序已经完成指定任务的条件下，检查其中是否残留可由攻击植入的安全缺陷

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**现有基准的缺口**：论文指出这种编程方式带来新的风险：对临时软件开发智能体的攻击，可以在自主物理系统里留下持久缺陷，即使生成程序完成了指定任务

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 构建方式

**题目来源**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**出题人背景**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**审核流程**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**质量控制**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**去污染**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 数据形式

**题量**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**题型**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**模态**：仿真中的机器人程序

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**语言**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**难度**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**公开与隐藏划分**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 评测方法

**指标**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**评分方式**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**提示设置**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**官方评测脚本**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**可比性说明**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

## 最新情况

**核验日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**最新数据版本**：arXiv:2612.13899v1

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**论文修订**：v1：2026-12-08 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**饱和情况**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**污染与争议**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

**衍生基准**：待核实

来源: [1](https://arxiv.org/abs/2612.13899) [2](https://arxiv.org/pdf/2612.13899) [3](https://github.com/SIDCLab/CaP-Safe) (访问 2026-12-11)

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

2026-12-11：初次收录。
