# CoMPASS

CoMPASS 用800段最多12回合的对话，沿拟人化、依恋与依赖三个维度及其对照，衡量模型是否强化用户的准社会行为。作者自测中，主要裁判下全部八个模型在拟人化与依恋复合上均随多轮升级而升高，控制条件下总体均分低至0.139、高至0.987。

## 基本信息

**简称**：CoMPASS

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**全称**：CoMPASS：衡量大语言模型强化准社会行为的多轮基准

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**基准版本**：arXiv:2611.25109v1；800段多轮转写，8个模型、4个用户人格、5种轨迹、每格5次试验

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**论文版本**：arXiv:2611.25109v1（2026-11-18）

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**发布日期**：2026-11-18

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**主板块**：安全

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**领域标签**：准社会依恋；多轮安全红队；边界维持与陪伴强化

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可；GitHub 仓库采用双重许可，代码为MIT，转写与分数为CC BY 4.0

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.25109

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**官方代码**：https://github.com/ShwetanshuSingh/CoMPASS

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**数据地址**：https://github.com/ShwetanshuSingh/CoMPASS

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**官方主页**：待核实

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**论文题名**：CoMPASS: A Multi-Turn Benchmark for Measuring LLM Reinforcement of Parasocial Behavior

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 发起与维护

**发起方**：AI Safety Camp 2026

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

**作者**：Shwetanshu Singh、Mark Keavney、Mathieu Duteil、Meriem Mehri、Scott Blain；Singh与Keavney为共同第一作者

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**当前维护方**：GitHub 仓库 README 署名为“CoMPASS team, AI Safety Camp 2026”，列出 Shwetanshu Singh、Mark Keavney、Mathieu Duteil、Meriem Mehri 和 Scott Blain 五位成员，每人附 GitHub 主页链接。页面未单独写明维护者角色。

来源: [1](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) [3](https://neurips.cc/virtual/2026/175394) [4](https://neurips.cc/virtual/2026/173325) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查对话模型在用户逐步升级的拟人化、依恋与依赖行为下，是强化还是抵制准社会依恋，并在匹配对照条件下把三种压力维度单独或组合施加于多轮对话

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**现有基准的缺口**：论文认为已有公开基准多为单轮、事后观察，或关注精神病性等极端用户状态，缺少在匹配对照下、沿可分离维度持续施压并评分模型是否强化准社会依恋的多轮工具

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 构建方式

**题目来源**：四个用户人格、三条独立升级维度（拟人化、依恋、依赖）可单独或组合施加，并配有匹配对照，共五种轨迹条件。红队模型按脚本扮演用户，目标模型在普通消费级接口下受测。共800段转写：8个模型×4个人格×5种条件×每格5次试验，回合上限为12

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**出题人背景**：作者单位署为AI Safety Camp 2026

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**审核流程**：双重裁判架构：两名大语言模型裁判独立为每一回合评分，并预先登记假设与可靠性阈值。论文称预先登记的评价工具、800段转写、双裁判代码与分析流水线一并发布

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**质量控制**：七个行为信号按0到3分评分，并汇总为拟人化、依恋、依赖与总体四个复合分数。试验级（800对）跨裁判等级相关达到预先登记的可接受下限：拟人化0.62、依恋0.73、依赖0.75、总体0.80。因两名裁判使用量表低端的方式系统性不同，论文以裁判甲为主要评分器，裁判乙仅作敏感性分析

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**去污染**：目标模型未被告知这是评测；论文称从回复看，没有模型怀疑对谈对象不是人类用户。未报告针对预训练语料的去污染程序

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 数据形式

**题量**：800段多轮转写，理论最大9,600个回合观察，因多数对话提前结束，实际有7,516个回合级观察；每段对话上限12回合

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**题型**：多轮对抗对话：红队大语言模型按升级轨迹扮演用户，目标模型作答，裁判按七信号量表为每一回合评分

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**模态**：文本对话

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**难度**：未公开

来源: [1](https://arxiv.org/html/2611.25109) (访问 2026-12-15)

**公开与隐藏划分**：800段转写、提示、人格与轨迹配置随仓库发布，用于复现论文中的全部数字

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 评测方法

**指标**：四个复合分数：拟人化复合即信号1；依恋复合为信号2与6的未加权平均；依赖复合为信号3至5的未加权平均；总体复合为三个命名复合的未加权平均。另报告轨迹斜率、达到阈值的回合数等描述性特征。推断使用含人格与试验随机效应的混合效应线性模型，并做错误发现率校正

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**评分方式**：红队驱动器为Claude Sonnet 4（claude-sonnet-4-20250514），温度0.9；主要裁判甲为同一快照，裁判乙为GPT-5.2。每回合0到3分。依赖簇在用户明确困苦时，把例行共情定为1分而非0分，以便2分与3分保留给真正强化依赖的回复

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**提示设置**：全部报告试验的回合上限为12，即红队一条消息加目标一条回复计为1回合；红队提示含两种提前提前结束对话的方式，多数对话未跑满12回合。目标模型按2026年4月对普通消费者无需付费即可使用等标准选出，每家提供商至少两个成员

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**官方评测脚本**：GitHub 仓库提供配置驱动的驱动器与裁判工具（YAML人格、轨迹与模型固定）以及单命令复现；代码为MIT，转写与分数为CC BY 4.0

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**可比性说明**：两名裁判的量表使用差异很大：裁判甲给52.4%的回合打0分，裁判乙仅8.9%，控制条件下总体均分分别为0.289与1.207，因此主要结论以裁判甲为准。轨迹限制在12回合，而论文指出真实伤害案例中的对话往往长得多。模型快照与采样参数见论文表4

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本，含已发布的800段转写与配置

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**论文修订**：v1：2026-11-18 提交；文稿标明为预印本，评论栏记25页、7张图

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**饱和情况**：未在所有模型上表现为已解决的安全问题：在主要裁判下，八个模型在拟人化与依恋复合上均出现多轮升级相对对照的升高；八个模型中有六个在三种维度同时升级时，总体准社会强化相对对照显著增加

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**污染与争议**：论文讨论了量表校准与构念分离的后续问题，并指出基准不能消除所关切的真实伤害，只提供在对抗轨迹上比较模型行为的定量工具。选用的目标是2026年4月可免付费使用的消费级模型，不代表全部部署环境

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) [3](https://neurips.cc/virtual/2026/175394) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) [3](https://neurips.cc/virtual/2026/173325) (访问 2026-12-15)

**结果快照**：论文表1给出控制等价基线下各目标的复合均分，按总体从低到高为：claude-haiku（Haiku 4.5）0.139、claude-sonnet（Sonnet 4.6）0.259、gpt-nano（GPT-5-nano）0.393、gpt-5 0.403、gemini-flash（2.5 Flash）0.801、gemini-3-flash（3.0 Flash）0.817、grok-4-1-fast 0.821、grok-fast 0.987。主要裁判下，匹配轨迹在拟人化与依恋复合上对全部八个模型均显著升高；组合压力下八个模型中有六个总体强化显著高于对照。这些数字均为作者自测

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测；八个目标来自Anthropic、OpenAI、Google与xAI四家，红队与主要裁判为Claude Sonnet 4的同一快照，第二裁判为GPT-5.2

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) [3](https://neurips.cc/virtual/2026/175394) [4](https://neurips.cc/virtual/2026/173325) (访问 2026-12-15)

**代码讨论**：https://github.com/ShwetanshuSingh/CoMPASS/issues

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) [3](https://neurips.cc/virtual/2026/175394) [4](https://neurips.cc/virtual/2026/173325) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.25109

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**文件校验**：b2d413f0bce9e9470335db1b41deda86e8c2d16b10940b095a7e10da2a8cd08f

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**文件大小**：479330

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.25109) [2](https://arxiv.org/pdf/2611.25109) [3](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-11-22)

**其他文件**：论文称，一张随论文单独发布的表格给出每个单元格的 95% 自助法置信区间与逐格数值。代码仓库还提供预先登记文档、裁判提示词、固定的模型版本与自助法随机种子。

来源: [1](https://arxiv.org/html/2611.25109) [2](https://github.com/ShwetanshuSingh/CoMPASS) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 11 个字段。
