# BioBasicsBench

Measures whether agents can interpret raw data from routine wet-lab work, identify errors, and recognize when the evidence cannot support a conclusion.

## Basic information

**Short name**：BioBasicsBench

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Full name**：BioBasicsBench

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Version**：The version described on the official page dated 6 Nov 2026

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Paper version**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Release date**：2026-11-06

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Section**：Biology and medicine

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Tags**：湿实验；实验数据判读

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**License**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Paper or report**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Code**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Homepage**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Paper title**：No separate paper has been published. The official page is titled "Measuring how AI agents handle everyday wet-lab science" and is labeled "Publication".

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Origin and maintenance

**Initiators**：OpenAI and Ligo. The page describes Ligo as a biotechnology company focused on enzyme design.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Partners**：The collaborating organization is Ligo, which the page describes as a biotechnology company focused on enzyme design. The benchmark was developed by OpenAI with Ligo. The page lists no other partners.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Authors**：OpenAI is the only author listed on the page. No individual authors or contributors are named.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Maintainer**：OpenAI

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Funders**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Interpret raw experimental data, identify errors, and judge whether the evidence can support a conclusion.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Gap in prior benchmarks**：The page says benchmarks built from charts and images selected for papers can miss failed experiments, ambiguous images, and conflicting observations in wet-lab work.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

## Construction

**Question sources**：Scientists created the tasks from data in their own experiments and wrote grading criteria for each question.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Author background**：The tasks were written by scientists. External review was done by a PhD-level scientist working in a wet lab.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Review process**：Each task had an internal review by a Ligo scientist who had not written it, an external review by a PhD-level wet-lab scientist, and a final internal review.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Quality control**：Reviewers checked the prompt, the experimental evidence, the rubric, the author notes, and a graded model attempt.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Decontamination**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Data format

**Size**：100 tasks, in protein methods, imaging and cytometry, quantification and assays, nucleic acid methods, and molecular cloning.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Question types**：Agents return a structured answer with the requested conclusion, measurement, or recommendation, and supporting reasoning where required.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Modalities**：Raw evidence such as gel and blot images, plate photographs, microscopy stacks, sequencing reads, plate-reader exports, and videos of bench work.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Languages**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Difficulty**：Tasks range from reading the molecular weight of a DNA sample in a gel to detailed assay analysis. The page says all of them are routine work a wet-lab scientist should be able to complete reliably.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Public and hidden split**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Evaluation

**Metrics**：Mean reward, the average task score as a percentage of the available credit.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Scoring**：Credit is assigned against individual rubric criteria, so a correct conclusion can be distinguished from a partly correct analysis.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Prompt settings**：The page reports seven models and 37 model and reasoning-effort settings, with five attempts on each of the 100 tasks per setting.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Official scripts**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Comparability note**：The scores on the page are reported by OpenAI, not by an independent re-evaluation.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Latest data version**：The version described on the official page dated 6 Nov 2026

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Paper revisions**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Saturation**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Contamination and disputes**：The page does not mention contamination or decontamination checks. The limitations it lists are: an assumption overrode control-based interpretation, leading to the wrong colonies being selected in a colony PCR; a microscopy conclusion discounted contradictory observations; and colony counts on one plate were overcounted by about 12%. The scores are results OpenAI reported on its own page, and the page does not mention independent verification.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Related benchmarks**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-06

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Official board**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Third-party board**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Results snapshot**：In the xhigh table on the page, GPT-6 Astra has a mean reward of 66.7% and GPT-5.6 Sol has 43.8%.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Coverage note**：These are results the vendor reports on its own page.

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

## Contact

**Public email**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**File size**：Unverified

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Folder**：Unverified

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

**Other documents**：https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/

Sources: [1](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science/) (accessed 2026-11-08)

## Changelog

2026-11-08: Latest review; 2026-12-15: Filled 23 fields from the official release pages.
