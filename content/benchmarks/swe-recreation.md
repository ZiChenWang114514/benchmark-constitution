# SWE-Recreation

SWE-Recreation 要求智能体仅通过像素与键鼠操作理解并重建54个真实网站与安卓应用，对应1,446条隐藏工作流需求。作者自测中，五个系统按应用等权平均的加权保真最高为0.530，完全复现需求比例最高为22.9%，由Kimi Code与Kimi K3取得。

## 基本信息

**简称**：SWE-Recreation

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**全称**：SWE-Recreation：面向软件复现的编码智能体基准

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**基准版本**：arXiv:2611.26311v1；54个真实应用、1,446条隐藏需求

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**论文版本**：arXiv:2611.26311v1（2026-11-19）

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**发布日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**主板块**：代码

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**领域标签**：软件复现；黑盒界面交互；编码智能体

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可；已获取的GitHub仓库未公布许可证文件

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.26311

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**官方代码**：https://github.com/nologistic/recreate-anything

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**数据地址**：https://github.com/nologistic/recreate-anything

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

**论文题名**：SWE-Recreation: Benchmarking Coding Agents for Software Recreation

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

## 发起与维护

**发起方**：清华大学深圳国际研究生院、清华大学与香港中文大学

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**协作机构**：未公开

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) (访问 2026-12-15)

**作者**：Zhiyao Xu、Zhanjie Ding、Hongyao Yu、Jingyu Xiao；Xu、Ding与Yu为共同第一作者

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**当前维护方**：GitHub 仓库 nologistic/recreate-anything 的所有者账号为 nologistic，贡献者列表为空。论文未指定维护方，论文由 Jingyu Xiao 于 2026 年 11 月 19 日提交至 arXiv。

来源: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/abs/2611.26311) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查智能体能否只通过渲染像素以及指针与键盘，在无法访问文档对象模型、源码、日志或后端的条件下，主动探索陌生应用并重建可运行的复现件，使隐藏的多步、有状态工作流在自适应裁判下得到满足

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**现有基准的缺口**：论文认为现有网页与计算机使用基准以及从截图或规格生成代码的工作，通常预先告知目标、提供演示或允许读取内部结构；交互式重建基准则由他人选定观察轨迹，因而没有检验智能体能否像人一样靠使用产品来理解并重建软件

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

## 构建方式

**题目来源**：54个真实应用，其中28个网站、26个安卓应用；共1,446条由人工撰写的隐藏需求，网站共848条（每应用均值30.3、范围12至57）、安卓共598条（每应用均值23.0、范围13至77）。明确排除集覆盖无法在单机上忠实复现或验证的行为，网站排除条目438条；持久化需求分别占网站的16.9%（143条）与安卓的22.6%（135条）

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**出题人背景**：作者来自清华大学深圳国际研究生院、清华大学与香港中文大学

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**审核流程**：每条需求由视觉语言模型根据探索轨迹起草清单，并由第二位标注者对照在线应用核对，删除含糊或不可测项目；论文称专家抽查中超过95%的已审裁判判断被视为正确

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**质量控制**：代码层强制要求引用观察帧、封闭评分词表、完整需求覆盖与固定报告格式；持久化需求须提供变化前、变化后以及重新加载或重启后的证据才能得满分；同一固定裁判模型评测所有系统，该裁判不是被评系统之一

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**去污染**：论文未描述去污染或防泄漏流程。附录A指出，实时目标缺少确定性重置，且可能已出现在预训练数据中。论文另称，工作流集合 W 从不向智能体透露，复现件使用公开的虚构素材，不需要真实用户数据。

来源: [1](https://arxiv.org/html/2611.26311v1) (访问 2026-12-15)

## 数据形式

**题量**：完整基准为54个应用、1,446条需求。平衡对照覆盖16个共有网站与全部26个安卓应用，共42个目标、1,111条需求；网站功能类型分析另用513条网站需求

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**题型**：隐藏工作流复现任务：智能体须探索参考应用、实现复现件并自检；裁判自适应执行每条工作流并对照预期结果评分，等级为完全、部分、占位或损坏

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**模态**：界面截图像素、指针与键盘操作，以及生成的代码与可运行复现件

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**语言**：论文未说明应用或界面的自然语言。论文称安卓复现件面向一个固定的原生技术栈，但未点名。仓库 README 写明运行环境为 Python 3.12，并称安卓流水线生成的工程为 Kotlin 加 Compose。

来源: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

**难度**：不同应用与工作流差异明显：论文举例称Trello的36条需求中有26条涉及自动化，Desmos Geometry的均分为0.203、极差仅0.066，显示分数普遍偏低

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**公开与隐藏划分**：评分用需求清单对智能体隐藏；排除集既不要求智能体实现，也不计分

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

## 评测方法

**指标**：加权保真分数按完全、部分、占位、损坏分别赋权1、0.5、0.25、0并在需求上平均；另报告完全得分比例、持久化加权保真、探索覆盖、发现到实现、视觉相似度、探索动作比等过程与落地指标。主要对照采用按应用等权平均

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**评分方式**：固定裁判模型GPT-6-Astra通过人机式界面自适应执行隐藏工作流，并以像素证据给出等级；另有事后裁判估计探索覆盖。覆盖为对采样关键帧的估计而非真值，缺失判断被排除而非计为未到达

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**提示设置**：智能体只看到渲染像素，通过指针与键盘操作，没有任务提示或特权接口；论文报告五种系统的探索步数与耗时不等，例如DeepSeek平均167.9步、45.1分钟，Kimi平均133.9步、112.9分钟

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**官方评测脚本**：论文称代码与数据位于 https://github.com/nologistic/recreate-anything ；仓库提供评测基础设施说明

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**可比性说明**：分数描述的是包含规划、工具使用与上下文管理在内的整套系统。平衡对照使用42个目标而非全部54个应用，部分指标因可用目标数不同而分母不一；排名会随应用组合变化。结果为描述性模式，论文认为需要重复运行、独立标注与受控干预才能解释原因

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**论文修订**：v1：2026-11-19 提交

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**饱和情况**：未饱和：在按应用等权平均下，五个前沿系统的加权保真最高为0.530，完全复现需求比例最高为22.9%，部分得分仍是最强复现件中的最大份额

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**污染与争议**：探索覆盖是事后裁判对采样关键帧的估计，负向判断不能核实遗漏，正向判断可能只覆盖工作流的一部分；安卓导出提供任务级分数与覆盖，但不含理由、截图或已核实的规格编号映射。网站功能类型由人工智能辅助编码，未经独立人工验证

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.26311v1) [2](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/html/2611.26311v1) [3](https://github.com/nologistic/recreate-anything) (访问 2026-12-15)

**结果快照**：论文在42个目标的应用宏平均上报告：Kimi Code加Kimi K3 加权保真0.530、完全得分22.9%；DeepSeek Harness加V4.1-Flash为0.472；ZCode加GLM-5.3-Flash为0.362；Codex加GPT-6-Sol为0.352；Claude Code加Opus 4.8为0.277。Kimi的组合视觉相似度为0.295、探索动作比为0.535。这些数字均为作者自测

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测；五种被评系统为Kimi Code加Kimi K3、DeepSeek Harness加V4.1-Flash、ZCode加GLM-5.3-Flash、Codex加GPT-6-Sol、Claude Code加Opus 4.8。加权保真等主指标使用42个目标，持久化加权保真使用38个目标

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

## 联系方式

**公开邮箱**：论文列出的作者邮箱：xu-zy25@mails.tsinghua.edu.cn、dingzj25@mails.tsinghua.edu.cn、3075401625@qq.com、jyxiao@link.cuhk.edu.hk

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**代码讨论**：https://github.com/nologistic/recreate-anything/issues

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**官方社交账号**：未公开

来源: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/html/2611.26311v1) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/html/2611.26311v1) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.26311

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**文件校验**：936d5868dbb12c8f32d9669efd62b215e94d760ce96afdf766292849b4238ccd

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**文件大小**：1190951

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.26311) [2](https://arxiv.org/pdf/2611.26311) [3](https://github.com/nologistic/recreate-anything) (访问 2026-11-22)

**其他文件**：代码仓库另有 README.zh-CN.md、USAGE.md、AGENTS.md，以及 docs 目录（含架构、API 契约、评测契约、指标、安卓平台与安全模型等说明），并附带 review_specs 评审清单、android_targets 安卓目标登记、android_apks 目标安装包、android_seeds 种子材料、sample_apps 示例应用与 schemas 模式定义。arXiv 摘要页另给出论文的 TeX 源文件。

来源: [1](https://github.com/nologistic/recreate-anything) [2](https://arxiv.org/abs/2611.26311) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 12 个字段。
