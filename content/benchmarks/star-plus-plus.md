# STAR++

由2,019幅哈勃科学图像生成的多滤光片天文超分辨率基准，含1,697,816对通量一致的低–高分辨率图像对，覆盖36个滤光片。作者报告所提 FISR++ 的 PSNR 为35.42、通量误差为0.4341。

## 基本信息

**简称**：STAR++

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**全称**：STAR++：面向多滤光片天文超分辨率的物理感知基准与框架

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**基准版本**：arXiv:2611.24023v1；1,697,816对通量一致的低–高分辨率图像对、36个滤光片、2,019幅哈勃科学图像

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**论文版本**：arXiv:2611.24023v1（2026-11-18）

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**发布日期**：2026-11-18

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**主板块**：地球与天文

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**领域标签**：天文超分辨率；通量一致性；跨滤光片泛化；哈勃空间望远镜成像

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**许可证**：论文在 arXiv 采用 CC-BY-4.0 许可；数据与代码许可证未在论文中公布

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**论文或技术报告**：https://arxiv.org/abs/2611.24023

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**官方代码**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (访问 2026-12-15)

**数据地址**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) [4](https://huggingface.co/datasets/KUOCHENG/STAR) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**论文题名**：STAR++: A Physical-Aware Benchmark and Framework for Astronomical Super-Resolution across Multiple Filters

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 发起与维护

**发起方**：合肥工业大学、中国科学技术大学、香港中文大学、上海人工智能实验室与天津大学

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**协作机构**：上海人工智能实验室为部分作者的兼职或实习单位

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**作者**：Guohang Zhuang、Jiaze Li、Kuo-Cheng Wu、Hao Du、Jinyang Huang、Xiang Zhang、Wanli Ouyang、Yan Lu；Guohang Zhuang 与 Jiaze Li 贡献等同

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**当前维护方**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**资助方**：由香港赛马会慈善信托基金资助的 JC STEM Lab of AI for Science and Engineering，以及香港研究资助局项目 CUHK14213224；第一作者部分工作完成于在上海人工智能实验室的实习期间

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 设计目标

**要测的能力**：考查模型能否在多滤光片条件下由低分辨率天文观测重建高分辨率星场，并保持恒星通量一致性、星体位置与轮廓，以及向未见滤光片泛化

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**现有基准的缺口**：论文认为已有天文超分辨率基准覆盖的滤光片有限，缺少对未见滤光片的系统评测；现有方法往往不能在不同空间分辨率下保持恒星通量，且相对自然图像超分辨率具有更强的空间不适定性

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 构建方式

**题目来源**：由2,019幅哈勃空间望远镜科学图像经保通量数据生成流程构造低–高分辨率对，覆盖36个滤光片、波长范围222.4至906.0纳米；平均每幅图像约55个天体，并包含多天体、天体交互与弱引力透镜等情形；该基准将先前 STAR 由单一滤光片扩展到36个滤光片

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**出题人背景**：作者单位包括合肥工业大学计算机与信息工程学院、中国科学技术大学、香港中文大学、上海人工智能实验室与天津大学网络空间安全学院

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**审核流程**：除常规重建质量外，引入通量误差（Flux Error，FE）从物理角度评测；并在插值与外推的未见滤光片设置下比较方法

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**质量控制**：数据生成流程被描述为保通量，以在不同空间分辨率下保持测光一致性；论文提出空间模糊解耦损失，将像素位移不确定性与图像重建分离

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**去污染**：论文未描述针对模型预训练语料的去污染程序；评测强调对未见滤光片的泛化

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 数据形式

**题量**：1,697,816对通量一致的低–高分辨率图像对，来自2,019幅哈勃科学图像，覆盖36个滤光片（222.4至906.0纳米）

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**题型**：场级天文图像超分辨率，含通量保持与跨滤光片泛化评测

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**模态**：多滤光片天文图像对与滤光片元数据

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**语言**：英语

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**难度**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**公开与隐藏划分**：论文给出了四个划分：训练集含29个滤光片、1,008幅图像、922,586对；验证集含29个滤光片、237幅图像、162,593对；未见插值测试集含F435W、F555W、F606W、F625W四个滤光片、606幅图像、523,137对；未见外推测试集含F218W、F225W、F850LP三个滤光片、168幅图像、89,500对。划分按天区进行。论文未说明测试集标签是否公开或隐藏。

来源: [1](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

## 评测方法

**指标**：峰值信噪比（PSNR）、结构相似性（SSIM）与通量误差（FE）；并分析恒星质心偏移

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**评分方式**：在重建质量、通量精度与未见滤光片泛化上比较方法；通量误差用于衡量物理一致性

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**提示设置**：不适用为语言模型提示设置；作者提出的 FISR++ 含滤光片感知适配器与空间模糊解耦损失，推理时去掉不确定性项以得到清晰高分辨率图像

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**官方评测脚本**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (访问 2026-12-15)

**可比性说明**：论文未提供已解析的官方代码或数据发布地址；摘要写作“约170万”对，正文统计表给出精确总数1,697,816

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (访问 2026-12-15)

**最新数据版本**：论文 v1 所述版本

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**论文修订**：v1：2026-11-18 提交

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**饱和情况**：作者报告所提 FISR++ 在 STAR++ 上达到 PSNR 35.42、通量误差0.4341，并优于比较方法，但论文将其作为尚待研究的大规模基准发布

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**污染与争议**：论文未讨论与预训练语料或其他公开基准的污染问题。作者称划分按天区进行，并验证各划分之间没有天区重叠或共享原始曝光。论文 v1 中未记录争议或更正。

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**衍生基准**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-22

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**官方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**结果快照**：论文报告：作者提出的 FISR++ 在 STAR++ 上的 PSNR 为35.42、通量误差为0.4341，相对会议版 FISR 提升1.1分贝的 PSNR，并在未见插值与外推滤光片上保持更小的恒星质心偏移。结果为作者自测

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**覆盖说明**：结果均为论文作者自测，比较对象包括双三次插值、SwinIR 与 FISR 等超分辨率方法

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

## 联系方式

**公开邮箱**：论文列出的作者邮箱：guohang_zhuang@mail.hfut.edu.cn、hjy@hfut.edu.cn、zhuangguohang@pjlab.org.cn、jz_li@mail.ustc.edu.cn、dh97@mail.ustc.edu.cn、12guocheng@gmail.com、wlouyang@ie.cuhk.edu.hk、luyan@pjlab.org.cn、zhangxiang@ieee.org

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**代码讨论**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) [3](https://github.com/GuoCheng12/STAR) (访问 2026-12-15)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/html/2611.24023v1) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.24023

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**文件校验**：8d55ae672a0d2f7add6a3ae6881012e167978ec2744c781dc216a530e1c0fd19

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**文件大小**：8809298

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.24023) [2](https://arxiv.org/pdf/2611.24023) (访问 2026-11-22)

**其他文件**：arXiv 页面提供论文的 PDF、HTML（实验版）与 TeX 源文件下载。

来源: [1](https://arxiv.org/abs/2611.24023) (访问 2026-12-15)

## 变更记录

2026-11-22：初次收录；2026-12-15：按官方发布页补全 15 个字段。
