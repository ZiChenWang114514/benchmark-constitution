# CryoAnalysisBench

OpenAI 与 Ligo Biosciences 发布的冷冻电镜基准，智能体要从原始数据出发重建分子结构并搭建原子模型。

## 基本信息

**简称**：CryoAnalysisBench

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**全称**：CryoAnalysisBench。预印本和主页都没有给出更长的全称。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**基准版本**：预印本和主页都没有标注版本号，本档案以 2026-12-10 发布的首个版本为准。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**论文版本**：预印本 PDF 封面日期为 2026-12-10，PDF 元数据显示创建于 2026-12-10，最后修改于 2026-12-14。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**发布日期**：2026-12-10

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**主板块**：生物与医学

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**领域标签**：生物与医学；冷冻电镜；结构生物学；科学智能体

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**许可证**：未公开

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**论文或技术报告**：官方主页把 https://cdn.openai.com/pdf/cryoanalysisbench.pdf 标为预印本的链接。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**官方代码**：未公开

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**数据地址**：任务数据没有公开。主页只链接了预印本，BenchLM 也称 OpenAI 没有发布任务。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [3](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

**官方主页**：https://openai.com/index/reconstructing-molecular-structures-with-ai

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**论文题名**：CryoAnalysisBench

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

## 发起与维护

**发起方**：OpenAI；Ligo Biosciences

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**协作机构**：官方主页称 Ligo Biosciences 与 OpenAI 共同构建了该基准。页面未列出其他合作机构。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**作者**：Oliver Cort、Matthew Buckley、Emily Egerton-Warburton、Arda Göreci、Edward Harris（Ligo Biosciences）；Masatoshi Uehara、Yu Tin Lin、Joy Jiao（OpenAI）。通讯作者为 Masatoshi Uehara 和 Joy Jiao，另列 Ligo Biosciences 的研究联系邮箱。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**当前维护方**：官方主页署名为 OpenAI，页面未另行列出维护方。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

## 设计目标

**要测的能力**：该基准测试智能体的四类能力：由原始冷冻电镜电影重建密度图，由密度图搭建原子模型，提高局部分辨率，以及从电影到原子模型的端到端工作流程。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**现有基准的缺口**：预印本称，AI 智能体完成冷冻电镜分析的能力此前尚未被评估。单颗粒分析的各个步骤已有 RELION、cryoSPARC 等自动化软件，但把这些步骤串成完整流程仍要靠专家的人工干预和判断，处理一个数据集可能要专家花上数月。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

## 构建方式

**题目来源**：题目对应实验测得的冷冻电镜复合物。评分时以专家制作的结构为参照，地图分辨率等结果与已存入（deposited）的数值比较。主页未说明题目具体取自哪个数据库。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**出题人背景**：研究由 Ligo Biosciences 的 Oliver Cort 和 Matthew Buckley 牵头，与 OpenAI 的 Yu Tin Lin、Masatoshi Uehara 密切合作。致谢称华盛顿大学蛋白质设计研究所的 Andrew Borst 在整个项目中给予了指导。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**审核流程**：预印本没有描述题目的人工审核流程。每道题的参照答案是专家存入 EMPIAR 与 EMDB 的密度图或原子模型。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**质量控制**：附录 A.1 称，复合物按冷冻电镜项目的多样性挑选，多数参照结构报告的分辨率在 2 到 4 Å 之间，以代表现有重建的分布。评分是确定性的：先用刚性对齐把智能体的输出叠合到参照上，再用一组互补指标打分，每道题固定一张可信参照图。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**去污染**：预印本没有讨论数据污染。参照结构来自公开的 EMPIAR 与 EMDB 条目。智能体运行时不能联网，评分用的参照数据放在智能体环境之外，作为任务输入明确提供的除外。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

## 数据形式

**题量**：共 100 题：地图重建 50 题，由密度图搭建模型 30 题，从原始电影到原子模型的完整流程 10 题，局部分辨率提升 10 题。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**题型**：共四类任务，即地图重建、由密度图搭建原子模型、从电影到原子模型的完整流程，以及局部分辨率提升。每道题都附有“Given”和“Returns”两段说明，分别描述给定的输入与要求返回的输出。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**模态**：原始显微镜电影、三维密度图、蛋白质序列和原子模型。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**语言**：英文。任务说明和预印本都用英文。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**难度**：难度随复合物大小、对称性和构象异质性而变化。复合物质量从 40 kDa 到 3.4 MDa，另含一个完整腺病毒颗粒，题目覆盖所有点群对称类别。按对称性统计，C1 有 49 个，Cn（C2 到 C11）30 个，Dn（D2 到 D7）6 个，T、O、I 群 7 个，螺旋对称 8 个。按复合物类型统计，膜蛋白 40 个，细丝 8 个，蛋白笼 6 个，病毒 4 个，核糖体 4 个，其他 38 个。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**公开与隐藏划分**：任务没有公开发布，预印本和主页都没有划分公开集和隐藏集。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [3](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

## 评测方法

**指标**：地图质量以 FSC 为 0.143 时的校正半图分辨率衡量。模型质量以 Cα lDDT 衡量，不低于 0.85 视为匹配，同时报告 MolProbity 分数与空间冲突（steric clash）数量。另报告以百分比显示的奖励分（reward），主页未给出其计算公式。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**评分方式**：智能体的输出与专家制作的结构比对，并按上一项指标评分。主页报告，在三个标准样品上，GPT-6.2 Astra 的校正半图分辨率与已存入的数值相差在 0.1 Å 以内；超过 80% 的复合物，Cα lDDT 不低于 0.85。主页未给出奖励分的计算公式。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**提示设置**：每道题给出任务说明、数据和科学工具。智能体在隔离容器中自主完成任务，容器无法访问互联网。主页所示结果均在标准 Codex 框架中产生，不联网且不使用专门工具，另外对比了安装与未安装 RELION 的情况。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**官方评测脚本**：未公开

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**可比性说明**：主页没有给出专门的可比性警示，只说明所列结果在标准 Codex 框架中产生，不联网，也不使用专门工具。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**最新数据版本**：2026-12-10 发布的首个版本，检索时未见更新。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**论文修订**：只有 2026-12-10 的预印本 PDF。PDF 元数据显示最后修改于 2026-12-14，主页没有列出修订记录。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**饱和情况**：未饱和。在不使用 RELION 的地图重建任务上，GPT-6.2 Astra 的平均奖励为 0.47，GPT-6.2 Sol 为 0.40；超过 60% 的任务里，Astra 提交的密度图与参照图几乎没有相似之处，质量低于 100 kDa 的样品奖励都低于 0.5。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**污染与争议**：预印本指出，智能体常常只优化自己两张半图之间的 FSC，却得不到可解释的结构，还常把分类后识别出的垃圾类颗粒留在最终重建里；构象异质性明显的复合物尚未测试。BenchLM 指出任务没有公开，第三方无法复现分数。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) [2](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

**衍生基准**：检索时未见衍生基准或改编版本。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

## 榜单快照

**快照日期**：2026-12-15，即 BenchLM 页面标注的最近更新日期。

来源: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

**官方榜**：没有官方排行榜。主页和预印本只用图表报告 GPT-6.2 Astra 与 GPT-6.2 Sol 的结果。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**第三方榜**：BenchLM 第三方聚合页：https://benchlm.ai/benchmarks/cryo-analysis-bench。

来源: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

**结果快照**：BenchLM 页面列出的是 OpenAI 自报的结果：GPT-6.2 Astra 为 47%，GPT-6.2 Sol 为 40%，指标为 50 个地图重建任务在不使用 RELION 时的平均奖励。在 30 个模型搭建任务上，Astra 不使用 Coot 时得分 0.76，使用 Coot 时得分 0.90，Sol 不使用 Coot 时得分 0.44。该页面未说明推理强度。主页另报告了三个标准样品的分辨率结果和超过 80% 复合物的 Cα lDDT 结果，见评分方式一栏。

来源: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) [2](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**覆盖说明**：BenchLM 称 OpenAI 未发布任务，因此这些分数只用于展示，不计入它的加权排名。页面上的分数均为 OpenAI 自报，BenchLM 没有自行运行评测。

来源: [1](https://benchlm.ai/benchmarks/cryo-analysis-bench) (访问 2026-12-16)

## 联系方式

**公开邮箱**：预印本第 1 页列出的通讯邮箱：research@ligo.bio、masatoshiuehara@openai.com、yjiao@openai.com。

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**代码讨论**：未公开

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) [2](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**官方社交账号**：主页页脚列出的是 OpenAI 的通用社交账号，包括 X、YouTube、LinkedIn、GitHub、Instagram、TikTok 和 Discord，页面上没有该基准单独的账号。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**隐私政策**：主页页脚链接的是 OpenAI 网站的通用隐私政策，页面没有列出针对该基准的隐私政策。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

## 原始文件

**论文PDF**：官方主页上“Read the preprint”按钮指向 https://cdn.openai.com/pdf/cryoanalysisbench.pdf。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

**文件校验**：0eb07bc4402b116321e074af930ff6686bc90fed0afff5d8a0ab84e7110cce3c

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**文件大小**：187216563

来源: [1](https://cdn.openai.com/pdf/cryoanalysisbench.pdf) (访问 2026-12-16)

**文件夹**：{}

来源: [1](urn:benchmark-constitution:record) (访问 2026-12-16)

**其他文件**：主页只链接了预印本 PDF，未见其他下载文件。

来源: [1](https://openai.com/index/reconstructing-molecular-structures-with-ai) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 16 个字段；2026-12-16：按官方发布页补全 5 个字段。
