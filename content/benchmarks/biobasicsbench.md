# BioBasicsBench

衡量智能体能否判读日常湿实验的原始数据、识别错误，并知道证据何时不能支持结论。

## 基本信息

**简称**：BioBasicsBench

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**全称**：BioBasicsBench

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**基准版本**：2026-11-06官方页面所述版本

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**论文版本**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**发布日期**：2026-11-06

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**主板块**：生物与医学

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**领域标签**：湿实验；实验数据判读

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**许可证**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**论文或技术报告**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**官方代码**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**官方主页**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**论文题名**：官方没有发布独立论文，官网发布页标题为“Measuring how AI agents handle everyday wet-lab science”，页面类别标为“Publication”。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 发起与维护

**发起方**：OpenAI与Ligo。页面称Ligo是一家做酶设计的生物技术公司。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**协作机构**：协作机构为Ligo，页面称其为专注酶设计的生物技术公司，该基准由OpenAI与Ligo共同开发。页面未列出其他合作方。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**作者**：页面的作者署名只有OpenAI，没有列出任何个人作者或贡献者。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**当前维护方**：OpenAI

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**资助方**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 设计目标

**要测的能力**：判读原始实验数据，识别错误，并判断证据能否支持结论。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**现有基准的缺口**：页面认为，用论文里挑选过的图表和图像做成的基准，会漏掉湿实验里失败实验、含糊图像和互相冲突的观察。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

## 构建方式

**题目来源**：科学家用自己实验中的数据出题，并为每题写评分标准。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**出题人背景**：出题的是做湿实验的科学家；外部复核者是在湿实验室工作的博士层级科学家。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**审核流程**：每题经过未参与出题的Ligo科学家内部复核、湿实验室博士层级科学家外部复核，以及最后一次内部复核。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**质量控制**：复核者检查提示、实验证据、量规、作者笔记，以及一次已评分的模型作答。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**去污染**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 数据形式

**题量**：100道任务，分属蛋白质方法、成像与流式、定量与测定、核酸方法、分子克隆。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**题型**：智能体返回结构化答案，包含所要求的结论、测量或建议，并在需要时给出推理。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**模态**：凝胶和印迹图像、平板照片、显微镜堆栈、测序读段、酶标仪导出和实验台视频等原始证据。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**语言**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**难度**：从读取凝胶中DNA样品分子量，到较详细的测定分析。页面称这些都是湿实验科学家应能稳定完成的日常工作。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**公开与隐藏划分**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 评测方法

**指标**：平均奖励，即任务得分占可用分数的百分比。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**评分方式**：按量规中的单项标准给分，用以区分正确结论和部分正确的分析。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**提示设置**：页面报告7个模型、37组模型与推理力度设置，每个设置对100题各做5次。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**官方评测脚本**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**可比性说明**：页面上的分数是OpenAI自报，不是独立机构复测。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**最新数据版本**：2026-11-06官方页面所述版本

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**论文修订**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**饱和情况**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**污染与争议**：页面未提及数据污染或去污染检查。页面列出的局限包括：某个假设压过了依据对照做出的判读，导致菌落PCR选错了菌落；一条显微镜结论忽略了相互矛盾的观察；某一平板的菌落计数约高估12%。这些分数是OpenAI在自家页面报告的结果，页面未提及独立验证。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-06

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**官方榜**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**第三方榜**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**结果快照**：页面的xhigh表中，GPT-6 Astra平均奖励66.7%，GPT-5.6 Sol为43.8%。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**覆盖说明**：这是厂商在自己的页面上报告的结果。

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

## 联系方式

**公开邮箱**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**代码讨论**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

## 原始文件

**论文PDF**：未公开

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-12-15)

**文件校验**：待核实

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**文件大小**：待核实

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**文件夹**：待核实

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

**其他文件**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

来源: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (访问 2026-11-08)

## 变更记录

2026-11-08：最近复核；2026-12-15：按官方发布页补全 23 个字段。
