# MolDiscoveryBench

100 道题重建已发表发现项目中的决策，覆盖六个研发领域；智能体提交后由校验器对照扣留测量，须同时满足全部条件才算通过。共同协议下最强系统通过 31/100。

## 基本信息

**简称**：MolDiscoveryBench

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**全称**：MolDiscoveryBench：语言模型智能体能否根据真实实验数据做出药物发现决策

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**基准版本**：论文与官网均按 100 道分子发现任务报告；公开完整包为其中 10 道已退役题目。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**论文版本**：arXiv:2612.43443v1，提交日期 2026-12-27。

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**发布日期**：2026-12-27

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**领域标签**：药物化学；药物发现；分子发现决策；智能体评测；实验测量

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) (访问 2027-01-01)

**许可证**：arXiv 页面将论文标为 CC BY 4.0。Hugging Face 数据集卡写明公开的十题按 CC BY 4.0 发布；各题所用实验记录另有各自许可，见题目内 SOURCES.md。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**开放程度**：部分公开

来源: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**论文或技术报告**：https://arxiv.org/abs/2612.43443

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**官方代码**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) [4](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**数据地址**：https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench

来源: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**官方主页**：https://scienceintelligence.org/bio

来源: [1](https://scienceintelligence.org/bio) (访问 2027-01-01)

**论文题名**：MolDiscoveryBench: Can AI Agents Make Drug Discovery Decisions from Real Experimental Data?

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

## 发起与维护

**发起方**：Science Intelligence；Embedding Labs

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**协作机构**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**作者**：Robert Wang（Science Intelligence）、Hejia Geng（Embedding Labs）；论文标注两人同等贡献。通讯作者为 Hejia Geng，邮箱 hejia@embedding.studio。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**当前维护方**：Science Intelligence；Embedding Labs

来源: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

## 设计目标

**要测的能力**：测量语言模型智能体能否在同一提交里同时满足提名、数值预测和排序等项目要求。论文写明 100 道题覆盖六个研发领域和五项主要能力；五项能力的正式名称与分项题量在已读正文中未完整列出。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**现有基准的缺口**：论文指出，分子预测基准量化单项性质；决策评测还需要说明团队当时知道什么、还能获得哪些证据，以及同一答案必须同时满足哪些要求。单独看各条标准的成功率，会把“同一题上同时达标”和“不同题上各达标一项”混为一谈。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

## 构建方式

**题目来源**：每题重建已发表发现项目中的一个决策：放出当时可得的证据，扣留其后测量。附录表把题目来源对应到实验记录、读出和划分。影响声明写明题目使用已发表或获许可的实验数据。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**出题人背景**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**审核流程**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**质量控制**：离线校验器对照隐藏参考答案检查提交。全部 100 道题把校验器的 environment_mode 设为 separate：智能体容器停止后，评分在独立镜像中进行，并关闭网络。校验器的参考数据不挂载到智能体环境。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**去污染**：智能体容器的外网访问限制为只允许模型 API 的 CONNECT 代理，以阻止直接查找已发表测量。论文写明隔离不能排除预训练接触；许多扣留测量本身是公开的。按实验日期划分并不能证明模型从未见过答案。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

## 数据形式

**题量**：100 道题。六个领域题量为：抗体治疗 24、小分子 22、多肽治疗 21、蛋白治疗与靶点 14、酶工程 11、抗体偶联药物 8。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**题型**：智能体提交候选名单、排序、逐分子预测，或在预算内请求下一轮测量。通过要求同一提交满足全部门槛。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**模态**：结构化文件；序列；三维结构；分子图

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**语言**：英文

来源: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**难度**：论文写明冻结难度带为 76 题 frontier、19 题 hard、5 题 medium、0 题 easy，依据是发表时冻结门槛下的三次校准运行。重新评分后有 13 道题的导出难度带发生变化，公开标签仍保留作溯源。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**公开与隐藏划分**：官网写明十题完整公开，其余九十题只公开题面，完整数据和校验器保持关闭。Hugging Face 写明这十题已从基准计分中退役，因为答案已在仓库中，不能把这十题上的分数当作 MolDiscoveryBench 成绩。

来源: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

## 评测方法

**指标**：严格通过率：每次尝试仅在全部规定条件同时满足时记为通过。官网另给出以 1000 为中心的 Science Intelligence Index，论文主结果仍是严格通过率。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**评分方式**：通过率对尝试的二元奖励取平均。若智能体已提交通过答案，即使随后超时仍算通过；其余超时与完成但未通过分开。校验器在独立容器中运行。连续分数保留与各门槛的距离，但不改变二元通过判定。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**提示设置**：共同协议下九个系统每题一次尝试，时限为题目声明时限的两倍；声明时限不超过一小时的有 81 道题。九个系统使用相同的每题 CPU 和内存限制，不用 GPU。GPT-6.2 Sol 另按每题三次、原声明时限报告，不与共同协议互换。

来源: [1](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**官方评测脚本**：Hugging Face 公开十题的 tests/ 校验器。官网写明其余九十题的校验器不公开。未找到单独的官方 GitHub 评测仓库。

来源: [1](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [2](https://scienceintelligence.org/bio) [3](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**可比性说明**：GPT-6.2 Sol 使用不同协议，不能与九个单次尝试系统直接比较。公开十题已退役，且不是随机样本。共同协议下每题只有一次尝试，不能据此判断可重复性。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://scienceintelligence.org/bio) (访问 2027-01-01)

## 最新情况

**核验日期**：2027-01-01

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) [3](https://scienceintelligence.org/bio) [4](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**最新数据版本**：论文 v1 对应 100 题。公开数据为 Hugging Face 上十题完整包；其余九十题的完整输入和校验器未发布。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://scienceintelligence.org/bio) (访问 2027-01-01)

**论文修订**：arXiv 仅列出 v1，提交日 2026-12-27。

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**饱和情况**：共同协议下最强系统 GPT-6.3 Astra 通过 31/100。九个系统合计通过 55 道不同题目，其余 45 道全部得零。论文未宣布饱和。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

**污染与争议**：论文写明已发表数据可能省略失败实验，隔离不能排除预训练接触。评测期间有一家提供商替换了端点构建；排行榜上的 DeepSeek V4.1 Flash 行对应构建 deepseek-v4-1-flash-261017。公开十题的答案已发布，因此这些题目不能再用于计分。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**衍生基准**：已读论文、官网和数据集卡未报告衍生基准。

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

## 榜单快照

**快照日期**：2027-01-01（访问论文与官网；实验运行日期另见论文）

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**官方榜**：https://scienceintelligence.org/bio

来源: [1](https://scienceintelligence.org/bio) (访问 2027-01-01)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**结果快照**：[{"rank": 1, "model": "GPT-6.3 Astra", "score": 31, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Codex", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 2, "model": "Muse Wonder", "score": 19, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Muse Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 3, "model": "Claude Sonnet 5.5", "score": 13, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "DeepSeek V4.1 Flash", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "Gemini 4 Carbon", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 4, "model": "Gemini 4 Neon", "score": 12, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 7, "model": "Kimi K3.1 Pro", "score": 11, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 8, "model": "Gemini 4 Hydrogen", "score": 10, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Antigravity CLI", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": 9, "model": "GLM-5.4", "score": 3, "unit": "/100", "metric": "strict pass", "track": "common protocol / 1 attempt / 2x time limit", "harness": "Claude Code", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1"}, {"rank": null, "model": "GPT-6.2 Sol", "score": 53, "unit": "/300", "metric": "strict pass", "track": "separate protocol / 3 attempts / original time limit", "harness": "Codex (mixed)", "source_url": "https://arxiv.org/html/2612.43443", "accessed": "2027-01-01", "result_type": "论文表 B1；通过率 0.177"}]

来源: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

**覆盖说明**：共同协议九个系统各 100 次尝试。GPT-6.2 Sol 为 300 次尝试，通过 53 次，通过率 0.177，单独列出。早期 GPT-6 Astra 在 6 道题上的校准不进入排行榜。官网 Science Intelligence Index 是另一套评分，不替代严格通过率。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://scienceintelligence.org/bio) (访问 2027-01-01)

## 联系方式

**公开邮箱**：论文通讯邮箱为 hejia@embedding.studio。

来源: [1](https://arxiv.org/html/2612.43443) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**代码讨论**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://scienceintelligence.org/bio) [3](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**官方社交账号**：待核实

来源: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

**隐私政策**：待核实

来源: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) (访问 2027-01-01)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.43443

来源: [1](https://arxiv.org/abs/2612.43443) [2](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**文件校验**：18e77c5c389b080d82d7a0f1fe8356329f1ab8a16dfb02323c238e68e2cd645f

来源: [1](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**文件大小**：3006357

来源: [1](https://arxiv.org/pdf/2612.43443) (访问 2027-01-01)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.43443) (访问 2027-01-01)

**其他文件**：[{"title": "MolDiscoveryBench project page", "url": "https://scienceintelligence.org/bio"}, {"title": "MolDiscoveryBench ten public tasks", "url": "https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench"}, {"title": "arXiv HTML", "url": "https://arxiv.org/html/2612.43443"}]

来源: [1](https://scienceintelligence.org/bio) [2](https://huggingface.co/datasets/hhhhhhejia/MolDiscoveryBench) [3](https://arxiv.org/html/2612.43443) (访问 2027-01-01)

## 变更记录

2027-01-01：初次收录。
