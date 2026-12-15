# AI4Sci-Bench

由科研人员按其自身研究构建的100项端到端分析任务，覆盖生命科学、化学与材料、临床与人群健康、物理、数学与神经科学。七个前沿模型中最好的单次通过率为24.3%，有31项任务无人通过。

## 基本信息

**简称**：AI4Sci-Bench

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**全称**：AI4Sci-Bench：面向人工智能智能体的端到端科学分析任务基准

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**基准版本**：arXiv:2612.13502v1

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**论文版本**：arXiv:2612.13502v1（2026-12-08）

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**发布日期**：2026-12-08

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**主板块**：综合科学

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**领域标签**：端到端科学分析；可核验实验结果；多智能体科学工作流

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**许可证**：论文在 arXiv 采用 CC BY-NC-SA 4.0 许可

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**论文或技术报告**：https://arxiv.org/abs/2612.13502

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**官方代码**：https://github.com/scaleapi/ai4sci-benchmark-public

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-11)

**数据地址**：https://huggingface.co/datasets/ScaleAI/AI4SCI-bench

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-11)

**官方主页**：https://github.com/scaleapi/ai4sci-benchmark-public

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-11)

**论文题名**：AI4Sci-Bench: End-To-End Science Tasks for AI Agents

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

## 发起与维护

**发起方**：Scale AI（论文首页单位标注1）；合作者来自多所大学、研究所与国家实验室

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**协作机构**：任务由超过10所大学、研究所与国家实验室的科学家和课题负责人构建。项目页面展示了哈佛大学、麻省总医院、橡树岭国家实验室、杜克大学、佐治亚理工学院、多伦多大学、波士顿大学、乔治敦大学、石溪大学与罗格斯大学的标识，并将哈佛公共卫生学院与哈佛工程与应用科学学院列为任务来源。

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) (访问 2026-12-15)

**作者**：论文首页列出大规模合作者名单。同等贡献标注包括 Guangze Luo 与 Weijun Luo；通讯标注还包括 Mohamed Elfeki。完整名单以 PDF 首页为准

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**当前维护方**：维护方为 Scale Labs 与 Scale AI。项目页面标注的维护方为 Scale Inc.，版权归其所有。Hugging Face 数据卡写明数据集由 Scale AI 维护。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science) (访问 2026-12-15)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

## 设计目标

**要测的能力**：智能体在时限内自行选择方法，处理课题组提供的原始仪器文件、公开数据或模拟器以及领域软件，并由核验器重跑代码、对照密封参考

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**现有基准的缺口**：论文针对可与真值核对的计算科学研究，衡量从原始数据到正确科学结果的决策链，而不是孤立的软件调用是否成功

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

## 构建方式

**题目来源**：任务由超过10所大学、研究所与国家实验室的科学家和课题负责人按其自身研究中的分析工作构建

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**出题人背景**：出题方为贡献任务的科研组；论文首页单位1为 Scale AI

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**审核流程**：投稿者提交一份简短提案，内容包括任务（问题及其起始数据或模拟器）、常用开源工具，以及区分正确与错误答案的核对方式。项目页称两周内答复，入选的提案与投稿者共同建成完整题目。题目平均经过7.1轮迭代，其中3.4轮为重大或小幅修订。

来源: [1](https://labs.scale.com/ai4science/contribute) [2](https://labs.scale.com/ai4science/tasks) (访问 2026-12-15)

**质量控制**：参考解需通过真实验证器运行，并与 tasks/manifest.json 中的 oracle_reward 对照。部分题目的参考解得分低于1.0，清单中的 oracle_note 说明了原因。验证器评分前先核对哈希清单。项目页称，每个智能体结果都与贡献专家认可的答案核对，该答案保密，仅用于评分。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/contribute) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**去污染**：任务说明、task.toml、多数文档与多数代码中嵌有金丝雀字符串“SCIAGENT-BENCHMARK-DO-NOT-TRAIN GUID d8ec8e24-034f-4b1a-9c5f-55d52f1e7047”，数据文件（CSV、JSON、二进制）中没有，因此过滤时还需按仓库与数据集路径排除。封闭文件（参考答案、留出数据、答案键）不放在 GitHub 上，使浏览网页的智能体无法找到答案。Hugging Face 封闭数据集需用机构邮箱申请，使用者须承诺不用于训练、不再分发封闭文件，也不放在被评测智能体可访问的位置。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

## 数据形式

**题量**：100项端到端分析任务

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**题型**：端到端科学分析：给定输入、领域软件与时限，由核验器对照密封参考检查结果

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**模态**：原始仪器文件、公开数据或模拟器，以及领域软件

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**语言**：未公开

来源: [1](https://labs.scale.com/ai4science/tasks) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://github.com/scaleapi/ai4sci-benchmark-public) (访问 2026-12-15)

**难度**：题目分三档：T1 答案已知，要求恢复隐藏参数或预测留存的测量值；T2 为真实数据上的专家工作流，要求在不给方法的情况下从原始文件复现专家结果；T3 为开放问题，要求找出未发表的结果，以封闭参考或冻结基线评判，通过率为零也属有效。GitHub 公开的33项中 T1、T2、T3 分别为7、13、13项；项目页100项的任务列表逐条统计为 T1 20 项、T2 41 项、T3 39 项。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/tasks) (访问 2026-12-15)

**公开与隐藏划分**：GitHub 公开仓库包含33项题目，内容有任务说明、Harbor 配置、运行环境、验证器入口，以及不泄露答案的评分代码。Hugging Face 门控数据集保存封闭部分，包括封闭参考、留出数据、答案键、solution 目录和多数哈希清单；其中21项题目的评分代码会泄露答案，也放在封闭部分。数据卡未列出划分并称将很快发布更多题目，项目页称部分题目使用留出或未见过的回放数据。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science/tasks) (访问 2026-12-15)

## 评测方法

**指标**：报告指标为 pass@1、pass@3 与 pass^3。pass@1 是单次尝试的平均通过率，可分总体与各档统计；pass@3 是至少一次通过的题目占比；pass^3 是三次尝试全部通过的题目占比。GitHub 说明还记录每次尝试的成本、输出 token 数与智能体用时。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://labs.scale.com/ai4science) (访问 2026-12-15)

**评分方式**：一次尝试通过的条件是验证器给出的奖励为1.0。验证器把智能体提交的文件与封闭参考对照，多数验证器先核对哈希清单。公开的33项中有一道多阶段题目，按阶段评分，阶段之间把材料返还给智能体。T3 题目的阶段节点通过重新运行智能体代码进行核查。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science/tasks) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**提示设置**：智能体获得课题组提供的原始输入、领域软件与时限，自行选择方法。项目页称每次尝试时长为1.5到8小时，但其任务列表中有3项题目时限为1小时，不在该范围内。评测通过 Harbor 框架运行，智能体可为 claude-code 或 codex 等，推理强度通过参数设置，每个模型与每档强度各运行三次。每题在 task.toml 中设置资源、超时与网络策略，多数为4核与不超过16 GB 内存，个别题目需16核与最多56 GB 内存；智能体只能访问白名单中的主机。

来源: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/tasks) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**官方评测脚本**：官方评测基于 Harbor 框架。GitHub 仓库提供 tools/fetch_inputs.py 用于获取第三方输入，tools/prepare-gated 用于重建封闭文件，tools/harbor_patches 为多阶段题目所需的 Harbor 补丁。每题附带验证器入口，参考解可用 Harbor 的 oracle 模式运行以作检查。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**可比性说明**：数据卡称有7项题目依赖未托管的第三方输入，需用脚本获取或重建。题目 ukb-aou-sdoh-harmonization 需用户从自己的源页面副本构建页面文本索引，prs-disclosure-overlap 的两个留出上下文于2026-12-05由公开来源重建。数据卡于2026-12-14新增 GPT-6.3 Astra 的结果，而项目页结果表打开时的首行仍为 GPT-6.2 Astra (Max)，pass@1 为24.3%。

来源: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://labs.scale.com/ai4science) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) (访问 2026-12-15)

**最新数据版本**：arXiv:2612.13502v1

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**论文修订**：v1：2026-12-08 的 arXiv 版本

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**饱和情况**：未饱和：最好单次通过率24.3%，且31项任务无人通过

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**污染与争议**：数据卡记录了2026-12-08的更新，补充金丝雀行、更新哈希清单并修正准备步骤，此前恢复封闭文件的用户应重新运行下载命令。论文记述，团队在复现一个智能体给出的较低能量结果后，替换了铀氮化物的参考磁基态。已打开的页面未报告数据污染事件。

来源: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://arxiv.org/abs/2612.13502) [3](https://labs.scale.com/papers/ai4sci) (访问 2026-12-15)

**衍生基准**：Hugging Face 数据卡写明，除 GitHub 仓库与 Hugging Face Space 外没有列出衍生数据集。

来源: [1](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [2](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-12-11

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**官方榜**：项目主页的 Results 部分有官方结果表，网址为 https://labs.scale.com/ai4science#results，页面没有单独的榜单链接。数据卡称榜单与任务列表位于 Hugging Face Space https://huggingface.co/spaces/ScaleAI/AI4SCI-bench ，但打开该 Space 时未见榜单内容。

来源: [1](https://labs.scale.com/ai4science) [2](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [3](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/ai4science) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) [4](https://huggingface.co/spaces/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**结果快照**：七个前沿模型中，最好者单次尝试通过率为24.3%；31项任务没有任何模型通过。论文还记述两例智能体给出贡献专家原先没有的结果，其中一例在复核后替换了参考答案

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**覆盖说明**：分数来自论文对七个前沿模型单次尝试的汇总，不是独立第三方复测榜

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://labs.scale.com/ai4science) [3](https://labs.scale.com/ai4science/contribute) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**代码讨论**：https://github.com/scaleapi/ai4sci-benchmark-public/issues

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) [3](https://github.com/scaleapi/ai4sci-benchmark-public) [4](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-11)

**官方社交账号**：未公开

来源: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/contribute) [3](https://huggingface.co/datasets/ScaleAI/AI4SCI-bench) (访问 2026-12-15)

**隐私政策**：项目页脚部链接的是 Scale 公司的隐私政策页面，网址为 https://scale.com/legal/privacy ，已打开的页面未另给基准专属的隐私政策。

来源: [1](https://labs.scale.com/ai4science) [2](https://labs.scale.com/ai4science/contribute) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2612.13502

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**文件校验**：88e48207ff9c621a656594f1f7f6ac55b1851a01459493d2a16c156fbd17ebb9

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**文件大小**：627539

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2612.13502) [2](https://arxiv.org/pdf/2612.13502) (访问 2026-12-11)

**其他文件**：GitHub 仓库包含 tasks/manifest.json，记录各题的 oracle_reward 与 oracle_note；tools 目录下有输入获取、封闭文件重建与 Harbor 补丁等脚本。项目页链接了论文 PDF，该文件托管在 static.remotasks.com。

来源: [1](https://github.com/scaleapi/ai4sci-benchmark-public) [2](https://labs.scale.com/papers/ai4sci) [3](https://arxiv.org/pdf/2612.13502) (访问 2026-12-15)

## 变更记录

2026-12-11：初次收录；2026-12-11：补上论文 Data Availability 中的 GitHub 与 Hugging Face 地址；2026-12-15：按官方发布页补全 21 个字段。
