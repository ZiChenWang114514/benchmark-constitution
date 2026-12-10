# vEM-Bench

235项任务来自16个数据源、五类结构（包括神经元、线粒体与突触）。智能体需要自行完成重建、测量并给出有证据支持的结论；论文比较了12种配置。

## 基本信息

**简称**：vEM-Bench

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**全称**：vEM-Bench：从体素到结论的细胞超微结构端到端智能体基准

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**基准版本**：arXiv:2612.12808v1

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**论文版本**：arXiv:2612.12808v1（2026-12-08）

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**发布日期**：2026-12-08

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**领域标签**：体积电子显微镜；细胞超微结构；证据链

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**许可证**：论文在 arXiv 采用 CC BY 4.0 许可

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2612.12808

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**官方代码**：https://github.com/fenglingbai/vEM-Bench

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**数据地址**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**官方主页**：https://github.com/fenglingbai/vEM-Bench

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**论文题名**：vEM-Bench: An End-to-End Agent Benchmark for Cellular Ultrastructure Analysis from Voxels to Conclusions

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 发起与维护

**发起方**：上海人工智能实验室

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**协作机构**：中国科学院自动化研究所、马克斯·普朗克脑研究所

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**作者**：Jinyue Guo、Yanchao Zhang、Hao Zhai、Juntao Deng、Zicheng Zhang、Hua Han、Chunfeng Song、Chi Zhang

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**当前维护方**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 设计目标

**要测的能力**：给定结构化查询、体数据与元数据，智能体需自主重建结构、计算测量并产出有证据支持的发现；评价覆盖重建、测量保真、证据判断与运行可靠性

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**现有基准的缺口**：论文指出既有评测多用 Dice 或信息变差等指标给孤立重建模型打分，很少检查测量和分析结论是否支持预定的科学分析

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 构建方式

**题目来源**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**出题人背景**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**审核流程**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**质量控制**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**去污染**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 数据形式

**题量**：235项任务，16个数据源，五类结构

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**题型**：从体素重建到测量再到结论的端到端分析

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**模态**：体积电子显微镜体数据、元数据与结构化查询

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**语言**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**难度**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**公开与隐藏划分**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 评测方法

**指标**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**评分方式**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**提示设置**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**官方评测脚本**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**可比性说明**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 最新情况

**核验日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**最新数据版本**：arXiv:2612.12808v1

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**论文修订**：v1：2026-12-08 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**饱和情况**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**污染与争议**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**衍生基准**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**官方榜**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**结果快照**：论文报告在覆盖六个模型家族、七种框架的12种配置上，运行可靠性与科学有效性存在短板，突触的三维重建尤其弱。本次未逐项抄录分数表

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**覆盖说明**：结果为论文中的作者评测，不是独立第三方榜

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 联系方式

**公开邮箱**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**代码讨论**：https://github.com/fenglingbai/vEM-Bench/issues

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**官方社交账号**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**隐私政策**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.12808

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**文件校验**：db9ca8d93c5aaa68ef2da0f49cdcb3678f2d86f24c08443d60c1c720c59f67f9

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**文件大小**：12136205

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

**其他文件**：待核实

来源: [1](https://arxiv.org/abs/2612.12808) [2](https://arxiv.org/pdf/2612.12808) [3](https://github.com/fenglingbai/vEM-Bench) (访问 2026-12-11)

## 变更记录

2026-12-11：初次收录。
