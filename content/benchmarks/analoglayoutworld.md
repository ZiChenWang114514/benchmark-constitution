# AnalogLayoutWorld

智能体模拟电路版图设计基准：40 项基于 SKY130 固定网表、经专家审核的任务，在开源电子设计自动化环境中由智能体自主设计与验证，按设计规则、一致性、版图后仿真与工程质量独立评分。论文报告作者内部系统 Novara 最高，GPT-6 Astra 次之。

## 基本信息

**简称**：AnalogLayoutWorld

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**全称**：AnalogLayoutWorld：面向智能体模拟电路版图设计的开放基准

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**基准版本**：arXiv:2611.16991v1；40 项任务

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**论文版本**：arXiv:2611.16991v1（2026-11-12首次提交）

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**发布日期**：2026-11-12

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**领域标签**：集成电路设计；模拟版图；电子设计自动化；编码智能体

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可。数据与代码许可以官方仓库为准。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**论文或技术报告**：https://arxiv.org/abs/2611.16991

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**官方代码**：官方代码仓库为 https://github.com/Nova-Silicon/AnalogLayoutWorld，仓库描述为 AnalogLayoutWorld 的官方实现，主要语言为 Python，许可证为 Apache-2.0。论文本身未给出代码链接。

来源: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://arxiv.org/abs/2611.16991) (访问 2026-12-15)

**数据地址**：论文未给出独立的数据集链接。40 项任务位于仓库的 tasks 目录（https://github.com/Nova-Silicon/AnalogLayoutWorld/tree/main/tasks），每项任务包含电路输入、指令和测试平台文件。在 Hugging Face 上搜索 AnalogLayoutWorld 没有结果。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/tree/main/tasks) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://huggingface.co/datasets?search=AnalogLayoutWorld) [4](https://arxiv.org/abs/2611.16991) (访问 2026-12-15)

**官方主页**：官方主页为 https://nova-silicon.github.io/，即 NovaSilicon 公司网站。其研究栏目中有 AnalogLayoutWorld 条目，写明独立的物理、电气与版图质量评测，并列出 40 项专家审核任务与 13 个通用配置。

来源: [1](https://nova-silicon.github.io/) (访问 2026-12-15)

**论文题名**：AnalogLayoutWorld: An Open Benchmark for Agentic Analog Layout Design

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

## 发起与维护

**发起方**：Nova-Silicon 团队（论文以团队署名）

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**协作机构**：论文未声明协作机构。致谢部分感谢 Analog Design Bench 团队公开电路数据，并感谢上海人工智能实验室与复旦大学的研究人员提供建议，这些是致谢，并非协作关系的声明。

来源: [1](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

**作者**：NovaSilicon Team（共1位作者）

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**当前维护方**：维护方为 NovaSilicon 团队，仓库位于 Nova-Silicon GitHub 组织下。NovaSilicon 公司主页页脚列出的公司名称为上海芯星元智能科技有限公司。仓库 README 中没有维护人员信息。

来源: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [4](https://nova-silicon.github.io/) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://nova-silicon.github.io/) (访问 2026-12-15)

## 设计目标

**要测的能力**：考察编码智能体能否把固定的晶体管级网表变成器件布局与互连，并借助验证反馈迭代改进，完成端到端的模拟电路版图设计。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**现有基准的缺口**：论文指出，集成电路领域的智能体基准多集中于数字设计，从功能验证的寄存器传输级代码生成到负载到版图的流程；模拟版图需要领域知识与几何推理，并依赖反复验证，缺少开放的端到端评测。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

## 构建方式

**题目来源**：电路取自 Analog Design Bench Team（2026）与 Leibl 等人的工作；每项任务包含固定的 SKY130 晶体管级网表、电气指标与可执行的验证流程。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**出题人背景**：模拟电路专家参与任务选择以及任务设计与审核。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**审核流程**：论文称模拟电路专家参与任务选择，并参与网表、规格说明与验证流程的设计与审核。论文未给出参与专家人数、审核协议或一致性度量。

来源: [1](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

**质量控制**：所有电路均通过版图前仿真，作为后续版图生成的电气基准。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

## 数据形式

**题量**：40 项经专家审核的固定网表版图任务

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**题型**：在开源电子设计自动化环境中多步交互完成版图

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**模态**：网表、版图文件、代码与工具输出

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**语言**：任务指令与文档有英文和中文两个版本。电路输入为 SKY130 工艺下的晶体管级 SPICE 网表。提交物为 submission/layout.gds 版图文件，以及 submission/src/ 下的 Python 源代码。论文未说明智能体脚本使用的编程语言，仓库运行步骤要求 Python 3.12 及以上版本。

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) (访问 2026-12-15)

**难度**：论文报告器件数量与任务层面平均分的相关系数 ρs 为 −0.73，并据此称较大的电路对被评测系统更困难。论文还报告，部分系统的相关性更强，ρs 在 −0.82 到 −0.44 之间。摘要称 91.1% 的尝试生成了 GDS 版图，但通过全部验收标准的比例远低于此。

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://arxiv.org/abs/2611.16991) (访问 2026-12-15)

**公开与隐藏划分**：论文与协议文档均未定义公开与隐藏划分，也没有保留任务。协议文档写明，智能体只接收任务的公开环境与指令，验证阶段使用任务自身的输入与可信测试。仓库 README 写明每项任务包含电路输入、指令和测试平台文件。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

## 评测方法

**指标**：设计规则检查、版图与原理图一致性检查、寄生参数提取与版图后仿真，以及几何与工程质量测量，合成为单任务得分；报告 40 项任务平均总分

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**评分方式**：独立评分，指标与工程师共同设计；智能体可用各自框架的原生执行工具自由决定设计与验证流程，环境不提供专用工具或定制接口。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**提示设置**：论文表 1 的配置名后标注了推理强度，例如 DeepSeek V4.1 Flash [max]，仓库文档则写明各 harness 未设置推理强度参数（仅 Kimi Code 另设上下文与能力环境变量）。论文与仓库文档均未公开共享的系统提示或提示模板，任务指令有英文和中文两个版本。每项任务进行三次独立尝试，每次智能体时限为 10800 秒，含生成、调试与自检。论文不提供共享的专用工具或 MCP 接口，智能体使用各自 harness 的原生执行工具。

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/agents.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) (访问 2026-12-15)

**官方评测脚本**：官方仓库 https://github.com/Nova-Silicon/AnalogLayoutWorld 为官方实现，采用 Apache-2.0 许可，提供 alw 命令行工具，其中 alw list 列出全部 40 项任务。运行经由 Harbor 框架进行，结果写入 jobs 目录下的 result.json，评分规则见 docs/protocol.md。NovaSilicon 公司主页仍标注评测代码“即将发布”，与仓库已有的运行说明不一致。论文未单独给出评测脚本链接。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [4](https://nova-silicon.github.io/) (访问 2026-12-15)

**可比性说明**：论文称所有配置面对同一任务集与评分标准，因此对比有意义，但正文未专门讨论 harness 对结果的影响。同一模型在不同 harness 下得分不同，例如 DeepSeek V4.1 Flash [max] 在 Claude Code 下为 0.1974，在 DSH 下为 0.2246。Novara 为作者团队内部系统，仅在作者集群本地部署，不使用外部 API，论文未说明其评测是否独立进行。论文称三小时预算不含评分阶段，评分在智能体终止或超时后进行。

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://github.com/Nova-Silicon) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://arxiv.org/abs/2611.16991) (访问 2026-12-15)

**最新数据版本**：仓库没有发布版本标签，Releases 页面为空。仓库中的配置与数据文件命名为 paper-v1，例如 configs/paper-v1/tasks.json 与 src/analoglayoutworld/data/paper-v1.json。仓库最近更新时间为 2026 年 12 月 1 日。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld) [3](https://github.com/Nova-Silicon) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-12 15:56:13 UTC。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**饱和情况**：未饱和；论文指出在固定预算下，提升取决于推理效率以及把环境反馈转化为已验证改进的能力。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**污染与争议**：最高分来自作者团队内部开发、未公开的智能体系统 Novara，比较时需注意其并非同等条件下的公开模型。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.16991v1) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-16

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**官方榜**：未公开

来源: [1](https://nova-silicon.github.io/) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [3](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

**结果快照**：论文作者自测。作者内部智能体系统 Novara 总分最高（0.8154），其次为 GPT-6 Astra（0.7483）。GPT-6 Astra 在设计规则检查与全部用例的版图后仿真上领先，Novara 在版图与原理图一致性检查及工程质量得分上领先。

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**覆盖说明**：表 1 共 14 行，包括 13 个模型与 harness 组合和作者内部系统 Novara。各行结果为每项任务三次独立试验的平均值，对应 40 项任务。

来源: [1](https://arxiv.org/html/2611.16991v1) (访问 2026-12-15)

## 联系方式

**公开邮箱**：论文所列联系邮箱：xinxingyuan-sh@nova-silicon.com

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**代码讨论**：仓库的 Issues 页面已开启，当前开放议题数为 0。讨论入口为 https://github.com/Nova-Silicon/AnalogLayoutWorld/issues。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/issues) (访问 2026-12-15)

**官方社交账号**：NovaSilicon 公司主页未列出 X、LinkedIn、Discord 等社交账号。主页上的外部链接为 GitHub 组织页 https://github.com/Nova-Silicon 和一个邮箱地址，另有一篇介绍公司的微信公众号文章链接。

来源: [1](https://nova-silicon.github.io/) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://nova-silicon.github.io/) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.16991

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**文件校验**：7e8824d78e6f7c5257c00ffe5769d8a82d28184618fd0fb63401f361796c3b3e

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**文件大小**：8496840

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.16991) [2](https://arxiv.org/pdf/2611.16991) (访问 2026-11-16)

**其他文件**：仓库 docs 目录下有协议文档 protocol.md、运行指南 running.md、智能体说明 agents.md、图片说明 images.md 和索引 README.md。仓库根目录有许可说明 LICENSING.md，README 还链接到根目录的 THIRD_PARTY_NOTICES.md 与中文版 README.zh-CN.md。论文 TeX 源码可通过 arXiv 的 src 地址获取。

来源: [1](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/README.md) [2](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/LICENSING.md) [3](https://github.com/Nova-Silicon/AnalogLayoutWorld/blob/main/docs/protocol.md) [4](https://arxiv.org/abs/2611.16991) (访问 2026-12-15)

## 变更记录

2026-11-16：最近复核；2026-12-15：按官方发布页补全 23 个字段。
