# TrialDesignBench

临床试验统计设计推荐基准：617 项早期肿瘤剂量探索试验，各配专家验证的参考设计（11 类方法），以五级信息配置考察大模型。论文报告在信息最完整的配置下 Claude Opus 5 类别准确率最高，为 0.955。

## 基本信息

**简称**：TrialDesignBench

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**全称**：TrialDesignBench：临床试验统计设计推荐基准

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**基准版本**：arXiv:2611.12640v1；617 项早期肿瘤剂量探索试验

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**论文版本**：arXiv:2611.12640v1（2026-11-09首次提交）

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**发布日期**：2026-11-09

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**领域标签**：临床试验；统计设计；肿瘤学；剂量探索

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可。数据与代码许可以官方仓库为准。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**论文或技术报告**：https://arxiv.org/abs/2611.12640

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**官方代码**：https://github.com/hanktang-research/TrialDesignBench

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**数据地址**：数据随官方 GitHub 仓库发布，位于 data/ 文件夹。其中 reference_standard.csv 收录 617 项试验，含 490 项剂量探索试验的参考设计；structured_fields.csv 收录同样 617 项试验提供给模型的字段。试验方案摘录不随仓库发布，需按各试验的 NCT 编号到 ClinicalTrials.gov 获取。

来源: [1](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**论文题名**：TrialDesignBench: Benchmarking Language Models for Phase-I Trial Design Against Clinical Knowledge

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

## 发起与维护

**发起方**：宾夕法尼亚大学

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**协作机构**：美国得克萨斯大学 MD 安德森癌症中心

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**作者**：Yihan Hank Tang、Peng Yang、Jiayi Xin、Tianqi Shang、Xuyang Chen、Ying Yuan、Yi Lian、Qi Long（共8位作者）

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**当前维护方**：未公开

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

## 设计目标

**要测的能力**：根据试验的临床信息，为早期肿瘤剂量探索试验推荐合适的统计设计方法（如 BOIN、3+3、CRM），并检验信息丰富程度与专家设计原则对推荐质量的影响。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**现有基准的缺口**：论文称这是首个面向人工智能辅助临床试验统计设计推荐的基准；统计设计会显著影响评估准确性与所需患者数，进而影响研发周期、成本与成功率。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

## 构建方式

**题目来源**：抽样框来自 AACT 数据库约 70,810 条干预性试验记录（2026-05-28 获取）；每项试验整理三个层次的试验属性信息。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**出题人背景**：参考设计由资深试验方法学家与生物统计学家审核验证。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**审核流程**：参考设计通过把专家设计流程形式化为决策树生成，符合美国食品药品监督管理局 Project Optimus 指南；节点规则（尤其是迟发毒性判定）按专家标注的案例集校准，专家还逐项复核了单药与联合用药节点。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**质量控制**：参考标准由经验丰富的试验方法学家与生物统计学家复核验证，并按专家标注的案例集校准，论文未报告评审者之间的一致性。模型评测每个配置运行三次，并给出基于试验与运行的 95% 自助法区间。格式错误的回复最多再请求两次，46,275 条输出中仍有 19 条不可用，计为错误。评测固定模型版本，各模型使用相同提示词。

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**去污染**：论文未报告专门的污染检测。为降低泄露，附录提示词要求模型只依据给定信息作答，不得识别具体试验或查找相关材料。已采纳的设计、已报告的结果与暴露设计的登记字段被遮蔽，试验使用匿名案例编号。仓库说明，设计名称遮蔽并不完整，部分拼写变体会漏掉。

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

## 数据形式

**题量**：617 项早期肿瘤剂量探索试验，参考设计覆盖 11 类设计方法

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**题型**：根据试验信息生成设计方法推荐

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**模态**：文本

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**语言**：未公开

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**难度**：论文未做正式的难度分层。参考标准中约 76% 的剂量探索试验属于 BOIN 类，另有三类分别只有 1 项、1 项和 4 项试验。作者因此指出平衡准确率与宏平均 F1 不稳定，主要以类别准确率为准。

来源: [1](https://arxiv.org/html/2611.12640) (访问 2026-12-15)

**公开与隐藏划分**：论文未描述训练集与测试集或公开集与隐藏集的划分，617 项试验整体用于评测。参考标准文件与结构化字段文件均随官方仓库公开发布，试验数据源自公开的 AACT 数据库。

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

## 评测方法

**指标**：类别准确率、类别平衡准确率、宏平均 F1 与 Cohen κ

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**评分方式**：将模型推荐与参考设计映射到设计方法类别后比较。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**提示设置**：五种输入配置（A 至 E）由少到多逐级提供试验信息，并与专家设计流程交叉；所有配置共享一段系统提示，含角色定义与禁止外部检索的指令。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**官方评测脚本**：官方仓库的 code/ 文件夹提供评测与运行代码。code/score.py 读取 results/per_cell.csv，无需访问模型即可重新计算论文全部表格，约一分钟运行完毕，自助法随机种子固定。code/run.py 负责调用模型，需要试验方案摘录和 Databricks Model Serving 访问权限，完整运行一次进行 15,425 次模型调用，论文报告的是三次运行的均值。README 另列出 prompts.py、tree_walker.py、labels.py 和 models.py 等模块。

来源: [1](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**可比性说明**：论文与仓库列出的可比性限制包括：每项试验只有一个参考设计，但许多试验实际可接受多种设计方法。计分方式影响结果：决策树走不到终点的记为错误，这会压低 gpt-oss 在配置 D 与 E 中的得分，若改按模型点名的方法计分则会抬高得分。系统提示的输出示例点名 BOIN，Llama 常照抄示例中的前三名列表，输出 token 上限也因模型和配置而异。未设置解码参数，同一设置的多次运行结果会有波动，类别分布偏斜则使平衡准确率与宏平均 F1 不稳定。

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/html/2611.12640) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

**最新数据版本**：最新版本为 v2.0，GitHub 标签日期为 2026 年 12 月 13 日，与修订后的论文稿一致；上一版 v1.0 保留在 Git 标签 v1.0 下，页面显示其日期为 2026 年 10 月 23 日。v2.0 将剂量探索试验集由 475 项增至 490 项，组合标签为 93 项，迟发入组截止值为 3，删除单独的 3+3 标签并以 BOIN 作为第 1 类。提示词改为遮蔽设计名称与登记编号，评测增加每个模型与配置三次运行、自助法区间和非剂量探索试验的检出任务。

来源: [1](https://github.com/hanktang-research/TrialDesignBench/tags) [2](https://github.com/hanktang-research/TrialDesignBench) [3](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-09 16:15:57 UTC。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**饱和情况**：论文称当前没有模型达到参考标准，引言指出两者之间存在较大的性能差距。结论写道，该基准仍留有明显的提升空间。

来源: [1](https://arxiv.org/html/2611.12640) (访问 2026-12-15)

**污染与争议**：局限部分指出，许多试验存在多种可接受的设计方法，而基准只给出一种参考设计，作者通过将多个设计方法归并为类别来缓解。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.12640) [2](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-16

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**官方榜**：未公开

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

**结果快照**：论文作者自测五个模型（Claude Opus 5、GPT-5、OpenAI o3、gpt-oss-120b、Llama 4 Maverick）。在信息最完整的配置 E 下，Claude Opus 5 类别准确率最高，为 0.955。消融显示两个瓶颈：从源文本恢复未记录的潜在设计信息（提供后类别平衡准确率提高 0.22），以及结构化决策推理。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**覆盖说明**：论文为 NeurIPS 2026 高风险医疗世界模型研讨会（WMHS）海报论文，13 页。

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

## 联系方式

**公开邮箱**：论文标题下方的通讯作者脚注列出三位作者的邮箱：Yihan Hank Tang 为 hanktang@engineering.upenn.edu，Yi Lian 为 yi.lian@pennmedicine.upenn.edu，Qi Long 为 qlong@pennmedicine.upenn.edu。

来源: [1](https://arxiv.org/html/2611.12640) (访问 2026-12-15)

**代码讨论**：官方代码仓库的议题页：https://github.com/hanktang-research/TrialDesignBench/issues

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**官方社交账号**：未公开

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.12640

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**文件校验**：81fe41d62552d0ba7c3792a9d6369ebc074bd5fdd0966acf9f5f2bac0f28cf8e

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**文件大小**：383277

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.12640) [2](https://arxiv.org/pdf/2611.12640) [3](https://github.com/hanktang-research/TrialDesignBench) (访问 2026-11-16)

**其他文件**：仓库另有 results/per_cell.csv，逐行记录各模型的输出，共 46,275 行（5 个模型、5 个配置、617 项试验、3 次运行），并有 prompts/ 文件夹存放提示词模板。仓库给出 BibTeX 引用条目，键为 tang2026trialdesignbench，注明为 NeurIPS 2026 高风险医疗世界模型研讨会（WMHS）的非存档稿件。arXiv 另提供 HTML 版与 TeX 源码。

来源: [1](https://github.com/hanktang-research/TrialDesignBench) [2](https://arxiv.org/abs/2611.12640) (访问 2026-12-15)

## 变更记录

2026-11-16：最近复核；2026-12-15：按官方发布页补全 20 个字段。
