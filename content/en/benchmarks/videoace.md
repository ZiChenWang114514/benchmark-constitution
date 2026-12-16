# VideoACE

VideoACE uses 1,000 fine-grained action questions on 100 high-frame-rate videos to compare single-pass observation, autonomous tool use and user feedback. In the authors' runs, Gemini 4 Argon reaches 88.1% with tool use, and Gemini 3.6 Flash has the largest gain, 14.2 points; no official data or code link could be verified.

## Basic information

**Short name**：VideoACE

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Full name**：VideoACE: a benchmark of agentic video understanding through high-frame-rate actions

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Version**：arXiv:2611.24184v1; 100 videos, 1,000 four-choice questions and six categories of fine-grained action understanding

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Paper version**：arXiv:2611.24184v1（2026-11-18）

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Release date**：2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Section**：Multimodal

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Tags**：Agentic video understanding; High-frame-rate action understanding; Interactive video observation

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**License**：The paper is distributed on arXiv under the arXiv non-exclusive distribution license; no code or data license is stated in the paper, and no resolvable official repository was found

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Paper or report**：https://arxiv.org/abs/2611.24184

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) [3](https://github.com/search?q=VideoACE&type=repositories) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) [3](https://huggingface.co/datasets?search=VideoACE) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Paper title**：VideoACE: Benchmarking Agentic Video Understanding through High-Frame-Rate Actions

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Origin and maintenance

**Initiators**：KlingAI Research

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Partners**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Authors**：Luoyuan Zhang, Xuanyu Zheng, Yancheng Long, Haoyang Xu, Bin Wen and Tingting Gao; four authors are marked as equal contributors, the corresponding authors are Xuanyu Zheng and Bin Wen, and the project lead is Xuanyu Zheng. Zhang's work was conducted during an internship at KlingAI

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether a model can actively gather evidence in a video environment that supports sustained interaction: using video inspection tools to adjust temporal coverage, sampling density and spatial detail, and revisiting evidence and revising judgements under hints from a user simulator, so that opportunities for interaction improve high-frame-rate, fine-grained action understanding

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Gap in prior benchmarks**：The paper argues that existing video question-answering and broad video-understanding benchmarks usually score answers from a fixed observation of the video, and therefore cannot measure whether models turn opportunities for further observation into better understanding

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Construction

**Question sources**：100 videos are curated from an online library of high-resolution, high-frame-rate footage; the source library has 800 videos spanning film fights, combat sports, martial arts, team sports, fast non-contact sports, dance, drama action, single-person motion and animation or game footage, with a cap of six clips per channel. Each video contributes ten four-choice questions, for 1,000 questions and 5,744 seconds of footage. The six types have 75 binding, 165 interaction, 227 order, 84 counting, 132 spatial and 317 transient items. The median evidence window is 0.90 seconds; 307 questions are annotated at 24 frames per second and 693 at 8 frames per second. Answer letters are balanced to 250 instances each

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Author background**：The authors are affiliated with KlingAI Research; one equal first author's work was conducted during an internship there

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Review process**：Questions are rewritten to reduce the shortcut of choosing the longest option, cutting the strictly-longest-key rate from 42.7% to 8.5%. User hints are screened against answer leakage: the task artifact provides position hints for 999 questions and visual focus cues for 682; hint release never depends on correctness, and the simulator never reveals whether an option is correct

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Quality control**：Of the 1,000 questions, 991 are rewritten in one round and nine need a second. An appendix describes leakage and task-consistency checks: the simulator artifact's options and answer keys match the primary question bank exactly, while stems are rewritten to remove explicit temporal references

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Decontamination**：Hints, evidence annotations and answer keys are withheld from the model in the main evaluation; user hints are screened against answer leakage. No decontamination against a pretraining corpus is reported

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Data format

**Size**：100 videos, 1,000 four-choice questions and 5,744 seconds of footage; questions are grouped four, three and three per video, yielding 300 groups. The source library has 800 videos, of which 100 are curated for the benchmark

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Question types**：Fine-grained action multiple-choice questions on actor binding, who acts on whom, temporal order, repetition counting, spatial direction and transient motion. Evaluation settings are single-pass observation, autonomous tool use, and tool use with user feedback

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Modalities**：High-frame-rate video, text questions and optional user hints

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Languages**：English

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Difficulty**：Counting is hardest under single-pass observation, at 36.9% to 45.2% accuracy; the 307 questions annotated at 24 frames per second have lower single-pass accuracy than the 693 annotated at 8 frames per second

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Public and hidden split**：All 1,000 questions are used to report accuracy; evidence annotations and answer keys are withheld from the evaluated model. The official data-release URL is unverified

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Evaluation

**Metrics**：The primary metrics are accuracy on the 1,000 questions and the percentage-point gain of autonomous tool use over single-pass observation. The feedback setting also reports first- and final-outer-turn accuracy on the same set, carrying the final answer forward when an episode ends early

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Scoring**：Exact match on four-choice questions. In the feedback setting, a reported window counts as located when it overlaps the annotated evidence interval by at least half and is no longer than max(10 seconds, three times the evidence length). Interaction ends when hints are exhausted or after four outer turns

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Prompt settings**：The single-pass setting gives the complete clip at 1 frame per second and allows one answer. Autonomous tool use gives the same overview plus video tools, so the model can adjust temporal range, frame rate and spatial detail. The feedback setting has a user simulator issue tighter temporal pointers and visual focus cues from the reported evidence, without revealing correctness. Gemini and Qwen backends encode frame-rate requests differently, as noted in the appendix

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) [3](https://github.com/search?q=VideoACE&type=repositories) (accessed 2026-12-15)

**Comparability note**：The shared tool interface is the same, but models differ in how much they gain from interaction. Temporal references in the original stems are kept in the single-pass and autonomous tool-use settings and rewritten in the simulator artifact. The paper also builds a vanilla contrast set of 1,000 questions on the same 100 source videos, covering broader questions, to show how item design changes the evidence required; it is not the main leaderboard

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) [3](https://github.com/search?q=VideoACE&type=repositories) (accessed 2026-12-15)

**Latest data version**：The version described in paper v1; the manuscript date is 18 November 2026

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Paper revisions**：v1 submitted on 2026-11-18

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Saturation**：Not saturated: single-pass accuracy ranges from 56.3% to 80.8%; with autonomous tool use it ranges from 59.3% to 88.1%, with gains of 3.0 to 14.2 percentage points. The strongest single-pass model is not the one with the largest gain

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Contamination and disputes**：No resolvable official code or data link was found in the paper or the fetched pages. Some models stop after one tool-use round in more than half of the question groups and gain little; Qwen3.7-Flash even falls below its single-pass score on transient details

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Related benchmarks**：The paper mentions an independently constructed 1,000-question vanilla contrast set on the same 100 source videos, used for a design comparison rather than as a separately released second benchmark

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Leaderboard snapshot

**Snapshot date**：2026-11-22

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Results snapshot**：Table 2 in the paper reports five models on all 1,000 questions: Gemini 4 Argon scores 80.8% single-pass and 88.1% with tool use, a gain of 7.3 points; Gemini 3.8 Flash scores 75.4% and 86.4%, a gain of 11.0; Gemini 3.6 Flash scores 65.6% and 79.8%, a gain of 14.2, the largest; Qwen3.8-Flash scores 63.5% and 76.2%, a gain of 12.7; Qwen3.7-Flash scores 56.3% and 59.3%, a gain of 3.0. In the tool-plus-feedback setting, Gemini 4 Argon rises from 84.8% to 87.1% by the final turn. These figures are the authors' own runs

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Coverage note**：All results are the authors' own runs; five models are evaluated in single-pass observation, autonomous tool use and tool use with user feedback

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) [3](https://github.com/search?q=VideoACE&type=repositories) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/html/2611.24184v1) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.24184

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Checksum**：3ddb6e17929c64a5e7aee0a5c21ccbf9783416ccc3194754613913b544eb5449

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**File size**：3983711

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.24184) [2](https://arxiv.org/pdf/2611.24184) (accessed 2026-11-22)

**Other documents**：Besides the paper PDF, the arXiv page also offers a TeX source archive at https://arxiv.org/src/2611.24184. No other original files were found.

Sources: [1](https://arxiv.org/abs/2611.24184) (accessed 2026-12-15)

## Changelog

2026-11-22: Initial filing; 2026-12-15: Filled 14 fields from the official release pages.
