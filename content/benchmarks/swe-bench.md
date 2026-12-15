# SWE-bench

根据真实 GitHub issue 修改代码库来解决问题，题目来自 12 个 Python 仓库。

## 基本信息

**简称**：SWE-bench

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**全称**：SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**基准版本**：arXiv:2310.06770 v3，2024-11-11

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**论文版本**：v3，2024-11-11；v1 于 2023-10-10 提交；ICLR 2024

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**发布日期**：2023-10-10

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**主板块**：Agent

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**领域标签**：Agent；代码；软件工程

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**许可证**：论文页面链接的许可证为知识共享署名 4.0 国际（CC BY 4.0）。代码仓库 README 标注为 MIT 许可证，完整文本见仓库中的 LICENSE.md。Hugging Face 数据卡页面未显示许可证标签。

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) [3](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (访问 2026-12-15)

**论文或技术报告**：https://arxiv.org/abs/2310.06770

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**官方代码**：官方代码仓库为 https://github.com/SWE-bench/SWE-bench，README 列出评测程序、数据集位置、安装与评测命令等内容。

来源: [1](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**数据地址**：README 列出的主数据集为 Hugging Face 上的 SWE-bench/SWE-bench，并列出 Lite、Verified、Multimodal 等变体。README 的快速开始示例加载的是 princeton-nlp/SWE-bench，其数据卡同样可以访问：https://huggingface.co/datasets/princeton-nlp/SWE-bench。

来源: [1](https://github.com/SWE-bench/SWE-bench) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (访问 2026-12-15)

**官方主页**：https://www.swebench.com/

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**论文题名**：SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

## 发起与维护

**发起方**：待核实

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**协作机构**：据 README，SWE-bench Verified 于 2024 年 8 月 13 日发布，与 OpenAI Preparedness 团队合作完成。README 的致谢部分还列出 Modal，由其提供云端评测。

来源: [1](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**作者**：Carlos E. Jimenez、John Yang、Alexander Wettig、Shunyu Yao、Kexin Pei、Ofir Press、Karthik Narasimhan

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**当前维护方**：GitHub README 列出的联系人为 Carlos E. Jimenez 与 John Yang，两人也是论文的第一作者与第二作者。README 未另行给出维护机构的名称。

来源: [1](https://github.com/SWE-bench/SWE-bench) [2](https://arxiv.org/abs/2310.06770) (访问 2026-12-15)

**资助方**：论文致谢部分写明获得美国国家科学基金会（National Science Foundation）Grant No. 2239363 的支持，并获得一项 Oracle 合作研究奖（Oracle Collaborative Research award）。论文声明其观点不一定代表 NSF 的观点。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

## 设计目标

**要测的能力**：给定代码库和 issue 描述，修改代码解决问题，常需跨多个函数、类和文件协调修改。

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**现有基准的缺口**：论文指出，已有基准趋于饱和，难以反映前沿语言模型的能力与局限。以 HumanEval 为代表的编程基准多是可以用几行代码解决的自包含题目，而真实软件工程远比这复杂。论文还认为部分 NLP 任务是为基准专门构造的人为任务。SWE-bench 的任务因此取自真实仓库中的真实问题。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

## 构建方式

**题目来源**：真实 GitHub issue 及其对应的 pull request

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**出题人背景**：论文称 SWE-bench 完全取自公开仓库，没有众包工作者或人类受试者参与。题目由作者团队搭建的流程从 GitHub issue 与 PR 构建，作者人工检查每个代码库并搭建可执行环境。论文未介绍出题人的专业背景。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**审核流程**：原始 SWE-bench 没有人工逐题审核，筛选全部由程序完成。筛选分三步：先按属性筛选，要求 PR 已合并、关联 issue 并修改测试文件；再运行测试，保留至少有一个测试由失败转为通过的实例，去掉安装或运行出错的实例；最后按附录规则去掉预补丁日志中出现 ImportError、AttributeError 的实例，以及测试调用了新建函数或类的实例。论文称执行验证大约去掉一半候选实例。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**质量控制**：质量控制以执行结果为依据，记录金标准补丁应用前后的测试结果。执行环境由作者依据各仓库的 README 与贡献指南人工搭建，每个发布版本一套。代码仓库镜像托管在 SWE-bench 的 GitHub 组织下，以保证基础提交可以复现。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**去污染**：论文提到，题目可以用模型训练截止之后创建的 PR 进行更新，数据中保留 created_at 创建时间字段，便于按时间分析。按创建年份的分析（附录 C.4，表 21）未显示表现与年份之间存在一致关系，作者认为模型可能在预训练数据中见过旧版代码。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

## 数据形式

**题量**：2,294 个软件工程问题，来自 12 个流行 Python 仓库

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**题型**：题型为代码修改任务。给定代码库快照和 issue 描述，模型需要输出一个统一差异格式（unified diff）的补丁，使其能够应用到基础提交并解决问题。题目不是选择题或问答题。

来源: [1](https://arxiv.org/html/2310.06770) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (访问 2026-12-15)

**模态**：输入为文本与代码，即 issue 描述和代码仓库快照；输出为文本形式的补丁。论文指出 issue 中可能嵌入图片，而基线模型无法读取图片，这会影响部分题目。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**语言**：代码仓库只使用 Python，来自 12 个流行的 Python 仓库。题目文本主要为英文，数据卡说明没有按语言做过滤或清洗。

来源: [1](https://arxiv.org/html/2310.06770) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (访问 2026-12-15)

**难度**：官方未给出难度分级。论文称模型只能解决最简单的问题，表现最好的 Claude 2 解决了 1.96% 的问题。规模方面，每个实例平均有 9.1 个 FAIL_TO_PASS 测试，其中 40% 的实例至少有两个；PASS_TO_PASS 测试的中位数为 51；代码库平均约 3,010 个非测试文件、438K 行代码，issue 平均约 195 个词。

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**公开与隐藏划分**：公开数据在 Hugging Face 发布。数据卡写明共 2,294 个 Issue-PR 对，数据查看器显示 test 划分约 2.29k 条、dev 划分 225 条、train 划分 19k 条。论文的训练集 SWE-bench-train 约 19,000 个实例，取自另外 37 个仓库。README 提供 sb-cli 与 Modal 的云端评测，但论文与 README 均未说明是否另有不公开的隐藏测试划分。

来源: [1](https://huggingface.co/datasets/princeton-nlp/SWE-bench) [2](https://arxiv.org/html/2310.06770) [3](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

## 评测方法

**指标**：主要指标是已解决题目的百分比（% resolved），即被正确解决的实例数占全部实例数的比例。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**评分方式**：补丁必须能够成功应用，并且 FAIL_TO_PASS 与 PASS_TO_PASS 中的全部测试都通过，该实例才计为解决。补丁无法直接应用时，评测程序会尝试自动修复，例如去掉多余的上下文行并重新计算 hunk 头；修复后仍无法应用，或测试命令出错，则该实例记 0 分。

来源: [1](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

**提示设置**：论文按上下文设置报告结果：BM25 检索按相关度加入文件，直到达到 13k、27k 或 50k token 上限；Oracle 检索只给出金标准补丁修改过的文件，Oracle-collapsed 则折叠未修改的代码，只保留改动前后各 15 行。论文中 ChatGPT-3.5、GPT-4、Claude 2 的上下文窗口分别为 16,385、32,768 与 100,000 token。推理采用贪婪解码，每个实例输出一个补丁，提示模板见附录 D.3。官方 README 列出的检索数据集还包括 BM25 40K 版本。

来源: [1](https://arxiv.org/html/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**官方评测脚本**：官方评测程序为 GitHub 仓库中的 swebench 包，通过 swebench eval 命令评测，例如 swebench eval verified -p <预测文件> --run-id <运行编号> -j <并发数>。运行需要 Docker，推荐 x86_64 机器、至少 120 GB 存储、16 GB 内存与 8 个 CPU 核心；结果输出到 logs/evaluation 目录，并按 run_id 与实例编号缓存。README 另提供 swebench infer 推理命令，可配合 mini-SWE-agent 使用，并提供基于 AWS 的 sb-cli 与基于 Modal 的云端评测。

来源: [1](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**可比性说明**：官方页面没有单独的可比性警告。官网在基准列表中把 Full、Verified、Lite、Multilingual、Multimodal 列为不同条目，论文则按不同检索设置与模型上下文窗口分别报告结果。

来源: [1](https://www.swebench.com/) [2](https://arxiv.org/html/2310.06770) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) [3](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (访问 2026-12-15)

**最新数据版本**：官方 README 的最新动态是 2026 年 9 月 1 日 SWE-bench Multimodal v2 完全开源，含 480 个任务用于本地评测，这属于 Multimodal 变体，不是 Full 集。README 与论文均未给出 Full 集的数据版本号。

来源: [1](https://github.com/SWE-bench/SWE-bench) [2](https://www.swebench.com/) (访问 2026-12-15)

**论文修订**：arXiv 共三个版本：v1 于 2023 年 10 月 10 日提交，v2 于 2024 年 4 月 5 日提交，v3 于 2024 年 11 月 11 日提交，为当前版本。arXiv 页面未给出各版本的修改说明。论文注明为 ICLR 2024，README 动态记录其于 2024 年 1 月 16 日作为口头报告（oral）被 ICLR 2024 接收。

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**饱和情况**：未公开

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://arxiv.org/html/2310.06770) [3](https://github.com/SWE-bench/SWE-bench) [4](https://www.swebench.com/) (访问 2026-12-15)

**污染与争议**：官方博客 2025 年 11 月 19 日发表的“[SWE-bench Verified] Detecting cheating in submissions”一文讨论提交中的作弊检测，其预告文字问的是智能体解答与标准答案的相似程度。论文中的年份分析见“去污染”一项。

来源: [1](https://www.swebench.com/blog.html) (访问 2026-12-15)

**衍生基准**：SWE-bench Verified（本站另有档案）

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

## 榜单快照

**快照日期**：未公开

来源: [1](https://www.swebench.com/index.html) [2](https://www.swebench.com/) (访问 2026-12-15)

**官方榜**：https://www.swebench.com/

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://www.swebench.com/index.html) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**结果快照**：论文报告表现最好的 Claude 2 解决了 1.96% 的问题。

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**覆盖说明**：官方排行榜页面列出 Full、Verified、Lite、Multilingual、Multimodal 等赛道，另有一个“Bash Only”标签，页面未说明它是赛道还是筛选条件。页面没有显示条目数量与更新日期。README 说明排行榜提交通过 sb-cli 完成。

来源: [1](https://www.swebench.com/index.html) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

## 联系方式

**公开邮箱**：GitHub README 列出两位联系人的邮箱：carlosej@princeton.edu（Carlos E. Jimenez）与 johnby@stanford.edu（John Yang）。

来源: [1](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**代码讨论**：代码讨论与问题反馈通过 GitHub 仓库的 issue 与 pull request 进行，并按仓库模板提交。README 未提及讨论区。

来源: [1](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

**官方社交账号**：官网列出的社交账号为 YouTube 的 @SWE-bench 与 Twitter 的 @SWEbench。官网另提供一个 Slack 工作区邀请链接。

来源: [1](https://www.swebench.com/) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://www.swebench.com/) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2310.06770

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (访问 2026-12-15)

**其他文件**：官网列出的其他文件有文档（swebench.com/SWE-bench/）、博客、引用信息、新闻页面与提交页面。仓库另有 CHANGELOG.md 变更记录。论文 PDF 也可在 OpenReview 上获取。

来源: [1](https://www.swebench.com/) [2](https://github.com/SWE-bench/SWE-bench) (访问 2026-12-15)

## 变更记录

2026-12-15：初次收录；2026-12-15：按官方发布页补全 33 个字段。
