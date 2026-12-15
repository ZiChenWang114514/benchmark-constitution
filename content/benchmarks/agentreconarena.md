# AgentReconArena

在真实 ScanNet++ 采集上评测视觉语言智能体的结构化三维重建，分数覆盖几何、物体匹配、布局、视觉保真和物理稳定性五个方面，并辅以人类与模型研究。

## 基本信息

**简称**：AgentReconArena

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**全称**：AgentReconArena：在真实扫描上评测结构化三维重建的视觉语言智能体

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**基准版本**：arXiv:2612.15179v1

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**论文版本**：arXiv:2612.15179v1（2026-12-09）

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**发布日期**：2026-12-09

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**主板块**：多模态

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**领域标签**：结构化三维重建；ScanNet++；可编辑物体

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**许可证**：arXiv 页面给出的是 arXiv 非独占发行许可 1.0，不是知识共享许可

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2612.15179

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**官方代码**：未公开

来源: [1](https://agentreconarena.github.io/paper/) [2](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**数据地址**：数据托管在 Hugging Face，地址为 https://huggingface.co/datasets/lihcxr/AgentReconArena。访问需先接受使用条款。

来源: [1](https://huggingface.co/datasets/lihcxr/AgentReconArena) [2](https://agentreconarena.github.io/paper/) (访问 2026-12-15)

**官方主页**：项目主页为 https://agentreconarena.github.io/ ，页面链接到论文页 agentreconarena.github.io/paper/。

来源: [1](https://agentreconarena.github.io/) [2](https://agentreconarena.github.io/paper/) (访问 2026-12-15)

**论文题名**：AgentReconArena: Benchmarking VLM Agents on 3D Reconstruction

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

## 发起与维护

**发起方**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) (访问 2026-12-15)

**协作机构**：论文未单列协作机构。作者单位为慕尼黑工业大学、AUDI AG 和弗吉尼亚大学。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**作者**：共 6 位作者：Haoxuan Li（慕尼黑工业大学）、Ziya Erkoç（慕尼黑工业大学）、Sebastian Schwarz（AUDI AG）、Lei Li（弗吉尼亚大学）、Angela Dai（慕尼黑工业大学）、Matthias Nießner（慕尼黑工业大学）。

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**当前维护方**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/submit/) [3](https://huggingface.co/datasets/lihcxr/AgentReconArena) (访问 2026-12-15)

**资助方**：AUDI AG 资助了本工作。另获 ERC Starting Grant SpatialSem（101076253）和 ERC Consolidator Grant Gen3D（101171131）的支持。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

## 设计目标

**要测的能力**：生成由可分开、可编辑物体组成的结构化场景，而不是点云或辐射场；评分看几何、物体匹配、布局、视觉保真和物理稳定性

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**现有基准的缺口**：论文针对智能体式结构化三维重建，而不是只给点云或辐射场打分

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

## 构建方式

**题目来源**：真实 ScanNet++ 采集

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**出题人背景**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**审核流程**：掩膜由 CropFormer 生成候选，匹配到三维实例后，由人工标注员在网页查看器中检查和编辑。物理角色由视觉语言模型提出，再由标注员审核。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**质量控制**：论文用受控编辑（移动、隐藏、扭曲）检验各指标的敏感性（附录 A.2.2）。各指标分数与两两比较 Elo 的斯皮尔曼相关系数，总分与人工判断为 0.96、与视觉语言模型判断为 0.97，各分项在 0.97 到 1.00 之间（附录表 A.3）。总分与人工判断的一致率为 83.4%，与视觉语言模型判断的一致率为 91.4%（附录表 A.4）。人工研究有 32 名参与者、715 次比较；视觉语言模型研究使用 GPT-6 Astra 和 Claude Opus 5.5，共 8,400 次比较。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**去污染**：论文未说明去污染的具体做法，也未讨论训练数据泄露的检查。数据页面要求接受使用条款后才能访问，并写明数据不用于训练或调参。

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (访问 2026-12-15)

## 数据形式

**题量**：真实扫描 20 个场景，分为单房间简单、单房间复杂、多房间简单、多房间复杂四类，每类 5 个。其中 8 个场景（每类 2 个）用于 harness 研究。另有 8 个 Physicl 合成场景作为验证。真实场景平均 117 个物体（29 到 179 个）。

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (访问 2026-12-15)

**题型**：单一任务：根据带位姿的室内照片，重建出可编辑的 Blender（.blend）场景。交付物需包含房间结构、带分组部件的命名物体，以及材质和灯光。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**模态**：真实室内扫描与结构化三维场景

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**语言**：论文未说明题目语言。智能体的任务提示为英文（附录图 A.4）。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**难度**：论文称真实场景明显比合成场景更难（附录 A.1.3）。复杂场景包含大量小而杂乱的物体。真实场景平均 117 个物体，合成场景平均 75 个。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**公开与隐藏划分**：数据卡称 20 个场景（scene_01 到 scene_20）为竞技场的隐藏测试集，访问需接受使用条款。论文另称将发布一个面向私有场景、接受竞赛提交的竞技场。项目页将竞技场标为“coming soon”，提交指南将提交功能标为“coming soon”。

来源: [1](https://huggingface.co/datasets/lihcxr/AgentReconArena) [2](https://arxiv.org/html/2612.15179v1) [3](https://agentreconarena.github.io/paper/) [4](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

## 评测方法

**指标**：五项指标：几何、物体匹配、布局、视觉保真和物理稳定性，总分为五项的等权平均。论文另用人工和视觉语言模型的两两比较作为感知类指标的补充，经 Bradley–Terry Elo 汇总。提交指南称，令牌数、价格和耗时由运行日志计算。

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/html/2612.15179v1) [3](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**评分方式**：总分为五项分数的等权平均。几何分数是 5 cm 阈值下的 F 分数（精确率与召回率的调和平均），采样密度为每平方米 10⁴ 个点，并限于可观测区域。物体匹配中，部件在匹配分数 ρ 不低于 0.4 时分配给物体，并以 κ = 7 归一化；布局与视觉保真分别用 DINOv3 ViT-L/16 的 28×42 图像块网格和 class token 的余弦相似度（负值计 0）计算。物理稳定性在 MuJoCo 中对每个物体单独模拟 10 秒，质心位移小于 5 cm 即为稳定，取稳定物体的比例，无匹配物体时为 0。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**提示设置**：默认框架为一个智能体，配有任务提示、shell 和 Blender。运行环境为 Codex CLI 0.154.0、Blender 5.2.2 和精简为五个工具的 Blender MCP 1.8.3，上下文窗口为 272k 令牌，在 245k 时自动压缩。每个配置在每个场景上运行一次，直到智能体交付场景，不设时间或令牌上限。闭源模型测试多个思考档位，开源权重模型取最高档位。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**官方评测脚本**：官方评测代码尚未公开，项目页将代码仓库标为“coming soon”。Hugging Face 数据集附有 make_workspace.py、convert_log.py 和 requirements.txt：前者生成含 start.blend 的智能体工作区，后者把 Codex CLI 与 Claude Code 的会话日志转换为提交格式的 log.jsonl 并检查日志。数据卡列出的文件中没有评分脚本。

来源: [1](https://agentreconarena.github.io/paper/) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) [3](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**可比性说明**：非智能体的高斯输出既无物体实例也无刚体，因此物体匹配、物理稳定性和总分对它无定义（附录 A.3.4）。物理稳定性只在匹配到的物体上计算，所以物体匹配会强烈影响它（附录 A.2.3）。论文报告单次运行的标准差在几何与物理稳定性上最大（附录 A.4.2）。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://agentreconarena.github.io/paper/) [2](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**最新数据版本**：arXiv:2612.15179v1

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**论文修订**：v1：2026-12-09 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**饱和情况**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**污染与争议**：论文未讨论数据污染。论文在局限性部分指出，基准尚未标注和评分真实场景中的关节、形变、材质和光照。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

**衍生基准**：论文未列出任何衍生基准。论文表示计划将真实场景的关节、形变、材质和光照纳入对基准的扩展。

来源: [1](https://arxiv.org/html/2612.15179v1) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**官方榜**：未公开

来源: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) (访问 2026-12-15)

**结果快照**：论文说明评分包含五个互补方面，并辅以人类和视觉语言模型研究。本次未抄录各模型分数

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**覆盖说明**：分数表本次未抄录

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2612.15179v1) [2](https://agentreconarena.github.io/paper/) [3](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**代码讨论**：未公开

来源: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://agentreconarena.github.io/paper/) [2](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

**隐私政策**：论文与项目页未提供独立的隐私政策。提交指南写明日志仅用于评测；数据卡写明照片中的人像已模糊、元数据已去除，并适用 ScanNet++ 使用条款。

来源: [1](https://agentreconarena.github.io/submit/) [2](https://huggingface.co/datasets/lihcxr/AgentReconArena) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.15179

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**文件校验**：a628495c159d86b6663cbc56bbd59bf5874186e13437321b89c6956fea5c348c

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**文件大小**：29792276

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://arxiv.org/pdf/2612.15179) (访问 2026-12-11)

**其他文件**：项目页提供视频链接（youtu.be/Q_nzKeIPUIc），并有提交指南（agentreconarena.github.io/submit/）。论文另有 HTML 版（arxiv.org/html/2612.15179v1）、TeX 源码（arxiv.org/src/2612.15179）和 DOI（10.48550/arXiv.2612.15179）。

来源: [1](https://arxiv.org/abs/2612.15179) [2](https://agentreconarena.github.io/paper/) [3](https://agentreconarena.github.io/submit/) (访问 2026-12-15)

## 变更记录

2026-12-11：初次收录；2026-12-15：按官方发布页补全 32 个字段。
