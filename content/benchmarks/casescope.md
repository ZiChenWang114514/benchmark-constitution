# CaseScope

病例级病理诊断多模态基准：教学集 436 例、图谱集 800 例，每例给出同一病变的多个 HE 视野，六项任务共 4,679 题，采用十种选项轮换的循环评测。论文报告最佳闭源模型在全部轮换下答对的比例为 61.7%。

## 基本信息

**简称**：CaseScope

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**全称**：CaseScope：多模态大模型病例级多视野病理诊断基准

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**基准版本**：arXiv:2611.15325v1；六项任务共 4,679 道题

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**论文版本**：arXiv:2611.15325v1（2026-11-11首次提交）

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**发布日期**：2026-11-11

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**主板块**：生物与医学

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**领域标签**：病理学；多模态大模型；病例级诊断；组织学图像

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**许可证**：论文在 arXiv 采用 arXiv 非独占分发许可。官方代码仓库声明 MIT 许可。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**论文或技术报告**：https://arxiv.org/abs/2611.15325

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**官方代码**：https://github.com/Wenchuan-Zhang/CaseScope

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**数据地址**：数据托管在 Hugging Face，地址为 https://huggingface.co/datasets/WenchuanZhang/CaseScope。该数据集为门控数据集，访问文件前需接受使用条件。代码仓库 README 给出的下载命令为 huggingface-cli download WenchuanZhang/CaseScope --repo-type dataset。

来源: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (访问 2026-12-15)

**论文题名**：CaseScope: A Multi-Field Benchmark for Case-Level Pathology Diagnosis with Multimodal LLMs

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

## 发起与维护

**发起方**：四川大学华西医院病理科与临床病理研究所

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**协作机构**：四川大学计算机学院、中国医科大学附属盛京医院病理科、武汉大学人民医院病理科

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**作者**：Wenchuan Zhang、Chengyang Zhang、Fengling Li、Ting Yin、Chen Shu、Jie Chen、Shuwan Zhang、Xiaoyan Wu、Zhang Zhang、Yuhao Yi、Jiancheng Lv、Hong Bu（共12位作者）

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

**资助方**：未公开

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/html/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

## 设计目标

**要测的能力**：模拟病理医生整合同一病变多个视野（由低倍到高倍）作出病例级诊断的过程，分别考察诊断、分诊、分级、形态学所见核实与所见定位。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**现有基准的缺口**：论文指出，已有病理视觉问答多针对单张图像；跨尺度基准只展示同一张 TCGA 切片的两三个嵌套区域并用大模型生成问题；通用多图基准考的是一般跨图关系，而非专家证据整合。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

## 构建方式

**题目来源**：CaseScope-Teaching 来自住院医师培训教学病例库，经去重合并（原始 3,291 个图像文件中仅 2,586 个不同）并剔除非 HE 染色图像；CaseScope-Atlas 来自 88 部已出版图谱。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**出题人背景**：作者来自四川大学华西医院病理科与临床病理研究所、四川大学计算机学院、中国医科大学附属盛京医院病理科和武汉大学人民医院病理科。论文称四名病理学家各自独立收集同一张全切片图像上的视野（第 3.1 节）。论文未说明这些人员的临床年资或个人资历。Wenchuan Zhang、Chengyang Zhang 与 Fengling Li 为同等贡献作者，Yuhao Yi 为通讯作者。

来源: [1](https://arxiv.org/html/2611.15325) (访问 2026-12-15)

**审核流程**：教学集标签先由多模态大模型预审，标出 64 个病例和 7 道题，病理医生逐一复核了所有被标出的病例和题目（第 3.4 节）；病理医生还检查了每个病例的视野顺序，修正了 76 个视野顺序（占 17%）（第 3.2 节）。图谱集标签由两个大模型映射且须相互一致，再由病理医生核实（第 3.6 节）；R1 所见核实陈述由大模型生成，经病理医生审阅（第 4 节）。A1 评判模型在 297 条回答上，与盲评 2、1、0 分的完全一致率为 80.5%，二次加权 κ 为 0.76（第 4 节）。论文未点名审核者。

来源: [1](https://arxiv.org/html/2611.15325) (访问 2026-12-15)

**质量控制**：同一病例在库中常以不同名称归入多个器官系统，作者合并共享图片的视野组，保留至少含两个 HE 视野的病例；跨部位出现的病种使用与部位无关的标签且不给部位提示。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**去污染**：作者在 228,899 张公开病理图像中检索两类来源全部视野的近似重复，未发现近似重复；论文也指出整图检索可能漏掉裁剪图。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

## 数据形式

**题量**：CaseScope-Teaching：436 个病例、2,448 个 HE 视野（中位数每例 5 个）、390 个病种、18 个器官系统；CaseScope-Atlas：800 个病例、2,664 个视野（中位数 3 个），其中 453 个病种在教学集中没有对应病例；六项任务共 4,679 道题

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**题型**：十选一诊断、分诊、分级、所见陈述真伪判断与所见定位

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**模态**：病理组织学图像（HE 染色）与文本

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**语言**：数据中每个实体同时记录英文名和中文名（第 3.3 节）。代码同时提供英文与中文两套提示模板。论文正文以英文撰写。

来源: [1](https://arxiv.org/html/2611.15325) [2](https://raw.githubusercontent.com/Wenchuan-Zhang/CaseScope/main/casescope/prompts.py) (访问 2026-12-15)

**难度**：论文称，教学病例与图谱选取的视野用于展示病种，比在未经挑选的切片上寻找病变更容易（第 6 节），因此本基准测的是教科书水平。

来源: [1](https://arxiv.org/html/2611.15325) (访问 2026-12-15)

**公开与隐藏划分**：论文只报告测试集，未描述训练集或验证集（附表 S2）。附表 S2 的污染检查一行注明，教学集图像为私有，图谱集图像为公开。Hugging Face 数据卡写明数据为门控访问，列出了教学集与图谱集的 JPEG 视野文件，数据卡未描述训练、测试、验证或隐藏划分；论文与 README 也未提及保留的隐藏测试集。

来源: [1](https://arxiv.org/html/2611.15325) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

## 评测方法

**指标**：单次准确率、十种选项轮换下全部答对的循环准确率、所见判断准确率及图像带来的增益；病例级自助法置信区间

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**评分方式**：采用循环评测：同一题在十种选项轮换下作答；所见核实的真值来自标签（教学集）或图注（图谱集）。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**提示设置**：每道题作为一个用户回合提交，不设系统提示词。英文模板中，多张图像各加“Image i:”标签，前面附一句说明（指出这些 H&E 染色图像是同一病例同一病变的视野，教学集另注明视野按由低倍到高倍排列），选项前有“Options:”标题，每行为“选项键. 选项内容”的形式。A1 任务要求模型以 JSON 返回一个诊断、两个鉴别诊断和置信度（第 4 节）；开放模型用 vLLM 贪心解码，新生成 token 上限为 1,024，推理模型为 4,096（第 5.1 节）。闭源模型的生成参数在正文中未给出。

来源: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://raw.githubusercontent.com/Wenchuan-Zhang/CaseScope/main/casescope/prompts.py) [3](https://arxiv.org/html/2611.15325) (访问 2026-12-15)

**官方评测脚本**：官方代码仓库提供三个评测入口：casescope/infer.py 负责运行模型，judge.py 负责答案抽取与 A1 评判，score.py 负责计算指标；另有 backends.py、prompts.py、parsing.py 和 data.py 等模块。README 给出对应的运行命令，并注明需要 Python 3.9 及以上版本；任何通过 OpenAI 兼容聊天接口提供的模型，都可用 --backend openai 接入。代码以 MIT 许可发布。

来源: [1](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

**可比性说明**：开放模型与推理模型的生成长度上限不同（第 5.1 节）。无法解析的回答交给裁判大模型处理，无法映射到选项的回答计为错误（第 5.1 节）。结果表中标注为†的两个模型是单图模型，输入为编号拼接的视野图。循环准确率要求一道题在所有选项轮换下全部答对才计为正确（第 4 节）。

来源: [1](https://arxiv.org/html/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope/releases) [3](https://arxiv.org/abs/2611.15325) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-11 11:04:30 UTC。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**饱和情况**：未饱和：最佳开放与闭源模型在十种轮换下全部答对的比例分别仅为 17.9% 与 61.7%。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**污染与争议**：局限部分指出：教学病例与图谱选取的视野用于展示病种，比在未经挑选的切片上寻找更容易，因此本基准测的是教科书水平；视野以固定顺序给出，未测视野选择；仅提供 HE 图像与部位信息。论文还发现错误答案偏向经典形似病种。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**衍生基准**：未公开

来源: [1](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [2](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-16

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (访问 2026-12-15)

**第三方榜**：待核实

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**结果快照**：论文作者自测，28 个开放模型与 4 个闭源模型（Claude Sonnet 5.5、Claude Haiku 5.5、GPT-5.6-sol、GPT-5.6-luna）。教学集十选一单次准确率开放模型最高 50.6%、闭源最高 78.3%；所见核实中，开放模型中位数 62.0%（最高 81.5%，随机 50%），图像带来中位数 3.4 个百分点增益；闭源模型为 83.2% 至 93.2%，图像增益 10.2 至 19.5 个百分点。仅保留最高倍视野时开放模型循环准确率变化为 −7.1 至 +2.1 个百分点，去掉一行标本部位则最多下降 9.4。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**覆盖说明**：README 与数据卡中的主结果表列出 21 个模型，分为专有、通用开放、医学和病理四组，其中开放模型 17 个、闭源模型 4 个。论文摘要称评测了 28 个开放模型与 4 个闭源模型，表中的开放模型数少于摘要所称的 28 个。表中教学集有分级任务 C 列而无所见定位 G1 列，图谱集有 G1 列而无 C 列。表中数值为论文作者自测的结果。

来源: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) [3](https://arxiv.org/abs/2611.15325) (访问 2026-12-15)

## 联系方式

**公开邮箱**：论文所列邮箱：zhangwenchuan@stu.scu.edu.cn、yuhaoyi@scu.edu.cn（通讯作者 Yuhao Yi）

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**代码讨论**：官方代码仓库的议题页：https://github.com/Wenchuan-Zhang/CaseScope/issues

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://github.com/Wenchuan-Zhang/CaseScope) [3](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://github.com/Wenchuan-Zhang/CaseScope) [2](https://huggingface.co/datasets/WenchuanZhang/CaseScope) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.15325

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**文件校验**：25e241eab8f018564a5af38003091f17bc56193366468d1a67b614595794143a

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**文件大小**：13156148

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/pdf/2611.15325) [3](https://github.com/Wenchuan-Zhang/CaseScope) (访问 2026-11-16)

**其他文件**：arXiv 页面除 PDF 外，还提供实验性 HTML 版本和 TeX 源文件，DOI 为 10.48550/arXiv.2611.15325（注册待定）。论文正文之后的附录包含提示词（S6）、读者研究与标签质控（S9）和推理细节（S10）。

来源: [1](https://arxiv.org/abs/2611.15325) [2](https://arxiv.org/html/2611.15325) (访问 2026-12-15)

## 变更记录

2026-11-16：最近复核；2026-12-15：按官方发布页补全 19 个字段。
