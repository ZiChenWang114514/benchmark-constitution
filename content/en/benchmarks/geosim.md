# GeoSim

A geodynamics surrogate benchmark of 237 high-resolution 2D I2VIS mantle-plume trajectories with six coupled fields (density, pressure, temperature, viscosity and two velocity components), split by trajectory. The paper finds a clear scalar-velocity gap and that short-window accuracy does not guarantee stable rollout.

## Basic information

**Short name**：GeoSim

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Full name**：GeoSim: Benchmarking Multi-Field Neural Operators for Geodynamics

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Version**：arXiv:2611.04517v1; 237 mantle-plume trajectories

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Paper version**：arXiv:2611.04517v1 (first submitted 2026-11-03)

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Release date**：2026-11-03

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Section**：Earth and astronomy

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Tags**：geodynamics; mantle plumes; neural operators; surrogate models

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**License**：The paper is posted on arXiv under CC BY-NC-ND 4.0. The Hugging Face dataset declares CC BY 4.0.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Paper or report**：https://arxiv.org/abs/2611.04517

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Code**：There are two official code locations. The GitHub repository is https://github.com/sea-dragon1/geosim-plume; its README says it accompanies a manuscript submitted to Geoscientific Model Development, names Hailong Liu as copyright holder, and provides a reproduction guide for the GeoSim-Plume1 and GeoSim-Plume2 subsets. The code archive is Zenodo record v1.0.0, with DOI 10.5281/zenodo.24110606.

Sources: [1](https://github.com/sea-dragon1/geosim-plume) [2](https://zenodo.org/records/24110606) (accessed 2026-12-15)

**Dataset**：https://huggingface.co/datasets/irenier/GeoSim

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://github.com/sea-dragon1/geosim-plume) [3](https://huggingface.co/datasets/irenier/GeoSim) [4](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Paper title**：GeoSim: Benchmarking Multi-Field Neural Operators for Geodynamics

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

## Origin and maintenance

**Initiators**：Department of Mathematical Sciences, Tsinghua University

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Partners**：State Key Laboratory of Earthquake Dynamics, Institute of Geology, China Earthquake Administration; School of Resources and Environment, University of Electronic Science and Technology of China

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Authors**：Hailong Liu, Dinghui Yang, Mengxue Liu, Rui Qi, Meng Zhao, Yihang Tang, Jin Wen, Zhilong Fang (8 authors)

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Maintainer**：The official pages name no maintainer or contact person. The creator of both the Zenodo dataset record and the Zenodo code record is Hailong Liu of Tsinghua University, and the Hugging Face data card shows only the account irenier, with no contact information.

Sources: [1](https://zenodo.org/records/24051319) [2](https://zenodo.org/records/24110606) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://huggingface.co/datasets/irenier/GeoSim) [3](https://zenodo.org/records/24051319) [4](https://zenodo.org/records/24110606) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Tests whether surrogates predict all coupled physical fields, especially velocity, with comparable fidelity, and whether short-window accuracy persists under autonomous long-horizon rollout.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Gap in prior benchmarks**：The paper notes that a surrogate can reproduce slowly varying scalar fields while missing the system's motion, and short-horizon accuracy may not survive autonomous rollout; WeatherBench and ClimSim serve weather and climate, but multi-field operator learning in geodynamics lacked a counterpart.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

## Construction

**Question sources**：High-resolution 2D mantle-plume simulations generated with I2VIS on a 1150 x 660 km domain with a 401 x 309 nonuniform Eulerian grid, with controlled parameter variation and physical timestamps.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Author background**：The paper lists the eight authors with their affiliations but does not describe their backgrounds separately. The creator of the Zenodo dataset and code records, Hailong Liu, is affiliated with Tsinghua University.

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Review process**：The arXiv page shows no journal reference and no peer-review status, and the paper does not describe an external review or independent validation process. The GitHub README says the code accompanies a manuscript submitted to Geoscientific Model Development, titled “GeoSim: A Reproducible Benchmark Dataset and Multi-Field Graph Neural Operator for Mantle-Plume Dynamics”. The Zenodo dataset record instead says the journal manuscript is still in preparation and has no DOI yet.

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://github.com/sea-dragon1/geosim-plume) [3](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Quality control**：Checkpoints are selected by validation MSE, early stopping does not use test data, no hyperparameter search was run, and no evaluated prediction became non-finite. A spot check of eight trajectories per training file found no non-finite values and strictly increasing timestamps, coordinate arrays were replaced with verified solver grid metadata, and the paper reports no grid-refinement or convergence study. Conservation checks show integrated fields preserved to float32-level error, with kinetic-energy ratios of 0.94 for Plume1 and 0.85 for Plume2. The sampler's outputs were recomputed and agree with the inputs that were kept, and reproducing the Sobol design depends on SciPy 1.10.1.

Sources: [1](https://arxiv.org/html/2611.04517) (accessed 2026-12-15)

**Decontamination**：The paper and data card do not describe a decontamination or pretraining-corpus deduplication procedure. Two practices relate to preventing test leakage: the split is made at the trajectory level, and model selection uses only validation MSE rather than early stopping on the test set.

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-12-15)

## Data format

**Size**：237 trajectories in two parameter regimes (GeoSim-Plume1 with 109, GeoSim-Plume2 with 128), each with six fields: density, pressure, temperature, log viscosity and horizontal and vertical velocity

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Question types**：Short-window multi-field prediction (10 input states to the next 10) and autonomous long-horizon rollout

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Modalities**：2D multi-field gridded data

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Languages**：The Hugging Face data card and the Zenodo dataset record both list English as the language. The data files consist of numerical arrays and coordinates, with no natural-language text.

Sources: [1](https://huggingface.co/datasets/irenier/GeoSim) [2](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Difficulty**：Predicting the velocity components is far harder than predicting the scalar fields, which the paper describes as a pronounced “scalar–velocity gap”. Scalar fields are reconstructed accurately, while velocity errors remain large. Long-horizon rollout stability is unsolved, and none of the evaluated models satisfies the stability criterion across the whole rollout.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/html/2611.04517) (accessed 2026-12-15)

**Public and hidden split**：Splits are at the trajectory level, so frames from one simulation never cross training and evaluation; splits are fixed.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

## Evaluation

**Metrics**：Field-wise trajectory-averaged relative L2 error; autonomous rollout stability

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Scoring**：All models use the same trajectory splits, the same 128 x 128 representation and the same 10-to-10 prediction task.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Prompt settings**：The benchmark involves no text prompts. Model inputs are normalized field histories, spatial coordinates, conditioning variables, and physical timestamps. Training uses the first 20 frames of each training trajectory, and the 21st frame is used for the time axis and the canonical evaluation.

Sources: [1](https://arxiv.org/html/2611.04517) (accessed 2026-12-15)

**Official scripts**：Official evaluation scripts are released with the code. The reproduction guide in the GitHub repository https://github.com/sea-dragon1/geosim-plume offers three paths: regenerating tables and figures from the shipped results, re-evaluating the released checkpoints, and retraining from scratch. The Zenodo code record v1.0.0 contains evaluation and plotting scripts and 24 trained checkpoints.

Sources: [1](https://github.com/sea-dragon1/geosim-plume) [2](https://zenodo.org/records/24110606) [3](https://arxiv.org/html/2611.04517) (accessed 2026-12-15)

**Comparability note**：External baselines FNO, GNOT and Transolver use their own MSE objectives, while the graph models (the independent-field MPNN and MFGNO) use a per-field relative L2 objective, so cross-protocol comparisons are not isolated architecture effects. Plume1 results use three prespecified random seeds, and Plume2 uses a single seed that the paper treats as complementary evidence.

Sources: [1](https://arxiv.org/html/2611.04517) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/sea-dragon1/geosim-plume) [2](https://zenodo.org/records/24110606) (accessed 2026-12-15)

**Latest data version**：The Zenodo dataset record has version 1.0, DOI 10.5281/zenodo.24051319, and was published on November 8, 2026; its Versions list is empty. The Hugging Face data card gives no version number or changelog.

Sources: [1](https://zenodo.org/records/24051319) [2](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-03 08:43:06 UTC.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Saturation**：Not saturated; the paper finds a substantial scalar-velocity prediction gap, and strong short-window accuracy does not imply stable rollout.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Contamination and disputes**：The limitations note that the data cover only 2D mantle-plume dynamics over a finite range of plume temperatures and lithospheric thicknesses, with trajectories that are expensive but modest in scale.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://huggingface.co/datasets/irenier/GeoSim) [3](https://zenodo.org/records/24051319) [4](https://github.com/sea-dragon1/geosim-plume) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-16

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://github.com/sea-dragon1/geosim-plume) [3](https://huggingface.co/datasets/irenier/GeoSim) [4](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Results snapshot**：Author-run. Under a fixed per-field objective, the authors' MFGNO cuts horizontal and vertical velocity errors by 58.4% and 38.5% relative to an independent-field graph model, which remains better on several scalar fields.

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Coverage note**：No official leaderboard is published, so there is no leaderboard coverage note. The paper's comparisons cover Persistence, FNO, GNOT, Transolver, the independent-field MPNN and MFGNO, and report results for both GeoSim-Plume1 and GeoSim-Plume2. The controlled ablation compares an independent-field model, a joint model without the difference input, and the full MFGNO.

Sources: [1](https://arxiv.org/html/2611.04517) [2](https://zenodo.org/records/24051319) (accessed 2026-12-15)

## Contact

**Public email**：Emails listed in the paper: ydh@mail.tsinghua.edu.cn (corresponding author Dinghui Yang), liuhl23@mails.tsinghua.edu.cn

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Code discussion**：The GitHub repository https://github.com/sea-dragon1/geosim-plume has Issues and Pull requests tabs, and the README does not explain how to use them.

Sources: [1](https://github.com/sea-dragon1/geosim-plume) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://huggingface.co/datasets/irenier/GeoSim) [3](https://github.com/sea-dragon1/geosim-plume) [4](https://zenodo.org/records/24051319) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://huggingface.co/datasets/irenier/GeoSim) [2](https://github.com/sea-dragon1/geosim-plume) [3](https://zenodo.org/records/24051319) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.04517

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Checksum**：43991fc306b7233478e3d3a9621b6d2ce9d0d74d6ab550d168beaf45bd461fe1

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**File size**：1202564

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.04517) [2](https://arxiv.org/pdf/2611.04517) [3](https://huggingface.co/datasets/irenier/GeoSim) (accessed 2026-11-16)

**Other documents**：The Zenodo dataset record includes checksum files, split manifests and README files. The Zenodo code record includes a README and a PERMISSIONS file. arXiv also provides a TeX source archive at https://arxiv.org/src/2611.04517.

Sources: [1](https://zenodo.org/records/24051319) [2](https://zenodo.org/records/24110606) [3](https://arxiv.org/abs/2611.04517) (accessed 2026-12-15)

## Changelog

2026-11-16: Latest review; 2026-12-15: Filled 21 fields from the official release pages.
