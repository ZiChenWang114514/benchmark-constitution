# RFBench

含10,000个经全波电磁仿真的双端口无源射频版图及七项多模态任务的基准。作者报告：未微调模型在版图生成的有效可仿真率上为0.0%，而其 Qwen3 GRPO 适配器在 T1a/T1b 上分别达到83.2%与86.4%。

## 基本信息

**简称**：RFBench

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**全称**：RFBench：面向无源射频版图设计与理解的仿真锚定多模态基准

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**基准版本**：arXiv:2611.23410v1；10,000个双端口平面版图、七项任务

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**论文版本**：arXiv:2611.23410v1（2026-11-17）

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**发布日期**：2026-11-17

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**主板块**：物理

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**领域标签**：射频电磁仿真；无源版图设计；多模态电路理解；散射参数预测

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可；论文列出的代码与数据地址在查阅时未能打开，许可证文本待核实

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.23410

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**官方代码**：论文列出 https://github.com/jerry66s6/RFBench

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**数据地址**：论文列出 https://huggingface.co/datasets/Jerry1030/RFBench

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**论文题名**：RFBench: A Simulator-Grounded Multimodal Benchmark for Passive RF Layout Design and Understanding

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 发起与维护

**发起方**：加州大学洛杉矶分校电气与计算机工程系

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) (访问 2026-12-15)

**作者**：Jiarui Cui、Boxun Yan；二人贡献等同

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**当前维护方**：未公开

来源: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/html/2611.23410) [3](https://github.com/jerry66s6/RFBench) (访问 2026-12-15)

## 设计目标

**要测的能力**：考查多模态模型能否把无源射频设计意图、可编辑金属版图几何与全波电磁行为联系起来，任务包括按指标生成版图、表示翻译、响应预测、仿真器验证、设计诊断与改进、结构理解与响应分类

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**现有基准的缺口**：论文认为虽然多模态模型已能解读图示并生成结构化输出，但其连接无源射频设计意图、版图几何与电磁行为的能力此前缺乏统一的仿真锚定数据集与评测协议

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 构建方式

**题目来源**：10,000个经 ADS Momentum 仿真的双端口平面版图，无精确重复；每个样本含可编辑几何基元、光栅图像、16×16占用网格、201个频率点上的复数散射参数（1至10吉赫共网格）、结构类别与射频响应标签，并经过确定性一致性检查

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**出题人背景**：作者来自加州大学洛杉矶分校电气与计算机工程系，联系邮箱为 jiaruicui99@ucla.edu 与 boxun@ucla.edu

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**审核流程**：七项任务使用留出模型输出或独立 ADS 评估；作者不以单一总分作为主排行榜标准，并在补充表中报告跨任务汇总与敏感性分析

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**质量控制**：不完整版图或响应被丢弃；最终语料含10,000个唯一设计标识与10,000个互异基元几何，散射参数在全部频率点有限；质量由确定性一致性检查保证

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**去污染**：论文称全部报告的基准分数来自留出模型输出或独立 ADS 评估

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 数据形式

**题量**：10,000个双端口平面版图；T1 与部分任务使用共享的1,000个设计面板，T4 使用250个目标的平衡子集，T5 含100个案例（64正、36负）

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**题型**：指标条件版图生成、受约束生成、表示翻译、散射参数响应预测、ADS 仿真验证、诊断与再设计、结构理解与响应分类

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**模态**：可编辑几何基元、版图图像、占用网格、复数散射参数与文本或结构化指标

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**难度**：未公开

来源: [1](https://arxiv.org/html/2611.23410) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**公开与隐藏划分**：评测分数在留出设计或独立仿真上计算；精确划分比例除上述任务子集外待核实

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 评测方法

**指标**：端口与金属有效性、可仿真比例、散射参数地标平均绝对误差、精确匹配、前景 F1、类别准确率与 F1 等任务特定指标；T4 的严格标准要求全部12个地标误差在3分贝以内，并将 ADS 失败计为不成功

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**评分方式**：各任务单独报告指标，不以单一总分作为主标准；生成任务的 Valid 表示可仿真的有效版图比例

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**提示设置**：比较闭源与开源多模态模型，以及作者训练的 Qwen3 监督微调与 GRPO 适配器；补充材料给出奖励分支与启动命令

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**官方评测脚本**：论文称代码与数据将在所列 GitHub 与 Hugging Face 地址发布，但查阅时这些地址未能打开

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**可比性说明**：2026-11-22 查阅时，论文列出的 GitHub 仓库返回404，Hugging Face 数据集接口返回401，因而无法核验已发布文件、许可证或下载量；作者训练的适配器在若干任务上远高于未微调的通用模型，比较时须区分

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**论文修订**：v1：2026-11-17 提交

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**饱和情况**：未饱和：在版图生成的 Valid 指标上，未微调的 Claude 4.5 与 GPT-5.4-mini 为0.0%，而 Qwen3 GRPO 在 T1a/T1b 上分别为83.2%与86.4%

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**污染与争议**：论文称无设计标识同时出现在两个划分中，附录 C 的面板校验器检查划分计数与连接，并把评测编号排除在每个适配划分之外。论文未讨论评测的基座模型在预训练阶段是否接触过类似数据。已记录的局限包括：仅覆盖单一衬底叠层的双端口平面版图，响应标签按构造不平衡，ADS 工程文件与仿真软件不予分发。

来源: [1](https://arxiv.org/html/2611.23410) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://github.com/jerry66s6/RFBench) [2](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**结果快照**：论文报告：在共享1,000个设计的 T1a/T1b 生成任务上，未微调模型的 Valid 均为0.0%，Qwen3 GRPO 分别为83.2%与86.4%，严格 T4 地标通过率为2.8%。在表示翻译等任务上，Qwen3 监督微调在基元输入下的精确匹配为99.4%。结果为作者自测

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测，覆盖 AnalogSeeker、Claude 4.5、GPT-5.4-mini、Llama 3.2-11B、Qwen3-VL-8B 以及作者的 Qwen3 监督微调与 GRPO 适配器

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

## 联系方式

**公开邮箱**：论文列出的作者邮箱：jiaruicui99@ucla.edu、boxun@ucla.edu

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**代码讨论**：GitHub 仓库 https://github.com/jerry66s6/RFBench 设有 Issues 页面，打开时显示 0 个开放问题。页面未说明可报告哪类问题，“New issue”按钮需先登录。README 也没有讨论或联系方式的说明。

来源: [1](https://github.com/jerry66s6/RFBench/issues) [2](https://github.com/jerry66s6/RFBench) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/jerry66s6/RFBench) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.23410

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**文件校验**：752e3ff527a73e662c9a7d28de6ec4d3a9339d0a0175626c34cce39a1d0b9bde

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**文件大小**：1362190

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://arxiv.org/pdf/2611.23410) (访问 2026-11-22)

**其他文件**：除论文 PDF 外，arXiv 摘要页还列出 TeX 源文件（https://arxiv.org/src/2611.23410）与实验性 HTML 版。GitHub 仓库含 evaluation/reported_results 目录，存放论文表格对应的各模型汇总结果。Hugging Face 数据集含 data、benchmark（task1 至 task7）与 splits 目录，以及 split_summary.json 文件。

来源: [1](https://arxiv.org/abs/2611.23410) [2](https://github.com/jerry66s6/RFBench) [3](https://huggingface.co/datasets/Jerry1030/RFBench) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 13 个字段。
