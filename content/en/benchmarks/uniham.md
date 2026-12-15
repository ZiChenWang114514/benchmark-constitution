# UniHam

A materials Hamiltonian-learning benchmark of 103,121 crystals over 72 elements, all with complex Hamiltonians under full spin-orbit coupling, with reconstruction, size and composition OOD, and downstream property tasks. The paper reports fine-tuned HamGNN at a 0.622 eV band-gap MAE, the best in its table.

## Basic information

**Short name**：UniHam

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Full name**：UniHam: A Large-Scale SOC-Complete Dataset and Benchmark for Hamiltonian Learning in Materials

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Version**：arXiv:2611.12509v1; 103,121 crystal structures

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Paper version**：arXiv:2611.12509v1 (first submitted 2026-11-09)

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Release date**：2026-11-09

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Section**：Materials

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Tags**：electronic Hamiltonians; spin-orbit coupling; equivariant graph networks; out-of-distribution generalization

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under CC BY 4.0. The official code repository declares the MIT License.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.12509

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Code**：https://github.com/WendyYW/UniHam

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Dataset**：Data files are fetched with the download tools in the official repository, starting from the index file at https://ai4m.nscc-gz.cn/datasets/public/uni-ham/index.txt. The repository provides two scripts, download_data.sh and download_data.py, for selective download by item count and file type. The paper states that the dataset, benchmark splits and evaluation code are publicly available at https://github.com/WendyYW/UniHam.

Sources: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Paper title**：UniHam: A Large-Scale SOC-Complete Dataset and Benchmark for Hamiltonian Learning in Materials

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Sun Yat-sen University

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Authors**：Yuewen Huang, Pin Chen, Yutong Lu (3 authors)

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Maintainer**：Neither the paper nor the README names a maintainer. The GitHub repository is owned by the account WendyYW, and the copyright line of the MIT license names Huang Yuewen.

Sources: [1](https://github.com/WendyYW/UniHam) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/LICENSE) [3](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Funders**：The acknowledgements say the work received support from the National Natural Science Foundation of China, grant 62461146204.

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Predict complex-valued Hermitian electronic Hamiltonians with full spin-orbit coupling from crystal structures, and test whether the predicted Hamiltonians support downstream band structures, band gaps and densities of states.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that existing Hamiltonian datasets rarely include spin-orbit coupling systematically, and the roughly 44k-structure HamGNN data are not public. UniHam is 6 times larger than the next public SOC dataset, the only one covering lanthanide 4f elements, and the only benchmark with systematic OOD evaluation and gauge-corrected multi-level metrics.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

## Construction

**Question sources**：Labels are computed with the relativistic DFT code OpenMX under non-collinear spin and full spin-orbit coupling, with DFT+U corrections.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Author background**：The paper has three authors, all listed with Sun Yat-Sen University in Guangzhou, China. The paper does not describe each author's professional background.

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Review process**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Quality control**：Appendix A states that about 33% of the initial candidates were filtered out, leaving 103,121 entries described as verified. The calculations use adaptive SCF convergence with automatic reruns on failure. Structures that do not converge are recalculated with the k-point density raised to 6000 to 8000 kppa. The paper does not describe a separate manual review or label-checking step.

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

## Data format

**Size**：103,121 structures over 72 elements and 225 of 230 space groups

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Question types**：Structure-to-Hamiltonian regression and property prediction by diagonalizing predicted Hamiltonians

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Modalities**：Crystal structures and complex Hermitian matrices

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Languages**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Difficulty**：The paper does not give a dataset-level difficulty grade. According to the paper's analysis, difficult samples cluster in phases with strong spin-orbit coupling, small unit cells and high symmetry. The compositional out-of-distribution setting and the property-level results both show clear gaps relative to the reconstruction task.

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Public and hidden split**：The training pool keeps structures with at most 60 atoms (about 90,000), stratified by rarest element into about 86,000 training, 2,000 validation and 2,000 test structures (seed 42). Tasks: Recon-ID (8:1:1 random split), OOD-Size (larger structures), OOD-Comp (retrain with given elements removed) and Prop-ID (property prediction).

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

## Evaluation

**Metrics**：Hamiltonian mean absolute error (real and imaginary parts, meV); MAE and Pearson r for band gap, band structure and density of states

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Scoring**：Errors on fixed splits; property-level metrics diagonalize predicted Hamiltonians before comparison.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Prompt settings**：Neither the paper nor the repository uses prompts. The model input is the crystal structure alone, and the zeroth-step Hamiltonian H(0) is not used. Training and inference are set through YAML and TOML configuration files.

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Official scripts**：The benchmark directory of the official repository provides three groups of evaluation scripts. The Hamiltonian error module uses batch_compare_h5_mae.py and cal_h5_mae_avg.py. The format conversion module uses batch_convert_npy_to_h5.py and npy_to_deeph_h5.py to turn HamGNN NPY predictions into DeepH H5 format. The band and DOS module uses scripts step0 to step4, calc_band_metrics.py and calc_dos_metrics.py, and steps 2 to 4 require the dock command-line tool from DeepH.

Sources: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Comparability note**：The paper's main text describes the Recon-ID split as stratified by the rarest element, while Table 2 lists it as a random split with an 8:1:1 ratio, so the split used must be stated when results are compared. The paper has no official leaderboard, and the property-level results in Table 7 come from the authors' own runs. The evaluation guide gives energy windows of -10.0 to 10.0 eV for step3 and -3.0 to 3.0 eV for step4, so results should be compared under the same parameters.

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-09 14:49:03 UTC.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Saturation**：Reconstruction error is already low: both equivariant models stay below 3 meV total MAE and 83.4% of samples are well predicted by both; property-level and compositional OOD settings still show clear gaps.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Contamination and disputes**：The paper reports that hard cases concentrate in strong-SOC, small-cell, high-symmetry phases, and stresses that Hamiltonian accuracy alone does not show whether downstream properties are reliable.

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Results snapshot**：Author-run. On property prediction, fine-tuned HamGNN reaches a band-gap MAE of 0.622 eV (Pearson r 0.988), band-structure MAE of 0.360 eV and DOS MAE of 4.73 st/eV, ahead of base HamGNN (1.697 eV) and DeepH-pack (1.925 eV).

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Coverage note**：The reported results cover three settings: Hamiltonian reconstruction, compositional out-of-distribution evaluation, and property prediction (Table 7 is in Section 5.3). The compared models are DeepH-pack, HamGNN (Base), and HamGNN (FT).

Sources: [1](https://arxiv.org/html/2611.12509) (accessed 2026-12-15)

## Contact

**Public email**：Emails listed in the paper: huangyw66@mail2.sysu.edu.cn, chenp85@mail.sysu.edu.cn (corresponding author Pin Chen), luyutong@mail.sysu.edu.cn

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Code discussion**：Issues page of the official code repository: https://github.com/WendyYW/UniHam/issues

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.12509

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Checksum**：bd053b3cb8ec9d08ed5064f8bf4bcae554fc9a5e3fe8db9f965262e172bd1b0a

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**File size**：17788071

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.12509) [2](https://arxiv.org/pdf/2611.12509) [3](https://github.com/WendyYW/UniHam) (accessed 2026-11-16)

**Other documents**：The repository also includes LICENSE (the full MIT license text), requirements.txt (dependency list), benchmark/README.md (evaluation guide), model/DeepH/README.md (notes on DeepH), and model/hamgnn_modifications/README.md (description of changes to HamGNN).

Sources: [1](https://raw.githubusercontent.com/WendyYW/UniHam/main/README.md) [2](https://raw.githubusercontent.com/WendyYW/UniHam/main/benchmark/README.md) [3](https://raw.githubusercontent.com/WendyYW/UniHam/main/LICENSE) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 22 fields from the official release pages.
