# OSWorld

Multimodal agent tasks in real computer environments, across web and desktop apps, file I/O and multi-app workflows.

## Basic information

**Short name**：OSWorld

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Full name**：OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Version**：arXiv:2404.07972 v2，2024-05-30

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Paper version**：v2, 2024-05-30; v1 submitted 2024-04-11

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Release date**：2024-04-11

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Section**：Agent

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Tags**：Agent; computer use; multimodal

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**License**：The LICENSE file in the official code repository is Apache License 2.0. The arXiv paper page is labeled CC BY 4.0.

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://raw.githubusercontent.com/xlang-ai/OSWorld/main/LICENSE) [3](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Paper or report**：https://arxiv.org/abs/2404.07972

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Code**：The official code repository is xlang-ai/OSWorld on GitHub, covering the run environment, evaluation scripts and agent interface documentation. The paper says the code, environment, baselines and data are all public.

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Dataset**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Homepage**：The official homepage is os-world.github.io, which redirects to osworld-v1.xlang.ai.

Sources: [1](https://os-world.github.io/) [2](http://osworld-v1.xlang.ai/) (accessed 2026-12-15)

**Paper title**：OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

## Origin and maintenance

**Initiators**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Partners**：The author affiliations are The University of Hong Kong, Salesforce Research, Carnegie Mellon University and the University of Waterloo. The OSWorld-Verified post thanks MoonShot AI, Human Data, OpenAI, ByteDance Seed TARS, Anthropic, Simular and the HKU Data Intelligence Lab for feedback and help with the fixes.

Sources: [1](https://arxiv.org/html/2404.07972) [2](http://osworld-v1.xlang.ai/) [3](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

**Authors**：Tianbao Xie, Danyang Zhang, Jixuan Chen, Xiaochuan Li, Siheng Zhao and 12 others (17 in all)

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Maintainer**：The code repository README lists two current maintainers, given only as email addresses without names.

Sources: [1](https://github.com/xlang-ai/OSWorld) (accessed 2026-12-15)

**Funders**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Open-ended tasks in real Ubuntu, Windows and macOS computers, covering web and desktop apps, file I/O and multi-app workflows.

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Gap in prior benchmarks**：The paper says earlier benchmarks offer demonstration datasets without executable environments. Their non-executing evaluation assumes a single solution per task and wrongly penalizes other correct solutions, and it misses interactive learning and similar agent development methods. Other executable environments simplify the observation and action spaces and limit tasks to specific applications or domains.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

## Construction

**Question sources**：Authors gathered tasks from official guides, video tutorials, how-to websites, Q&A forums, online courses and public blogs, and selected examples by popularity, helpfulness and diversity. Multi-app workflow tasks were hard to find online, so authors combined existing examples or drew on everyday scenarios. Another 84 tasks were integrated from related datasets such as NL2Bash, Mind2Web, SheetCopilot, PPTC and GAIA. The 30 infeasible tasks reflect deprecated or hallucinated features that real users raised.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Author background**：Nine authors, all computer science students, created the tasks over three months, using about 1,800 man-hours in total: 650 on single-app tasks, 750 on workflow tasks and 400 on double-checking.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Review process**：Two other authors cross-checked each task for feasibility, ambiguity and alignment with its source. Two authors who did not annotate a given example attempted it as agents and gave annotators feedback on quality. Each evaluation script was first tested by its annotator with self-designed cases, then reviewed and iterated three times by different people.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Quality control**：The paper reports that authors spent over 400 man-hours on four rounds of checks during the human-performance and baseline experiments, fixing examples with issues. It also notes that further red-teaming could reduce false positives and negatives, which it leaves to future work.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Decontamination**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

## Data format

**Size**：369 computer tasks

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Question types**：By application scope, 268 tasks (72.6%) are single-app and 101 (27.4%) are multi-app workflows. Categories are Office (LibreOffice Calc, Impress, Writer), Daily (Chrome, VLC, Thunderbird), Professional (VS Code, GIMP), OS and Workflow. A further 30 tasks (8.1%) are infeasible.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Modalities**：Observations are screenshots at a raw resolution of 1920×1080 plus an XML accessibility tree, obtained via ATSPI on Ubuntu and PyWinAuto on Windows. Actions are mouse and keyboard code based on pyautogui, plus three special actions, WAIT, FAIL and DONE.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Languages**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Difficulty**：Difficulty is grouped by human completion time: easy (0 to 60 seconds), medium (60 to 180 seconds) and hard (over 180 seconds), with human completion rates of 84.91%, 81.08% and 49.57% respectively. The median human completion time is 111.94 seconds for OSWorld tasks, against 35.38 seconds for WebArena.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Public and hidden split**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

## Evaluation

**Metrics**：The main metric is success rate. A task scores 1 if its final state fully meets the goal, a positive decimal below 1 if it partly meets it, and 1 if an infeasible task is correctly flagged as failing; otherwise it scores 0. Scoring relies on 134 unique execution-based evaluation functions, where getter functions extract state such as files, cookies or accessibility-tree content, and evaluator functions compare it with expectations.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Scoring**：Each task has an execution-based evaluation script

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Prompt settings**：The paper runs LLMs and VLMs under four input settings: accessibility tree only, screenshot only, screenshot plus accessibility tree, and Set-of-Marks. Baseline agents receive the most recent 3 observations and actions in chat mode, with temperature 1.0, top-p 0.9 and a maximum of 15 steps.

Sources: [1](https://arxiv.org/html/2404.07972) (accessed 2026-12-15)

**Official scripts**：Official scripts are quickstart.py for a quick start, run.py for single-threaded runs (marked deprecated), scripts/python/run_multienv.py for parallel runs, show_result.py for viewing results, which are written to all_result.json, and scripts/python/manual_examine.py for manual checks. Supported providers are VMware, VirtualBox, Docker, Modal, Daytona and AWS.

Sources: [1](https://github.com/xlang-ai/OSWorld) (accessed 2026-12-15)

**Comparability note**：The official README says the task count depends on the exact task list used and is not a fixed benchmark size. It also says the published Ubuntu qcow2 image may include an older in-guest server, so the guest image update notice should be read before long runs. Some tasks need OAuth setup for Google accounts, and some need proxy configuration. The OSWorld-Verified post says most fixes changed evaluators, and task descriptions were changed only when necessary.

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://raw.githubusercontent.com/xlang-ai/OSWorld/main/LICENSE) [3](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Latest data version**：The official post dated July 28, 2025 describes OSWorld-Verified as an in-place update to OSWorld that improves infrastructure and task quality, and says existing VMware and Docker setups still work. OSWorld 2.0 has its own paper (arXiv 2606.29537) and code repository (xlang-ai/OSWorld-V2), and its page describes 108 long-horizon workflow tasks.

Sources: [1](https://xlang.ai/blog/osworld-verified) [2](https://osworld-v2.xlang.ai/) (accessed 2026-12-15)

**Paper revisions**：The arXiv record has two versions: v1 submitted on April 11, 2024, and v2 submitted on May 30, 2024. The abstract page does not describe the changes between the two versions.

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Saturation**：The official post reports that on OSWorld-Verified the top system, CoACT-1, reaches 60.76%, which it says is 84.4% of human capability. Other results include Agent S2.5 w/ o3 at 56.0% and Claude 4 Sonnet at 43.9%, against a human level of about 72%.

Sources: [1](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

**Contamination and disputes**：The OSWorld-Verified post says the fixes covered website changes, anti-crawling blocks, time-sensitive bookings, ambiguous instructions and evaluation robustness.

Sources: [1](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

**Related benchmarks**：Derived and related benchmarks include OSWorld-Verified (an in-place upgrade, per the July 28, 2025 post), OSWorld 2.0 (arXiv 2606.29537, code repository xlang-ai/OSWorld-V2), and OSWorld-MCP (osworld-mcp.github.io, a benchmark for MCP tool invocation by computer-use agents).

Sources: [1](https://xlang.ai/blog/osworld-verified) [2](https://osworld-v2.xlang.ai/) [3](https://github.com/xlang-ai/OSWorld) (accessed 2026-12-15)

## Leaderboard snapshot

**Snapshot date**：Not disclosed

Sources: [1](http://osworld-v1.xlang.ai/) [2](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

**Official board**：The official leaderboard is in the Benchmark section of the project homepage (anchor #benchmark), which redirects to osworld-v1.xlang.ai. OSWorld-Verified results appear in a verified section that is shown by default. The site says the results were produced by the team itself, using common settings and an identical environment.

Sources: [1](http://osworld-v1.xlang.ai/) [2](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

**Third-party board**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Results snapshot**：The paper reports humans complete over 72.36% of tasks; the best model reaches 12.24%.

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Coverage note**：Results on the verified leaderboard must be verified by the maintainers. Applicants schedule a meeting with them, provide agent code and a report, and allow the implementation to be disclosed, after which the maintainers run the agent on their side. Trusted institutions may instead share monitoring data and trajectories. The leaderboard also links to Computer Agent Arena scores.

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://xlang.ai/blog/osworld-verified) (accessed 2026-12-15)

## Contact

**Public email**：The official README lists tianbaoxiexxx@gmail.com and yuanmengqi732@gmail.com as contacts for public evaluation.

Sources: [1](https://github.com/xlang-ai/OSWorld) (accessed 2026-12-15)

**Code discussion**：The code repository has Issues and Pull requests pages, and the repository page also has a content report link. The page gives no specific guidance on filing issues.

Sources: [1](https://github.com/xlang-ai/OSWorld) (accessed 2026-12-15)

**Official social accounts**：The official community is a Discord server, with invite link https://discord.gg/4Gnw7eTEZR. The OSWorld 2.0 page also links to a post from the XLangNLP account on X.

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](https://osworld-v2.xlang.ai/) (accessed 2026-12-15)

**Privacy policy**：Not disclosed

Sources: [1](https://github.com/xlang-ai/OSWorld) [2](http://osworld-v1.xlang.ai/) (accessed 2026-12-15)

## Original files

**Paper PDF**：https://arxiv.org/pdf/2404.07972

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**File size**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Folder**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

**Other documents**：Unverified

Sources: [1](https://arxiv.org/abs/2404.07972) (accessed 2026-12-15)

## Changelog

2026-12-15: Initial filing; 2026-12-15: Filled 29 fields from the official release pages.
