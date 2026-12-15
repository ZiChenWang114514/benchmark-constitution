# AfriNORM

AfriNORM 用情景选择题评测大语言模型对非洲文化规范与禁忌的推理。当前发布是约鲁巴语案例研究，共 65 道题，每题含正确规范、常识默认与对抗性干扰三项，并配有英语与约鲁巴语平行文本。论文报告，GPT-5 在英语提示下准确率为 98.46%，在约鲁巴语提示下为 89.23%；Llama 3.1 8B Instruct 则从 85.94% 降至 52.31%。

## 基本信息

**简称**：AfriNORM

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**全称**：AfriNORM：面向非洲文化规范推理的大语言模型评测基准

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**基准版本**：arXiv:2611.22580v1；约鲁巴语案例研究，含 65 道情景选择题

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**论文版本**：arXiv:2611.22580v1（2026-11-17首次提交）

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**发布日期**：2026-11-17

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**主板块**：推理

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**领域标签**：规范推理；文化评测；非洲语言

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**许可证**：论文在 arXiv 采用 Creative Commons Attribution 4.0 International（CC BY 4.0）许可。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**论文或技术报告**：https://arxiv.org/abs/2611.22580

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://huggingface.co/api/datasets?search=afrinorm) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**论文题名**：AfriNORM: An Evaluation Benchmark for Normative Reasoning of LLMs Across African Cultures

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

## 发起与维护

**发起方**：独立研究者 Ahmad Samuel Gali；墨西哥国立理工学院（Tadesse Destaw Belay）；南非比勒陀利亚大学（Idris Abdulmumin）；德国汉堡大学（Seid Muhie Yimam）；尼日利亚拜科大学与英国帝国理工学院（Shamsuddeen Hassan Muhammad）

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**协作机构**：论文未单列协作机构，仅列出作者所属机构：独立研究者 Ahmad Samuel Gali；Instituto Politécnico Nacional（Tadesse Destaw Belay）；University of Pretoria（Idris Abdulmumin）；University of Hamburg（Seid Muhie Yimam）；Bayero University Kano 与 Imperial College London（Shamsuddeen Hassan Muhammad）。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**作者**：Ahmad Samuel Gali、Tadesse Destaw Belay、Idris Abdulmumin、Seid Muhie Yimam、Shamsuddeen Hassan Muhammad（共5位作者）

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.22580) [2](https://arxiv.org/abs/2611.22580) (访问 2026-12-15)

## 设计目标

**要测的能力**：考察大语言模型在非洲社会文化语境中的规范推理，即对应当做与不应当做的义务、许可和禁忌的判断，而不只是语言流利度或一般习俗知识。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**现有基准的缺口**：论文指出，现有非洲自然语言处理基准多测语言能力或领域知识，BLEND 等文化基准主要覆盖人们通常怎么做的社会习俗，而较少测道义情态，即规范与禁忌。SocialIQA 采用情景问答，但限于英语且缺少非洲文化特异性。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

## 构建方式

**题目来源**：当前发布是针对约鲁巴文化的案例研究，问题由目标文化的本地专家根据真实社会情景编写，并配有平行的英语与约鲁巴语版本。构造流程计划扩展到另外 20 种非洲语言。选项按三步生成：正确的文化规范答案、去掉文化线索后由主流大语言模型给出的常识默认答案，以及对抗性文化干扰项。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**出题人背景**：论文只说明题目由目标文化的本地专家编写，未给出专家人数、背景、职业，也未说明招募与培训方式。

来源: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**审核流程**：双语题目先用英语或当地非洲语言撰写，再译成另一种语言。译文先经机器翻译，再由人工核验和修正。论文未说明核验人员是谁、有多少人参与，也没有报告一致性指标。

来源: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**质量控制**：题目由各目标文化的本地专家编写。论文强调用对抗性干扰项降低仅靠模式识别即可答对的可能。局限性中说明约鲁巴语部分只有 65 题，统计效力有限。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

## 数据形式

**题量**：约鲁巴语案例研究共 65 道题，每题为含三个选项的情景选择题（正确规范、常识默认、文化干扰项）。附录表 5 列出尊重、饮食许可、性别许可、王权、生命周期与形而上学、司法、誓约、环境规范、问候与社交、妊娠、死亡等文化领域。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**题型**：情景型三选一选择题

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**模态**：文本

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**语言**：英语与约鲁巴语平行文本

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**难度**：论文称通过引入对抗性干扰项生成技术，保证题目有足够难度。每题三个选项：正确的文化规范答案、常识默认答案和文化干扰项。在可能的情况下，三个选项的句式和长度相近。

来源: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**公开与隐藏划分**：未公开

来源: [1](https://arxiv.org/html/2611.22580) [2](https://arxiv.org/abs/2611.22580) (访问 2026-12-15)

## 评测方法

**指标**：准确率（是否选中正确规范答案）；普遍常识偏差分数（UCBS），即选择常识默认项的比例；干扰项偏差分数（DBS），即选择文化干扰项的比例。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**评分方式**：使用零样本提示，文化调参尽量少，以便观察模型的自然偏向。根据模型最终选择计分，而不是比较对数概率。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**提示设置**：零样本提示，模板见图 3；论文称文化调参尽量少，以免覆盖模型的自然偏向。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**可比性说明**：当前结果来自约鲁巴语试点，共 65 题，不可直接外推到其他非洲语言与文化。英语与约鲁巴语分数应分开报告。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-17 11:04:36 UTC。文内注释为 8 页、3 张图、5 张表。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**饱和情况**：英语提示下准确率已经较高，但约鲁巴语提示下明显下降，尤其是开放权重模型。论文未声称该基准已饱和。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**污染与争议**：论文将约鲁巴语上的表现下降主要归因于文化混淆而非偏向一般答案：三种模型的 UCBS 在两种语言上大致稳定，而 Llama 3.1 8B Instruct 的 DBS 从英语的 4.69% 升至约鲁巴语的 38.46%。当前实证仅覆盖约鲁巴语，且题量较小。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**衍生基准**：论文中未列出衍生基准。作者计划把构造流程扩展到另外 20 种非洲语言，并认为 AfriNORM 及后续工作可作为制作指令微调数据集的基础。

来源: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**结果快照**：均为论文作者自测，模型为 Llama 3.1 8B Instruct、Gemini 2.0 Flash 与 GPT-5。英语准确率分别为 85.94%、95.38%、98.46%，UCBS 为 9.23%、3.08%、0.00%，DBS 为 4.69%、1.54%、1.54%。约鲁巴语准确率分别为 52.31%、89.23%、89.23%，UCBS 为 9.23%、3.08%、1.54%，DBS 为 38.46%、7.69%、9.23%。论文称 Llama 在约鲁巴语上的准确率仅略高于随机水平。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**覆盖说明**：数值取自论文表 4。英语准确率 85.94% 与正文所述 65 题并存，是否有题目被排除，论文未另行说明。评测为案例研究，仅三种模型、两种语言。

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**代码讨论**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.22580

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**文件校验**：4a515f7371807bd0f4784120967239f1a8158c6201785dce20e846f03be3ad25

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**文件大小**：535219

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (访问 2026-11-19)

**其他文件**：arXiv 页面另提供 HTML（实验版）、TeX 源文件和音频摘要，并标注 DOI 10.48550/arXiv.2611.22580（注册待定）。

来源: [1](https://arxiv.org/abs/2611.22580) (访问 2026-12-15)

## 变更记录

2026-11-19：初次收录；2026-12-15：按官方发布页补全 20 个字段。
