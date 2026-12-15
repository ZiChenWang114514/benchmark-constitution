# PhyDEX

面向视觉–语言–动作模型的抛掷物理推理基准，含35,000条轨迹、9项任务与100个场景，要求推断质量、质心与摩擦。作者报告 GR00T N1.7、DynamicVLA 与 ForceVLA 的总体平均成功率分别为0.9%、0.2%与2.4%。

## 基本信息

**简称**：PhyDEX

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**全称**：PhyDEX：通过动态外在灵巧性考查视觉–语言–动作模型物理推理的基准

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**基准版本**：arXiv:2611.26565v1；35,000条轨迹（143小时）、9项任务、100个场景

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**论文版本**：arXiv:2611.26565v1（2026-11-19）

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**发布日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**主板块**：机器人与具身

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**领域标签**：视觉语言动作模型；抛掷操作；物理推理；外在灵巧性

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 CC-BY-4.0 许可；数据与代码许可证未在论文中公布

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.26565

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**官方代码**：官方代码仓库为 GitHub 上的 voanhhao3830/PhyDEX，项目页给出的代码链接指向该仓库。README 写明该版本提供仿真任务与自主数据生成，代码基于 Isaac Sim、Isaac Lab、RoboCasa、GraspGen-X、cuRobo 与 LeRobot 构建。

来源: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://uark-aicv.github.io/PhyDEX/) (访问 2026-12-15)

**数据地址**：数据集托管在 Hugging Face，地址为 https://huggingface.co/datasets/haov3830/PhyDEX，项目页与 GitHub README 均指向该地址。数据卡目前为空。页面显示约 35.4k 个回合，帧率 10 fps，3 路相机，视频为 352×256 的 AV1 编码。论文写明成功轨迹以 LeRobot 标准格式保存。

来源: [1](https://huggingface.co/datasets/haov3830/PhyDEX) [2](https://github.com/voanhhao3830/PhyDEX) [3](https://arxiv.org/html/2611.26565) (访问 2026-12-15)

**官方主页**：论文给出项目页 https://uark-aicv.github.io/PhyDEX/

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**论文题名**：PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

## 发起与维护

**发起方**：阿肯色大学 AICV Lab、VinUniversity、斯图加特大学、德国人工智能研究中心、马克斯·普朗克智能系统学院与利物浦大学

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**协作机构**：待核实

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**作者**：Hao Vo、Taisei Hanyu、Yuki Ikebe、Pham Tri Quang、Sreevenkata Anjani Tishita Godavarthi、Nghi D. Q. Bui、Daniel Sonntag、Chase Rainwater、Duy Minh Ho Nguyen、Anh Nguyen、Ngan Le；Hao Vo、Taisei Hanyu 与 Yuki Ikebe 贡献等同

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**当前维护方**：页面未说明维护方。代码仓库属主为 GitHub 账号 voanhhao3830，数据集属主为 Hugging Face 个人账号 haov3830。

来源: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://huggingface.co/datasets/haov3830/PhyDEX) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/html/2611.26565) [3](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查视觉–语言–动作模型能否在把物体抛向运动学工作空间之外的目标时，推断质量、质心与摩擦等物理属性并完成动态外在灵巧操作；覆盖均匀、不规则与变质量物体，以及静止、多个与移动目标

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**现有基准的缺口**：论文认为现有视觉–语言–动作评测主要关注夹爪与物体接触，较少考查物体通过重力、摩擦、惯性与质量分布与环境的相互作用，因而难以判断策略是真正理解物理还是仅在训练数据上插值

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

## 构建方式

**题目来源**：由可扩展的全自动仿真流水线生成，结合抓取生成、运动规划与在随机物理属性下的闭环抛掷优化；物理属性随机化包括质量缩放在0.5至2.0倍、质心沿各轴最多偏移15毫米等

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**出题人背景**：作者来自阿肯色大学 AICV Lab、VinUniversity、斯图加特大学、德国人工智能研究中心、马克斯·普朗克智能系统学院与利物浦大学

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**审核流程**：评测 GR00T N1.7、DynamicVLA 与 ForceVLA 三个代表性策略，并在人形机器人与真实世界设置中报告相同失败模式；另做提供真实物理属性的消融

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**质量控制**：流水线将资产规格、技能策略、任务组合与渲染解耦；规划需满足关节、速度、加速度与到达开口等约束，不可行则重新抓取或调整瞄准偏移

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**去污染**：数据为新生成的仿真轨迹；论文未描述与模型预训练数据的去重叠程序

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

## 数据形式

**题量**：35,000条轨迹（论文写作 35K），总时长143小时，跨越9项抛掷任务与100个场景

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**题型**：语言条件抛掷操作，按能否将物体送入目标评定成功，并按物体类型与目标类型分组

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**模态**：视觉观察、语言指令与机器人动作；部分模型使用力觉

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**难度**：作者称当前策略平均成功率低于3%，注入真实物理属性可显著提高向静止单一目标抛掷均匀物体的表现

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**公开与隐藏划分**：未公开

来源: [1](https://arxiv.org/html/2611.26565) [2](https://huggingface.co/datasets/haov3830/PhyDEX) (访问 2026-12-15)

## 评测方法

**指标**：任务成功率，按目标类型与物体类型分组，并报告总体平均

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**评分方式**：以物体是否到达目标开口等任务成功定义为准；论文给出总体平均成功率及按静止或多重目标等分组的成功率

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**提示设置**：对代表性视觉–语言–动作策略进行微调与闭环评测；提供真实物理属性的设置为分析用消融，而非主协议的默认输入

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**官方评测脚本**：未公开

来源: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://arxiv.org/html/2611.26565) (访问 2026-12-15)

**可比性说明**：论文给出的项目页 https://uark-aicv.github.io/PhyDEX/ 在2026-11-22查阅时返回404，相关 GitHub 探测亦为404，官方代码与数据发布地址待核实；摘要写作成功率低于3%，引言另有低于10%的表述，主表总体平均为0.9%、0.2%与2.4%，引用时应标明来源表

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://uark-aicv.github.io/PhyDEX/) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**论文修订**：v1：2026-11-19 提交

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**饱和情况**：未饱和：三个代表性策略的总体平均成功率分别为0.9%、0.2%与2.4%，均低于3%

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**污染与争议**：作者将主要瓶颈归纳为预训练模型在抛出前即失败的有限稳健性，以及物理盲目；提供真实物理属性约可把成功率提高一倍

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.26565) [2](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) [3](https://huggingface.co/datasets/haov3830/PhyDEX) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**结果快照**：论文报告：GR00T N1.7、DynamicVLA 与 ForceVLA 的总体平均成功率分别为0.9%、0.2%与2.4%。在多重目标设置上，ForceVLA 为10%，GR00T N1.7 为2%，DynamicVLA 为0%。人形机器人与真实世界实验呈现相同失败模式。结果为作者自测

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测，主比较为三个视觉–语言–动作策略，并包括人形与真实世界补充实验

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://uark-aicv.github.io/PhyDEX/) [3](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

**代码讨论**：代码仓库 https://github.com/voanhhao3830/PhyDEX 开放了 Issues 页面，目前没有开放中的问题单。README 未说明如何提交问题或发起讨论。

来源: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://github.com/voanhhao3830/PhyDEX/issues) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.26565

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**文件校验**：2ab3939c66583ba96a045115cd5a10e99100862242c6b60dadb084001caae21f

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**文件大小**：16826304

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (访问 2026-11-22)

**其他文件**：除论文 PDF 外，arXiv 另提供 TeX 源码包 https://arxiv.org/src/2611.26565 与 HTML 版 https://arxiv.org/html/2611.26565v1。项目页与 GitHub README 各给出一条 BibTeX 引用条目。

来源: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/html/2611.26565v1) [3](https://uark-aicv.github.io/PhyDEX/) [4](https://github.com/voanhhao3830/PhyDEX) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 13 个字段。
