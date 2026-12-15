# UniHam

材料电子哈密顿量学习基准：103,121 个晶体结构、72 种元素，全部以完整自旋轨道耦合计算复数哈密顿量，设重建、尺寸与组成分布外及下游性质任务。论文报告微调 HamGNN 带隙误差 0.622 eV，为表中最佳。

## 基本信息

**简称**：UniHam

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**全称**：UniHam：面向材料哈密顿量学习、完整包含自旋轨道耦合的大规模数据集与基准

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**基准版本**：arXiv:2611.12509v1；103,121 个晶体结构

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**论文版本**：arXiv:2611.12509v1（2026-11-09首次提交）

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**发布日期**：2026-11-09

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**主板块**：材料

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**领域标签**：电子哈密顿量；自旋轨道耦合；等变图神经网络；分布外泛化

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**许可证**：论文在 arXiv 采用知识共享署名 4.0 国际许可。官方代码仓库声明 MIT 许可。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**论文或技术报告**：https://arxiv.org/abs/2611.12509

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**官方代码**：https://github.com/WendyYW/UniHam

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**数据地址**：数据文件通过官方仓库提供的下载工具获取，索引文件地址为 https://ai4m.nscc-gz.cn/datasets/public/uni-ham/index.txt。仓库提供 download_data.sh 与 download_data.py 两个脚本，可按数量与文件类型选择性下载。论文称数据集、基准划分与评测代码均在 https://github.com/WendyYW/UniHam 公开。

来源: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**官方主页**：未公开

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**论文题名**：UniHam: A Large-Scale SOC-Complete Dataset and Benchmark for Hamiltonian Learning in Materials

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

## 发起与维护

**发起方**：中山大学

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**协作机构**：未公开

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**作者**：Yuewen Huang、Pin Chen、Yutong Lu（共3位作者）

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**当前维护方**：论文与 README 均未写明维护方。GitHub 仓库的拥有者为账号 WendyYW，MIT 许可证的版权声明人为 Huang Yuewen。

来源: [1](https://github.com/WendyYW/UniHam) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/LICENSE) [3](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**资助方**：论文致谢部分指出，研究得到中国国家自然科学基金资助，项目编号为 62461146204。

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

## 设计目标

**要测的能力**：从晶体结构预测完整包含自旋轨道耦合的复数厄米电子哈密顿量，并检验预测的哈密顿量能否支撑能带、带隙与态密度等下游电子性质计算。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**现有基准的缺口**：论文指出，已有哈密顿量数据集普遍缺少对自旋轨道耦合的系统纳入；HamGNN 报告的约 4.4 万结构数据未公开。UniHam 规模是次大公开自旋轨道耦合数据集的 6 倍，也是唯一覆盖镧系 4f 元素、带系统分布外评测与规范校正多层指标的基准。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

## 构建方式

**题目来源**：用相对论密度泛函程序 OpenMX 在非共线自旋与完整自旋轨道耦合下计算哈密顿量标签，并加 DFT+U 修正。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**出题人背景**：论文共三位作者，署名单位均为中山大学（广州，中国）。论文正文未介绍各作者的专业背景。

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**审核流程**：未公开

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**质量控制**：论文附录 A 写道，约 33% 的初始候选被过滤，最终得到 103,121 条“经验证的条目”。计算流程采用自适应 SCF 收敛，失败后自动重算；未收敛的结构把 k 点密度提高到 6000 到 8000 kppa。论文未描述独立的人工复核或标签校验步骤。

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**去污染**：未公开

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

## 数据形式

**题量**：103,121 个结构，覆盖 72 种元素与 230 个空间群中的 225 个

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**题型**：结构到哈密顿量的回归，及由预测哈密顿量对角化得到的性质预测

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**模态**：晶体结构与复数厄米矩阵

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**语言**：未公开

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**难度**：论文未给出数据集级别的难度等级。按论文分析，困难样本集中在强自旋轨道耦合、小晶胞与高对称性的物相。组成分布外设置与性质层面结果相对重建任务都有明显差距。

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**公开与隐藏划分**：训练池限于不超过 60 个原子的结构（约 9 万个），按最稀有元素分箱分层，划分为约 86,000 训练、2,000 验证、2,000 测试（随机种子 42）。任务包括 Recon-ID（8:1:1 随机划分）、OOD-Size（更大结构）、OOD-Comp（移除指定元素后重训）与 Prop-ID（性质预测）。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

## 评测方法

**指标**：哈密顿量平均绝对误差（实部与虚部，meV）；带隙、能带结构与态密度的平均绝对误差和皮尔逊相关系数

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**评分方式**：在固定划分上计算误差；性质层面先对角化预测哈密顿量再比较。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**提示设置**：论文与仓库均未使用提示词，模型输入只有晶体结构，且不使用零步哈密顿量 H(0)。训练与推理通过 YAML 与 TOML 配置文件设置。

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**官方评测脚本**：官方仓库的 benchmark 目录提供三组评测脚本。哈密顿量误差模块为 batch_compare_h5_mae.py 与 cal_h5_mae_avg.py。格式转换模块为 batch_convert_npy_to_h5.py 与 npy_to_deeph_h5.py，用于把 HamGNN 的 NPY 预测转为 DeepH 的 H5 格式。能带与态密度模块为 step0 到 step4 脚本，以及 calc_band_metrics.py 与 calc_dos_metrics.py，其中第 2 到 4 步需要 DeepH 的 dock 命令行工具。

来源: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**可比性说明**：论文正文把 Recon-ID 描述为按最稀有元素分层的划分，表 2 却写为随机 8:1:1 划分，两处表述不一致，比较时需注明所用划分。论文没有官方榜单，表 7 的性质结果由作者自测。评测指南给出的能量窗为 step3 的 -10.0 到 10.0 eV 与 step4 的 -3.0 到 3.0 eV，比较结果时需使用相同参数。

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) (访问 2026-12-15)

## 最新情况

**核验日期**：2026-12-15

来源: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

**最新数据版本**：未公开

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**论文修订**：arXiv 仅有 v1，v1 提交于2026-11-09 14:49:03 UTC。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**饱和情况**：重建任务误差已低：两种等变模型总平均绝对误差都低于 3 meV，83.4% 的样本两者均预测良好；性质层面与组成分布外设置仍有明显差距。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**污染与争议**：论文报告，困难样本集中在强自旋轨道耦合、小晶胞、高对称性的物相，并强调仅看哈密顿量精度不足以判断下游性质是否可靠。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**衍生基准**：未公开

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

## 榜单快照

**快照日期**：2026-11-16

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**官方榜**：未公开

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) (访问 2026-12-15)

**第三方榜**：未公开

来源: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**结果快照**：论文作者自测。性质预测任务中，微调后的 HamGNN 带隙平均绝对误差 0.622 eV（皮尔逊相关 0.988）、能带结构 0.360 eV、态密度 4.73 st/eV，优于 HamGNN 基础版（1.697 eV）与 DeepH-pack（1.925 eV）。

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**覆盖说明**：论文结果覆盖三类：结构到哈密顿量的重建、组成分布外设置，以及性质预测（表 7 位于第 5.3 节）。比较的模型为 DeepH-pack、HamGNN（Base）与 HamGNN（FT）。

来源: [1](https://arxiv.org/html/2611.12509) (访问 2026-12-15)

## 联系方式

**公开邮箱**：论文所列邮箱：huangyw66@mail2.sysu.edu.cn、chenp85@mail.sysu.edu.cn（通讯作者 Pin Chen）、luyutong@mail.sysu.edu.cn

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**代码讨论**：官方代码仓库的议题页：https://github.com/WendyYW/UniHam/issues

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**官方社交账号**：未公开

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

**隐私政策**：未公开

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (访问 2026-12-15)

## 原始文件

**论文PDF**：https://arxiv.org/pdf/2611.12509

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**文件校验**：bd053b3cb8ec9d08ed5064f8bf4bcae554fc9a5e3fe8db9f965262e172bd1b0a

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**文件大小**：17788071

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**文件夹**：待核实

来源: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (访问 2026-11-16)

**其他文件**：仓库还包含 LICENSE（MIT 许可证全文）、requirements.txt（依赖列表）、benchmark/README.md（评测指南）、model/DeepH/README.md（DeepH 相关说明）与 model/hamgnn_modifications/README.md（HamGNN 改动说明）。

来源: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) [3](https://raw.githubusercontent.com/WendyYW/UniHam/main/LICENSE) (访问 2026-12-15)

## 变更记录

2026-11-16：最近复核；2026-12-15：按官方发布页补全 22 个字段。
