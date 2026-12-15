# LabRobotBench

评测智能体能否在机器人湿实验室中诊断故障、恢复中断实验，并在互相竞争的生物时限下安排任务。

## 基本信息

**简称**：LabRobotBench

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**全称**：LabRobotBench V0.1

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**基准版本**：V0.1（研究预览，3个任务）

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**论文版本**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (访问 2026-12-15)

**发布日期**：2026-10-19

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**主板块**：生物与医学

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**领域标签**：湿实验；机器人；实验恢复；任务优先级

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**许可证**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/tasks) [3](https://gamowlabs.com/privacy) (访问 2026-12-15)

**论文或技术报告**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (访问 2026-12-15)

**官方代码**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://github.com/search?q=LabRobotBench&type=repositories) [3](https://github.com/gamow-labs) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://gamowlabs.com/tasks) [2](https://gamowlabs.com/tasks/05_lab_environments/pf400_el406_cellendpoint_001) [3](https://huggingface.co/datasets?search=LabRobotBench) (访问 2026-12-15)

**官方主页**：https://gamowlabs.com/lab-robot-bench-v0-1

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**论文题名**：LabRobotBench V0.1

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 发起与维护

**发起方**：Gamow Labs。作者署名 Ben Reilly 与 Jeff Hsu。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**协作机构**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-12-15)

**作者**：Ben Reilly；Jeff Hsu

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**当前维护方**：Gamow Labs

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**资助方**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) (访问 2026-12-15)

## 设计目标

**要测的能力**：评测前沿模型能否在机器人湿实验室中推理物理空间与复杂生物工作流，诊断故障并恢复、完成中断的实验，并在互相竞争的时限下安排任务。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**现有基准的缺口**：页面指出，机器人遇到错误时实验常停顿等待人工介入；需要能诊断问题并安全恢复工作的智能体，以提高实验通量。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 构建方式

**题目来源**：基于与物理机器人指令接口镜像的硅基仿真，围绕中断实验恢复、冷藏物料时限与测量时限等场景出题。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**出题人背景**：Gamow Labs 团队发布；页面署名 Ben Reilly 与 Jeff Hsu。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**审核流程**：官方基准页称，评分量规是事后选定的，并计入交接时继承的工作。11 月 20 日的 Gemini 复跑使用 Antigravity CLI 与 Gemini 开发者 API 运行，其中 9 条评分与独立回放结果一致。页面未描述其他正式的审阅流程。

来源: [1](https://gamowlabs.com/benchmarks) (访问 2026-12-15)

**质量控制**：官方基准页展示完整审阅的配置与记分卡；LabRobotBench 标注研究预览 V0.1，含3个任务。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**去污染**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-12-15)

## 数据形式

**题量**：V0.1 含3个任务；基准页显示3个完整配置。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**题型**：智能体通过仿真机器人接口操作实验室设备，完成中断实验的后续步骤并满足时限与样品处理约束。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**模态**：机器人状态、托盘与样品位置、化学处理步骤、测量仪器与冷藏时限等仿真观测。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**语言**：页面为英文。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**难度**：持有子集平均分最高约46.7%，显示当前模型在恢复与时限管理上仍有明显差距。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**公开与隐藏划分**：页面报告持有子集结果；公开任务入口见 gamowlabs.com/tasks，完整数据需授权。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 评测方法

**指标**：平均任务得分，即所需物理工作流的恢复比例。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**评分方式**：按任务量规统计通过的工作流标准占比，再对任务取平均。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**提示设置**：公开结果比较 GPT 6.1 Sol（Codex）、Opus 5.5（Claude Code）与 Gemini 4 Argon（Gemini CLI）。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**官方评测脚本**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://github.com/search?q=LabRobotBench&type=repositories) [3](https://github.com/gamow-labs) (访问 2026-12-15)

**可比性说明**：分数为 Gamow Labs 自报的研究预览结果，不是第三方独立复测；配置与任务集以官方页面为准。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (访问 2026-12-15)

**最新数据版本**：V0.1；基准页最新记分卡标注 2026-10-29。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**论文修订**：官方未公开论文修订记录。官方博客另有一篇 2026 年 10 月 30 日发布的 LabRobotBench V0.2 文章，页面未说明它与 V0.1 的关系。

来源: [1](https://gamowlabs.com/blog) [2](https://gamowlabs.com/lab-robot-bench-v0-2) (访问 2026-12-15)

**饱和情况**：未饱和。持有子集平均分：GPT 6.1 Sol 46.7%，Opus 5.5 23.0%，Gemini 4 Argon 20.9%。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**污染与争议**：官方页面未报告数据污染。页面注明评分量规是事后选定的，并计入交接时继承的工作，且 Gemini 4 Hydrogen 在剂量反应任务的 40 分钟运行时限处只获得部分分数。官方记分卡（2026 年 11 月 21 日）中 Gemini 4 Argon 为 12.3%，与首页 10 月 19 日报告的 20.9% 不一致。页面称六个模型在三个严格任务上均为 0/3 通过，而记分卡列出七个配置。

来源: [1](https://gamowlabs.com/benchmarks) [2](https://gamowlabs.com/lab-robot-bench-v0-1) (访问 2026-12-15)

**衍生基准**：同属湿实验室智能体评测，可对照本库 AISLE、SLE、BioBasicsBench 与后续 Gamow LabBench：LabRobotBench 侧重机器人操作与中断恢复，AISLE 侧重干湿闭环实验决策。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 榜单快照

**快照日期**：2026-10-19

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**官方榜**：https://gamowlabs.com/lab-robot-bench-v0-1

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**第三方榜**：https://stubbi.ai/rankings/labrobotbench（第三方排名站 Stubbi 收录了 LabRobotBench v0.1 并链接回官方页面，目前未显示任何模型分数）

来源: [1](https://stubbi.ai/rankings/labrobotbench) (访问 2026-12-15)

**结果快照**：持有子集平均分：GPT 6.1 Sol（Codex）46.7%，Claude Opus 5.5（Claude Code）23.0%，Gemini 4 Argon（Gemini CLI）20.9%。基准页同样列出 3/3 任务配置。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**覆盖说明**：结果来自官方博文与基准汇总页；任务级失败案例包括漏做化学步骤、冷藏超时与测量逾时。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 联系方式

**公开邮箱**：官网首页与隐私政策页给出的联系邮箱为 daniel@gamowlabs.com，首页的合作咨询按钮也指向这一地址。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/privacy) (访问 2026-12-15)

**代码讨论**：未公开

来源: [1](https://github.com/search?q=LabRobotBench&type=repositories) [2](https://github.com/gamow-labs) [3](https://gamowlabs.com/lab-robot-bench-v0-1) (访问 2026-12-15)

**官方社交账号**：官方社交账号为 https://x.com/gamowlabs，是首页上唯一的社交账号链接。

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) (访问 2026-12-15)

**隐私政策**：隐私政策页为 https://gamowlabs.com/privacy，生效日期为 2026 年 10 月 21 日，适用于官网以及联系和招聘邮件，不包括独立的研究或临床服务。政策称官网没有账号注册和患者数据上传表单，不设置 Cookie，不使用浏览器存储标识符、广告追踪器或分析追踪器，也不因 Do Not Track 信号改变行为。网站由 Vercel 托管，Vercel 会接收 IP 地址和浏览器等技术请求信息。隐私问题可发送至 daniel@gamowlabs.com。

来源: [1](https://gamowlabs.com/privacy) (访问 2026-12-15)

## 原始文件

**论文PDF**：未公开

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**文件大小**：待核实

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**文件夹**：待核实

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

**其他文件**：https://gamowlabs.com/lab-robot-bench-v0-1；https://gamowlabs.com/benchmarks

来源: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (访问 2026-11-10)

## 变更记录

2026-11-10：最近复核；2026-12-15：按官方发布页补全 18 个字段。
