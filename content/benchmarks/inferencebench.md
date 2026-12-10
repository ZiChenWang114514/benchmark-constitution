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

**协作机构**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**作者**：Jehyeok Yeon、Ben Rank、Maksym Andriushchenko

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**当前维护方**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**资助方**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 设计目标

**要测的能力**：在固定时间内交出一个兼容 OpenAI 接口的推理服务器，并提高相对 PyTorch 基线的速度。场景分开看预填充延迟、解码延迟、并发吞吐，以及三者兼顾。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**现有基准的缺口**：论文摘要写，许多看起来开放的任务其实可以靠检索已知配方再调几个超参数完成。这项基准要看智能体是否真的比较并保留有效配置。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 构建方式

**题目来源**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**出题人背景**：论文脚注写三人均属 ELLIS Institute Tübingen、Max Planck Institute for Intelligent Systems 与 Tübingen AI Center

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**审核流程**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**质量控制**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**去污染**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 数据形式

**题量**：论文摘要写 15 种前沿智能体配置。网站写当前排行榜背后有 635 次计分运行、53 种配置。两个数字属于不同版本，不能当成同一张表。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**题型**：四类服务场景：预填充延迟（首 token 时间）、解码延迟（每个输出 token 的时间）、吞吐（突发、泊松和恒定速率），以及三者的几何平均

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**模态**：大语言模型推理服务

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**语言**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**难度**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**公开与隐藏划分**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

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

**核验日期**：2026-12-11

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**最新数据版本**：网站版本记录写 v1.0.8，时间为 2026 年 11 月

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**论文修订**：arXiv v1：2026-05-20。网站版本记录另有 v1.0.1（2026 年 6 月）至 v1.0.8（2026 年 11 月）。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**饱和情况**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**污染与争议**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**衍生基准**：与 PreTrainBench、PostTrainBench 有重叠作者，评的是推理服务而不是训练。网站没有把它写成那两项的子集。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方榜**：https://inferencebench.ai/

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**第三方榜**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**结果快照**：网站当前榜写 Claude Opus 5.5（Max）以 12.08 倍领先，12 次运行都通过正确性和完整性检查。除最新的 Opus 5.5（Max）和 Sonnet 5.5（Max）外，智能体仍不如在同样时间内对现有引擎做简单超参数搜索。网站还写 92.8% 的运行提交了基于 vLLM 的服务器。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**覆盖说明**：网站分数和论文摘要分数来自不同日期，不能混成一张榜。

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

## 联系方式

**公开邮箱**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**代码讨论**：https://github.com/aisa-group/InferenceBench/issues

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**官方社交账号**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

**隐私政策**：待核实

来源: [1](https://inferencebench.ai/) [2](https://arxiv.org/abs/2607.20468) [3](https://github.com/aisa-group/InferenceBench) (访问 2026-12-11)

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

2026-12-11：初次收录。
