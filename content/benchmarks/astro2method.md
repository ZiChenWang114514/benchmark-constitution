# Astro2Method

根据天文论文里的研究问题，测大模型能不能选出合适的机器学习方法。

## 基本信息

**简称**：Astro2Method

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**全称**：Astro2Method，论文与数据卡均只使用这一名称，未给出更长的全称。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**基准版本**：未公开

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**论文版本**：arXiv:2610.30282v1。arXiv 摘要页只列出 v1，未见 v2。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**发布日期**：论文 arXiv v1 提交于 2026 年 10 月 21 日。Hugging Face 数据卡未给出数据集的发布日期。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**主板块**：地球与天文

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**领域标签**：地球与天文；天文；方法选择

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**许可证**：数据集采用 CC BY 4.0，即 Creative Commons Attribution 4.0 International License，数据卡元数据标注为 cc-by-4.0。源论文版权归各自作者所有。论文本身以 arXiv 非独占发布许可证 1.0 版发布。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**论文或技术报告**：https://arxiv.org/abs/2610.30282

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**数据地址**：Hugging Face 数据集页面：https://huggingface.co/datasets/Xingzhongfan/Astro2Method

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**论文题名**：论文题名为 Astro2Method: Benchmarking LLMs on Machine Learning Method Selection in Astronomy。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/pdf/2610.30282) (访问 2026-12-16)

## 发起与维护

**发起方**：论文未单独说明发起方。三位作者均来自美国罗切斯特大学计算机科学系。

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**作者**：共 3 位作者，依次为 Xingzhong Fan、Hangfeng He 和 Fatemeh Nargesian，均来自美国罗切斯特大学计算机科学系。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**当前维护方**：Hugging Face 数据集由用户 Xingzhongfan 持有，数据卡列出的唯一所有者为该用户。数据卡未说明其他维护方。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

## 设计目标

**要测的能力**：测试大模型能否在给定天文科学问题与实验设置时，判断两种机器学习方法哪一种表现更好。每题给出一个天文问题和两种候选方法，模型需选出源论文中表现更好的一方。论文还比较了直接提示、检索增强、网页搜索智能体，以及方法名已遮蔽的源论文流程描述等设置。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**现有基准的缺口**：论文指出，现有天文基准主要评估大模型的天文知识。它认为这使得大模型选择机器学习方法的能力缺少评估。

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

## 构建方式

**题目来源**：题目取自天文论文。作者在 NASA ADS 中检索 2024 年 1 月 1 日到 2026 年 6 月 30 日期间发表于主要天文期刊、且标题、摘要或关键词含 “neural network” 的论文，共检索到 1,091 篇，下载其中 1,028 篇，最终有 346 篇论文贡献了题目。

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**出题人背景**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**审核流程**：作者用大模型辅助，迭代审阅论文全文 PDF，找出其中的科学问题、机器学习方法对比及作者给出的解释。人类专家在全过程中审核并修改候选对比、证据、难度标签、实验设置和题目草稿，论文未点名专家。没有作者解释的方法对比会被剔除，一篇论文可贡献多道题，每个对比写成一道二选一题。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**质量控制**：性能差异须达到门槛：若源论文报告了差异的显著性，则要求至少两个标准差；若报告了标准差 σA 和 σB，则 mA 与 mB 之差的绝对值需不小于 2√(σA² + σB²)；二者皆无时，相对提升需至少 10%。对越高越好且有理论上限 U 的指标，相对提升按与 U 的差距缩小的比例计算。正确答案被随机分配为 A 或 B，多数类基线为 50.4%，随机猜测为 50%。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**去污染**：论文未描述去污染步骤。局限性部分指出，源论文均为公开文献，无法排除其中部分内容已进入受评模型的训练数据，这种预先接触可能影响准确率。

来源: [1](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

## 数据形式

**题量**：共 500 道二选一题，取自 346 篇论文。其中 Easy 题 376 道，Hard 题 124 道。按期刊分布为 MNRAS 70 题、ApJ 105 题、A&A 102 题、PhRvD 17 题、ApJS 94 题、AJ 51 题、A&C 16 题、RAA 18 题、ApJL 3 题、Universe 2 题、PASP 22 题。Hugging Face 数据卡标注 test 划分为 500 行。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**题型**：二选一题。每题给出一个天文问题和两种候选机器学习方法，要求选出在源论文中表现更好的一方，即更适合该科学问题与实验设置的方法。模型输出为 JSON，包含 predicted_option 字段和 1 到 3 句的 reason 说明。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**模态**：文本。Hugging Face 数据卡将模态标注为 Text，论文未正式列出其他模态。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**语言**：英语。Hugging Face 数据卡标注语言为 English，论文未说明语言。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**难度**：分为 Easy 与 Hard 两档。Easy 题来自作者对性能差异有完整解释的论文，共 376 题；Hard 题来自只有部分解释的论文，共 124 题。直接提示下，五个模型在 Easy 题上的准确率为 87.50% 到 92.55%，在 Hard 题上为 58.87% 到 64.52%。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [3](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**公开与隐藏划分**：数据集公开发布。Hugging Face 上只有一个名为 test 的划分，含 500 行。数据卡未说明是否存在隐藏测试集，论文也未提及隐藏划分。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

## 评测方法

**指标**：准确率，以百分比报告，分别计算总体、Easy 与 Hard 三组的结果。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**评分方式**：按所选选项（A 或 B）与标准答案是否一致计分，即选择准确率。论文未给出其他评分规则。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**提示设置**：直接提示使用分开的系统消息与用户消息，未附加逐步推理的指令。检索增强采用 E5-large-v2 分词器切块，每块最多 400 词元、重叠 50 词元；BM25 参数为 k1 = 1.2、b = 0.75；BM25 与 E5 稠密检索各取前 50 条，经倒数排序融合（RRF，常数 60），返回前 K = 3 条。智能体实验在 OpenClaw 2026.9.6 中运行，文献检索工具每次返回 3 条结果，Self-Ask 最多追问 6 个问题，CRITIC 最多 3 轮验证；网页搜索设置要求至少调用一次搜索。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**可比性说明**：RAG 与智能体实验只使用了 GPT-5.6 Luna、DeepSeek V4.1 Flash 与 Qwen 3.8 Flash 三个模型，直接提示则评测了五个模型。源论文公开，受评模型可能已接触过这些文献，这种接触可能影响准确率。数据卡建议随机化选项顺序以避免答案位置偏差，并分别报告总体、Easy 与 Hard 的准确率。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**最新数据版本**：未公开

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**论文修订**：arXiv 页面只列出 v1，提交于 2026 年 10 月 21 日，未见 v2 等后续修订。

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**饱和情况**：论文未讨论饱和情况。直接提示下，五个模型中 Easy 题的最高准确率为 92.55%，Hard 题的最高准确率为 64.52%。

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**污染与争议**：论文局限性部分指出，源论文公开，部分内容可能已进入受评模型的训练数据。数据卡未讨论污染问题。在所查页面中未见其他争议的记录。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2610.30282) [2](https://arxiv.org/html/2610.30282v1) [3](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

## 榜单快照

**快照日期**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**官方榜**：未公开

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) [2](https://arxiv.org/html/2610.30282v1) (访问 2026-12-16)

**第三方榜**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**结果快照**：论文表 1 给出直接提示下五个模型的总体、Easy 与 Hard 准确率（%）：GPT-5.6 Luna 为 82.40、89.63、60.48；GPT-6 Luna 为 80.40、87.50、58.87；GPT-6 Astra 为 85.60、92.55、64.52；DeepSeek V4.1 Flash 为 82.20、89.10、61.29；Qwen 3.8 Flash 为 82.60、89.89、60.48。在直接提示中加入方法名已遮蔽的源论文流程描述后，总体准确率提高 3.8 到 5.6 个百分点，Hard 题准确率提高 12.1 到 14.5 个百分点。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**覆盖说明**：直接提示评测了五个模型：GPT-5.6 Luna、GPT-6 Luna、GPT-6 Astra（均为 OpenAI 模型）、DeepSeek V4.1 Flash 和 Qwen 3.8 Flash。RAG 与智能体实验只使用其中的 GPT-5.6 Luna、DeepSeek V4.1 Flash 与 Qwen 3.8 Flash 三个模型。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

## 联系方式

**公开邮箱**：论文首页列出三位作者的邮箱：xfan17@ur.rochester.edu、hangfeng.he@rochester.edu 与 fnargesian@rochester.edu。所查页面中未见专门的基准联系邮箱。

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**代码讨论**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/html/2610.30282v1) [2](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

## 原始文件

**论文PDF**：论文 PDF 地址：https://arxiv.org/pdf/2610.30282

来源: [1](https://arxiv.org/pdf/2610.30282) [2](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2610.30282) (访问 2026-12-16)

**其他文件**：数据文件 benchmark.json，为 JSON 格式，大小约 210 kB，字段包括 question_id、paper_id、question、option_a、option_b、correct_option 与 difficulty。Hugging Face 数据集还提供自动转换的 Parquet 分支。

来源: [1](https://huggingface.co/datasets/Xingzhongfan/Astro2Method) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 48 个字段。
