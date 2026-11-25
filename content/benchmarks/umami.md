# UMAMI

把食物图像、营养记录与个人摄入历史联系起来的膳食决策基准，测试集含2708道视觉问答题、406项推荐与1220项替换。作者报告，规则流水线在问答上的成对正确率可达0.880，但推荐的完整请求准确率仍然很低，例如SGL为0.132、随机排序为0.095。

## 基本信息

**简称**：UMAMI

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**全称**：UMAMI：面向有证据依据的膳食决策的多模态基准数据集

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**基准版本**：arXiv:2611.31068v1；三项诊断任务

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**论文版本**：arXiv:2611.31068v1（2026-11-23）

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**发布日期**：2026-11-23

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**领域标签**：膳食决策；食物视觉问答；个性化推荐与替换

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**许可证**：论文在 arXiv 采用 CC BY 4.0 许可；题目、划分与派生表使用 CC BY 4.0，代码为MIT许可；图像保留其原始许可，部分为CC BY、CC BY-SA或公有领域

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**论文或技术报告**：https://arxiv.org/abs/2611.31068

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**官方代码**：https://anonymous.4open.science/r/UMAMI-B3EE/

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**数据地址**：https://umami-benchmark.github.io/

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**官方主页**：https://umami-benchmark.github.io/

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**论文题名**：UMAMI: A Multimodal Benchmark Dataset for Evidence-Grounded Dietary Decisions

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 发起与维护

**发起方**：康涅狄格大学

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**协作机构**：圣母大学（据论文作者单位）

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**作者**：Safal Thapaliya、Jiatan Huang、Debapriya Chatterjee、Yanfang Ye；通讯作者 Chuxu Zhang

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**当前维护方**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 设计目标

**要测的能力**：考查多模态系统能否把食物图像对应到正确的营养记录，并依据营养规则与个人摄入历史作答，覆盖视觉营养问答、个性化食物推荐与条件感知的食物替换三项任务

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**现有基准的缺口**：论文强调，仅识别图像中的食物并不能提供营养信息，视觉相似的食物可以有不同营养谱，满足营养约束也不等于该食物与个人随后摄入相关，因此需要把图像、营养记录与摄入历史连在一起评估

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 构建方式

**题目来源**：营养与摄入记录来自公开去标识的美国国家健康与营养检查调查；图像从Recipe1M、Openverse、维基共享、Open Food Facts与网络检索中独立收集，并经一致性、安全筛查与模型评审。评估按调查周期划分受访者，按任务划分重复图像组，并按食物编码前缀划分问答

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**出题人背景**：作者来自康涅狄格大学MINDS实验室与圣母大学

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**审核流程**：对初始收集的500项做盲审人工审计，三次完整评审的总体加权误接受率分别为7.9%、10.2%与11.7%，平均成对Cohen κ为0.40；该估计不包括仅用于测试的扩展集与任务标签

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**质量控制**：感知哈希与特征相似度用于排除与图库近重复的查询；静态目录属性可跨划分共享，但行为边与流行度估计只用训练受访者；推荐选项位置独立打乱

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**去污染**：用于收集图像的评审模型检查点与过滤器被排除在评测之外；训练受访者的评价历史不进入测试

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 数据形式

**题量**：资源概况为75857名受访者、2087312次可靠进食事件、10214个食物编码（其中7083个有营养剖面）、20492幅图像与30274条图像–食物链接、8821幅图库图像、10179条初始查询（其中9202条来自与图库不同的来源）、2040幅可分发图像。测试任务量为视觉问答2708题（1290对）、推荐406项、替换1220项（610对）；另有8428幅仅用于测试的查询扩展

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**题型**：视觉问答在成对题目上比较视觉证据变化；个性化推荐在营养约束下排序并要求完整请求同时满足合规与正相关；条件感知替强调源食物识别与全部营养约束，可输出唯一合法替换或无替换

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**模态**：食物图像、结构化营养记录与个人摄入及健康状态记录

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**难度**：完整请求准确率在所评系统上仍然很低；错误既来自食物记录选择，也来自营养规则应用

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**公开与隐藏划分**：数据集、任务实例、评测代码与仪表板在官方主页发布；受访者标识被标记化，使用须遵守国家卫生统计中心的数据使用条款

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 评测方法

**指标**：视觉问答报告题目正确率与成对正确率；推荐报告合规率、条件相关性与完整请求准确率；替换报告实例正确率与成对正确率

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**评分方式**：成对正确率要求一对中的两个答案都正确；推荐的完整请求准确率等于合规率与在合规请求上的条件相关性之积

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**提示设置**：论文按直接视觉语言模型、匹配加规则以及检索增强等配置报告结果，各配置在证据获取与推理设置上并不相同

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**官方评测脚本**：官方主页提供数据集卡、评测汇总与代码入口

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**可比性说明**：论文写明模型比较是描述性的，因为各配置在证据获取、适应与推理设置上不同，限制了关于架构优劣的结论；结果也不评估临床膳食适宜性或健康结局

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 最新情况

**核验日期**：2026-11-25

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**最新数据版本**：官方主页在2026-11-25提供的研究快照与论文v1汇总

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**论文修订**：v1：2026-11-23提交

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**饱和情况**：未饱和：推荐任务上完整请求准确率仍然很低，例如带共享匹配过滤器的排序方法为0.132，随机排序为0.095

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**污染与争议**：图像到食物的对应尚未经过完整人工验证，部分指定记录不能描述整餐；五幅图库图像因覆盖丢失，另有少量图像为感知近似恢复而非字节级原件；八幅被标记为不安全内容的图像已移除；使用受国家卫生统计中心条款约束，禁止试图识别受访者

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**衍生基准**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 榜单快照

**快照日期**：2026-11-25

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**官方榜**：https://umami-benchmark.github.io/

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**结果快照**：论文报告：在视觉问答上，SigLIP2零样本匹配配合确定性规则与KAPING（Qwen，推理）都达到0.922的题目正确率，规则流水线的成对正确率为0.880，领先的直接模型Qwen3-VL-8B（推理）为0.765。在推荐上，MOPI-HFRS的合规率为0.623但完整请求准确率为0.117，SGL对应为0.576与0.132，随机排序为0.095。在替换上，SigLIP2零样本加规则的成对正确率为0.936，领先的直接模型MiMo-VL-7B-RL为0.779。上述数字均为作者自测

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**覆盖说明**：结果为论文作者在所述配置下的自测；官方主页同时提供手稿汇总的JSON快照

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 联系方式

**公开邮箱**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**代码讨论**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**官方社交账号**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**隐私政策**：使用须遵守美国国家卫生统计中心关于国家健康与营养检查调查的数据使用条款

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.31068

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**文件校验**：c137c76911a3d4455dccbbba50b20268d128f61c42cd7de107629ff1f213dd03

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**文件大小**：2651422

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

**其他文件**：官方主页提供食物目录与结果汇总JSON；论文还讨论图像许可与八幅不安全图像的移除

来源: [1](https://arxiv.org/abs/2611.31068) [2](https://arxiv.org/pdf/2611.31068) [3](https://umami-benchmark.github.io/) (访问 2026-11-25)

## 变更记录

2026-11-25：初次收录。
