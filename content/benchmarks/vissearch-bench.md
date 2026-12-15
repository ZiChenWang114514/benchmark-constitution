# VisSearch-Bench

检验多模态智能体在长程开放网页搜索中如何组织和连接视觉证据。

## 基本信息

**简称**：VisSearch-Bench

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**全称**：VisSearch-Bench：评测多模态智能体的长程视觉搜索

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**基准版本**：arXiv:2611.04894，2026-11-03提交

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**论文版本**：arXiv首发版，2026-11-03提交

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**发布日期**：2026-11-03

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**主板块**：多模态

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**领域标签**：视觉搜索；多模态智能体

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**许可证**：代码仓库和 Hugging Face 数据集均未声明许可证。论文页面标注的是 arXiv 非独占分发许可证 v1.0，适用于论文本身。数据卡的许可证字段显示为“unknown”。

来源: [1](https://arxiv.org/abs/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**论文或技术报告**：https://arxiv.org/abs/2611.04894

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**官方代码**：官方代码仓库为 https://github.com/antins-labs/VisSearch-Bench-v1，为公开仓库，包含推理与评测代码、示例配置、使用说明和离线测试。

来源: [1](https://github.com/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) (访问 2026-12-15)

**数据地址**：Hugging Face 数据集地址为 https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1，发布的是英文版，只有一个 test 划分，共 204 条记录。

来源: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://arxiv.org/html/2611.04894) (访问 2026-12-15)

**官方主页**：https://arxiv.org/abs/2611.04894

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**论文题名**：VisSearch-Bench: Evaluating Long Horizon Visual Search in Multimodal Agents

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

## 发起与维护

**发起方**：论文列出清华大学、蚂蚁集团和中国人民大学。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**协作机构**：论文只列出作者单位清华大学、蚂蚁集团和中国人民大学。项目主页和仓库页面没有另列协作机构。

来源: [1](https://arxiv.org/html/2611.04894) [2](https://dingwu1021.github.io/VisSearch-Bench/) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**作者**：ZhengXian Wu; Qianhao Nie; Zhuohong Chen; Junjie Gao; Yuyao Zhang; Yunyao Yu; Hangrui Xu; Cheng Cheng; Guiyu Ma; Jin Zhang; Xingzhong Xu; Kai Yang; Haoqian Wang

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**当前维护方**：项目主页列出的通讯作者为 Kai Yang 和 Haoqian Wang，论文以†标注通讯作者。仓库和项目主页没有声明当前维护方。

来源: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894v1) [3](https://dingwu1021.github.io/VisSearch-Bench/) (访问 2026-12-15)

## 设计目标

**要测的能力**：在长程开放网页搜索中组织视觉信息，并把图像、物体和后续搜索连接起来。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**现有基准的缺口**：论文认为，有些搜索任务只用图像识别初始实体，之后主要靠文本检索，因而看不出智能体如何跨图像连接证据。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

## 构建方式

**题目来源**：人工从公开、可搜索的来源编写题目，收集图像、实体关系和事实，并写下参考答案与证据。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**出题人背景**：未公开

来源: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) (访问 2026-12-15)

**审核流程**：自动检查和人工复核用来看来源是否可访问、答案是否一致，以及是否存在绕过视觉要求的捷径。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**质量控制**：每题有参考答案、可追溯证据和评分规则。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) (访问 2026-12-15)

## 数据形式

**题量**：204道人工编写的题目，7个主领域、25个子领域。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**题型**：集合式、序列式、宽深混合、竞争性视觉消歧，以及由视觉结构引导的搜索。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**模态**：图像与开放网页搜索。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**语言**：发布的 Hugging Face 数据集为英文，题面字段为 question_en，原始图片中的文字保持原语言。英文版由中文版 VisBench-CN 翻译而来，二者的编号、类别、领域和图片顺序相同。论文附录 E.2 提到中文版本的题面字段为 question_zh，发布页未给出该中文版本的地址。

来源: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**难度**：论文和发布页没有定义难度等级。可见的难度指标是参考步骤数：全部 204 题共 3,593 步，平均 17.6 步，中位数 17.0 步，最多 61 步。各题族平均参考步骤从竞争性视觉消歧的 3.9 步到集合式视觉搜索的 23.9 步不等。参考步骤计入规划、检查和答案准备，不计工具调用。

来源: [1](https://arxiv.org/html/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**公开与隐藏划分**：只有一个公开的 test 划分，共 204 条记录，没有单独的公开或隐藏划分。论文没有描述训练、验证或隐藏划分。论文称参考答案和评分规则不包含在被评测智能体的输入中，但发布的数据字段包含 answer 和 gold_trajectory。

来源: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894v1) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

## 评测方法

**指标**：准确率衡量整题是否完成；过程分衡量单项结果和子题答案。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**评分方式**：准确率要求完整的任务成功。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**提示设置**：论文比较16个多模态模型，并比较直接作答与使用搜索工具。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**官方评测脚本**：官方仓库提供直接作答与 ReAct 的推理代码，以及准确率和过程分的评测代码，运行模块分别为 vissearch_bench.inference 和 vissearch_bench.evaluate。仓库还包含示例配置、使用说明和离线测试。README 称示例配置不能复现论文中每个模型的特定设置与重试策略。README 没有列出 DeerFlow 的推理代码。

来源: [1](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**可比性说明**：26.47%来自论文自身实验，不是独立实时榜。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.04894) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**最新数据版本**：arXiv:2611.04894，2026-11-03提交

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**论文修订**：本次只核到2026-11-03提交的版本。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**饱和情况**：未公开

来源: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) [4](https://dingwu1021.github.io/VisSearch-Bench/) (访问 2026-12-15)

**污染与争议**：官方页面没有记录污染或争议公告，论文也没有讨论训练数据污染。需要注意的是：参考答案和参考解已随数据公开，而论文称它们对被评测智能体保密。

来源: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [4](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**衍生基准**：论文和官方页面没有列出基于本基准的其他衍生版本或衍生基准，英文版与中文版的关系见语言字段。

来源: [1](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [2](https://arxiv.org/html/2611.04894) [3](https://github.com/antins-labs/VisSearch-Bench-v1) [4](https://dingwu1021.github.io/VisSearch-Bench/) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-03

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**官方榜**：未公开

来源: [1](https://github.com/antins-labs/VisSearch-Bench-v1) [2](https://dingwu1021.github.io/VisSearch-Bench/) [3](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [4](https://arxiv.org/abs/2611.04894) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**结果快照**：论文报告，最佳系统即使使用搜索工具也只完整解出26.47%的题目。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**覆盖说明**：数字来自论文自身实验，不是独立实时榜。

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2611.04894v1) [2](https://arxiv.org/html/2611.04894) [3](https://dingwu1021.github.io/VisSearch-Bench/) (访问 2026-12-15)

**代码讨论**：问题和反馈通过仓库的 Issues 页面提交。仓库页面没有提及 Discussions。

来源: [1](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://github.com/antins-labs/VisSearch-Bench-v1) [3](https://arxiv.org/abs/2611.04894) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://dingwu1021.github.io/VisSearch-Bench/) [2](https://huggingface.co/datasets/antins-labs/VisSearch-Bench-v1) [3](https://github.com/antins-labs/VisSearch-Bench-v1) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.04894

来源: [1](https://arxiv.org/pdf/2611.04894) (访问 2026-11-08)

**文件校验**：6d01993344ab278f517e5f1c73e1f92ebf992a2e81da515e4024cdabe8a8f2c9

来源: [1](https://arxiv.org/pdf/2611.04894) (访问 2026-11-10)

**文件大小**：49441850

来源: [1](https://arxiv.org/pdf/2611.04894) (访问 2026-11-10)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.04894) (访问 2026-11-08)

**其他文件**：arXiv 页面提供论文 PDF、实验性 HTML 版本和 TeX 源码。论文共 41 页、22 幅图，附录包括附录 F 的定性案例分析，均在同一论文内。

来源: [1](https://arxiv.org/abs/2611.04894) [2](https://arxiv.org/html/2611.04894v1) (访问 2026-12-15)

## 变更记录

2026-11-08：最近复核；2026-12-15：按官方发布页补全 21 个字段。
