# PhyDEX

A throwing benchmark of physical reasoning for vision-language-action models, with 35,000 trajectories, nine tasks and 100 scenes, requiring inference of mass, centre of mass and friction. The authors report overall average success rates of 0.9%, 0.2% and 2.4% for GR00T N1.7, DynamicVLA and ForceVLA.

## Basic information

**Short name**：PhyDEX

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Full name**：PhyDEX: a benchmark for physical reasoning in vision-language-action models via dynamic extrinsic dexterity

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Version**：arXiv:2611.26565v1; 35,000 trajectories (143 hours), nine tasks and 100 scenes

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Paper version**：arXiv:2611.26565v1 (2026-11-19)

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Release date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Section**：机器人与具身

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Tags**：Vision-language-action models; Throwing manipulation; Physical reasoning; Extrinsic dexterity

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under CC-BY-4.0; no licence for the data or code is stated in the paper

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.26565

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Code**：The official code is the GitHub repository voanhhao3830/PhyDEX, which the project page links to. The README states that this release covers simulated tasks and automatic data generation. The code is built on Isaac Sim, Isaac Lab, RoboCasa, GraspGen-X, cuRobo, and LeRobot.

Sources: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://uark-aicv.github.io/PhyDEX/) (accessed 2026-12-15)

**Dataset**：The dataset is hosted on Hugging Face at https://huggingface.co/datasets/haov3830/PhyDEX, and both the project page and the GitHub README point to it. The dataset card has not been filled in yet. The page lists about 35.4k episodes at 10 fps with 3 cameras, and the videos use AV1 encoding at 352×256. The paper states that successful trajectories are saved in the LeRobot standard format.

Sources: [1](https://huggingface.co/datasets/haov3830/PhyDEX) [2](https://github.com/voanhhao3830/PhyDEX) [3](https://arxiv.org/html/2611.26565) (accessed 2026-12-15)

**Homepage**：The paper gives the project page https://uark-aicv.github.io/PhyDEX/

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Paper title**：PhyDEX: A Benchmark for Physical Reasoning in Vision-Language-Action Models via Dynamic Extrinsic Dexterity

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：AICV Lab at the University of Arkansas, VinUniversity, the University of Stuttgart, DFKI, the Max Planck Research School for Intelligent Systems and the University of Liverpool

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Partners**：Unverified

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Authors**：Hao Vo, Taisei Hanyu, Yuki Ikebe, Pham Tri Quang, Sreevenkata Anjani Tishita Godavarthi, Nghi D. Q. Bui, Daniel Sonntag, Chase Rainwater, Duy Minh Ho Nguyen, Anh Nguyen and Ngan Le; Hao Vo, Taisei Hanyu and Yuki Ikebe contributed equally

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Maintainer**：The page does not name a maintainer. The code repository is owned by the GitHub account voanhhao3830, and the dataset is owned by the Hugging Face personal account haov3830.

Sources: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://huggingface.co/datasets/haov3830/PhyDEX) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/html/2611.26565) [3](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether vision-language-action models can infer physical properties such as mass, centre of mass and friction, and perform dynamic extrinsic dexterity, when throwing an object to a destination beyond the kinematic workspace; the tasks cover uniform, irregular and dynamic-mass objects and static, multiple and moving destinations

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing vision-language-action evaluations mainly test gripper–object contact and largely ignore how objects interact with the environment through gravity, friction, inertia and mass distribution, so it remains unclear whether policies truly understand physics or merely interpolate training data

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

## Construction

**Question sources**：Data are generated by a scalable, fully automatic simulation pipeline that combines grasp generation, motion planning and closed-loop throw optimisation under randomised physical properties, including mass scaled in [0.5, 2.0] and centre-of-mass offsets of up to 15 mm along each axis

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Author background**：The authors are at AICV Lab at the University of Arkansas, VinUniversity, the University of Stuttgart, DFKI, the Max Planck Research School for Intelligent Systems and the University of Liverpool

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Review process**：Three representative policies, GR00T N1.7, DynamicVLA and ForceVLA, are evaluated, with the same failure patterns reported on a humanoid robot and in the real world; an ablation also provides ground-truth physical properties

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Quality control**：The pipeline decouples asset specification, skill policies, task composition and rendering; plans must satisfy joint, velocity, acceleration and destination-opening constraints, and a new grasp or aim offset is used when a throw is infeasible

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Decontamination**：The data are newly generated simulation trajectories; the paper does not describe a de-overlap procedure against model pretraining data

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

## Data format

**Size**：35,000 trajectories (written as 35K in the paper) totalling 143 hours, across nine throwing tasks and 100 scenes

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Question types**：Language-conditioned throwing, scored by whether the object is delivered to the destination, and grouped by object type and destination type

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Modalities**：Visual observations, language instructions and robot actions; some models also use force sensing

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Difficulty**：The authors say current policies have average success rates below 3%, and that injecting ground-truth physical properties substantially improves throwing uniform objects to a static single destination

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.26565) [2](https://huggingface.co/datasets/haov3830/PhyDEX) (accessed 2026-12-15)

## Evaluation

**Metrics**：Task success rate, reported overall and grouped by destination type and object type

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Scoring**：Success is defined by whether the object reaches the target opening; the paper reports overall average success and grouped rates such as static or multiple destinations

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Prompt settings**：Representative vision-language-action policies are fine-tuned and evaluated in closed loop; providing ground-truth physical properties is an analysis ablation rather than the default input of the main protocol

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Official scripts**：Not disclosed

Sources: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://arxiv.org/html/2611.26565) (accessed 2026-12-15)

**Comparability note**：The project page given in the paper, https://uark-aicv.github.io/PhyDEX/, returned 404 on 2026-11-22, and related GitHub probes also returned 404, so official code and data URLs are unverified; the abstract says success rates below 3% and the introduction also mentions below 10%, while the main table’s overall averages are 0.9%, 0.2% and 2.4%, so quoted figures should cite the source table

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://uark-aicv.github.io/PhyDEX/) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-19

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Saturation**：Not saturated: the three representative policies have overall average success rates of 0.9%, 0.2% and 2.4%, all below 3%

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Contamination and disputes**：The authors attribute the main bottlenecks to limited robustness of pretrained models, which causes most failures before the throw, and to physical blindness; providing ground-truth physical properties roughly doubles success

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.26565) [2](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) [3](https://huggingface.co/datasets/haov3830/PhyDEX) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Results snapshot**：Reported in the paper: GR00T N1.7, DynamicVLA and ForceVLA obtain overall average success rates of 0.9%, 0.2% and 2.4%. On multiple destinations, ForceVLA scores 10%, GR00T N1.7 2% and DynamicVLA 0%. Experiments on a humanoid robot and in the real world show the same failure patterns. Results are author-reported

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Coverage note**：All results are the authors’ own runs; the main comparison covers three vision-language-action policies, with additional humanoid and real-world experiments

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://uark-aicv.github.io/PhyDEX/) [3](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

**Code discussion**：The code repository at https://github.com/voanhhao3830/PhyDEX has an Issues page, which currently lists no open issues. The README does not explain how to file an issue or start a discussion.

Sources: [1](https://github.com/voanhhao3830/PhyDEX) [2](https://github.com/voanhhao3830/PhyDEX/issues) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://uark-aicv.github.io/PhyDEX/) [2](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.26565

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Checksum**：2ab3939c66583ba96a045115cd5a10e99100862242c6b60dadb084001caae21f

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**File size**：16826304

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/pdf/2611.26565) (accessed 2026-11-22)

**Other documents**：Besides the PDF, arXiv provides a TeX source archive at https://arxiv.org/src/2611.26565 and an HTML version at https://arxiv.org/html/2611.26565v1. The project page and the GitHub README each provide a BibTeX citation entry.

Sources: [1](https://arxiv.org/abs/2611.26565) [2](https://arxiv.org/html/2611.26565v1) [3](https://uark-aicv.github.io/PhyDEX/) [4](https://github.com/voanhhao3830/PhyDEX) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 13 fields from the official release pages.
