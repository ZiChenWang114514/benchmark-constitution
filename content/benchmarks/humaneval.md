# HumanEval

根据函数说明文字生成 Python 程序，并按功能正确性判分。

## 基本信息

**简称**：HumanEval

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**全称**：HumanEval（随论文 Evaluating Large Language Models Trained on Code 发布）

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**基准版本**：arXiv:2107.03374 v2，2021-07-14

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**论文版本**：v2，2021-07-14；v1 于 2021-07-07 提交

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**发布日期**：2021-07-07

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**主板块**：代码

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**领域标签**：代码；代码生成；Python

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**许可证**：官方 GitHub 仓库与 Hugging Face 数据卡均标注为 MIT 许可证。

来源: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**论文或技术报告**：https://arxiv.org/abs/2107.03374

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**官方代码**：官方代码与评测框架位于 GitHub 仓库 https://github.com/openai/human-eval。论文称数据与评测框架一并在该仓库发布。

来源: [1](https://github.com/openai/human-eval) [2](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**数据地址**：数据可从 GitHub 仓库 https://github.com/openai/human-eval 获取，论文第 2.2 节给出的数据位置即为该仓库。Hugging Face 上另有数据集页面 https://huggingface.co/datasets/openai/openai_humaneval。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) [3](https://github.com/openai/human-eval) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

**论文题名**：Evaluating Large Language Models Trained on Code

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

## 发起与维护

**发起方**：发起方为 OpenAI。Hugging Face 数据卡称该数据集由 OpenAI 的工程师与研究人员手工编写，并随 GitHub 仓库 openai/human-eval 发布。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**协作机构**：论文没有列出 HumanEval 的协作机构。致谢部分提到 GitHub 在构建 GitHub Copilot 方面的合作，以及 Microsoft Azure 对模型训练的支持。

来源: [1](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**作者**：Mark Chen、Jerry Tworek、Heewoo Jun、Qiming Yuan、Henrique Ponde de Oliveira Pinto 等 58 人

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**当前维护方**：官方仓库 openai/human-eval 的 README 写明，该仓库已不再维护，仅供历史参考，不提供持续支持或更新。

来源: [1](https://github.com/openai/human-eval) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

## 设计目标

**要测的能力**：根据 docstring 合成程序的功能正确性。

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**现有基准的缺口**：论文称，模型训练数据涵盖 GitHub 的大部分内容，而 GitHub 中已有许多公开题目的解法，因此题目必须手工编写。论文指出，有十多个公开仓库收录了 APPS 所含 Codeforces 题目的解法，并认为 APPS 的多数测试题不是单函数合成任务。论文还认为，基于匹配的指标难以识别功能等价而写法不同的程序。FlashFill 与 Hearthstone 等早期数据集领域较窄，社区已转向更宽泛、更难的数据集。

来源: [1](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

## 构建方式

**题目来源**：全部 164 题均为手工编写。论文图 2 的说明文字表明，题目没有从现有来源程序化复制。论文认为手工编写很重要，因为训练数据中已有大量公开题目的解法。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**出题人背景**：论文列出 58 位作者，除注明者外均隶属 OpenAI。注明的少数作者属于 Anthropic AI 或 Zipline，其相关工作完成于其在 OpenAI 任职期间。论文未说明每道题由谁编写。Hugging Face 数据卡称该数据集由 OpenAI 的工程师与研究人员手工编写。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**审核流程**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**质量控制**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**去污染**：论文与数据卡均未描述针对 HumanEval 的去污染流程，也没有说明与训练语料的重合检查。论文的做法是全部题目手工编写，并承认这不能保证题目的新颖性。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

## 数据形式

**题量**：共 164 题。每题包含函数签名、文档字符串、参考函数体与单元测试，平均每题 7.7 个测试。Hugging Face 数据卡显示数据只有一个 test 划分，共 164 条。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**题型**：函数补全式程序合成。输入为函数签名与英文文档字符串，模型生成函数体，再由单元测试判断功能是否正确。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**模态**：文本与代码。数据卡只描述 Python 代码与英文文本，未列出其他模态。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**语言**：编程语言为 Python，自然语言为英文，出现在注释与文档字符串中。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**难度**：论文未给出难度分级。论文将题目描述为涵盖语言理解、算法和简单数学，其中部分题目与简单的软件面试题相当。论文还指出，文档字符串中串联的构件越多，模型表现按指数下降。

来源: [1](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**公开与隐藏划分**：只有一个 test 划分，共 164 条。论文与数据卡都没有描述公开集与隐藏集的划分。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

## 评测方法

**指标**：功能正确性；论文同时报告每题多次采样的结果

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**评分方式**：以功能正确性评分。每题采样 n 次（论文中 n 为 200，k 不超过 100），统计通过全部单元测试的样本数 c，用无偏估计量 1 − C(n−c, k) / C(n, k) 计算 pass@k，再对所有题目取平均。官方脚本 evaluate_functional_correctness 输出 pass@1、pass@10 和 pass@100；样本数少于 k 时不计算该 k 的 pass@k。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

**提示设置**：模型接收函数签名与英文文档字符串，补全函数体。论文报告所有采样的 top-p 为 0.95。图 1 注明所有样本的温度为 0.8；但调参结果显示，pass@1 与 pass@100 的最优温度不同，例如 Codex-S 在 pass@1 时取 0，在 pass@100 时取 1。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**官方评测脚本**：官方评测脚本位于 GitHub 仓库 openai/human-eval，命令为 evaluate_functional_correctness samples.jsonl。样本为 JSON Lines 格式，每行含 task_id 与 completion 字段，completion 只含生成的代码，不含题面。README 写明，该程序用于运行不可信的模型生成代码，强烈建议只在可靠的安全沙箱中运行。

来源: [1](https://github.com/openai/human-eval) (访问 2026-12-15)

**可比性说明**：论文报告的采样温度因模型与 k 而异。官方脚本在样本数少于 k 时不计算 pass@k，README 建议 k 之外的参数保持默认值。

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**论文修订**：论文共两个版本。v1 于 2021 年 7 月 7 日提交，v2 于 2021 年 7 月 14 日修订。v2 的修订说明为修正拼写错误、增加参考文献、增加作者与致谢。

来源: [1](https://arxiv.org/abs/2107.03374) [2](https://arxiv.org/abs/2107.03374v1) (访问 2026-12-15)

**饱和情况**：官方来源未讨论饱和情况。第三方榜 llm-stats 页面列出的最高分为 95.1%。

来源: [1](https://llm-stats.com/benchmarks/humaneval) [2](https://arxiv.org/html/2107.03374v2) [3](https://github.com/openai/human-eval) (访问 2026-12-15)

**污染与争议**：Hugging Face 数据卡认为，数据集已发布在 GitHub，因此可能被收入之后的 GitHub 数据转储，而代码模型常用此类转储训练。GitHub 仓库 README 写明，运行模型生成的代码存在风险，并提到内存不足时可能出现 malloc 错误，这可能使正确的程序判为失败。

来源: [1](https://huggingface.co/datasets/openai/openai_humaneval) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) [3](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

## 榜单快照

**快照日期**：官方未发布榜单，因而没有官方快照。第三方榜 llm-stats 页面标注的最近更新日期为 2026 年 12 月 15 日。

来源: [1](https://llm-stats.com/benchmarks/humaneval) (访问 2026-12-15)

**官方榜**：未公开

来源: [1](https://arxiv.org/html/2107.03374v2) [2](https://github.com/openai/human-eval) (访问 2026-12-15)

**第三方榜**：第三方榜为 llm-stats.com 的 HumanEval 榜单：https://llm-stats.com/benchmarks/humaneval。

来源: [1](https://llm-stats.com/benchmarks/humaneval) (访问 2026-12-15)

**结果快照**：论文报告 Codex 解出 28.8%，GPT-3 为 0%，GPT-J 为 11.4%；每题采样 100 次时解出 70.2%。

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**覆盖说明**：官方没有榜单。第三方榜 llm-stats 页面列出 66 个模型，其 FAQ 写明 0 条已验证结果、65 条自报结果，另有 1 条标为未验证。EvalPlus 榜单的 HumanEval 分数使用 HumanEval+ 测试计算，不是原版测试。

来源: [1](https://llm-stats.com/benchmarks/humaneval) [2](https://evalplus.github.io/leaderboard.html) (访问 2026-12-15)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

**代码讨论**：GitHub Issues 位于 https://github.com/openai/human-eval/issues，页面显示 Issues 功能已开放，侧栏标注 37 个未关闭议题。新建议题需要登录 GitHub。

来源: [1](https://github.com/openai/human-eval/issues) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://github.com/openai/human-eval) [2](https://arxiv.org/html/2107.03374v2) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/openai/human-eval) [2](https://huggingface.co/datasets/openai/openai_humaneval) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2107.03374

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**文件大小**：待核实

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2107.03374) (访问 2026-12-15)

**其他文件**：仓库的 data 目录提供示例文件 example_problem.jsonl 与 example_solutions.jsonl。README 还附有 BibTeX 引用条目，键名为 chen2021codex。

来源: [1](https://github.com/openai/human-eval) (访问 2026-12-15)

## 变更记录

2026-12-15：初次收录；2026-12-15：按官方发布页补全 38 个字段。
