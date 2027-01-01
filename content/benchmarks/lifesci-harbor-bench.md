# LifeSci-Harbor-Bench

Hugging Face 上的生命科学开放研究任务集，数据集信息与压缩包均计 503 道题，数据卡同时写有 500 题。任务目录含 instruction.md 与校验脚本，但缺少标准 Harbor 的 task.toml、Dockerfile 和 solution/。

## 基本信息

**简称**：LifeSci-Harbor-Bench

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**全称**：LifeSci-Harbor-Bench：面向智能体生命科学的开放研究任务集

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**基准版本**：数据卡同时出现 500 题与 503 题两种写法。Hugging Face 数据集信息与本次下载的压缩包均计为 503 道题。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**论文版本**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**发布日期**：Hugging Face 数据集创建于 2026-09-06，最近一次修改记录为 2026-09-14。数据卡未另给论文发表日期。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**主板块**：生物与医学

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**领域标签**：生命科学；衰老与健康寿命；智能体评测；干实验研究

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**许可证**：数据卡写明 MIT License。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**开放程度**：部分公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**论文或技术报告**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**官方代码**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**数据地址**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**官方主页**：https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**论文题名**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 发起与维护

**发起方**：Hugging Face 数据集作者账号为 mondaycake。数据卡未列出机构名称。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**协作机构**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**作者**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**当前维护方**：mondaycake

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**资助方**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 设计目标

**要测的能力**：评测编码智能体在真实、可计算核验的生命科学干实验研究上的长程开放研究能力，重点是衰老、长寿与健康寿命。数据卡写明评分看研究质量、方法严谨性和可复现性，而不是某一个数字是否正确。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**现有基准的缺口**：数据卡称，现有科学智能体基准要么在真实数据上只问一次分析且真值模糊，要么用已知答案的合成数据从而容易被刷分。该数据集改为在真实数据上做开放研究，并由校验器给过程质量打分。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 构建方式

**题目来源**：数据卡写明每道题来自真实科学文献、临床试验和公共数据库，并给出 DOI、PMID 与 NCT 编号。本次没有逐题核对这些来源。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**出题人背景**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**审核流程**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**质量控制**：数据卡描述 v4.0 校验器包含确定性检查、量表、主张核验、幻觉检测、认知陷阱和反作弊层，并可选用大语言模型裁判。压缩包内抽查的 verify.py 自称 v4.0 五层反作弊校验器。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**去污染**：数据卡写明每题放入 2 至 3 个标为不要使用的干扰数据集，并称来源均经核对、不使用虚构来源。抽查的 instruction.md 未见 harbor-canary 字符串。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

## 数据形式

**题量**：Hugging Face 数据集信息写明 train 划分为 503 条。下载的压缩包中有 503 个 instruction.md，分布在 30 个领域目录。数据卡正文多处写 500 题，关键数字表写 503，引用段又写 500。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**题型**：开放式干实验研究任务。智能体阅读 instruction.md，按数据说明获取数据，提交研究产物，再由 tests/verify.py 评分。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**模态**：任务说明为文本，并指向文献、临床试验登记和公共数据库。具体组学或结构数据因题而异，数据卡未给出统一模态清单。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**语言**：抽查的任务说明和数据卡为英文。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**难度**：数据卡写明平均估计工作量为 140 小时，v4.0 范围为 100 至 200 小时。抽查题目给出高级或专家难度档，以及估计工具调用次数。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**公开与隐藏划分**：503 道题的说明、参考流程骨架和校验脚本随压缩包公开。数据卡称 v3.0 起每题有 4 个不公开的校验不变量。压缩包内任务目录提供的是 environment/DATA_SOURCES.md，而不是随包附带的完整原始数据。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

## 评测方法

**指标**：数据卡给出 0 到 1 的 reward，以及分层分数。关键失败规则包括交付不完整、无可执行代码或检出幻觉时总分上限为 0.3。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**评分方式**：数据卡列出确定性检查 30%、细粒度量表 25%、主张核验 15%、幻觉检测 15%、认知陷阱 10%、迭代 5%，大语言模型裁判在有接口密钥时参与混合。反作弊层可把奖励清零或压低。无密钥时只做确定性评分。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**提示设置**：数据卡给出的智能体示例允许最多 1.5 万步工具调用。工作沙箱时限写为 80 至 200 小时，校验沙箱 30 分钟且关闭网络。这些是数据卡中的运行说明，不是已发表的模型榜单设置。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**官方评测脚本**：数据卡把任务结构称为 Harbor 格式，并给出 verify.py 与 E2B 兼容运行脚本。本次下载的压缩包中，503 道题均有 instruction.md、environment/DATA_SOURCES.md、reference/pipeline.py 和 tests/ 下的校验文件，但没有 task.toml、environment/Dockerfile、solution/ 目录，抽查文件也没有 harbor-canary 字符串。因此不能把它记为已核验的标准 Harbor 任务包，schema 版本未写明。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**可比性说明**：数据卡内部题量、领域数和校验层数写法不一致：有的段落写 500 题、29 个领域、6 层加 5 层，关键数字表写 503 题、30 个领域。在出现正式模型榜单之前，不宜把该数据集的自述分数与其他基准比较。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

## 最新情况

**核验日期**：2027-01-01

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**最新数据版本**：Hugging Face 记录的最近修改时间为 2026-09-14，提交哈希 47c52f6fa8501277616c75bd22337f409d23ec0c。数据卡自称 v4.0。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**论文修订**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**饱和情况**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**污染与争议**：数据卡在题量、领域数和版本叙述上互相矛盾。任务包缺少标准 Harbor 配置文件。数据卡引用的若干 arXiv 编号未在本次作为独立论文页打开。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) [2](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**衍生基准**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 榜单快照

**快照日期**：2027-01-01

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**官方榜**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**第三方榜**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**结果快照**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**覆盖说明**：已打开的数据卡和数据集接口没有给出模型评测分数或官方榜单。

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 联系方式

**公开邮箱**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**代码讨论**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**官方社交账号**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**隐私政策**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 原始文件

**论文PDF**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**文件校验**：待核实

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench/resolve/main/lifesci-harbor-bench.tar.gz) (访问 2027-01-01)

**文件大小**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**文件夹**：未公开

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

**其他文件**：[{"title": "LifeSci-Harbor-Bench dataset card", "url": "https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench"}, {"title": "Hugging Face dataset API", "url": "https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench"}]

来源: [1](https://huggingface.co/datasets/mondaycake/lifesci-harbor-bench) (访问 2027-01-01)

## 变更记录

2027-01-01：初次收录。
