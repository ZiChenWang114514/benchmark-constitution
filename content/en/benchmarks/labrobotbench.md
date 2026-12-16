# LabRobotBench

Evaluates whether agents can diagnose faults in a robotic wet lab, recover interrupted experiments, and schedule competing biological deadlines.

## Basic information

**Short name**：LabRobotBench

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Full name**：LabRobotBench V0.1

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Version**：V0.1 (research preview, 3 tasks)

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Paper version**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (accessed 2026-12-15)

**Release date**：2026-10-19

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Section**：Biology and medicine

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Tags**：wet lab; robotics; experiment recovery; task prioritization

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**License**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/tasks) [3](https://gamowlabs.com/privacy) (accessed 2026-12-15)

**Paper or report**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (accessed 2026-12-15)

**Code**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://github.com/search?q=LabRobotBench&type=repositories) [3](https://github.com/gamow-labs) (accessed 2026-12-15)

**Dataset**：Not disclosed

Sources: [1](https://gamowlabs.com/tasks) [2](https://gamowlabs.com/tasks/05_lab_environments/pf400_el406_cellendpoint_001) [3](https://huggingface.co/datasets?search=LabRobotBench) (accessed 2026-12-15)

**Homepage**：https://gamowlabs.com/lab-robot-bench-v0-1

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Paper title**：LabRobotBench V0.1

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Origin and maintenance

**Initiators**：Gamow Labs. Authored by Ben Reilly and Jeff Hsu.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Partners**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-12-15)

**Authors**：Ben Reilly；Jeff Hsu

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Maintainer**：Gamow Labs

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Funders**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) (accessed 2026-12-15)

## Design goals

**Capabilities tested**：Tests whether frontier models can reason about physical space and complex biological workflows in a robotic wet lab, diagnose faults, recover interrupted experiments, and schedule competing deadlines.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Gap in prior benchmarks**：The page notes that when a robot hits an error, experiments often stall until a person intervenes; agents that can diagnose problems and safely resume work could raise experimental throughput.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Construction

**Question sources**：Built on an in-silico simulation that mirrors the command interfaces of Gamow Labs physical robots, with scenarios such as interrupted-experiment recovery, cold-storage time limits, and measurement deadlines.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Author background**：Released by Gamow Labs; the page lists Ben Reilly and Jeff Hsu.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Review process**：The official benchmarks page says the scoring rubric was chosen after the runs and counts work inherited at handover. The November 20 Gemini reruns ran through the Antigravity CLI with the Gemini Developer API, and nine of their grades matched an independent replay. The page describes no other formal review process.

Sources: [1](https://gamowlabs.com/benchmarks) (accessed 2026-12-15)

**Quality control**：The benchmarks page shows fully reviewed configurations and scorecards; LabRobotBench is labeled a research preview V0.1 with 3 tasks.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Decontamination**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-12-15)

## Data format

**Size**：V0.1 has 3 tasks; the benchmarks page lists 3 complete configurations.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Question types**：Agents operate lab equipment through a simulated robot interface, finish interrupted workflows, and satisfy timing and sample-handling constraints.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Modalities**：Simulated observations of robot state, tray and sample positions, chemical treatment steps, measuring instruments, and cold-storage limits.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Languages**：The pages are in English.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Difficulty**：The best mean score on the held-out subset is about 46.7%, showing a clear gap in recovery and deadline management.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Public and hidden split**：The page reports held-out subset results; some tasks are linked from gamowlabs.com/tasks, and fuller data require licensing.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Evaluation

**Metrics**：Mean task score, the average fraction of the required physical workflow recovered.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Scoring**：Rubric criteria for each workflow are averaged within a task, then across tasks.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Prompt settings**：Published results compare GPT 6.1 Sol (Codex), Opus 5.5 (Claude Code), and Gemini 4 Argon (Gemini CLI).

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Official scripts**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://github.com/search?q=LabRobotBench&type=repositories) [3](https://github.com/gamow-labs) (accessed 2026-12-15)

**Comparability note**：Scores are Gamow Labs research-preview self-reports, not an independent third-party retest; configurations and task sets follow the official pages.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Current status

**Checked on**：2026-12-15

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (accessed 2026-12-15)

**Latest data version**：V0.1; the benchmarks page lists a selected scorecard dated 2026-10-29.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Paper revisions**：The official site publishes no paper revision history. Its blog has a separate LabRobotBench V0.2 post dated October 30, 2026, and the pages do not state how that post relates to V0.1.

Sources: [1](https://gamowlabs.com/blog) [2](https://gamowlabs.com/lab-robot-bench-v0-2) (accessed 2026-12-15)

**Saturation**：Not saturated. Held-out mean scores: GPT 6.1 Sol 46.7%, Opus 5.5 23.0%, Gemini 4 Argon 20.9%.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Contamination and disputes**：The official pages report no data contamination. They note that the scoring rubric was chosen after the fact and counts work inherited at handover, and that Gemini 4 Hydrogen received only partial credit when the 40-minute run clock expired on the dose-response task. The November 21 scorecard lists Gemini 4 Argon at 12.3%, while the homepage reported 20.9% on October 19. The page says all six models passed 0 of 3 strict tasks, yet the scorecard lists seven configurations.

Sources: [1](https://gamowlabs.com/benchmarks) [2](https://gamowlabs.com/lab-robot-bench-v0-1) (accessed 2026-12-15)

**Related benchmarks**：Related wet-lab agent benchmarks already filed here include AISLE, SLE, and BioBasicsBench. LabRobotBench focuses on robot operation and interrupted-experiment recovery, while AISLE focuses on closed-loop experimental decisions.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Leaderboard snapshot

**Snapshot date**：2026-10-19

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Official board**：https://gamowlabs.com/lab-robot-bench-v0-1

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Third-party board**：https://stubbi.ai/rankings/labrobotbench (the third-party rankings site Stubbi lists LabRobotBench v0.1 with a link back to the official page and shows no model scores)

Sources: [1](https://stubbi.ai/rankings/labrobotbench) (accessed 2026-12-15)

**Results snapshot**：Held-out mean scores: GPT 6.1 Sol (Codex) 46.7%, Claude Opus 5.5 (Claude Code) 23.0%, Gemini 4 Argon (Gemini CLI) 20.9%. The benchmarks page likewise lists 3/3-task configurations.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Coverage note**：Results come from the official post and benchmarks page; illustrated failures include skipped chemical steps, cold-storage overtime, and late measurements.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Contact

**Public email**：The homepage and privacy page list daniel@gamowlabs.com as the contact address. The homepage's partnership button also points to this address.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/privacy) (accessed 2026-12-15)

**Code discussion**：Not disclosed

Sources: [1](https://github.com/search?q=LabRobotBench&type=repositories) [2](https://github.com/gamow-labs) [3](https://gamowlabs.com/lab-robot-bench-v0-1) (accessed 2026-12-15)

**Official social accounts**：The official social account is https://x.com/gamowlabs, the only social account link on the homepage.

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) (accessed 2026-12-15)

**Privacy policy**：The privacy policy is at https://gamowlabs.com/privacy and took effect October 21, 2026. It covers the public website and emails sent through its contact and careers links, but not separate research or clinical services. The policy says the site has no account registration or patient-data upload forms, sets no cookies, and uses no browser-storage IDs, advertising trackers or analytics trackers. The site is hosted by Vercel, which gets technical details of each request, including the visitor's IP address and browser. Privacy questions go to daniel@gamowlabs.com.

Sources: [1](https://gamowlabs.com/privacy) (accessed 2026-12-15)

## Original files

**Paper PDF**：Not disclosed

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://arxiv.org/search/?query=LabRobotBench&searchtype=all) (accessed 2026-12-15)

**Checksum**：Unverified

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**File size**：Unverified

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Folder**：Unverified

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

**Other documents**：https://gamowlabs.com/lab-robot-bench-v0-1；https://gamowlabs.com/benchmarks

Sources: [1](https://gamowlabs.com/lab-robot-bench-v0-1) [2](https://gamowlabs.com/benchmarks) (accessed 2026-11-10)

## Changelog

2026-11-10: Latest review; 2026-12-15: Filled 18 fields from the official release pages.
