# SWE-bench

Edit a real codebase to resolve a GitHub issue; tasks come from 12 Python repositories.

## Basic information

**Short name**：SWE-bench

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Full name**：SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Version**：arXiv:2310.06770 v3，2024-11-11

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Paper version**：v3, 2024-11-11; v1 submitted 2023-10-10; ICLR 2024

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Release date**：2023-10-10

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Tags**：Agent; code; software engineering

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**License**：The arXiv page links to the Creative Commons Attribution 4.0 license (CC BY 4.0) for the paper. The code repository README states the MIT license, with the full text in LICENSE.md in the repository. The Hugging Face dataset card does not show a license tag.

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) [3](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (accessed 2026-12-15)

**Paper or report**：https://arxiv.org/abs/2310.06770

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Code**：The official code repository is https://github.com/SWE-bench/SWE-bench. Its README covers the evaluation harness, dataset locations, and installation and evaluation commands.

Sources: [1](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Dataset**：The README lists the main dataset as SWE-bench/SWE-bench on Hugging Face, along with the Lite, Verified and Multimodal variants. Its quick-start example loads princeton-nlp/SWE-bench instead, and that dataset card is also accessible at https://huggingface.co/datasets/princeton-nlp/SWE-bench.

Sources: [1](https://github.com/SWE-bench/SWE-bench) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (accessed 2026-12-15)

**Homepage**：https://www.swebench.com/

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Paper title**：SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

## Origin and maintenance

**Initiators**：Unverified

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Partners**：According to the README, SWE-bench Verified was released on August 13, 2024 in collaboration with the OpenAI Preparedness team. The README's acknowledgments also name Modal, which provides cloud evaluation.

Sources: [1](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Authors**：Carlos E. Jimenez、John Yang、Alexander Wettig、Shunyu Yao、Kexin Pei、Ofir Press、Karthik Narasimhan

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Maintainer**：The GitHub README lists Carlos E. Jimenez and John Yang as contacts, who are also the first and second authors of the paper. The README does not name a separate maintaining organization.

Sources: [1](https://github.com/SWE-bench/SWE-bench) [2](https://arxiv.org/abs/2310.06770) (accessed 2026-12-15)

**Funders**：The acknowledgments section says the work was supported by National Science Foundation Grant No. 2239363 and an Oracle Collaborative Research award. It notes that the views expressed do not necessarily reflect those of the NSF.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Given a codebase and an issue, edit the code to resolve it, often coordinating changes across functions, classes and files.

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Gap in prior benchmarks**：The paper says existing benchmarks have become saturated and no longer capture the frontier of what language models can and cannot do. It notes that coding benchmarks such as HumanEval mostly consist of self-contained problems solvable in a few lines of code, while real software engineering is far more involved. It also describes some prior NLP tasks as contrived, created specifically for the benchmark. SWE-bench instead draws its tasks from real issues in real repositories.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

## Construction

**Question sources**：Real GitHub issues and their matching pull requests

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Author background**：The paper states that SWE-bench is collected entirely from public repositories, with no crowdsourcing or human subject participation. The tasks are built from GitHub issues and pull requests by a pipeline the authors ran, and the authors manually examined each codebase and built its executable environment. The paper does not describe the professional background of the task builders.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Review process**：The original SWE-bench has no manual per-item review, and filtering is done entirely by programs in three steps. First, attribute filtering requires merged PRs that resolve a linked GitHub issue and modify test files. Second, tests are run, and only instances with at least one test changing from fail to pass are kept, while instances with installation or runtime errors are dropped. Third, appendix rules remove instances with ImportError or AttributeError in the pre-patch log and instances whose tests call newly created functions or classes. The paper says this validation removes about half of the candidates.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Quality control**：Quality control relies on execution results, with test outcomes logged before and after the gold patch. The authors manually built the execution environments from each repository's README and contributing guides, one per release version. Repository mirrors are hosted under the SWE-bench GitHub organization so that base commits stay reproducible.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Decontamination**：The paper mentions that instances can be refreshed with pull requests created after a model's training cutoff, and the data keeps a created_at field for time-based analysis. Its analysis by creation year (appendix C.4, Table 21) shows no consistent link between performance and year. The authors note that models may have seen older versions of the code during pretraining.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

## Data format

**Size**：2,294 software engineering problems from 12 popular Python repositories

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Question types**：Each item is a code modification task. Given a snapshot of the codebase and an issue description, the model must output a patch in unified diff format that applies to the base commit and resolves the issue. The items are not multiple-choice or question-answering tasks.

Sources: [1](https://arxiv.org/html/2310.06770) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (accessed 2026-12-15)

**Modalities**：Inputs are text and code: the issue description and a repository snapshot. The output is a text patch. The paper notes that issues may contain embedded images, which the baseline models cannot read, and that this affects some tasks.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Languages**：The programming language is Python only, drawn from 12 popular Python repositories. Issue text is primarily in English, and the dataset card states that no effort was made to filter or clean by language.

Sources: [1](https://arxiv.org/html/2310.06770) [2](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (accessed 2026-12-15)

**Difficulty**：The official materials give no difficulty grading. The paper says models can resolve only the simplest issues, and the best model, Claude 2, resolves 1.96% of them. On scale, each instance has on average 9.1 FAIL_TO_PASS tests, with 40% of instances having at least two, and PASS_TO_PASS tests have a median of 51. Codebases average about 3,010 non-test files and 438K lines of code, and issues average about 195 words.

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Public and hidden split**：The data is published openly on Hugging Face. The dataset card lists 2,294 issue-PR pairs, and the dataset viewer shows about 2.29k rows in the test split, 225 in dev, and 19k in train. The paper's training set, SWE-bench-train, has about 19,000 instances from 37 other repositories. The README offers cloud evaluation through sb-cli and Modal, but neither the paper nor the README says whether a separate hidden test split exists.

Sources: [1](https://huggingface.co/datasets/princeton-nlp/SWE-bench) [2](https://arxiv.org/html/2310.06770) [3](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

## Evaluation

**Metrics**：The main metric is the percentage of task instances resolved, meaning the share of all instances whose patches are judged correct.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Scoring**：An instance counts as resolved only if the patch applies and every test in FAIL_TO_PASS and PASS_TO_PASS passes. When a patch fails to apply, the harness first tries an automatic repair, such as removing extra context lines and recalculating hunk headers. If the patch still cannot be applied or the test command fails, the instance scores zero.

Sources: [1](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

**Prompt settings**：The paper reports results under several context settings: BM25 retrieval adds files by relevance up to a 13k, 27k or 50k token limit, Oracle retrieval gives only the files edited by the gold patch, and Oracle-collapsed folds unchanged code and keeps 15 lines around each edit. The context windows reported for ChatGPT-3.5, GPT-4 and Claude 2 are 16,385, 32,768 and 100,000 tokens. Inference uses greedy decoding with one patch per instance, and the prompt template is in appendix D.3. The README's list of retrieval datasets also includes a BM25 40K version.

Sources: [1](https://arxiv.org/html/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Official scripts**：The official evaluation program is the swebench package in the GitHub repository, run with the swebench eval command, for example swebench eval verified -p <predictions file> --run-id <run id> -j <workers>. It requires Docker, and the README recommends an x86_64 machine with at least 120 GB of storage, 16 GB of RAM and 8 CPU cores, with results written to logs/evaluation and cached by run_id and instance. The README also provides an swebench infer command for generating patches, which can be used with mini-SWE-agent, and offers cloud evaluation through AWS-based sb-cli and Modal.

Sources: [1](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Comparability note**：The official pages give no separate comparability warning. The homepage lists Full, Verified, Lite, Multilingual and Multimodal as separate benchmark entries, and the paper reports results separately for each retrieval setting and model context window.

Sources: [1](https://www.swebench.com/) [2](https://arxiv.org/html/2310.06770) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) [3](https://huggingface.co/datasets/princeton-nlp/SWE-bench) (accessed 2026-12-15)

**Latest data version**：The most recent item in the README news is the full open-sourcing of SWE-bench Multimodal v2 on September 1, 2026, with 480 tasks for local evaluation. This concerns the Multimodal variant, not the Full set. Neither the README nor the paper gives a dataset version number for the Full set.

Sources: [1](https://github.com/SWE-bench/SWE-bench) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Paper revisions**：arXiv lists three versions: v1 submitted on October 10, 2023, v2 on April 5, 2024, and v3 on November 11, 2024, which is the current version. The arXiv page gives no change notes for any version. The paper is marked as ICLR 2024, and the README news records its acceptance as an oral presentation on January 16, 2024.

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Saturation**：Not disclosed

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://arxiv.org/html/2310.06770) [3](https://github.com/SWE-bench/SWE-bench) [4](https://www.swebench.com/) (accessed 2026-12-15)

**Contamination and disputes**：A blog post on the official site dated November 19, 2025, titled '[SWE-bench Verified] Detecting cheating in submissions', discusses detecting cheating in submitted results, and its teaser asks how similar agent solutions are to the ground-truth patches. The paper's year-based analysis is covered under decontamination.

Sources: [1](https://www.swebench.com/blog.html) (accessed 2026-12-15)

**Related benchmarks**：SWE-bench Verified (separate dossier on this site)

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](https://www.swebench.com/index.html) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Official board**：https://www.swebench.com/

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Third-party board**：Not disclosed

Sources: [1](https://www.swebench.com/index.html) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Results snapshot**：The paper reports the best model, Claude 2, resolved 1.96% of issues.

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Coverage note**：The official leaderboard page shows tracks labeled Full, Verified, Lite, Multilingual and Multimodal, plus a separate Bash Only label whose role the page does not explain. The page shows no entry counts or update dates. The README says that leaderboard submissions go through sb-cli.

Sources: [1](https://www.swebench.com/index.html) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

## Contact

**Public email**：The GitHub README lists two contact emails: carlosej@princeton.edu for Carlos E. Jimenez and johnby@stanford.edu for John Yang.

Sources: [1](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Code discussion**：Code discussion and problem reports go through issues and pull requests in the GitHub repository, using the repository's templates. The README does not mention a discussion forum.

Sources: [1](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

**Official social accounts**：The official site lists the YouTube account @SWE-bench and the Twitter account @SWEbench. It also offers a link to join a Slack workspace.

Sources: [1](https://www.swebench.com/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://www.swebench.com/) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2310.06770

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2310.06770) [2](https://www.swebench.com/) (accessed 2026-12-15)

**Other documents**：Other files listed on the official site include the documentation at swebench.com/SWE-bench/, the blog, citation information, a press page and a submission page. The repository also has a CHANGELOG.md file. The paper PDF is also available through OpenReview.

Sources: [1](https://www.swebench.com/) [2](https://github.com/SWE-bench/SWE-bench) (accessed 2026-12-15)

## Changelog

2026-12-15: Initial filing; 2026-12-15: Filled 33 fields from the official release pages.
