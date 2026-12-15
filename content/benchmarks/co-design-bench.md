# Co-Design Bench

从真实开发会话中提炼的编码任务，要求智能体按用户的多模态需求修改界面或代码库，检查是否整件交付完成。

## 基本信息

**简称**：Co-Design Bench

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**全称**：Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**基准版本**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**论文版本**：arXiv 上的当前版本为 v2，提交于 2026 年 12 月 2 日。

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**发布日期**：论文 v1 于 2026 年 10 月 26 日提交到 arXiv。页面未给出数据集或排行榜的单独发布日期。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://codesignbench.github.io/) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**主板块**：代码

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**领域标签**：代码；编码智能体；多模态

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**许可证**：arXiv 页面标注论文的许可证为 CC BY-NC-SA 4.0。GitHub 仓库、Hugging Face 数据卡和项目主页均未标注基准数据或代码的许可证。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [4](https://codesignbench.github.io/) (访问 2026-12-16)

**论文或技术报告**：https://arxiv.org/abs/2610.35138

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**官方代码**：项目主页链接的代码与评测仓库为 https://github.com/Wiselnn570/Co-Design-Bench，主页上将其描述为“Code & evaluation”。

来源: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**数据地址**：Hugging Face 数据集页为 https://huggingface.co/datasets/Wiselnn/Co-Design-Bench，目前只含公开子集，即 96 个 ME 任务与 521 条验收标准，不含 RE 任务。GitHub README 写明数据包与代码仓库分开分发。

来源: [1](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [2](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**官方主页**：项目主页为 https://codesignbench.github.io/，论文摘要页、GitHub README 和 Hugging Face 数据卡都指向这里。主页提供完整评测结果和交互式排行榜。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) [4](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**论文题名**：Co-Design Bench: Multimodal Collaborative Coding Evaluation for Agentic Models

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

## 发起与维护

**发起方**：论文未单独说明发起方。作者单位包括复旦大学、阿里巴巴集团、浙江大学、香港中文大学、上海交通大学和南洋理工大学，通讯作者为 Dahua Lin、Hang Zhang 和 Shuai Bai。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**协作机构**：论文只列出作者所属机构：复旦大学、阿里巴巴 Token Hub（阿里巴巴集团）、浙江大学、香港中文大学、上海交通大学和南洋理工大学。论文未说明各机构之间的合作分工。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) (访问 2026-12-16)

**作者**：共 16 位作者，依次为 Xilin Wei、Shengyuan Ding、Xinyu Fang、Tiancheng Gu、Yuchi Wang、Zhixun Li、Ziyu Liu、Yuhang Zang、Weixiang Yu、Cheng Lu、Chonggao Sun、Tong Zhou、Dahua Lin、Hang Zhang、Shuai Bai 和 Dayiheng Liu。其中 Xilin Wei、Shengyuan Ding、Xinyu Fang 为同等贡献作者，Dahua Lin、Hang Zhang、Shuai Bai 为通讯作者。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**当前维护方**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) (访问 2026-12-16)

## 设计目标

**要测的能力**：基准测量编码智能体能否依据真实用户的多模态请求，修改一个可运行的现有应用。多模态编辑（ME）的请求可附带图片、音频、视频或文档；仓库编辑（RE）要求跨组件、路由、状态和数据流做修改，173 个起始应用中有 171 个为 React 项目。论文把能力归为 3 个维度、9 类和 30 项能力，三个维度为 Grounded Understanding、UI Transformation 和 Functional Implementation。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**现有基准的缺口**：论文指出，多数已有修改类基准依赖合成或预定义的编辑。DesignBench 取自 V0 与 Vue0 的版本历史，MT-Web2Code 通过破坏参考页面制造修复任务，WebCompass 使用预定义的编辑操作。截图转代码类基准（如 Design2Code、WebSight-Test）以参考页面为依据，表 1 中没有一个使用会话导出的编辑，论文还称很少有工作从真实编码会话中导出困难案例。Chatbot Arena 与 WebDev Arena 这类实时偏好榜只记录两个输出之间的偏好，无法说明漏掉了哪条需求；MiniAppBench 只评测由文本生成的单个 HTML 文件应用；SWE-bench Multimodal 与 SWE-Lancer 取材于 GitHub 问题与自由职业需求。本基准的定位是把真实会话派生的多模态与仓库修改请求和可运行的基线配对，并同时报告标准满足率与整任务完成率。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

## 构建方式

**题目来源**：题目来自真实用户编码会话。语料含 39,325 条查询记录，来自 26,314 个会话，其中 25,373 个为前端应用会话。删去分词后 Jaccard 相似度高于 0.80 的近重复项后，剩余 37,463 个候选。依赖私有接口、需要认证后端或专有 SDK 的候选被排除。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**出题人背景**：验收标准由专家编写，RE 轨道中专家还负责精修请求。论文只把这些专家描述为“前端专家”，未给出其他背景信息。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**审核流程**：修改前的应用须通过依赖安装、构建、容器启动和 Playwright 渲染检查，无法恢复的案例被排除，环境受阻、不可执行和非编辑类请求也被过滤。候选按结构难度、可验证性和历史失败信号排序，每个会话至多保留三条合格查询。专家核对合并后的请求并编写隐藏标准。ME 检查附件可解码、目标区域标注和标准可验证性，RE 另检查路由可达性。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**质量控制**：评测裁判在 100 个任务（ME 与 RE 各 50 个）上与前端专家核对的参考标签比对：仅用裁判时整体一致率为 64.69%、线性加权 κ 为 0.518，加入反驳步骤后分别为 66.04% 与 0.538。同一裁判三次独立运行，输出级严格分数两两 Pearson 相关系数为 0.92 到 0.96。另用 32 个任务（ME 12 个，RE 20 个）比较了 Claude Opus 4.8、GPT-6 Astra 与 Gemini 3.1 Pro 三个裁判。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**去污染**：论文未描述针对模型训练数据的去污染检查。数据构建中的去重只针对基准内部的近重复样本（分词后 Jaccard 相似度高于 0.80 的样本被删除），不属于去污染。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

## 数据形式

**题量**：完整评测集共 273 个任务，其中 ME 100 个、RE 173 个，并有 2,331 条隐藏验收标准。ME 任务共 553 条标准，平均 5.5 条，中位数 6，最多 11 条；RE 任务共 1,778 条标准，平均 10.3 条，中位数 8，最多 46 条。公开的 Hugging Face 子集仅含 96 个 ME 任务与 521 条标准。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**题型**：题型分为两条轨道。ME 的 100 个任务中，79 个起始应用为单页面，21 个为打包应用，80 个任务带附件。RE 的 173 个任务中，142 个附有捕获样本，平均每题 5.1 个。RE 的修改类型包括结构（151 个任务）、样式（133 个）、交互（131 个）和内容（112 个），96% 的任务含多种修改类型。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**模态**：请求可附带图片、音频、视频或文档。ME 轨道的附件标签为音频 32、视频 27、图片 24、文档 17，共 80 个任务带附件，平均每题另有 1.35 个附件。RE 任务附有捕获样本。公开子集的主附件为音频 32、视频 24、文档 16、图片 4，另有 20 个任务无附件。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**语言**：论文与 arXiv 摘要均未写明语言。Hugging Face 数据查看器中的请求文本同时有中文和英文。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**难度**：题目按结构难度、可验证性和历史失败信号排序，失败信号包括用户反复改写和回退。排序分数为 r(q) = d(q) + v(q) + f(q)，其中 d 取 0 到 5，v 取 0 到 3，f 取 0 到 2；每个会话至多保留三条 r 大于 1 的候选。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**公开与隐藏划分**：验收标准和评测所需的文件保持隐藏。解题包含任务描述与工作副本，评测包另含评分标准。Hugging Face 公开子集为单一 test 划分，含 96 个 ME 任务（tasks 配置）与 521 条标准（rubrics 配置），不含 RE 任务。论文图 1 提到“public ME tasks”，但没有定义公开与隐藏的划分规则。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) [3](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

## 评测方法

**指标**：以任务为单位计算三项指标。严格完成率 R_t 为任务 t 中判为 Pass 的标准数除以标准总数 n_t；分级完成率 G_t 为已得分除以满分，其中 Pass 计 1 分、Partial 计 0.5 分、Fail 计 0 分；完整通过率为 R_t 等于 1 的任务所占比例。评测失败的记为 0 分，汇总时各任务等权平均，结果以 0 到 100 表示。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**评分方式**：采用“先判后驳”流程。固定的智能体评测器依据源码差异、渲染页面和 Playwright 追踪，把每条标准判为 Pass、Partial 或 Fail；独立的 LLM 验证器会质疑 Pass 与 Partial 判定，检查桩代码、硬编码、不可达功能和需求不符等问题。视觉类结论须有成功渲染与截图，交互类结论须有浏览器操作日志，违反者在汇总前即中止评测。评测器与验证器的主裁判为 Claude Opus 4.8。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**提示设置**：所有模型都在同一套共享的 Claude Code 框架下运行，推理强度设为低，每题最多 120 轮，每题的挂钟时限为三小时，超时计为基础设施失败。输入为请求、附件和修改前应用的干净副本，验收标准保持隐藏。只计最终工作区中的结果，中途出现又被删除的行为不计分。附录 H 提到了 Claude Code、OpenAI Codex CLI 与 OpenCode 的跨框架比较。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**官方评测脚本**：官方代码仓库提供 cdb 命令行工具，可用 python -m pip install -e . 安装，再用 cdb list 查看命令。仓库附有示例，cdb score 可直接在示例数据上打分，无需模型或下载。完整流程依次为 cdb prepare、cdb judge 和 cdb score，其中 cdb judge 需要已登录的 Claude CLI、Node.js、Playwright 与 Chromium。参考运行器支持静态前端应用和 npm 构建，README 说明复现论文还需要完整的基础设施与证据审计。

来源: [1](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**可比性说明**：论文说明，模态和修改广度的比较描述的是任务构成，不是受控的效应；两条轨道的请求、起始应用和标准类型不同；部分 RE 标准要求请求中未出现的选择器或类名；自动评测仍可能有判断错误；人工参考标签只覆盖 100 个任务。附录 K 的问卷由 GPT-6 Astra 模拟生成，论文称其不能说明真实的人类偏好。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

## 最新情况

**核验日期**：2026-12-16

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://arxiv.org/abs/2610.35138) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**论文修订**：论文在 arXiv 上有两个版本。v1 于 2026 年 10 月 26 日（UTC 10:10:21）提交，文件约 3,846 KB；v2 于 2026 年 12 月 2 日（UTC 08:45:35）提交，约 3,741 KB，为当前版本。本次读取的页面未列出两版之间的改动说明。

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**饱和情况**：论文报告的最好结果为严格完成率 69.9%、完整通过率 26.4%，并把标准级完成与整任务验收之间的差距作为主要发现。ME 与 RE 轨道的完整通过率在十个模型端点上的平均值分别为 23.5% 与 9.5%。页面上没有关于饱和的直接表述。

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**污染与争议**：论文未描述对模型训练数据的污染检查。论文中说明的问题包括：裁判模型 Claude Opus 4.8 同时也是被评测的十个模型端点之一；失败类型标注由被评测的 GPT-6 Astra 完成，未经人工核验，也未盲化，论文表示无法区分自我偏好与其他解释；失败标签还早于对逻辑错误与构建失败定义的修订，未被重新标注。

来源: [1](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

## 榜单快照

**快照日期**：未公开

来源: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**官方榜**：官方榜单位于项目主页的排行榜部分：https://codesignbench.github.io/#leaderboard，GitHub README 与 Hugging Face 数据卡都指向这里。

来源: [1](https://codesignbench.github.io/) [2](https://github.com/Wiselnn570/Co-Design-Bench) [3](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2610.35138) [2](https://arxiv.org/html/2610.35138v2) [3](https://codesignbench.github.io/) [4](https://github.com/Wiselnn570/Co-Design-Bench) [5](https://huggingface.co/datasets/Wiselnn/Co-Design-Bench) (访问 2026-12-16)

**结果快照**：论文主表（273 个任务，严格完成率、分级完成率、完整通过率，单位为%）：GPT-6 Astra 为 69.9、75.3、26.4；Claude Opus 5 为 66.1、71.9、18.3；Qwen3.8-Max 为 65.3、71.6、16.5；Qwen3.8-27B 为 64.4、70.9、15.0；Kimi K3 为 62.9、69.5、15.8；GPT-5.6 Sol 为 61.1、67.9、14.3；Claude Opus 4.8 为 58.1、64.9、10.3；GLM-5.3-Flash 为 57.3、63.9、10.6；GLM-5.2 为 56.7、63.7、9.5；Grok 4.6 为 55.8、61.9、9.5。GitHub README 表中 Grok 4.6 为 51.1、58.0、6.6，与论文不一致。项目主页报告 ME 与 RE 严格完成率的 Spearman 秩相关为 0.818，论文正文为 0.78。

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**覆盖说明**：排行榜覆盖十个模型端点，每个端点都在全部 273 个任务（ME 100 个，RE 173 个）上评测。端点为 GPT-6 Astra、Claude Opus 5、Qwen3.8-Max（0902）、Qwen3.8-27B、Kimi K3、GPT-5.6 Sol、Claude Opus 4.8、GLM-5.3-Flash、GLM-5.2 和 Grok 4.6。公开的 Hugging Face 子集只含 ME 任务，不含 RE。

来源: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://arxiv.org/html/2610.35138v2) [2](https://codesignbench.github.io/) [3](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**代码讨论**：GitHub 仓库设有 Issues 页面，页面与 README 都未写明提交问题或联系维护者的方式。

来源: [1](https://github.com/Wiselnn570/Co-Design-Bench) (访问 2026-12-16)

**官方社交账号**：未公开

来源: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

**隐私政策**：未公开

来源: [1](https://codesignbench.github.io/) [2](https://arxiv.org/html/2610.35138v2) (访问 2026-12-16)

## 原始文件

**论文PDF**：论文 PDF 地址为 https://arxiv.org/pdf/2610.35138。

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2610.35138) (访问 2026-12-16)

**其他文件**：GitHub 仓库另含：docs/Co-Design-Bench.pdf（随仓库附带的论文 PDF）、docs/dataset.md（数据说明）、data/case_ids_me96.txt（公开 ME 子集的任务编号）、data/public_release_manifest.json（发布清单）和 CITATION.cff（引用文件）。项目主页另有 data/site-data.json，内含排行榜、图表、任务和运行数据。

来源: [1](https://github.com/Wiselnn570/Co-Design-Bench) [2](https://codesignbench.github.io/) (访问 2026-12-16)

## 变更记录

2026-12-16：初次收录；2026-12-16：按官方发布页补全 45 个字段；2026-12-16：按官方发布页补全 2 个字段。
