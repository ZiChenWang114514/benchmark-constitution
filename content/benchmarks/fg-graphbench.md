# FG-GraphBench

FG-GraphBench 用细粒度问答、字幕与描述三项任务考查多模态模型对细微物体及其关系的理解，其中FG-QA有43,384题。作者自测中，配套方法FiGRA的问答总体准确率为59.59%；论文未提供可核验的官方数据或代码链接。

## 基本信息

**简称**：FG-GraphBench

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**全称**：FG-GraphBench：面向细粒度视觉理解的多模态场景图基准

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**基准版本**：arXiv:2611.25408v1；含FG-QA、FG-Caption与FG-Description三项任务，并配套方法FiGRA

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**论文版本**：arXiv:2611.25408v1（2026-11-19）

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**发布日期**：2026-11-19

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**主板块**：多模态

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**领域标签**：细粒度视觉理解；多模态场景图；视觉问答与描述

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可；代码与数据许可证未在论文中公布，也未检索到已解析的官方仓库

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.25408

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://github.com/search?q=FiGRA&type=repositories) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://huggingface.co/papers/2611.25408) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**论文题名**：FG-GraphBench: Benchmarking and Enhancing Fine-Grained Visual Understanding with Multimodal Scene Graphs

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 发起与维护

**发起方**：北京理工大学计算机学院与山东大学空天科学与工程学院

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**协作机构**：据论文作者单位：北京理工大学计算机学院、山东大学空天科学与工程学院

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**作者**：Sicheng Liu、Xunkai Li、Ziyu Han、Xingnan Zhang、Ru Zhang、Rong-Hua Li；通讯作者 Rong-Hua Li

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查多模态大模型能否识别细粒度视觉实体并理解其关系，分别通过细粒度视觉问答、图像字幕与图像描述三项任务，以及在引入细粒度多模态场景图后这些能力能否提升

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**现有基准的缺口**：论文认为现有场景图基准对细粒度实体及其关系的覆盖不足，而已有细粒度视觉理解方法也尚未把这类图结构信息有效用于多模态大模型

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 构建方式

**题目来源**：三项任务分别建立在已有场景图数据上：FG-QA来自GQA（并排除与MS COCO Captions重叠的图像），FG-Caption来自COCO，FG-Description来自Action Genome。构建分两阶段：先用词表接地与两轮视觉语言模型发现扩充实体并过滤不可靠项，再预测整体视觉关系并用依赖候选树构造依赖关系。与原始图相比，FG-Description、FG-Caption与FG-QA的节点数分别增至155,373、491,677与1,244,016，边数分别增至336,586、1,421,056与3,523,486

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**出题人背景**：作者来自北京理工大学计算机学院与山东大学空天科学与工程学院

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**审核流程**：人工检查新引入节点与边是否与原图及掩码一致。质量抽查覆盖FG-QA 100个样本、FG-Description 74个样本、FG-Caption 100个样本，并按相对原始图的扩展幅度分为简单组与高风险组

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**质量控制**：人工核验报告新增实体准确率为88.0%至90.4%、关系准确率为83.4%至86.0%；细粒度实体与关系准确率略低，分别为85.1%至86.0%与79.8%至82.2%。FG-QA含四类问题：queryRel 24,824题、verifyRel 6,977题、existRel 6,974题、chooseRel 4,609题，合计43,384题，其中55.19%为三跳

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**去污染**：构建FG-QA时排除与MS COCO Captions重叠的GQA图像；未报告针对模型预训练语料的去污染程序

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 数据形式

**题量**：FG-QA共43,384题；论文给出的扩充后节点数为FG-Description 155,373、FG-Caption 491,677、FG-QA 1,244,016，对应边数为336,586、1,421,056与3,523,486。各数据集按6:2:2划分为训练、验证与测试，论文写明训练集用于训练、测试集用于模型选择、验证集用于最终评价。表12的分项样本数在文本抽取中未能可靠读出，记为待核实

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**题型**：FG-QA为细粒度关系问答，类型包括查询关系、验证关系、存在关系与选择关系；FG-Caption为细粒度图像字幕；FG-Description为细粒度图像描述生成

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**模态**：图像、场景图与文本

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**难度**：FG-QA中55.19%的问题为三跳推理；论文报告其方法在FG-QA上的总体准确率为59.59%

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**公开与隐藏划分**：各数据集按6:2:2划分训练、验证与测试。论文写明测试集用于模型选择、验证集用于最终评价，与常见命名习惯不同，引用时以原文为准。官方数据发布地址待核实

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 评测方法

**指标**：FG-QA报告总体及分类型准确率、WUPS与宏平均F1，以及备选答案集准确率；FG-Description与FG-Caption报告BLEU、CIDEr、ROUGE-L、METEOR与CLIP-Score，其中对照表常用BLEU-4

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**评分方式**：问答按与参考答案或备选答案匹配计分；生成任务使用标准文本生成与图像—文本相似性指标。论文还用实体准确率与CAPTURE等指标比较场景图质量

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**提示设置**：论文在多个多模态大模型上评测有无细粒度场景图及作者提出的FiGRA方法；具体提示模板见论文与附录，此处不展开未独立核验的超参

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/html/2611.25408v1) [2](https://github.com/search?q=FG-GraphBench&type=repositories) (访问 2026-12-15)

**可比性说明**：场景图由自动流程扩充后再经抽样人工核验，质量指标针对新引入节点与边，并不等于全图无错误。移除不同比例的节点会降低问答准确率，例如论文称总体准确率可由59.59%降至53.09%

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) [3](https://github.com/search?q=FG-GraphBench&type=repositories) [4](https://github.com/search?q=FiGRA&type=repositories) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**论文修订**：v1：2026-11-19 提交

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**饱和情况**：未显示已饱和：作者方法FiGRA在FG-QA上总体准确率为59.59%，并在四类问题上均为最高；去掉部分图节点后准确率下降

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**污染与争议**：论文与已获取的页面中未给出可解析的官方代码或数据链接。划分说明中测试集与验证集的用途与常见习惯相反，使用时需按原文执行

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**衍生基准**：作者同时提出增强方法FiGRA，用于把细粒度多模态场景图引入多模态大模型，但该方法本身不是独立基准

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**结果快照**：论文报告FiGRA在FG-QA上总体准确率为59.59%，并在全部四类问题上取得最高准确率；去掉部分场景图节点后，准确率可降至53.09%。作者还称FG-GraphBench在四个多模态大模型上均取得最高的实体准确率与CAPTURE分数。这些数字均为作者自测。完整分模型对照表的逐行数字以论文表格为准，未在此全部转写

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测；同时报告基准本身与增强方法FiGRA。因未找到官方评测脚本或排行榜，无法核对外源复现数字

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

## 联系方式

**公开邮箱**：论文列出的通讯作者邮箱：lironghuabit@126.com

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**代码讨论**：未公开

来源: [1](https://github.com/search?q=FG-GraphBench&type=repositories) [2](https://github.com/search?q=FiGRA&type=repositories) [3](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.25408

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**文件校验**：073e9ac2b8db085342bfa537fad83d0b27869c4d97fb2733000900908d393cd4

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**文件大小**：3782496

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/pdf/2611.25408) (访问 2026-11-22)

**其他文件**：未公开

来源: [1](https://arxiv.org/abs/2611.25408) [2](https://arxiv.org/html/2611.25408v1) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 12 个字段。
