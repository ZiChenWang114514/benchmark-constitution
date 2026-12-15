# HEmIF-Bench

评测苏木精–伊红到多重免疫荧光生成模型在像素级保真之外的下游效用，覆盖五个冻结生成器、五项任务和八个公开数据集，并与纯苏木精–伊红基础模型 UNI2 对照。基础模型路线的 MIPHEI-ViT 在生成器中领先，例如单细胞分类宏平均 AUROC 为 0.807；但各生成器的内部特征与生成输出均未能稳定超过 UNI2 的 0.816。论文未给出官方代码或评测包地址。

## 基本信息

**简称**：HEmIF-Bench

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**全称**：HEmIF-Bench：超越虚拟染色保真度的苏木精–伊红到多重免疫荧光模型基准

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**基准版本**：arXiv:2611.19905v1；五个生成器，五项任务，八个公开数据集

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**论文版本**：arXiv:2611.19905v1（2026-11-15首次提交）

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**发布日期**：2026-11-15

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**领域标签**：计算病理；虚拟染色；多重免疫荧光；下游效用

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可。评测代码或汇总包的许可未在论文中给出。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**论文或技术报告**：https://arxiv.org/abs/2611.19905

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://github.com/search?q=HEmIF-Bench&type=repositories) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://huggingface.co/datasets?search=HEmIF) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**论文题名**：HEmIF-Bench: Benchmarking H&E-to-mIF Models Beyond Virtual-Stain Fidelity

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 发起与维护

**发起方**：香港科技大学物理系与生命科学部

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**协作机构**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**作者**：Fuxian Zhao、Hyokeun Park（共2位作者）

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**资助方**：香港研究资助局项目 16103224、16103625、16102322、16100926，以及 N_HKUST648/24（资助 Hyokeun Park）

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 设计目标

**要测的能力**：考察苏木精–伊红到多重免疫荧光生成器的内部编码器特征与生成输出，能否在分子、细胞、组织和患者尺度的下游任务上提供效用，包括外部 CD3 恢复、单细胞分类、致密核分割、三级淋巴结构与生发中心分割，以及患者生存预测，并与冻结的 UNI2 对照。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**现有基准的缺口**：论文指出，已有虚拟染色研究主要看与实测蛋白信号的像素级相关，近期基准也只覆盖部分下游应用；仅评估生成输出，无法判断翻译是否得到强于纯苏木精–伊红基础模型的内部特征，以及生成输出是否保留了这些特征中的预测信号。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 构建方式

**题目来源**：五项任务、八个公开数据集：Cell-niches 上的外部 CD3 恢复，Immunocto 与 NuCLS 上的单细胞分类，PathoCell 与 Lizard 上的致密核分割，HookNet-TLS 上的三级淋巴结构与生发中心分割，以及 TCGA-COAD 与 TCGA-LUAD 上的生存预测。五个已公开的生成器被冻结评测。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**出题人背景**：论文作者为香港科技大学物理系的 Fuxian Zhao 与香港科技大学生命科学部的 Hyokeun Park（通讯作者）。论文未另外介绍作者的专业背景。

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

**审核流程**：未公开

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

**质量控制**：生成器内部特征从最深的解码前瓶颈层或最终骨干 token 提取，与生成输出分开评测。外部 CD3 恢复单独报告，以区分像素级相关与下游效用。作者声明无相关利益冲突。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**去污染**：论文未给出通用的去污染流程。唯一涉及重叠的处理针对 Immunocto：其训练、验证、测试切片数为 32、4、4 的划分把 MIPHEI-ViT 的全部训练切片排除在测试之外，但有两张测试切片与验证集重叠。

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

## 数据形式

**题量**：五个冻结的苏木精–伊红到多重免疫荧光生成器，五项下游任务，八个公开数据集。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**题型**：下游探测任务，包括回归或相关、单细胞分类、分割与生存预测；比较内部特征路线与生成输出路线

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**模态**：苏木精–伊红病理图像、生成的多重免疫荧光输出，以及各数据集中的细胞、组织和患者标签

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**语言**：未公开

来源: [1](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**难度**：未公开

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

**公开与隐藏划分**：评测建立在八个已有公开数据集之上；论文未另述本基准自有的隐藏划分，也未提供统一评测包地址。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 评测方法

**指标**：按任务分别使用 Spearman 相关、宏平均 AUROC、宏平均 F1 和 C 指数等。并报告内部特征相对生成输出的平均差值，以及与 UNI2 的对照。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**评分方式**：五个生成器冻结，用任务特定的探测头评测内部特征或生成输出，并与冻结 UNI2 比较。论文未提供官方评测脚本地址。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**提示设置**：未公开

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://github.com/search?q=HEmIF-Bench&type=repositories) (访问 2026-12-15)

**可比性说明**：内部特征与生成输出分开评测，分割探测头按路线匹配。五个生成器各自输出 3 到 50 个标记，UNI2 只作为仅含编码器的冻结参考。CD3 恢复单独报告，表 2 注明 GigaTIME 训练所用的器官与亚型与 Cell-niches 相同，均为肺腺癌。

来源: [1](https://arxiv.org/html/2611.19905) [2](https://arxiv.org/html/2611.19905v1) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://github.com/search?q=HEmIF-Bench&type=repositories) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://huggingface.co/datasets?search=HEmIF) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，首次提交日期为 2026-11-15。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**饱和情况**：在当前成对翻译数据规模下，生成器尚未稳定超过大规模纯苏木精–伊红基础模型。UNI2 的相应指标为宏平均 AUROC 0.816、宏平均 F1 0.517 与 0.876，以及 C 指数 0.664。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**污染与争议**：更大的输出标记面板并不保证更强的下游效用：16 标记的 MIPHEI-ViT 总体强于 50 标记的 ROSIE 与 23 标记的 GigaTIME。内部特征通常优于生成输出，但并非所有任务都如此。未找到官方代码发布。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) [3](https://github.com/search?q=HEmIF-Bench&type=repositories) [4](https://huggingface.co/datasets?search=HEmIF) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**结果快照**：均为论文作者自测。生成器中，基础模型路线的 MIPHEI-ViT 在内部特征上于单细胞分类（宏平均 AUROC 0.807）、致密核分割（宏平均 F1 0.527）、三级淋巴结构与生发中心分割（宏平均 F1 0.884）和患者生存（C 指数 0.655）领先，并在生成输出的外部 CD3 恢复上达到 Spearman ρ 0.265。生成输出在单细胞分类上平均落后内部特征 0.093 宏平均 AUROC（0.721 对 0.627），在致密核分割上落后 0.084 宏平均 F1（0.363 对 0.279）。没有任何生成器稳定超过冻结 UNI2。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**覆盖说明**：协议与主要数字取自摘要、引言和第 2 节及结果概述。各数据集的详细划分和实现细节未全部转入快照。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 联系方式

**公开邮箱**：fzhaoai@connect.ust.hk、hkpark@ust.hk

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**代码讨论**：未公开

来源: [1](https://github.com/search?q=HEmIF-Bench&type=repositories) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/html/2611.19905) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.19905

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**文件校验**：ce10cd3f2ba95025bde9991296216490871535cdbfa644a9a18ca6733c1ef1d6

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**文件大小**：2599443

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

**其他文件**：下游评测使用的八个数据集均为既有公开资源，地址以各原数据集发布为准。

来源: [1](https://arxiv.org/abs/2611.19905) [2](https://arxiv.org/pdf/2611.19905) (访问 2026-11-19)

## 变更记录

2026-11-19：初次收录；2026-12-15：按官方发布页补全 20 个字段。
