# NatureBench-Harbor

NatureBench 的 90 道预构建 Harbor 任务，覆盖细胞组学、蛋白质、生物医学建模、分子设计、物理建模和关系推理。抽查任务为 schema_version 1.4，含 instruction.md、task.toml、Dockerfile 与 tests/，未见 solution/ 与 harbor-canary。

## 基本信息

**简称**：NatureBench-Harbor

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**全称**：NatureBench 的 Harbor 预构建任务集

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (访问 2027-01-01)

**基准版本**：Hugging Face 数据集提供 90 道已转换的 NatureBench 任务。dataset.toml 将集合命名为 naturebench/naturebench。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (访问 2027-01-01)

**论文版本**：对应论文为 arXiv:2606.24530v2，2026-06-23 提交，2026-07-06 修订。

来源: [1](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**发布日期**：Hugging Face 数据集创建于 2026-08-31，最近修改记录为 2026-11-24。论文首次提交为 2026-06-23。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**主板块**：综合科学

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**领域标签**：科学机器学习；编码智能体；细胞组学；蛋白质生物学；生物医学建模；分子设计；物理建模；关系推理

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**许可证**：数据集 LICENSE 为 MIT，版权记为 Frontis.AI 与清华大学，且只覆盖基准原创贡献。第三方数据仍按各题 licenses/ 目录中的原始许可。数据卡将许可标为 other。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/LICENSE) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**开放程度**：完全公开

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**论文或技术报告**：https://arxiv.org/abs/2606.24530

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**官方代码**：https://github.com/FrontisAI/NatureBench

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench) (访问 2027-01-01)

**数据地址**：https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**官方主页**：https://frontisai.github.io/NatureBench/

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**论文题名**：NatureBench: Can Coding Agents Match the Published SOTA of Nature-Family Papers?

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

## 发起与维护

**发起方**：论文作者单位包括 Horizon Research、Frontis.AI 与清华大学。数据集账号为 FrontisAI。

来源: [1](https://arxiv.org/html/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**协作机构**：论文页面列出 Horizon Research、Frontis.AI 与清华大学。

来源: [1](https://arxiv.org/html/2606.24530) (访问 2027-01-01)

**作者**：Yuru Wang、Lejun Cheng、Yuxin Zuo、Sihang Zeng、Bingxiang He、Che Jiang、Junlin Yang、Yuchong Wang、Kaikai Zhao、Weifeng Huang、Kai Tian、Zhenzhao Yuan、Jincheng Zhong、Weizhi Wang、Ning Ding、Bowen Zhou、Kaiyan Zhang。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**当前维护方**：FrontisAI

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench) (访问 2027-01-01)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

## 设计目标

**要测的能力**：评测编码智能体能否在 Nature 系列论文中的科学机器学习问题上达到或超过已发表的当时最优结果，而不是只复现原文方法。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) [3](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**现有基准的缺口**：论文认为，基于论文的基准多测量复现已发表方法，工程优化基准又不要求自然科学中的领域推理。NatureBench 要求智能体自己找出有竞争力的方法。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://arxiv.org/html/2606.24530) (访问 2027-01-01)

## 构建方式

**题目来源**：论文写明从 2022 至 2025 年十种 Nature 系列期刊收集约 5,500 篇论文，经三阶段构建与核验得到 90 道题。Hugging Face 清单按六领域计数为细胞组学 31、蛋白质生物学 16、生物医学建模 14、物理建模 13、分子设计 11、关系推理 5。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**出题人背景**：论文作者来自 Horizon Research、Frontis.AI 与清华大学。任务由 NatureGym 流程从已发表论文自动构建，关键修正由人工确认。

来源: [1](https://arxiv.org/html/2606.24530) [2](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**审核流程**：论文描述论文筛选、数据获取和任务包构建三个阶段，每阶段结束后有独立复核，关键更正由人工确认。

来源: [1](https://arxiv.org/html/2606.24530) (访问 2027-01-01)

**质量控制**：论文要求数据公开、评价可全自动，并设置信息防火墙去掉原文方法。Harbor 说明写明单独的校验器读取最终最佳分数并运行有效性裁判。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (访问 2027-01-01)

**去污染**：论文写明信息防火墙从任务包中移除来源方法。榜单页写明关闭网页搜索与网页抓取。抽查的两个任务包未见 harbor-canary 字符串。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) [3](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) [4](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s42256-022-00447-x.tar.gz) (访问 2027-01-01)

## 数据形式

**题量**：Hugging Face 页面写明 90 行，manifest.jsonl 有 90 条，任务压缩包对应 90 个不同题号。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**题型**：容器中的科学机器学习任务。智能体阅读任务说明和数据，在工作区生成解答，可多次向评价服务提交，最终由独立校验器给出奖励。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (访问 2027-01-01)

**模态**：因来源论文而异，清单中的题目覆盖组学表格、序列、图像、结构和分子等科学机器学习输入。数据卡将语言标为英文。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**语言**：英文

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**难度**：榜单页写明参考设置为每题 4 小时解题预算。Harbor 说明写明 cpu、gpu_low 与 gpu_high 三类算力，gpu_low 需要一张 RTX 3090 或 RTX 4090，gpu_high 需要一张 A800 或 A100。

来源: [1](https://frontisai.github.io/NatureBench/) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) (访问 2027-01-01)

**公开与隐藏划分**：90 道 Harbor 任务包可从该数据集直接下载。抽查压缩包中，评价用真值位于 environment/sidecar/evaluation/ground_truth/，测试输入对智能体可见。原始 NatureBench 数据包另在 FrontisAI/NatureBench。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) (访问 2027-01-01)

## 评测方法

**指标**：主指标是相对已发表最优结果的归一化差距 g。Surpass-SOTA 统计有效任务中 g>0.1 的比例，Match-SOTA 统计 g>=0 的比例。有效性裁判用于发现伪造输出和利用反馈等捷径。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**评分方式**：Harbor 说明写明，有效得分运行的奖励等于最佳综合改进；无分数或裁判判定无效时奖励为 -1。榜单按 Surpass-SOTA、再按 Match-SOTA 排序。

来源: [1](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**提示设置**：论文与榜单页写明关闭网页搜索。Harbor 参考运行默认解题时限 14,400 秒，且不计入评价服务耗时；task.toml 中的智能体时限为 43,200 秒，用作含评价在内的墙钟上限。

来源: [1](https://arxiv.org/abs/2606.24530) [2](https://frontisai.github.io/NatureBench/) [3](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [4](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) (访问 2027-01-01)

**官方评测脚本**：该数据集分发已渲染的 Harbor 任务包。抽查 s41467-025-63412-3 与 s42256-022-00447-x，均含 task.toml（schema_version 1.4）、instruction.md、environment/Dockerfile 和 tests/，没有 solution/ 目录，抽查文件未见 harbor-canary。官方下载脚本、适配器和运行配置在 GitHub 仓库的 harbor/ 目录。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s41467-025-63412-3.tar.gz) [3](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/resolve/main/task_archives/s42256-022-00447-x.tar.gz) [4](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [5](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor/raw/main/dataset.toml) (访问 2027-01-01)

**可比性说明**：论文摘要中的最强结果与当前榜单页头条数字不是同一快照：论文 HTML 写 Claude Opus 4.7 在 17.8% 的任务上超过已发表最优，榜单页写最佳 Surpass-SOTA 为 23.3%。比较时需固定参考设置、算力和是否关闭检索。

来源: [1](https://arxiv.org/html/2606.24530) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

## 最新情况

**核验日期**：2027-01-01

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://arxiv.org/abs/2606.24530) [3](https://github.com/FrontisAI/NatureBench) (访问 2027-01-01)

**最新数据版本**：Hugging Face 最近修改记录为 2026-11-24，提交哈希 f942d6baa044c33988d1a3e968bf9d7cabeaa5b8。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**论文修订**：arXiv 记录 v1 提交于 2026-06-23，v2 修订于 2026-07-06。

来源: [1](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**饱和情况**：榜单页写明最佳 Surpass-SOTA 为 23.3%，最佳 Match-SOTA 为 57.8%。发布方未宣布饱和。

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**污染与争议**：本次打开的榜单页写出了头条比例，但主表行在抓取结果中为空，因此不把未读到的逐模型分数写入档案。

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**衍生基准**：该数据集是 NatureBench 的 Harbor 预构建分发，原始数据包为 https://huggingface.co/datasets/FrontisAI/NatureBench。

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

## 榜单快照

**快照日期**：2027-01-01

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**官方榜**：https://frontisai.github.io/NatureBench/

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**第三方榜**：未公开

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**结果快照**：[{"rank": null, "model": "leaderboard headline", "score": 23.3, "unit": "%", "metric": "best Surpass-SOTA", "track": "full 90-task track", "harness": "reference setup", "source_url": "https://frontisai.github.io/NatureBench/", "accessed": "2027-01-01", "result_type": "leaderboard headline"}, {"rank": null, "model": "leaderboard headline", "score": 57.8, "unit": "%", "metric": "best Match-SOTA", "track": "full 90-task track", "harness": "reference setup", "source_url": "https://frontisai.github.io/NatureBench/", "accessed": "2027-01-01", "result_type": "leaderboard headline"}]

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**覆盖说明**：只记录榜单页写出的最佳 Surpass-SOTA 与 Match-SOTA。主表逐模型分数在本次抓取中未显示，故不补录。

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

## 联系方式

**公开邮箱**：论文通讯作者邮箱为 zhangkaiyan@frontis.cn。

来源: [1](https://arxiv.org/html/2606.24530) (访问 2027-01-01)

**代码讨论**：https://github.com/FrontisAI/NatureBench/issues

来源: [1](https://github.com/FrontisAI/NatureBench) (访问 2027-01-01)

**官方社交账号**：待核实

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

**隐私政策**：待核实

来源: [1](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2606.24530

来源: [1](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2606.24530) (访问 2027-01-01)

**文件夹**：未公开

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) (访问 2027-01-01)

**其他文件**：[{"title": "NatureBench-Harbor dataset", "url": "https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor"}, {"title": "NatureBench Harbor guide", "url": "https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md"}, {"title": "NatureBench leaderboard", "url": "https://frontisai.github.io/NatureBench/"}, {"title": "Original NatureBench packages", "url": "https://huggingface.co/datasets/FrontisAI/NatureBench"}]

来源: [1](https://huggingface.co/datasets/FrontisAI/NatureBench-Harbor) [2](https://github.com/FrontisAI/NatureBench/blob/main/harbor/README.md) [3](https://frontisai.github.io/NatureBench/) (访问 2027-01-01)

## 变更记录

2027-01-01：初次收录。
