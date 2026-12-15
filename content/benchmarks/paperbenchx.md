# PaperBenchX

跨电磁、光子、化学、材料、生物和机器人等方向，复现论文中的关键实验。

## 基本信息

**简称**：PaperBenchX

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**全称**：PaperBenchX：智能体能否跨学科复现科学

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**基准版本**：arXiv:2610.39744，2026-10-29提交

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**论文版本**：arXiv首发版，2026-10-29提交

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**发布日期**：2026-10-29

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**主板块**：综合科学

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**领域标签**：论文复现；科学计算

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**许可证**：MIT（代码仓库）

来源: [1](https://github.com/UniPat-AI/PaperBenchX) (访问 2026-11-10)

**论文或技术报告**：https://arxiv.org/abs/2610.39744

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**官方代码**：https://github.com/UniPat-AI/PaperBenchX

来源: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (访问 2026-11-08)

**数据地址**：https://github.com/UniPat-AI/PaperBenchX

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**官方主页**：https://arxiv.org/abs/2610.39744

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**论文题名**：PaperBenchX: Can AI Reproduce Science Across Disciplines?

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 发起与维护

**发起方**：论文署名机构包括UniPat AI和北京大学。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**协作机构**：论文署名单位为UniPat AI与北京大学。17位作者中，14位署UniPat AI，Baobao Chang、Lin Chang和Jianjun Wu三位顾问署北京大学。论文未列出其他协作机构。

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**作者**：Ruoyu Wu; Zengji Tu; Aolong Sun; Tianyi Ma; Junren Li; Xinbo Xu; Li Fu; Ziyan Zhang; Pinrui Huang; Xiaochen Wang; Chengda Wu; Yutao Zhou; Jianjun Wu; Lin Chang; Baobao Chang; Liang Chen; Kuan Li

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**当前维护方**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

## 设计目标

**要测的能力**：把论文中的关键实验做成可运行流程，并在干净环境中重放后，用重新生成的证据支持原科学主张。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**现有基准的缺口**：论文认为已有复现基准主要集中在人工智能和机器学习，软件栈比较同质；跨学科复现还要求操作学科自己的科学软件。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 构建方式

**题目来源**：93个由专家构建的任务，各自对应一篇已发表论文中的可核验科学主张。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**出题人背景**：每个任务由一名领域专家从论文中选定主张、确定范围并完成构建。论文称构建与校验共需超过1000小时的博士水平专家工作。论文未说明这些专家的学位、职称或其他资质。

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**审核流程**：构建分两阶段：领域专家选定论文主张、确定范围、配置环境、编写公开任务说明并实现私有参考流程；随后编写评分量规，在干净容器中重跑参考流程，并用成功、部分成功和无效的流程做校准评分。两位独立领域专家审核科学范围、公平性、可复现性、证据要求和评分。范围、环境或参考流程不合格的任务回到第一阶段重建，评分或评测器问题退回量规构建，只有通过全部流程的任务才会冻结。

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**质量控制**：提交的流程会在干净环境中从头重放，只对重新生成的证据按专家标准计分。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**去污染**：除公开的代表性任务外，其余任务作为隐藏评测集保留，以降低测试集污染。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 数据形式

**题量**：93个任务，覆盖12个研究方向和10种科学计算环境。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**题型**：智能体需要重建实验、运行并诊断，然后交付可运行的流程。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**模态**：论文、任务说明，以及学科原生的科学计算环境。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**语言**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**难度**：论文和项目博客没有给出任务级难度等级。领域难度定义为100减去跨模型平均部分分，见论文图5。全部93个任务共3168条可评分条目，每题中位数为38条；智能体运行时限中位数为7小时。

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**公开与隐藏划分**：论文公开每个研究方向的一个代表性任务，共十二个；其中九个带可再分发环境，三个依赖商业许可软件，只公开任务说明和评分细节。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 评测方法

**指标**：完全复现以90%为阈值；同时报告平均量规分。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**评分方式**：只对干净重放中重新生成的证据计分，不接受只是看起来合理的最终答案。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**提示设置**：论文比较了10个前沿智能体配置。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**官方评测脚本**：https://github.com/UniPat-AI/PaperBenchX

来源: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (访问 2026-11-08)

**可比性说明**：摘要中的14%与正文中的13个任务都来自同一篇论文的自报实验。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**最新数据版本**：论文所述的十二任务公开包，仓库为UniPat-AI/PaperBenchX。

来源: [1](https://arxiv.org/abs/2610.39744) [2](https://github.com/UniPat-AI/PaperBenchX) (访问 2026-11-08)

**论文修订**：本次只核到2026-10-29提交的版本。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**饱和情况**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**污染与争议**：论文与README称，除12个公开代表任务外，其余81个任务作为受控访问的隐藏评测集保留，以降低测试集污染。私有参考流程、参考产物和评分容差不提供给智能体，回归检查中也包含提示注入用例。3个依赖商用软件的公开任务需自备许可证才能运行（README指明为HFSS）。README提醒，12个演示任务上的结果不能代表81个受限任务。

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-10-29

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**官方榜**：官方榜单位于 https://unipat.ai/blog/PaperBenchX 页面的第05节“Leaderboard”，展示十个智能体配置在93个任务上的完全复现分与部分分，并附阶段与研究方向视图。该节没有独立页面，内容为动态加载。

来源: [1](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/html/2610.39744v1) [2](https://github.com/UniPat-AI/PaperBenchX) [3](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**结果快照**：论文摘要称，最佳配置在90%阈值下只完全复现14%的任务，平均量规分介于27.53%与59.08%。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**覆盖说明**：数字来自论文自身实验，不是独立实时榜。

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 联系方式

**公开邮箱**：paperbenchx@unipat.ai，项目博客贡献者部分写明用于PaperBenchX后续合作；contact@unipat.ai，见站点页脚。

来源: [1](https://unipat.ai/blog/PaperBenchX) [2](https://unipat.ai/) (访问 2026-12-15)

**代码讨论**：https://github.com/UniPat-AI/PaperBenchX

来源: [1](https://github.com/UniPat-AI/PaperBenchX) (访问 2026-11-08)

**官方社交账号**：X账号 @UniPat_AI，链接为 https://x.com/UniPat_AI。

来源: [1](https://unipat.ai/) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://unipat.ai/) [2](https://unipat.ai/blog/PaperBenchX) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2610.39744

来源: [1](https://arxiv.org/pdf/2610.39744) (访问 2026-11-08)

**文件校验**：b3290184c24169a32b1439121cf800fca648bfde90a8422e34cba136defd1444

来源: [1](https://arxiv.org/pdf/2610.39744) (访问 2026-11-10)

**文件大小**：7384443

来源: [1](https://arxiv.org/pdf/2610.39744) (访问 2026-11-10)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

**其他文件**：https://github.com/UniPat-AI/PaperBenchX

来源: [1](https://arxiv.org/abs/2610.39744) (访问 2026-11-08)

## 变更记录

2026-11-08：最近复核；2026-12-15：按官方发布页补全 15 个字段。
