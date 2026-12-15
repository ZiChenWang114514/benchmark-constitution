# FrontierPhysics

物理研究者用本人真实课题出题的端到端研究基准：56个任务要求智能体自主检索文献、开展计算或实验并写出论文，最高通过率不足三成。

## 基本信息

**简称**：FrontierPhysics

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**全称**：FrontierPhysics: Evaluating Agents for End-to-End Physics Research

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**基准版本**：v0.1

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**论文版本**：arXiv v1

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**发布日期**：arXiv v1 提交日期为2026-11-04。

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**主板块**：物理

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**领域标签**：凝聚态物理；原子分子与光物理；量子信息；天体物理；流体力学；统计物理；光子学与成像；高能物理；化学物理

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**许可证**：论文以 CC BY 4.0 发布；任务数据与评测代码的许可证待核实。

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**论文或技术报告**：https://arxiv.org/abs/2611.06910

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**官方代码**：论文和官网均未列出 FrontierPhysics 专用代码仓库。论文引用了 BenchFlow CLI，其 GitHub 仓库为 https://github.com/benchflow-ai/benchflow。

来源: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://github.com/benchflow-ai/benchflow) (访问 2026-12-15)

**数据地址**：https://huggingface.co/collections/benchflow/frontierphysics-task-datasets

来源: [1](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (访问 2026-11-09)

**官方主页**：官方项目页为 https://benchflow.ai/frontierphysics，由 BenchFlow 团队搭建。页面包含排行榜、示例任务、评测方法、常见问题和作者署名等内容。

来源: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/) (访问 2026-12-15)

**论文题名**：FrontierPhysics: Evaluating Agents for End-to-End Physics Research

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

## 发起与维护

**发起方**：BenchFlow 与 University of California, Berkeley 等机构的物理研究者

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**协作机构**：论文作者来自37个机构，包括 Caltech、Harvard、Stanford、Lawrence Berkeley National Laboratory、Oak Ridge National Laboratory 等。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**作者**：Bingran You；Wenjun Ke；Ria Rosenauer；Bo Liu；Wenbo Chen；Min Chen；Shuqi Xu；Yue Ma；Jiechao Feng；Bo Chen；Xiangkai Sun；Jiarui Liu；Jinen Guo；Zeyu Zhou；Xu Huang；Zhuohan Li；Haoyu Li；Heguang Lin；Lijie Ding；Yadong Zeng；Kangqi Zhang；Xinge Liu；Hanwen Liu；Zhenghong Li；Alexander von Recum；Yuchen Zhu；Felix Schwarzfischer；Yizhou Zhao；Jicheng Wang；Binxu Li；Qian Yu；Chan Li；Cheng Dai；Di Wang；Haoyu Zhang；Jiankai Sun；Kaituo Feng；Mian Qin；Ruihong Yin；Yiqun Luo；Weiwei Wu；Shihong Pan；Tsung Yeh Hsieh；Xiao Huang；Yan Zhang；Sihan Li；Zirui Ren；Zengji Tu；Kyoung Whan Choe；Ke Sun；Vincenzo Galia；Vaisakhi Mishra；Jiashu He；Hongyang Wang；Zhiheng Yang；Shubham Gaur；Yifan Gu；Shuyi Wang；Zihao Zuo；Steven Dillmann；Yiyou Sun；Xinyang Han；Hanchung Lee；Molei Tao；Yue Zhao；Shilong Liu；Yuchen Wu；Xuandong Zhao；Xiangyi Li；Florian Brand；Gerbrand Ceder；Hartmut Haeffner

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**当前维护方**：BenchFlow 团队（论文作者署名）

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) (访问 2026-12-15)

## 设计目标

**要测的能力**：评测智能体能否端到端完成理论、计算与实验物理研究：检索文献、制定研究计划、开展研究与实验，并产出结构化结果和科研论文。

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**现有基准的缺口**：作者指出，现有物理基准多为固定问题、孤立子任务或给定答案的论文复现，很少同时检查研究质量与结果正确性。

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

## 构建方式

**题目来源**：42位物理研究者依据本人亲自完成的研究项目出题；182份投稿中录用56题。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**出题人背景**：出题人包括博士生、博士后与研究科学家，来自26个机构；论文称每位出题人平均被引420次。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**审核流程**：三道审核：真实性与来源审查、相近领域专家同行评审、由六位物理学博士组成的管理团队终审。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**质量控制**：出题人须用当前最强智能体本地运行至少三次并做失败模式分析；团队人工复核 GPT-6 Astra 的168次运行，发现9次误判失败并据此修订任务。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**去污染**：运行时源论文默认被屏蔽，只有任务明确列为许可阅读的材料才可读取。官网称，每个通过的结果都会与来源论文核对，若智能体从论文中抄取答案而不是由任务输入算出，该次运行记为失败，排行榜上的通过结果均未如此。论文提到一次试验曾尝试访问截止日期之后的文献，说明设有文献截止时间，但未公开具体日期。

来源: [1](https://benchflow.ai/frontierphysics) [2](https://arxiv.org/html/2611.06910v1) (访问 2026-12-15)

## 数据形式

**题量**：56个任务，覆盖9个物理领域。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**题型**：开放式多步研究任务，需提交可确定性校验的数值产物与论文 paper.pdf。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**模态**：文本、代码、数据文件，部分任务含图像或仿真设备；具体分布见论文附录C。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**语言**：英语

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**难度**：研究级；论文称原项目平均耗时约270天，累计超过8,000小时研究。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**公开与隐藏划分**：论文和官网均未给出公开题与隐藏题的划分规则或题数。论文提到存在隐藏测试，参考值也未公开。官网将示例任务的验证器文件（如 reward.py、rubric.json、test_outputs.py）标为仅供评分者使用的隐藏材料。Hugging Face 合集列出 5 个数据集，内容为任务的科学输入数据。

来源: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (访问 2026-12-15)

## 评测方法

**指标**：总体 Pass@1（三次运行平均）、Pass@3、确定性通过率与公式(1)的加权得分。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**评分方式**：确定性校验器检查数值结果；评审智能体（GPT-5.6 Sol xhigh，运行于 Codex CLI）按出题人编写的评分细则打分；未通过校验器或任一阻断项则记0分。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**提示设置**：各模型用最高可用推理强度，每题运行3次，单次上限10小时；GPT 用 Codex CLI，Claude 用 Claude Code，Grok 用 Grok Build，Gemini 用 Antigravity，其余模型用 Claude Code。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**官方评测脚本**：实验使用 BenchFlow CLI；FrontierPhysics 专用评测仓库地址待核实。

来源: [1](https://arxiv.org/pdf/2611.06910) [2](https://github.com/benchflow-ai/benchflow) (访问 2026-11-09)

**可比性说明**：不同模型使用不同智能体框架，分数同时反映模型与框架；论文另指出 Claude Opus 5.5 作评审时对同系列模型更宽松。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/html/2611.06910v1) [2](https://benchflow.ai/frontierphysics) [3](https://github.com/benchflow-ai/benchflow) (访问 2026-12-15)

**最新数据版本**：v0.1

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**论文修订**：arXiv v1：2026-11-04。

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**饱和情况**：远未饱和：最高总体 Pass@1 为 Claude Opus 5.5 的27.4%。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**污染与争议**：人工复核发现评审与任务设计会造成误判失败；修正后 GPT-6 Astra（xhigh）通过率由14.9%升至20.2%。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2611.06910) [2](https://benchflow.ai/frontierphysics) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-09

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**官方榜**：https://arxiv.org/pdf/2611.06910

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**第三方榜**：第三方网站 Artificial Analysis 在 https://artificialanalysis.ai/evaluations/frontierphysics 收录了该基准的实现。页面称其运行 56 个任务中的 54 个（排除两个依赖 GPU 的任务），所有模型统一使用其 Stirrup 框架并设 750 轮上限，并提醒这些设置与 BenchFlow 官方榜单不同，不宜直接比较。

来源: [1](https://artificialanalysis.ai/evaluations/frontierphysics) (访问 2026-12-15)

**结果快照**：{'rank': 1, 'model': 'claude-opus-5-5', 'score': 27.4, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 2, 'model': 'gpt-6-astra', 'score': 23.2, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / max / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 3, 'model': 'gpt-6-astra', 'score': 19.6, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / xhigh / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 4, 'model': 'gpt-6-1-sol', 'score': 19.6, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 5, 'model': 'gpt-6-1-terra', 'score': 14.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 6, 'model': 'gpt-6-sol', 'score': 14.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 7, 'model': 'claude-fable-5-1', 'score': 11.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 8, 'model': 'claude-opus-5', 'score': 9.5, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 9, 'model': 'gemini-4-argon', 'score': 8.3, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}；{'rank': 10, 'model': 'kimi-k3-1-pro', 'score': 6.5, 'metric': 'overall Pass@1 (%)', 'track': 'FrontierPhysics v0.1 / 56 tasks / 3 rollouts per task / paper Table 8', 'source_url': 'https://arxiv.org/pdf/2611.06910', 'accessed': '2026-11-09'}

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**覆盖说明**：以下为论文表8所列总体 Pass@1 前十个配置，均由基准作者测得。

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

## 联系方式

**公开邮箱**：FrontierPhysics 项目页的“Work with us”链接指向 bingran@benchflow.ai 与 xiangyi@benchflow.ai，用于基准合作咨询。BenchFlow 联系页另列出 xiangyi@benchflow.ai，标注为联合创始人 Xiangyi Li。

来源: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/contact) (访问 2026-12-15)

**代码讨论**：官网未列出 FrontierPhysics 专属的 Issue 页面。项目页的 GitHub 链接指向 BenchFlow 主仓库，其 Issues 页面为 https://github.com/benchflow-ai/benchflow/issues。

来源: [1](https://benchflow.ai/frontierphysics) [2](https://github.com/benchflow-ai/benchflow) (访问 2026-12-15)

**官方社交账号**：官网未列出 FrontierPhysics 专属的社交账号。BenchFlow 官网列出的社交入口只有 Discord 社区，未见 X 等账号。首页与联系页的邀请链接为 https://discord.gg/mZ9Rc8q8W3，项目页的邀请链接为 https://discord.gg/G9dg3EfSva。

来源: [1](https://benchflow.ai/frontierphysics) [2](https://benchflow.ai/) [3](https://benchflow.ai/contact) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://benchflow.ai/contact) [2](https://benchflow.ai/privacy) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.06910

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**文件校验**：afec72218ffc2b82ebdf9a73374b6ed95c75e2ea8b292b21788555db8efb42cc

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**文件大小**：3235112

来源: [1](https://arxiv.org/pdf/2611.06910) (访问 2026-11-09)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.06910) (访问 2026-11-09)

**其他文件**：{'type': 'Hugging Face 任务数据集合集', 'url': 'https://huggingface.co/collections/benchflow/frontierphysics-task-datasets'}

来源: [1](https://huggingface.co/collections/benchflow/frontierphysics-task-datasets) (访问 2026-11-09)

## 变更记录

2026-11-09：最近复核；2026-12-15：按官方发布页补全 11 个字段。
