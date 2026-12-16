# ALiBi-Bench

Asks models to combine geographic evidence across locations with event-defined temporal constraints and retrieve every qualifying activity occurrence in city-scale video. The paper calls the task compositional geo-temporal grounding.

## Basic information

**Short name**：ALiBi-Bench

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Full name**：ALiBi-Bench: an activity-linked inter-location benchmark for compositional geo-temporal grounding in urban scenes

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Version**：arXiv:2612.13455v1

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Paper version**：arXiv:2612.13455v1（2026-12-08）

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Release date**：2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Tags**：urban video; geo-temporal composition; activity intervals

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**License**：The arXiv page shows the arXiv non-exclusive distribution license 1.0, not a Creative Commons license

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Paper or report**：https://arxiv.org/abs/2612.13455

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Homepage**：https://alibibenchprojectpage.vercel.app/

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-11)

**Paper title**：ALiBi-Bench: Activity-Linked Inter-location Benchmark for Compositional Geo-Temporal Grounding in Urban Scenes

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

## Origin and maintenance

**Initiators**：Keio University

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Partners**：The University of Tokyo

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Authors**：Kei Katsumata and Hina Kogure (equal contribution), Komei Sugiura, Taiki Miyanishi

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Funders**：The acknowledgments state partial support from JSPS KAKENHI (grant number 25K03177), JST PRESTO (JPMJPR22P8), JST Moonshot, and JST BOOST (JPMJBS2409).

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Compose spatial and temporal evidence and retrieve every qualifying activity interval in city-scale video

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Gap in prior benchmarks**：The paper treats activity-linked geo-temporal grounding across locations as an underexplored video-understanding capability

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

## Construction

**Question sources**：The videos are front-camera recordings from nuPlan, paired with HD maps and object annotations. They come from four cities (Las Vegas, Boston, Pittsburgh, and Singapore) on two continents. FiRM generates the queries automatically, and the generator sees the video, the map, and a 4D scene graph built from the annotations, which the evaluated models do not receive.

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Author background**：The paper gives only the authors' affiliations, Keio University and the University of Tokyo, and describes no other background for the authors or the annotators.

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Review process**：Construction has two phases. Phase 1 refines the generation framework (meta-harness) using verifier decisions and solver failures, and phase 2 produces the final queries once the framework is frozen. Solver outcomes never accept or reject an individual query. GPT-6.1 Sol serves as generator, verifier, and solver, each in a separate call with an independent context.

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Quality control**：Manual checks cover grounding correctness, query uniqueness, answerability, and ground-truth correctness. Two annotators verified 200 queries and separately served as the human reference on a 200-query subset. Ground truth agrees with human annotation on 96.5% of queries at tIoU 0.5 and 93.3% at tIoU 0.75, with mIoU agreement of 93.0%. Agreement between the two annotators is 93.0% at tIoU 0.5 and 88.0% at tIoU 0.75, with mIoU agreement of 92.2%, and Gwet’s AC1 on verification outcomes is 0.925 and 0.880.

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Data format

**Size**：The benchmark has 3,509 queries over 457 city-scale videos totaling 69.0 hours. Most videos carry 5 to 9 queries, the longest video runs 49.7 minutes, and 92 videos exceed 12 minutes. The paper does not report the total number of activity intervals. The 100, 200, and 300-query figures in the paper refer to experimental subsets, not official splits.

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Question types**：There are ten query operations in four categories: window-based selection has full containment (626), overlap retrieval (518), onset selection (420), boundary straddling (318), and window coverage (311), together 62.5%; ordinal selection has 333 queries (9.5%); state composition has intersection (429), union (53), and difference (112), together 16.9%; and referent event has 389 queries (11.1%). By geographic scope, 714 queries are local, 1,629 are road-layout, and 1,166 are cross-location. Empty-answer queries make up 2.4%.

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Modalities**：City-scale video and geographic evidence

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Languages**：Queries are in English. They average 66.3 words (median 65, range 23 to 141), and the vocabulary contains 4,260 distinct words.

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Difficulty**：Queries require between 3 and 25 reasoning steps, with a median of 10. 79.7% of queries need road-network or cross-location reasoning. Empty-answer queries make up 2.4%, and 20.8% of non-empty answers contain two or more intervals, up to eight. The project page reports that Claude Fable 5.2 reaches 61.5% accuracy on queries with at most 9 reasoning steps and 34.2% on queries with 14 or more.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Evaluation

**Metrics**：The benchmark reports GAcc@θ, F1@θ, mIoU, and Viol., with GAcc@0.5 as the primary metric. tIoU is computed on sets of inclusive integer seconds, and predicted and ground-truth intervals are matched one to one by maximum bipartite matching at threshold θ. F1@θ equals 2TP divided by (N_GT plus N_pred), and mIoU averages, over ground-truth intervals, the tIoU with each interval's best-matching prediction. Viol. is the fraction of predicted intervals on full-containment queries that fall outside the event window, and F1 and mIoU are macro-averaged over positive queries.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Scoring**：GAcc@θ scores each query as correct or incorrect. A positive query is correct only when every ground-truth interval is matched and the number of predictions equals the number of ground-truth intervals. A negative query is correct only when the model explicitly returns an empty set. Abstentions score zero on every metric, invalid outputs count as incorrect, and outputs are parsed into integer-second intervals before scoring.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Prompt settings**：The default input is the English query, shared answer rules, the map as an image, and the full video sampled at 1 FPS. Models whose context cannot hold every frame receive 64 or 512 uniformly sampled frames. No scene graph, ground truth, construction record, or tools are given. The full prompt text is not given in the paper.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Comparability note**：Points relevant to comparability include the following. Models run under different frame settings (1 FPS, 64 frames, or 512 frames). At 64 frames, 59.2% of answer intervals last at most 5 seconds, so short occurrences can fall between sampled frames. GPT-6.1 Sol served as generator, verifier, and solver during construction, and the paper argues that the difficulty is not specific to it, since Claude Opus 5.5, which took no part in construction, scores lower.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Latest data version**：arXiv:2612.13455v1

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Paper revisions**：v1: arXiv version dated 2026-12-08

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Saturation**：The paper states that none of the evaluated models reliably finds the complete answer set. The highest GAcc@0.5 is 48.19% (Claude Fable 5.2), while humans reach 89.00% on the 200-query subset. An always-empty baseline scores 2.39%.

Sources: [1](https://arxiv.org/html/2612.13455v1) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Contamination and disputes**：The paper does not discuss data contamination. On disputes, it states that a disagreement does not necessarily indicate a ground-truth error, and ground truth matches human annotation on 96.5% of queries at tIoU 0.5.

Sources: [1](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-12-11

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Official board**：Not disclosed

Sources: [1](https://alibibenchprojectpage.vercel.app/) [2](https://arxiv.org/html/2612.13455v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/html/2612.13455v1) [3](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Results snapshot**：The paper names Claude Fable 5.2 and GPT-6 Astra while discussing query generation. Temporal IoU and full-retrieval rates were not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Coverage note**：The model score table was not transcribed in this filing

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

## Contact

**Public email**：ke59ka77@keio.jp；hina.chick1717@keio.jp；komei.sugiura@keio.jp；taiki.miyanishi@weblab.t.u-tokyo.ac.jp

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2612.13455

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Checksum**：a54f3b7a336cf79c9a41940869b7f9c46a26d2d6919b8cdb50abdd6bbac05764

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**File size**：12890956

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://arxiv.org/pdf/2612.13455) (accessed 2026-12-11)

**Other documents**：The arXiv page offers the paper as PDF, HTML (experimental), and TeX source. The project page gives a BibTeX entry with the key katsumata2026alibibench and lists the paper as under review.

Sources: [1](https://arxiv.org/abs/2612.13455) [2](https://alibibenchprojectpage.vercel.app/) (accessed 2026-12-15)

## Changelog

2026-12-11: Initial filing; 2026-12-11: Filled in the project-page URL that was split across lines in the paper.; 2026-12-15: Filled 28 fields from the official release pages.
