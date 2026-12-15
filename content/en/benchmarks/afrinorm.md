# AfriNORM

AfriNORM evaluates normative reasoning about African cultural norms and taboos with scenario-based multiple-choice questions. The current release is a Yoruba case study of 65 items, each with a correct norm, a commonsense default, and an adversarial distractor, in parallel English and Yoruba. The paper reports GPT-5 accuracy of 98.46% in English and 89.23% in Yoruba, while Llama 3.1 8B Instruct falls from 85.94% to 52.31%.

## Basic information

**Short name**：AfriNORM

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Full name**：AfriNORM: An Evaluation Benchmark for Normative Reasoning of LLMs Across African Cultures

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Version**：arXiv:2611.22580v1; Yoruba case study with 65 scenario-based multiple-choice questions

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Paper version**：arXiv:2611.22580v1 (first submitted 2026-11-17)

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Release date**：2026-11-17

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Section**：Reasoning

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Tags**：normative reasoning; cultural evaluation; African languages

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**License**：The paper is posted on arXiv under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Paper or report**：https://arxiv.org/abs/2611.22580

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Code**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://huggingface.co/api/datasets?search=afrinorm) (accessed 2026-12-15)

**Homepage**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Paper title**：AfriNORM: An Evaluation Benchmark for Normative Reasoning of LLMs Across African Cultures

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

## Origin and maintenance

**Initiators**：Independent researcher Ahmad Samuel Gali; Instituto Politécnico Nacional (Tadesse Destaw Belay); University of Pretoria (Idris Abdulmumin); University of Hamburg (Seid Muhie Yimam); Bayero University Kano and Imperial College London (Shamsuddeen Hassan Muhammad)

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Partners**：The paper does not list partner organizations separately. It lists only the author affiliations: Independent Researcher (Ahmad Samuel Gali); Instituto Politécnico Nacional (Tadesse Destaw Belay); University of Pretoria (Idris Abdulmumin); University of Hamburg (Seid Muhie Yimam); Bayero University Kano and Imperial College London (Shamsuddeen Hassan Muhammad).

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Authors**：Ahmad Samuel Gali, Tadesse Destaw Belay, Idris Abdulmumin, Seid Muhie Yimam, Shamsuddeen Hassan Muhammad (5 authors)

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Maintainer**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Funders**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.22580) [2](https://arxiv.org/abs/2611.22580) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Whether large language models can perform normative reasoning in African sociocultural settings—judging obligations, permissions, and taboos—rather than only linguistic fluency or everyday convention.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Gap in prior benchmarks**：The paper argues that existing African NLP benchmarks largely test linguistic skill or domain knowledge, and that cultural benchmarks such as BLEND cover social conventions (what people typically do) rather than deontic modality (norms and taboos). SocialIQA uses scenario-based QA but is English-only and lacks African cultural specificity.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

## Construction

**Question sources**：The current release is a Yoruba-culture case study. Local experts from the target culture write culturally grounded scenarios as multiple-choice questions, with parallel English and Yoruba versions. The pipeline is planned to expand to 20 other African languages. Options are built in three steps: the correct culture-specific normative answer, a commonsense default obtained by stripping cultural cues and querying a mainstream LLM, and an adversarial cultural distractor.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Author background**：The paper only states that the questions were written by local experts from each target culture. It gives no number of experts and no information on their background, occupation, recruitment or training.

Sources: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Review process**：Each item is written in English or in the local African language and then translated into the other language. The translations are first produced by machine translation and then checked and corrected by humans. The paper does not say who performed the verification or how many people took part, and it reports no agreement measure.

Sources: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Quality control**：Questions are curated by local experts from each target culture. Adversarial distractors are used to reduce success by simple pattern recognition. The limitations section notes that the Yoruba set has only 65 questions, which may limit statistical power.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Decontamination**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

## Data format

**Size**：The Yoruba case study comprises 65 questions, each a three-option scenario-based multiple-choice item (correct norm, commonsense default, cultural distractor). Appendix Table 5 lists cultural domains including respect, dietary permissions, gender permissions, kingship, life cycle and metaphysics, justice, oaths, environmental norms, greetings and social interaction, pregnancy, and death.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Question types**：Scenario-based three-option multiple-choice questions

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Modalities**：Text

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Languages**：Parallel English and Yoruba

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Difficulty**：The paper says an adversarial distractor generation technique is used to make the questions sufficiently challenging. Each question has three options: the correct cultural norm, the commonsense default answer and a cultural distractor. Where possible, the three options share similar sentence structure and length.

Sources: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Public and hidden split**：Not disclosed

Sources: [1](https://arxiv.org/html/2611.22580) [2](https://arxiv.org/abs/2611.22580) (accessed 2026-12-15)

## Evaluation

**Metrics**：Accuracy (whether the correct normative option is chosen); Universal Commonsense Bias Score (UCBS), the share of commonsense-default choices; Distractor Bias Score (DBS), the share of cultural-distractor choices.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Scoring**：Zero-shot prompting with minimal cultural tuning, so as to observe natural bias. Scoring uses the model's final choice rather than log-probability comparisons.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Prompt settings**：Zero-shot prompting with the template in Figure 3; the paper says cultural tuning is kept minimal so as not to override natural bias.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Official scripts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Comparability note**：Results come from a 65-question Yoruba pilot and should not be generalized directly to other African languages or cultures. English and Yoruba scores should be reported separately.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (accessed 2026-12-15)

**Latest data version**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Paper revisions**：Only arXiv v1 is available; it was submitted at 2026-11-17 11:04:36 UTC. The arXiv comment lists 8 pages, 3 figures, and 5 tables.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Saturation**：English-prompt accuracy is already high, but Yoruba-prompt accuracy drops, especially for the open-weight model. The paper does not claim saturation.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Contamination and disputes**：The paper attributes the Yoruba drop mainly to cultural confusion rather than bias toward general answers: UCBS stays roughly stable across languages, while DBS for Llama 3.1 8B Instruct rises from 4.69% in English to 38.46% in Yoruba. Empirical validation is limited to Yoruba and a small item set.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Related benchmarks**：The paper lists no derivative benchmark. The authors plan to extend the construction process to 20 other African languages, and they suggest that AfriNORM and later work could serve as a basis for instruction-tuning datasets.

Sources: [1](https://arxiv.org/html/2611.22580v1) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：2026-11-19

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Official board**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Results snapshot**：All author-run, on Llama 3.1 8B Instruct, Gemini 2.0 Flash, and GPT-5. English accuracy is 85.94%, 95.38%, and 98.46%, with UCBS 9.23%, 3.08%, and 0.00%, and DBS 4.69%, 1.54%, and 1.54%. Yoruba accuracy is 52.31%, 89.23%, and 89.23%, with UCBS 9.23%, 3.08%, and 1.54%, and DBS 38.46%, 7.69%, and 9.23%. The paper describes the Llama Yoruba accuracy as barely above chance.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Coverage note**：Figures are from Table 4. The reported English accuracy of 85.94% coexists with the stated 65-question size; the paper does not separately explain whether any item was excluded. The evaluation is a case study with three models and two languages.

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

## Contact

**Public email**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) [3](https://api.github.com/search/repositories?q=afrinorm) (accessed 2026-12-15)

**Official social accounts**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/html/2611.22580) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2611.22580

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Checksum**：4a515f7371807bd0f4784120967239f1a8158c6201785dce20e846f03be3ad25

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**File size**：535219

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2611.22580) [2](https://arxiv.org/pdf/2611.22580) (accessed 2026-11-19)

**Other documents**：The arXiv page also offers an HTML (experimental) version, the TeX source and an audio summary, and gives the DOI 10.48550/arXiv.2611.22580 (pending registration).

Sources: [1](https://arxiv.org/abs/2611.22580) (accessed 2026-12-15)

## Changelog

2026-11-19: Initial filing; 2026-12-15: Filled 20 fields from the official release pages.
