# ARE-bench

科研智能体基准：75 项取自真实研究者会话、配有重放工作区的任务，覆盖七个研究阶段，以 1,173 个二值检查项评分。论文报告最强的 GPT-6.1-Sol 只有 66.2% 的任务全部检查项通过。

## 基本信息

**简称**：ARE-bench

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**全称**：ARE-bench：在真实研究者会话与工作区中评测智能体科研能力

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**基准版本**：arXiv:2611.14364v1；75 项任务、1,173 个检查项

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**论文版本**：arXiv:2611.14364v1（2026-11-10首次提交）

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**发布日期**：2026-11-10

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**领域标签**：科研智能体；有状态工作区；检查清单评分；长程任务

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可。数据与代码许可以官方仓库为准。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**论文或技术报告**：https://arxiv.org/abs/2611.14364

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) [3](https://arebench.com) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com/#/tasks) [3](https://arebench.com) (访问 2026-12-15)

**官方主页**：https://arebench.com

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**论文题名**：ARE-bench: Benchmarking Agents' Research Ability in Real-World Researcher Sessions and Workspaces

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

## 发起与维护

**发起方**：上海人工智能实验室

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**协作机构**：复旦大学、华东师范大学、上海交通大学、中国人民大学、北京大学

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**作者**：Jiahang Lin、Wanying Ren、Wanghan Xu、Huayu Sha、Yang Shu、Zhonghang Lu、Chengjun Pan、Yi Dong、Shichun Liu、Yuyang Hu、Shihan Dou、Honglin Guo、Huijie Lv、Pujun Zheng、Zhe Sun、Yuankai Ying、Yiding Wang、Jiahao Chen、Zhixiong Yang、Dingbo Yuan、Yicheng Zou、Zhecan Wang、Guoxiu He、Xiaoyu Xing、Qi Zhang、Tao Gui、Xuanjing Huang（共27位作者）

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arebench.com) (访问 2026-12-15)

**资助方**：待核实

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

## 设计目标

**要测的能力**：评估科研智能体能否在进行中的项目里推进一步工作，同时遵守会话中先前的决定，并正确处理工作区中未完成的文件、过时版本与失败尝试。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**现有基准的缺口**：论文指出，许多科研智能体基准强调独立任务和相对自足的流程，工作区干净或经整理；而研究者实际让智能体完成进行中项目的一步，请求依赖先前决定，工作区状态复杂，高分不一定转化为可靠交付。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

## 构建方式

**题目来源**：任务取自真实研究者会话，并配有重放到请求时刻的项目内工作区。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**出题人背景**：论文称任务取自招募研究者自己的会话与项目工作区。论文没有给出被招募研究者的人数、学科、身份或职称、所属机构。论文把流程分为三种角色：整理者挑选研究者会话，构建者把请求编译成可见指令、重放工作区并生成检查清单，验证者测试任务。论文没有说明这些角色由人还是自动系统承担，但称评分细则的撰写仍是人工判断过程，人工审核时由任务作者逐条检查未通过的项。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) (访问 2026-12-15)

**审核流程**：三阶段流水线：整理者规范化原始会话、对照完整交互核实需求并按需求分类标注；构建者把目标请求与仍有效的历史编译成可见指令、重放工作区，并把隐藏评分细则编译成二值检查清单；验证者校准裁判、核验任务包、运行智能体，并逐项送人工审核，不合格任务退回构建者。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**质量控制**：要求空交付得分接近零，看似完整但含虚假内容的伪造交付得分应明显低于实际运行；每条标签都引用原话证据，并最终逐条核对引文。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**去污染**：评分细则与含原话、来源轮次、路径映射、重放日志及匿名化决策的溯源包构成隐藏评测集。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

## 数据形式

**题量**：75 项任务，覆盖七个研究阶段（调研、设计、数据与环境、代码、执行、分析、写作）、33 项需求与 150 项子需求，共 1,173 个二值检查项（平均每项任务 15.6 个）

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**题型**：在真实工作区中多步交互完成研究请求

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**模态**：文本、代码与文件

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**语言**：待核实

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**难度**：整理规则 S2 要求入选任务为中等或高难度。按阶段看，设计与执行两个阶段在所有模型中都属最难之列。论文给出各阶段的实例成功率（表 9）和各阶段最优与最差模型之间的差距（表 10）。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) (访问 2026-12-15)

**公开与隐藏划分**：论文没有描述公开与隐藏的划分，也没有给出两部分各自的题数。论文称评分细则与溯源包构成隐藏评测集，溯源包设有访问控制，不包含在智能体输入中。论文还称只发布复现每项任务所需的工作区文件，但没有说明 75 项任务中哪些会公开。

来源: [1](https://arxiv.org/html/2611.14364v1) (访问 2026-12-15)

## 评测方法

**指标**：实例成功率（全部检查项通过的任务比例）；检查项成功率（给部分分）

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**评分方式**：每项任务三次运行取平均；可验证的检查项逐项判为通过或不通过，未触发的条件项不计。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**提示设置**：智能体框架：GPT-6.1-Sol 使用 Codex，其余模型使用 Claude Code。GPU 与研究批次使用的框架版本为 Codex 0.118.0 或 Claude Code 2.1.283，CPU 批次未给出版本号。CPU 任务在 E2B 沙箱或 Docker 中运行，GPU 任务在 Docker 中运行。时间上限为 CPU 任务 30 分钟到 6 小时，GPU 任务 2、3、4、6 或 48 小时；到时仍未结束的运行，按届时已交付的产物评分。每个模型对每项任务运行三次。正文未给出系统提示词、最大轮数、采样温度和推理设置。

来源: [1](https://arxiv.org/html/2611.14364v1) (访问 2026-12-15)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (访问 2026-12-15)

**可比性说明**：论文指出，GPT-6.1-Sol 使用 Codex 框架，其余模型使用 Claude Code，因此跨模型的差异同时反映模型与框架。论文还指出，源会话可能偏向某些项目、工具或研究者群体，分数应理解为对已发布任务分布的证据，而不是对科研能力的通用度量。回放可能丢失上下文，匿名化可能去掉线索，检查项评估器可能漏掉证据或高估看似合理的说法。裁判为 GLM-5.3，另用 deepseek-v4.1-flash-1017 和 qwen3.8-flash 两个裁判做敏感性分析。

来源: [1](https://arxiv.org/html/2611.14364v1) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/html/2611.14364v1) [3](https://arebench.com) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arebench.com) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-10 17:21:31 UTC。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**饱和情况**：未饱和：最强模型实例成功率 66.2%；设计与执行阶段对所有模型都属最难之列。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**污染与争议**：论文发现，检查项成功率在各模型之间只相差 13.1 个百分点，而实例成功率相差 40.4 个百分点，说明模型多能满足大部分检查项但难以全部满足；阶段排名与总体排名不一致。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-16

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**官方榜**：官方榜位于项目主页的排行榜页面：https://arebench.com/#/leaderboard

来源: [1](https://arebench.com) [2](https://arebench.com/#/leaderboard) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arebench.com/#/leaderboard) [2](https://arxiv.org/abs/2611.14364) (访问 2026-12-15)

**结果快照**：论文作者自测七个前沿模型，每任务三次运行。GPT-6.1-Sol 实例成功率 66.2%，Claude Opus 5.5 为 56.9%，其余五个模型低于 40%，Qwen3.8-27B 仅 25.8%。

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**覆盖说明**：论文报告的成绩是作者自测的结果，覆盖七个前沿模型，每项任务运行三次。论文表 3 列出各模型的归档标识，例如 gpt-6.1-sol、claude-opus-5-5 和 kimi-k3。主页写明，测试其他模型需要联系官方邮箱。

来源: [1](https://arxiv.org/html/2611.14364v1) [2](https://arebench.com) (访问 2026-12-15)

## 联系方式

**公开邮箱**：官方主页写明的联系邮箱：25213050261@m.fudan.edu.cn

来源: [1](https://arebench.com) (访问 2026-11-19)

**代码讨论**：未公开

来源: [1](https://arebench.com) [2](https://arxiv.org/abs/2611.14364) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arebench.com) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arebench.com) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.14364

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**文件校验**：fb8f375d824ed5d301f0bfce44f2ed96306665d4c865c562c8a635adb27d7f4c

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**文件大小**：1490259

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

**其他文件**：项目主页：https://arebench.com

来源: [1](https://arxiv.org/abs/2611.14364) [2](https://arxiv.org/pdf/2611.14364) [3](https://arebench.com) (访问 2026-11-16)

## 变更记录

2026-11-16：最近复核；2026-11-19：补充公开联系邮箱；2026-12-15：按官方发布页补全 17 个字段。
