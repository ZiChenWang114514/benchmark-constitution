# Humanity's First Exam

Google DeepMind 用一组日常简单题测模型的可靠性：同一道题的几个变体要全部答对才算通过。

## 基本信息

**简称**：Humanity's First Exam

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**全称**：Humanity's First Exam (HFE)

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**基准版本**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**论文版本**：arXiv 论文版本为 v1，只有这一版，提交于 2026 年 11 月 29 日。

来源: [1](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

**发布日期**：2026-11-24

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**主板块**：多模态

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**领域标签**：多模态；推理；可靠性

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**许可证**：论文以 CC BY 4.0 许可发布。论文称，Kaggle 上的公开子集同样以 CC BY 4.0 发布。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**论文或技术报告**：arXiv 论文页 https://arxiv.org/abs/2611.39374 ，DOI 为 10.48550/arXiv.2611.39374 。

来源: [1](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

**官方代码**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**数据地址**：公开子集在 Kaggle 上，地址为 https://www.kaggle.com/datasets/deepmind/hfe-public 。其余 432 题作为私有保留集，不对外公开。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://www.kaggle.com/datasets/deepmind/hfe-public) (访问 2026-12-16)

**官方主页**：https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**论文题名**：Humanity's First Exam: Measuring the Reliability Floor of LLMs

来源: [1](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

## 发起与维护

**发起方**：Google DeepMind

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**协作机构**：Kaggle 托管公开榜单和公开子集，论文致谢中感谢其支持社区任务提交。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**作者**：共 9 位作者：Oran Kelly、Anastasios Kementsietsidis、Chrysovalantis Anastasiou、Alex Yakubovich、Beat Weichsler、Natalie Ha、Ryan Burnell、Samuel Albanie、Orhan Firat。按论文页眉，其中 Oran Kelly、Anastasios Kementsietsidis、Chrysovalantis Anastasiou、Ryan Burnell、Samuel Albanie 和 Orhan Firat 属于 Google DeepMind，Alex Yakubovich 和 Natalie Ha 属于 Google Cloud，Beat Weichsler 属于 Google Research。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**当前维护方**：论文作者属于 Google DeepMind，博客也以 Google DeepMind 名义发布。公开榜单和数据集托管在 Kaggle。论文和博客没有单独说明维护方。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

## 设计目标

**要测的能力**：HFE 考察前沿模型能否稳定地完成大多数人都能完成的初等任务，也就是同一任务的各个变体是否每次都答对。论文将 20 个基础子类归为四大类：数学与算法 40 个题族，推理与语言 18 个题族，空间与位置 27 个题族，视觉 51 个题族。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**现有基准的缺口**：论文认为，只报告峰值能力的评测会掩盖可靠性问题。论文显示，前五名模型单次作答的 pass@1 为 96% 到 98%，而同一题族四道题的全部变体都答对的 family pass^4 平均只有 85.8%，因此主张评测应衡量可靠性，而不只是峰值能力。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

## 构建方式

**题目来源**：题目的分类体系先参考前沿模型发布后在 X 和 Reddit 上广泛流传的帖子。试验集共 500 题，取自社交媒体、公开的失败题单和初等水平的推理考试。博客还提到，Kaggle 上举办过为期三周的竞赛，截止到 12 月 15 日，并邀请社区提交当前模型仍会答错的日常问题。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**出题人背景**：论文称每个子类的种子题都由作者新写，论文未逐一说明各作者的专业背景。博客作者 Oran Kelly 的身份为 Google DeepMind 研究科学家。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**审核流程**：种子题须是单一子能力，并在五模型校准组（Gemini 3.1 Flash-Lite、Gemini 3.1 Pro、Claude Opus 4.7、Claude Sonnet 4.6、GPT-5.5）中至少让一个模型答错，同时按简单性、可关联性和冲击性打三个二元标签。变体须在七模型组中至少引发一次失败，论文称该组是在初始五模型组上加入 Gemini 3.5 Flash 和 Claude Opus 4.8 形成的。人工复核要求四名标注者中至少三人答对每个种子题，标注者不得是该题的作者，也不得此前审过该题。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**质量控制**：质量审核会删去存在题面歧义、判分器问题或变体与种子题不一致的题族，最终保留 136 个题族，各步骤计数见论文表 2。544 道题的单人正确率为 90.8%（494 道答对）。论文致谢称，Gemini 参与了编码、数据审计、数据分析以及起草和编辑工作。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**去污染**：论文称种子题为未泄露过的新题，并称公开一部分题目有助于缓解基准污染。论文没有描述与训练数据的重叠检测方法。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

## 数据形式

**题量**：共 544 题，分为 136 个题族，每族 4 题（1 道种子题加 3 道变体）。其中公开子集为 112 题（28 个完整题族），私有保留集为 432 题（108 个题族）。论文对每题做 6 次采样，每个模型共 3,264 次作答。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**题型**：题目按 20 个基础子类组织，依次为：算法与符号执行、因果与反事实推理、常识与物理推理、约束满足、通用算术与计算、泛化与模式识别、逻辑演绎、数学与定量推理、位置追踪、序列操作、排序与次序、空间与拓扑推理、否定事实核验、语用推理、颜色识别、计数、文字与符号识别、箭头与指示物、图表理解、空间推理。每道题的判定结果为正确或错误。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**模态**：题目分为纯文本和文本加图像两类。316 题（79 个题族）含图像，228 题（57 个题族）为纯文本。论文称多数图像由 Gemini 生成，并说明未包含图像生成任务。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**语言**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**难度**：难度以人类可解性定义，题目是大多数人能完成的初等任务。在 544 道题中，单人正确率为 90.8%，视觉类与空间位置类种子题的单人作答中位时间均为 1.0 分钟。博客称这些题目为初等题，未给出难度分级。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**公开与隐藏划分**：公开子集按各子类内的难度分层，选取区分度最高的约 20% 种子题（共 28 个）及其变体，共 112 题（28 个完整题族），在 Kaggle 上以 CC BY 4.0 发布。其余 432 题（108 个题族）作为私有保留集，不对外公开。论文用二参数逻辑斯谛项目反应模型拟合了 84,864 条结果（544 题乘 26 种配置乘 6 次采样），并报告公开子集与全集的 Spearman 排序相关系数为 0.97。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://www.kaggle.com/datasets/deepmind/hfe-public) (访问 2026-12-16)

## 评测方法

**指标**：论文的可靠性底线指标是 family pass^4，即一个题族内全部 16 次采样（4 道题各 4 次）都答对的概率。主要指标为 Family Reliability Gap，即 family pass@4 减去 family pass^4，表示能解出某题族却未能稳定解出的频率。论文另定义了 pass@k，即 6 次采样中抽取 k 次至少一次正确的概率，以及 pass^k，即抽取 k 次全部正确的概率。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**评分方式**：判分由 Gemini 3.1 Pro 作为确定性判分器完成，温度为 0，只输出“是”或“否”的二元判定。判分前去除推理过程和控制符号，空输出计为 0，生成失败也计为 0。论文主要成绩中，拒答计为失败。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**提示设置**：模型以零样本单轮方式评测，不设系统提示，也不允许调用外部工具。图像以原始未裁剪的字节输入。每题采样 6 次，解码参数（如温度与 top-p）使用各服务商的默认值，推理强度档位见论文表 4 和附录表 A1。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**官方评测脚本**：论文公开了题目数据和榜单，但没有说明评测代码或判分脚本的发布位置，博客也未列出单独的代码仓库。附录给出了判分器使用的评分提示模板原文。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**可比性说明**：判分器 Gemini 3.1 Pro 同时也是被评模型之一，论文承认存在同厂商偏差的风险。论文在局限部分说明，种子题和变体经过对抗筛选，以引发至少一次失败。不同模型使用的推理强度不同，跨模型比较时需要对照论文列出的设置。

来源: [1](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**论文修订**：arXiv 上只有 v1 一个版本，没有修订记录。

来源: [1](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

**饱和情况**：单次作答已接近上限：前五名模型的 pass@1 为 96% 到 98%，family pass@4 为 100%。在更严格的 family pass^4 上，前五名的平均值为 85.8%，范围为 80.5% 到 92.4%。论文称视觉感知错误占错误作答的 73%（第二个判分器给出的数值为 72%），推理额外投入对视觉类题目的帮助小于对文本与符号类题目。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**污染与争议**：论文未报告与训练数据的污染检测结果。第三方榜 BenchLM 的数值与论文主表不一致，例如 GPT-6.2 Astra 在 BenchLM 上为 90.7%，论文中为 92.4%，该页面称两者排序相近但数值并不一致。

来源: [1](https://benchlm.ai/benchmarks/humanitys-first-exam) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

## 榜单快照

**快照日期**：待核实

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**官方榜**：官方榜单托管在 Kaggle，地址为 https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard 。

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) [3](https://www.kaggle.com/benchmarks/deepmind/hfe/leaderboard) (访问 2026-12-16)

**第三方榜**：第三方榜 BenchLM 的页面为 https://benchlm.ai/benchmarks/humanitys-first-exam 。该页列出 16 个模型的 family pass^4 分数及 95% 区间，并注明这些数值仅供展示，不计入其综合排名。

来源: [1](https://benchlm.ai/benchmarks/humanitys-first-exam) (访问 2026-12-16)

**结果快照**：论文主表取每个模型的最高推理强度档位，给出 18 个模型的 family pass^4。前三名为 GPT-6.2 Astra 92.4%、GPT-6.2 Sol 86.9%、Gemini 4 Neon 85.8%，末位为 Gemini 3.5 Flash-Lite 18.6%。论文报告的 Family Reliability Gap 在这 18 个模型上的范围为 7.6 到 80.1 个百分点。

来源: [1](https://arxiv.org/abs/2611.39374) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**覆盖说明**：论文主表评测 18 个模型，附录表 A1 列出了更多模型，包括参考模型和不同推理强度的配置。第三方榜 BenchLM 覆盖 16 个模型。

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://benchlm.ai/benchmarks/humanitys-first-exam) (访问 2026-12-16)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2611.39374v1) [2](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**代码讨论**：未公开

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/html/2611.39374v1) (访问 2026-12-16)

## 原始文件

**论文PDF**：arXiv PDF：https://arxiv.org/pdf/2611.39374

来源: [1](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) (访问 2026-12-16)

**其他文件**：博客页另链接了一份标为技术报告的 PDF，地址为 https://storage.googleapis.com/deepmind-media/papers/hfe_tech_paper.pdf 。arXiv 页面还提供 HTML 版、TeX 源码和 DOI。

来源: [1](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/) [2](https://arxiv.org/abs/2611.39374) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 44 个字段。
