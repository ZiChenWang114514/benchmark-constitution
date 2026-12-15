# OSWorld

真实电脑环境中的多模态智能体任务，跨网页、桌面应用、文件读写和多应用流程。

## 基本信息

**简称**：OSWorld

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**全称**：OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**基准版本**：arXiv:2404.07972 v2，2024-05-30

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**论文版本**：v2，2024-05-30；v1 于 2024-04-11 提交

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**发布日期**：2024-04-11

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**领域标签**：Agent；计算机使用；多模态

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**许可证**：官方代码仓库的 LICENSE 文件为 Apache License 2.0。arXiv 论文页面标注的许可证为 CC BY 4.0。

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://raw.githubusercontent.com/xlang-ai/OSWorld/main/LICENSE) [3](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**论文或技术报告**：https://arxiv.org/abs/2404.07972

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**官方代码**：官方代码仓库为 GitHub 上的 xlang-ai/OSWorld，包含运行环境、评测脚本与智能体接口说明。论文表示代码、环境、基线模型和数据均已公开。

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**数据地址**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**官方主页**：官方主页为 os-world.github.io，该地址会跳转到 osworld-v1.xlang.ai。

来源: [1](https://os-world.github.io/) [2](http://osworld-v1.xlang.ai/) (访问 2026-12-15)

**论文题名**：OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

## 发起与维护

**发起方**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**协作机构**：论文作者单位为香港大学、Salesforce Research、卡内基梅隆大学和滑铁卢大学。OSWorld-Verified 博文感谢 MoonShot AI、Human Data、OpenAI、ByteDance Seed TARS、Anthropic、Simular 和 HKU Data Intelligence Lab 在反馈与修复中的参与。

来源: [1](https://arxiv.org/html/2404.07972) [2](http://osworld-v1.xlang.ai/) [3](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

**作者**：Tianbao Xie、Danyang Zhang、Jixuan Chen、Xiaochuan Li、Siheng Zhao 等 17 人

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**当前维护方**：代码仓库 README 列出两位当前维护者，仅以邮箱形式给出，未写出姓名。

来源: [1](https://github.com/xlang-ai/OSWorld) (访问 2026-12-15)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

## 设计目标

**要测的能力**：在 Ubuntu、Windows、macOS 真实电脑环境中，完成涉及网页与桌面应用、文件读写和多应用流程的开放式任务。

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**现有基准的缺口**：论文指出，既有基准多只提供演示数据而没有可执行环境。它们不执行的评测假定每个任务只有一种解法，会误罚其他正确解法，也错过了交互式学习等关键的智能体开发方法。另有一些可执行环境简化了观察与动作空间，并把任务限制在特定应用或领域内。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

## 构建方式

**题目来源**：题目由作者参考官方指南、视频教程、操作指南网站、问答论坛、在线课程和公开博客收集，并按流行度、帮助性和多样性挑选示例。多应用流程题在网上较难找到，作者便组合已有示例或参考日常场景编写。另有 84 个题目整合自 NL2Bash、Mind2Web、SheetCopilot、PPTC 和 GAIA 等相关数据集。30 个不可行任务反映的是真实用户提出的已弃用或幻觉出的功能。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**出题人背景**：任务由 9 位作者创建，他们均为计算机科学专业的学生。工作历时 3 个多月，共投入约 1800 人时，其中单应用任务 650 人时，工作流任务 750 人时，交叉核对 400 人时。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**审核流程**：每个任务由另外两位作者从可行性、歧义性以及与原始来源的一致性三方面交叉核查。每个示例还由两位未参与标注该示例的作者充当智能体尝试完成，并据此向标注者反馈质量问题。评测脚本先由标注者用自设用例测试，再由不同人员分三轮审查和迭代。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**质量控制**：论文报告，作者在人类与基线实验期间投入超过 400 人时，进行了四轮检查，并修正有问题的示例。论文还指出，进一步的红队测试可能减少假阳性与假阴性，此项留给未来工作。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**去污染**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

## 数据形式

**题量**：369 个电脑任务

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**题型**：按应用范围划分，单应用任务 268 个（72.6%），多应用工作流任务 101 个（27.4%）。类别包括 Office（LibreOffice Calc、Impress、Writer）、Daily（Chrome、VLC、Thunderbird）、Professional（VS Code、GIMP）、OS 与 Workflow。另有 30 个不可行任务（8.1%）。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**模态**：观察输入为屏幕截图，原始分辨率 1920×1080，并包含 XML 格式的无障碍树（Ubuntu 经 ATSPI 获取，Windows 经 PyWinAuto 获取）。动作为基于 pyautogui 的鼠标与键盘代码，另有 WAIT、FAIL、DONE 三种特殊动作。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**语言**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**难度**：难度按人类完成时间划分：简单（0 到 60 秒）、中等（60 到 180 秒）、困难（180 秒以上），三组的人类完成率分别为 84.91%、81.08% 和 49.57%。OSWorld 任务的人类完成时间中位数为 111.94 秒，WebArena 为 35.38 秒。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**公开与隐藏划分**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

## 评测方法

**指标**：主要指标为任务成功率。任务最终状态完全满足目标时记 1 分，部分满足时记大于 0 且小于 1 的小数；不可行任务若被正确判定为失败，同样记 1 分；其余记 0 分。评分依赖 134 个唯一的执行式评测函数，取值函数提取文件、Cookie 或无障碍树内容等状态，评估函数将其与预期比较。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**评分方式**：每个任务带基于执行的评测脚本

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**提示设置**：论文在大语言模型与视觉语言模型上实现四种输入设置：仅无障碍树、仅截图、截图加无障碍树，以及 Set-of-Marks。基线智能体以聊天模式提供最近 3 轮的观察与动作，温度为 1.0，top-p 为 0.9，最大步数为 15。

来源: [1](https://arxiv.org/html/2404.07972) (访问 2026-12-15)

**官方评测脚本**：官方脚本包括：quickstart.py 用于快速开始；run.py 为单线程运行，已标注弃用；scripts/python/run_multienv.py 用于并行运行；show_result.py 用于查看结果，结果写入 all_result.json；scripts/python/manual_examine.py 用于人工检查。支持的运行后端有 VMware、VirtualBox、Docker、Modal、Daytona 和 AWS。

来源: [1](https://github.com/xlang-ai/OSWorld) (访问 2026-12-15)

**可比性说明**：官方 README 称，任务数取决于所用的任务列表，并非固定规模。README 还提示，公开的 Ubuntu qcow2 镜像可能带有较旧的虚拟机内服务程序，长时间运行前应先阅读镜像更新通知。部分任务需要 Google 账号的 OAuth 配置，部分需要代理配置。OSWorld-Verified 博文称，其修复多数通过修改评估器完成，只在必要时修改任务描述。

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://raw.githubusercontent.com/xlang-ai/OSWorld/main/LICENSE) [3](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**最新数据版本**：官方博文（2025 年 7 月 28 日）称，OSWorld-Verified 是对 OSWorld 的原地升级，改进了基础设施与任务质量，原有的 VMware、Docker 等部署方式仍可使用。OSWorld 2.0 另有独立的论文（arXiv 2606.29537）与代码仓库（xlang-ai/OSWorld-V2），页面称其包含 108 个长程工作流任务。

来源: [1](https://xlang.ai/blog/osworld-verified) [2](https://osworld-v2.xlang.ai/) (访问 2026-12-15)

**论文修订**：arXiv 上有两个版本：v1 于 2024 年 4 月 11 日提交，v2 于 2024 年 5 月 30 日提交。摘要页未说明两版之间的具体修改。

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**饱和情况**：官方博文报告，在 OSWorld-Verified 上，表现最好的系统 CoACT-1 达到 60.76%，博文称这相当于人类水平的 84.4%。其他结果包括 Agent S2.5 w/ o3 为 56.0%、Claude 4 Sonnet 为 43.9%，人类水平约为 72%。

来源: [1](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

**污染与争议**：OSWorld-Verified 博文称，修复覆盖网站改版、反爬虫拦截、与时间相关的预订类任务、指令含糊以及评测稳健性等问题。

来源: [1](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

**衍生基准**：衍生与相关基准包括：OSWorld-Verified（原地升级版，对应 2025 年 7 月 28 日博文）；OSWorld 2.0（arXiv 2606.29537，代码仓库 xlang-ai/OSWorld-V2）；OSWorld-MCP（osworld-mcp.github.io，面向计算机使用智能体的 MCP 工具调用基准）。

来源: [1](https://xlang.ai/blog/osworld-verified) [2](https://osworld-v2.xlang.ai/) [3](https://github.com/xlang-ai/OSWorld) (访问 2026-12-15)

## 榜单快照

**快照日期**：未公开

来源: [1](http://osworld-v1.xlang.ai/) [2](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

**官方榜**：官方榜单位于项目主页的 Benchmark 部分（锚点 #benchmark），主页跳转到 osworld-v1.xlang.ai。OSWorld-Verified 的结果显示在已验证榜单中，该榜单默认展示。官方网站称，这些结果由团队自行在统一的设置与环境下评测。

来源: [1](http://osworld-v1.xlang.ai/) [2](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**结果快照**：论文报告人类完成率超过 72.36%，最好的模型成功率为 12.24%。

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**覆盖说明**：已验证榜单的结果需经维护方验证。申请者需与维护方约定会议，提交智能体代码与报告，并允许公开智能体实现，之后由维护方在其一侧运行。信任的机构也可改为提供监控数据与轨迹。榜单另链接到 Computer Agent Arena 的分数。

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://xlang.ai/blog/osworld-verified) (访问 2026-12-15)

## 联系方式

**公开邮箱**：官方 README 列出的公共评测联系邮箱为 tianbaoxiexxx@gmail.com 和 yuanmengqi732@gmail.com。

来源: [1](https://github.com/xlang-ai/OSWorld) (访问 2026-12-15)

**代码讨论**：代码仓库设有 Issues 与 Pull requests 页面，仓库页面另有内容举报入口。页面未给出提交 Issue 的具体指引。

来源: [1](https://github.com/xlang-ai/OSWorld) (访问 2026-12-15)

**官方社交账号**：官方社区为 Discord，邀请链接为 https://discord.gg/4Gnw7eTEZR。OSWorld 2.0 页面还链接到 X 平台上 XLangNLP 账号的一条帖子。

来源: [1](https://github.com/xlang-ai/OSWorld) [2](https://osworld-v2.xlang.ai/) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/xlang-ai/OSWorld) [2](http://osworld-v1.xlang.ai/) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2404.07972

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

**其他文件**：待核实

来源: [1](https://arxiv.org/abs/2404.07972) (访问 2026-12-15)

## 变更记录

2026-12-15：初次收录；2026-12-15：按官方发布页补全 29 个字段。
