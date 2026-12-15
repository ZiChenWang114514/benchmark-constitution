# ALiBi-Bench

要求模型把跨地点的地理证据和由事件定义的时间约束组合起来，找回城市尺度视频里全部符合条件的活动出现。论文把这项任务称为组合式地理–时间定位。

## 基本信息

**简称**：ALiBi-Bench

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**全称**：ALiBi-Bench：城市场景中组合地理–时间定位基准

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**基准版本**：arXiv:2612.13455v1

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**论文版本**：arXiv:2612.13455v1（2026-12-08）

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**发布日期**：2026-12-08

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**主板块**：多模态

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**领域标签**：城市视频；地理时间组合；活动区间

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**许可证**：arXiv 页面给出的是 arXiv 非独占发行许可 1.0，不是知识共享许可

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2612.13455

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**官方主页**：https://alibibenchprojectpage.vercel.app/

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-11)

**论文题名**：ALiBi-Bench: Activity-Linked Inter-location Benchmark for Compositional Geo-Temporal Grounding in Urban Scenes

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

## 发起与维护

**发起方**：庆应义塾大学

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**协作机构**：东京大学

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**作者**：Kei Katsumata、Hina Kogure（二人同等贡献）、Komei Sugiura、Taiki Miyanishi

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**资助方**：论文致谢写明部分资助来自 JSPS KAKENHI（编号 25K03177）、JST PRESTO（编号 JPMJPR22P8）、JST Moonshot 与 JST BOOST（编号 JPMJBS2409）。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

## 设计目标

**要测的能力**：组合空间证据与时间证据，找回城市尺度视频中全部符合条件的活动区间

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**现有基准的缺口**：论文把跨地点、由活动联系起来的地理–时间组合定位视为视频理解中尚未被充分评测的能力

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

## 构建方式

**题目来源**：视频为 nuPlan 数据集的前置摄像头录像，配有高精地图与物体标注。视频取自拉斯维加斯、波士顿、匹兹堡和新加坡四座城市，分属两个大洲。查询由 FiRM 自动生成，生成器可见视频、地图以及由标注构建的 4D 场景图，被评测的模型不提供场景图。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**出题人背景**：论文只给出作者所属机构，即庆应义塾大学与东京大学，没有描述作者或标注人员的其他背景。

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**审核流程**：构建分为两个阶段。第一阶段依据验证器的判定和求解器的失败情况改进生成框架（meta-harness）；第二阶段在框架冻结后生成最终查询。求解器的结果从不用于接受或拒绝单条查询。生成器、验证器和求解器均由 GPT-6.1 Sol 担任，分别在相互独立的上下文中调用。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**质量控制**：人工检查覆盖定位是否正确、查询是否唯一、问题能否回答以及真值是否正确。两名标注人员核验了 200 条查询，并分别作为 200 条查询子集的人类参照。真值与人工标注在 tIoU 0.5 和 0.75 下分别在 96.5% 和 93.3% 的查询上一致，以 mIoU 计的一致率为 93.0%。两名标注人员之间的一致率在 tIoU 0.5 和 0.75 下分别为 93.0% 和 88.0%，以 mIoU 计为 92.2%；验证结果的 Gwet’s AC1 为 0.925 和 0.880。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**去污染**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 数据形式

**题量**：共 3,509 条查询，分布在 457 段城市尺度视频中，视频总时长 69.0 小时。多数视频对应 5 到 9 条查询，最长一段为 49.7 分钟，超过 12 分钟的视频有 92 段。论文未给出活动区间总数。文中提到的 100、200、300 条查询规模指的是实验子集，不是正式划分。

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**题型**：共十种查询操作，分为四类：窗口选择类包括完整包含 626 条、重叠检索 518 条、起点选择 420 条、边界跨越 318 条和窗口覆盖 311 条，合计占 62.5%；序数选择类 333 条，占 9.5%；状态组合类包括交集 429 条、并集 53 条和差集 112 条，合计占 16.9%；指代事件类 389 条，占 11.1%。按地理范围划分，本地查询 714 条，路网布局查询 1,629 条，跨地点查询 1,166 条。空答案查询占 2.4%。

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**模态**：城市尺度视频与地理证据

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**语言**：查询为英文。查询平均 66.3 个词，中位数为 65 个词，范围为 23 到 141 个词，全部查询的词表共含 4,260 个不同的词。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**难度**：查询的推理步数为 3 到 25 步，中位数为 10 步。79.7% 的查询需要道路网络推理或跨地点推理。空答案查询占 2.4%，非空答案中 20.8% 包含两个或更多区间，最多 8 个。项目页显示，Claude Fable 5.2 在推理步数不超过 9 步的查询上准确率为 61.5%，在 14 步及以上的查询上为 34.2%。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**公开与隐藏划分**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 评测方法

**指标**：评测报告 GAcc@θ、F1@θ、mIoU 和 Viol. 四项指标，其中主指标为 GAcc@0.5。tIoU 按整数秒的集合计算，预测区间与真值区间通过最大二分图匹配在阈值 θ 下一一配对。F1@θ 等于 2TP 除以（真值区间数加预测区间数），mIoU 对每个真值区间取与其最匹配预测区间的 tIoU 后求平均。Viol. 为完整包含类查询中落在事件窗口之外的预测区间所占比例，F1 与 mIoU 对正例查询做宏平均。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**评分方式**：GAcc@θ 逐条计分。正例查询只有在每个真值区间都被匹配，且预测区间数等于真值区间数时才算正确；负例查询只有模型明确返回空集时才算正确。弃权的得分为零，无效输出按错误计。模型输出先解析为整数秒区间，再进行计分。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**提示设置**：默认输入包括英文查询、统一的回答规则、以图片形式给出的地图，以及以 1 FPS 采样的完整视频。上下文无法容纳全部帧的模型改用 64 帧或 512 帧的均匀采样。输入中不提供场景图、真值、构建记录和工具。论文未给出完整提示词原文。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**可比性说明**：与可比性相关的说明包括：各模型采用的帧数设置不同（1 FPS、64 帧或 512 帧）；64 帧时 59.2% 的答案区间时长不超过 5 秒，短片段可能落在采样帧之间。构建时使用的 GPT-6.1 Sol 同时担任生成器、验证器和求解器，论文称难度并不专属于它，依据是未参与构建的 Claude Opus 5.5 得分更低。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**最新数据版本**：arXiv:2612.13455v1

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**论文修订**：v1：2026-12-08 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**饱和情况**：论文指出，没有任何被评测模型能可靠地找回完整答案集。目前最高的 GAcc@0.5 为 Claude Fable 5.2 的 48.19%，人类在 200 条查询子集上为 89.00%。始终返回空集的平凡基线得分为 2.39%。

来源: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**污染与争议**：论文未讨论数据污染。争议方面，论文称分歧不一定说明真值有误，真值与人工标注在 tIoU 0.5 下的一致率为 96.5%。

来源: [1](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**官方榜**：未公开

来源: [1](https://alibibenchprojectpage.vercel.app/) [2](https://arxiv.org/html/2612.13455v1) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**结果快照**：论文在讨论查询生成时提到 Claude Fable 5.2 与 GPT-6 Astra。本次未抄录各模型的时间交并比或完整找回率

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**覆盖说明**：模型分数表本次未抄录

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

## 联系方式

**公开邮箱**：ke59ka77@keio.jp；hina.chick1717@keio.jp；komei.sugiura@keio.jp；taiki.miyanishi@weblab.t.u-tokyo.ac.jp

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**代码讨论**：未公开

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.13455

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**文件校验**：a54f3b7a336cf79c9a41940869b7f9c46a26d2d6919b8cdb50abdd6bbac05764

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**文件大小**：12890956

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (访问 2026-12-11)

**其他文件**：arXiv 页面提供论文 PDF、HTML（实验性）和 TeX 源码三种格式。项目页提供 BibTeX 引用条目，键名为 katsumata2026alibibench，并标注论文状态为审稿中（Under review）。

来源: [1](https://arxiv.org/abs/2612.13455) [2](https://alibibenchprojectpage.vercel.app/) (访问 2026-12-15)

## 变更记录

2026-12-11：初次收录；2026-12-11：补上论文中换行断开的项目页地址；2026-12-15：按官方发布页补全 28 个字段。
