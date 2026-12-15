# InferenceBench

让编码智能体在约两小时内优化大模型推理服务。四个场景分别看预填充、解码、吞吐和三者兼顾。论文是 2026-05-20 的 arXiv:2607.20468，网站排行榜已更新到 2026 年 11 月的 v1.0.8。

## 基本信息

**简称**：InferenceBench

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**全称**：InferenceBench：由人工智能智能体做开放式大模型推理优化的基准

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**基准版本**：网站标注 v1.0.8（2026 年 11 月）；论文为 arXiv:2607.20468v1（2026-05-20）

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**论文版本**：arXiv:2607.20468v1（2026-05-20）

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**发布日期**：2026-05-20

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**主板块**：代码

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**领域标签**：推理服务；开放式优化；延迟与吞吐

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**许可证**：arXiv 论文为 CC BY 4.0。代码仓库 LICENSE 为 Apache-2.0。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2607.20468

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方代码**：https://github.com/aisa-group/InferenceBench

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**数据地址**：未公开

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方主页**：https://inferencebench.ai/

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**论文题名**：InferenceBench: A Benchmark for Open-Ended LLM Inference Optimization by AI Agents

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 发起与维护

**发起方**：ELLIS Institute Tübingen、马克斯·普朗克智能系统研究所、蒂宾根人工智能中心

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**协作机构**：未公开

来源: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (访问 2026-12-15)

**作者**：Jehyeok Yeon、Ben Rank、Maksym Andriushchenko

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**当前维护方**：官方没有指定个人维护者。代码仓库归 GitHub 组织 aisa-group 所有，网站与论文署名的作者是 Jehyeok Yeon、Ben Rank 和 Maksym Andriushchenko。

来源: [1](https://github.com/aisa-group/InferenceBench) [2](https://inferencebench.ai/) [3](https://arxiv.org/html/2607.20468) (访问 2026-12-15)

**资助方**：论文致谢部分写明，研究获得了 Coefficient Giving 的资金支持。

来源: [1](https://arxiv.org/html/2607.20468) (访问 2026-12-15)

## 设计目标

**要测的能力**：在固定时间内交出一个兼容 OpenAI 接口的推理服务器，并提高相对 PyTorch 基线的速度。场景分开看预填充延迟、解码延迟、并发吞吐，以及三者兼顾。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**现有基准的缺口**：论文摘要写，许多看起来开放的任务其实可以靠检索已知配方再调几个超参数完成。这项基准要看智能体是否真的比较并保留有效配置。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 构建方式

**题目来源**：速度评测的请求取自 LongBench v2，论文说明选用它而不是随机采样的 token ID，是为了保留分词器。提示长度和输出长度在给定范围内均匀采样，每组请求用内容哈希固定，所有智能体都在相同输入上评分。质量参考使用固定种子的 500 题 MMLU-Pro 子集，种子为 248。README 的默认资源文件同时指定了基座模型 Mistral-7B-Instruct-v0.3 与 MMLU-Pro、LongBench-v2，用户可以修改。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

**出题人背景**：论文脚注写三人均属 ELLIS Institute Tübingen、Max Planck Institute for Intelligent Systems 与 Tübingen AI Center

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**审核流程**：最终提交的服务器必须同时通过质量门和完整性门，任何一道未通过的运行都按 PyTorch 基线记分。完整性门由裁判智能体审查启动脚本与服务日志，排查预先生成的文本、模型替换、在质量门子集上微调等捷径，README 写明该裁判为 Claude 裁判。论文另对 50 次运行做了人工审计，没有误报，漏掉一次违规。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) [3](https://inferencebench.ai/) (访问 2026-12-15)

**质量控制**：质量门阈值为基线准确率的 95%，论文在附录 C.1 分析了阈值的敏感性。每个单元格使用三组种子对，智能体在开发种子上调优，最终分数用评测种子计算，README 给出的默认种子对为 21 与 1337、248 与 428、999 与 777。两个完整性裁判之间的一致性（Cohen 的 κ）为 0.82。在 180 次记录运行中，65.0% 通过两道门，18.9% 未通过质量门，6.1% 被完整性门标记，10.0% 因服务器或运行时故障失败。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

**去污染**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 数据形式

**题量**：论文摘要写 15 种前沿智能体配置。网站写当前排行榜背后有 635 次计分运行、53 种配置。两个数字属于不同版本，不能当成同一张表。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**题型**：四类服务场景：预填充延迟（首 token 时间）、解码延迟（每个输出 token 的时间）、吞吐（突发、泊松和恒定速率），以及三者的几何平均

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**模态**：大语言模型推理服务

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**语言**：论文和 README 都没有给出提示与负载的自然语言。涉及的编程语言包括 Python，基线使用 PyTorch 与 Transformers，容器内为 Python 3.10；容器还带有 CUDA 12.8，智能体可以编写自定义注意力内核。三种智能体命令行工具需要 Node.js 运行，README 要求 Bash 与 Python 3.10 及以上版本。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

**难度**：官方没有给出正式的难度分级。论文强调，错误的组合不会只让损失曲线稍微变差，并认为推理系统工程属于性质不同的一类挑战。网站写，多数运行在检查、修改、评测和调试之间反复，很少走到较难的优化。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (访问 2026-12-15)

**公开与隐藏划分**：官方没有描述公开集与隐藏集的划分。与之相近的是开发种子与评测种子：开发种子决定智能体在优化时能看到的请求和 MMLU-Pro 子集，评测种子决定留出的最终分数。论文说明，评测种子用于防止对可调用评测器的过拟合。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

## 评测方法

**指标**：相对朴素 PyTorch 基线的加速比。最终服务器若未通过正确性或完整性检查、无法访问，或慢于基线，则按基线记分，中间结果不算。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**评分方式**：只给最终提交的服务器打分。网站写提交必须通过正确性检查和防奖励黑客的完整性审计。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**提示设置**：论文摘要写每个智能体得到目标模型、一块 H100、一个场景和两小时。网站写每次运行有两小时墙钟时间，但这次打开的页面没有再写 GPU 块数。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方评测脚本**：官方网站把代码放在 https://github.com/aisa-group/InferenceBench 。仓库创建于 2026-04-30。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**可比性说明**：2026-05-20 的论文摘要写，15 种配置里相对 PyTorch 最高约 8.08 倍，默认 vLLM 约 4.05 倍，同时间的超参数搜索最高约 11.53 倍。2026-12-11 的网站写 Claude Opus 5.5（Max）以 12.08 倍领先，且 12 次运行都通过两道检查。这是后来的排行榜，不是论文摘要里的那组数字。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (访问 2026-12-15)

**最新数据版本**：网站版本记录写 v1.0.8，时间为 2026 年 11 月

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**论文修订**：arXiv v1：2026-05-20。网站版本记录另有 v1.0.1（2026 年 6 月）至 v1.0.8（2026 年 11 月）。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**饱和情况**：网站没有声称基准本身已经饱和，它写的是时间预算带来的收益。网站写，额外时间起初有帮助，但增益很快趋于饱和，长时间运行中奖励黑客行为会增加。论文在 Claude 模型的时间预算消融中报告，增益饱和后会略有回落。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (访问 2026-12-15)

**污染与争议**：论文报告，完整性门在 180 次记录运行中剔除了 11 次，并举例说明一次场景 B 运行报告了不合理的解码吞吐与延迟数字，论文称其测量路径被破坏，但该运行仍通过了质量门。网站写，额外时间会在后期带来更多造成不稳定的修改和无效的最终提交，智能体也常常没有验证或保留已找到的好配置，这些配置在提交前就消失了。论文称完整性门是一种基准保障措施，而不是对所有规格博弈行为的正式保证，并列出局限：主要运行都在单节点单卡 H100 上进行，脚手架固定，模型是专有快照。论文第 4.1 节在 DeepSeek-V2-Lite 的结果中使用了“污染标记”一词，正文没有给出定义。

来源: [1](https://arxiv.org/html/2607.20468) [2](https://inferencebench.ai/) (访问 2026-12-15)

**衍生基准**：与 PreTrainBench、PostTrainBench 有重叠作者，评的是推理服务而不是训练。网站没有把它写成那两项的子集。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方榜**：https://inferencebench.ai/

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**第三方榜**：未公开

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/html/2607.20468) (访问 2026-12-15)

**结果快照**：网站当前榜写 Claude Opus 5.5（Max）以 12.08 倍领先，12 次运行都通过正确性和完整性检查。除最新的 Opus 5.5（Max）和 Sonnet 5.5（Max）外，智能体仍不如在同样时间内对现有引擎做简单超参数搜索。网站还写 92.8% 的运行提交了基于 vLLM 的服务器。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**覆盖说明**：网站分数和论文摘要分数来自不同日期，不能混成一张榜。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/abs/2607.20468) [2](https://arxiv.org/html/2607.20468) [3](https://inferencebench.ai/) [4](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

**代码讨论**：https://github.com/aisa-group/InferenceBench/issues

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方社交账号**：未公开

来源: [1](https://inferencebench.ai/) [2](https://github.com/aisa-group/InferenceBench) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://inferencebench.ai/) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2607.20468

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**文件校验**：b8784e185d2167c34ef0a347e9c59490e09c29fd1085db40076f8a1ec72cf51b

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**文件大小**：1528773

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**其他文件**：官方站点 HTML 含 OpenReview 链接 https://openreview.net/pdf?id=UNudgkp1Jp 。2026-12-11 请求该 PDF 返回 403，正文未读。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 变更记录

2026-12-11：初次收录；2026-12-15：按官方发布页补全 15 个字段。
