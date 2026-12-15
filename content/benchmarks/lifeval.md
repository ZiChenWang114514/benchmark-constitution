# LifeVal

OpenAI 的日常事务基准，测模型能不能真正帮人办成生活里的事，而不只是知道答案。

## 基本信息

**简称**：LifeVal

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**全称**：未公开

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://openai.com/index/lifeval) [3](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**基准版本**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**论文版本**：论文在 arXiv 上只有一个版本 v1，提交于 2026 年 11 月 4 日。

来源: [1](https://arxiv.org/abs/2611.06687) (访问 2026-12-16)

**发布日期**：2026-11-02

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**主板块**：Agent

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**领域标签**：Agent；日常任务

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**许可证**：论文在 arXiv 上以 CC BY 4.0 许可发布。论文没有给出任务数据、评分量规或榜单数据的许可证声明。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**论文或技术报告**：论文为 arXiv 预印本，摘要页为 https://arxiv.org/abs/2611.06687，HTML 全文为 https://arxiv.org/html/2611.06687v1。发布页的“Read the paper”链接指向同一摘要页。

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/abs/2611.06687) [3](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**官方代码**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) [3](https://github.com/openai/lifeval) (访问 2026-12-16)

**数据地址**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) [3](https://huggingface.co/datasets/openai/lifeval) (访问 2026-12-16)

**官方主页**：https://openai.com/index/lifeval

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**论文题名**：LifeVal：面向个性化代理式消费任务的 AI 模型性能评测

来源: [1](https://arxiv.org/abs/2611.06687) (访问 2026-12-16)

## 发起与维护

**发起方**：OpenAI

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

**作者**：论文共 10 位作者：Jenny Yang、Elizabeth Proehl、Anjan Bharadwaj、Emily Fan、Charlotte Cole、James Kim、Noam Brown、Phoebe Thacker、Amelia Glaese、Tejal Patwardhan。作者单位均署名为 OpenAI。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**当前维护方**：论文和发布页都以 OpenAI 的名义发布，论文作者单位均为 OpenAI。论文和发布页没有单独写明维护方。

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

## 设计目标

**要测的能力**：测试模型能否完成个性化、代理式的日常消费任务，这类任务可能涉及网页浏览、电脑操作、文件处理和账户操作，并依赖用户的聊天记录、记忆、参考文件和个人情境。发布页称，这套评测用于追踪过去一年模型在日常任务上的进步。

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/abs/2611.06687) [3](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**现有基准的缺口**：论文认为，使用量数据无法反映用户尚未采用的新能力，也无法反映用户想不到要提出的任务。论文对比的 PrefEval 与 Persona2Web 等个性化评测基于合成的长对话或合成的用户画像，PersonalWAB 则结合了真实购物记录与生成的用户画像。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

## 构建方式

**题目来源**：活动类别来自两项时间使用调查：美国时间使用调查（ATUS，2024 年，样本 7,700）和多国时间使用研究（MTUS，2020 年，样本 8,782）。支付意愿问卷完成人数为 3,837，筛选后保留 1,826 人，发布页则写为 3,995 人，与论文不一致。任务由专家依据真实的 ChatGPT 对话、记忆、参考文件和个人情境编写，其中个人信息已替换为合成数据。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) [3](https://openai.com/index/lifeval) (访问 2026-12-16)

**出题人背景**：出题人为专家，需满足经验门槛，包括亲自多次完成所出的任务，并在真实生活中跟进结果一年以上。作者从既有的通才人员池中招募，小众类别另行定向招募。论文没有描述出题人的职业背景。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**审核流程**：每个任务至少经过三轮人工审核，依次为同行审核、负责人审核和最终签收。作者亲自审核了所有提出的任务，并举办了现场培训和答疑时段。负责人审核时需检查任务是否具有足够的难度。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**质量控制**：除人工审核外，还有模型参与的质量控制：一个模型尝试完成每个任务，另一个模型归类失败原因并提出修改建议，修改方案需经人工批准。评分器也做了与人工的对照：在 30 个任务各一条 GPT-5.5 轨迹上，17 位训练者给出人工评分，人工平均分为 83.61%，GPT-5.6 评分平均为 84.20%，两者的皮尔逊相关系数为 0.864。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

## 数据形式

**题量**：论文第 4 节写道制作了 169 个任务，并用于评测 GPT-5.2、GPT-5.4、GPT-5.5、GPT-5.6 和 GPT-6 Astra 五个模型。附录 A.2 给出的收集目标为 702 个任务，对应美国消费者每年支付意愿超过 1.7 万亿美元。任务分配到 148 个活动类别，分配时以 800 个任务为目标按比例取整。论文没有给出各类别的任务数，也没有说明 169 与 702 两个数字的关系。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**题型**：题目是多步骤的个性化代理任务，每个任务附有评分量规。任务在强化学习环境中运行，涉及浏览、电脑操作、文件处理、账户操作和连接器。发布页给出的示例包括搬家后为孩子选择并报名幼儿园，以及洪水来临前安排志愿者。论文没有把题型划分为正式类别。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) [3](https://openai.com/index/lifeval) (访问 2026-12-16)

**模态**：论文没有用模态分类描述任务。发布页提到的任务类型包括浏览器使用、电脑操作和连接器任务。

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**语言**：论文没有说明任务的语言。用于估计活动价值的支付意愿问卷以英文进行，并以美国人群为主。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**难度**：论文没有划分难度等级，也没有按难度统计题量。与难度相关的只有负责人审核环节，需检查任务是否足够困难。发布页称，最新模型在许多任务上得分很高。

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

**公开与隐藏划分**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

## 评测方法

**指标**：主要指标为各模型设置下的平均量规奖励（mean reward），即按评分量规计算的奖励在所有样本上的平均。失败率为 1 减去奖励后的平均值。95% 置信区间由对自动评分结果做有放回重抽样（bootstrap）得到。附录 B 的个性化消融实验报告了胜率，但论文没有定义胜率的算法。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**评分方式**：使用两个自动评分器，均基于 GPT-5.6。主评分器逐条独立为每个评分量规项打分，且只依据提供的证据。若检测到作弊，即模型访问了内部 RLE API，该样本记为 0 分。主评分器为 GPT-5.6 Sol，推理强度设为 xhigh。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**提示设置**：单次运行（rollout）的超时时间为 8 小时。论文在不同推理强度（reasoning effort）设置下比较模型，但正文没有列出具体档位。论文没有公开完整提示词。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) [3](https://github.com/openai/lifeval) (访问 2026-12-16)

**可比性说明**：论文自述的局限包括：ATUS 数据止于 2021 年，较新的任务可能缺失；支付意愿调查以美国为主，并以英文进行；支付意愿为自我报告，只是代理指标；网页缓存会随运行变化，可能影响依赖浏览的任务分数。论文没有数据或代码的发布声明。

来源: [1](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://openai.com/index/lifeval) [3](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**最新数据版本**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**论文修订**：截至 2026 年 12 月 16 日查询时，arXiv 上只有 v1 一个版本，提交于 2026 年 11 月 4 日。

来源: [1](https://arxiv.org/abs/2611.06687) (访问 2026-12-16)

**饱和情况**：发布页称，最新模型在许多 LifeVal 任务上得分很高。页面用五个示例任务展示得分，分别为 93.1%、98.0%、100%、96.3% 和 90.4%，但没有定义这些百分比所用的指标，也没有给出整体饱和判断。

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**污染与争议**：论文没有去污染声明，也没有发布任务集，因此外部无法对照训练数据核查任务。论文自述的其他局限见“可比性说明”一项。

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

## 榜单快照

**快照日期**：结果快照取自第三方页面 BenchLM 与 llm-stats，两页均标注更新日期为 2026 年 12 月 15 日。

来源: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) (访问 2026-12-16)

**官方榜**：未公开

来源: [1](https://openai.com/index/lifeval) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**第三方榜**：第三方榜有两个：BenchLM（https://benchlm.ai/benchmarks/lifeval）和 llm-stats（https://llm-stats.com/benchmarks/lifeval）。两页列出的分数都归于 OpenAI，但都不是官方榜。

来源: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) (访问 2026-12-16)

**结果快照**：BenchLM 页面列出 7 个结果，全部归于 OpenAI：GPT-6.2 Astra 86.1%、GPT-6.2 Sol 83.8%、GPT-6 Astra 80.6%（页面注明推理强度为 xhigh，数值取自发布博客）、GPT-5.6 Sol 80.0%（页面将图表中的“GPT-5.6”对应为 Sol）、GPT-5.5 77.4%、GPT-5.4 73.0%、GPT-5.2 49.3%。llm-stats 页面只列出 GPT-6.2 Astra 为 0.861、GPT-6.2 Sol 为 0.838，并标注为自我报告且未经验证。论文正文中的分数只出现在图中，没有逐模型数值。

来源: [1](https://benchlm.ai/benchmarks/lifeval) [2](https://llm-stats.com/benchmarks/lifeval) [3](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

**覆盖说明**：论文评测的五个模型为 GPT-5.2、GPT-5.4、GPT-5.5、GPT-5.6 和 GPT-6 Astra，不含第三方榜中的 GPT-6.2 系列。BenchLM 列出 7 个模型，llm-stats 列出 2 个模型，两者覆盖范围不同。论文的逐模型数值只见于图中，正文没有完整结果表。

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://benchlm.ai/benchmarks/lifeval) [3](https://llm-stats.com/benchmarks/lifeval) (访问 2026-12-16)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2611.06687v1) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

**代码讨论**：未公开

来源: [1](https://github.com/openai/lifeval) [2](https://openai.com/index/lifeval) (访问 2026-12-16)

**官方社交账号**：LifeVal 没有单独的社交账号。发布页底部链接的是 OpenAI 的通用账号：X（https://x.com/OpenAI）、YouTube（https://www.youtube.com/OpenAI）、LinkedIn（https://www.linkedin.com/company/openai）、GitHub 组织页（https://github.com/openai）、Instagram（https://www.instagram.com/openai/）、TikTok（https://www.tiktok.com/@openai）和 Discord（https://discord.gg/openai）。

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**隐私政策**：LifeVal 没有单独的隐私政策。发布页页脚链接的是 OpenAI 通用隐私政策（https://openai.com/policies/privacy-policy/）。本次打开的是韩国地区版本，标题为 Korea privacy policy，最后更新于 2026 年 9 月 10 日，政策内容未提及研究评测或基准。

来源: [1](https://openai.com/index/lifeval) [2](https://openai.com/policies/privacy-policy) (访问 2026-12-16)

## 原始文件

**论文PDF**：论文 PDF 为 https://arxiv.org/pdf/2611.06687，由 arXiv 摘要页提供链接。

来源: [1](https://arxiv.org/abs/2611.06687) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://openai.com/index/lifeval) (访问 2026-12-16)

**其他文件**：arXiv 还提供同一论文的 HTML 全文（https://arxiv.org/html/2611.06687v1）、TeX 源码（https://arxiv.org/src/2611.06687）和音频摘要页（https://arxiv.org/audio/2611.06687）。论文没有提供数据、榜单或其他附件。

来源: [1](https://arxiv.org/abs/2611.06687) [2](https://arxiv.org/html/2611.06687v1) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 46 个字段。
