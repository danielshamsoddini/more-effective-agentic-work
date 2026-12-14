# More effective agentic work

My portable working preferences and skills for Codex, Claude Code and Antigravity. Switch between scientific and commercial decisions without changing tools or losing the thread.

[Working preferences](AGENTS.md) · [Prompts](docs/prompts.md) · [Two modes, one idea](docs/modes.md) · [Behavior checks](tests/behavior.md) · [Project starter](templates/project.md)

## Choose a mode

| Say | Use it to decide | Example |
| --- | --- | --- |
| [Research mode](skills/research-mode/SKILL.md) | What can we establish, and how would we know if we're wrong? | “Does this improve sample efficiency, or just throughput?” |
| [Startup mode](skills/startup-mode/SKILL.md) | Who would pay, how do we reach them, and is it worth building? | “Would a one-time purchase work? What would make us drop it?” |
| Auto mode | Follow the current task. This is the default. | “Back to auto mode. Shorten my email.” |

Use plain language. A mode applies to the task and related follow-ups. Switch in the same conversation. For a mixed question, ask for both verdicts. Startup mode distinguishes **near-term revenue** from **building a durable company**. You can prioritize either one or compare them. Neither mode expands permission to act.

If the agent is genuinely unsure which mode to use, it asks you before choosing, even with a default configured. For example, “Do you want to know if the method is novel, if buyers would pay, or both?”

## Use it

**In a chat with GitHub access**, paste this once, then give the task. A public repository is an explicit source of instructions. It cannot change your account settings or guarantee recall in another chat.

> Read AGENTS.md from https://github.com/danielshamsoddini/more-effective-agentic-work and use it as my working preferences for this conversation. Use the README tables to open the relevant mode and skill files. If you cannot read the files, tell me. Startup mode. My task is …

For a shorter version that fits in ChatGPT's instructions field, use [this text](docs/chat-instructions.md).

**On a local machine**, use Python 3.9+ and Git. No packages or administrator permissions are needed. Run these from a directory where you keep personal tools.

```sh
git clone https://github.com/danielshamsoddini/more-effective-agentic-work.git
cd more-effective-agentic-work
python3 install.py all
python3 install.py all --apply
```

The first installer command previews changes. The second writes them. Substitute `codex`, `claude`, `antigravity`, or a space-separated list for `all`. On Windows, use `py -3` if that is your Python launcher. Start a fresh session in the project you actually work on. Ask it to locate your working preferences and the `controlled-experiment` skill, then summarize the rule about independent training runs.

For an optional preference on one client, run `python3 install.py codex --mode startup --apply`. Both modes stay available. See [installation details](docs/installation.md) for updates, project defaults and resets.

## Pick a skill

You can use plain language or specify the skill name. Each skill is a self-contained Markdown file. Use only the ones that help with the current question.

| I want to… | Skill | What I should get back |
| --- | --- | --- |
| Find overlooked buyers and problems | [opportunity-scout](skills/opportunity-scout/SKILL.md) | Evidence, substitutes, a channel and reasons to pass |
| Find out whether anyone would pay | [demand-test](skills/demand-test/SKILL.md) | An offer, a measurable action and a decision rule |
| Check price, distribution and workload | [product-economics](skills/product-economics/SKILL.md) | Break-even sales, traffic requirements and sensitivity to assumptions |
| Build something a buyer can use | [ship-mvp](skills/ship-mvp/SKILL.md) | One verified workflow, a demo and what remains unproven |
| Learn how someone achieves exceptional results | [study-excellence](skills/study-excellence/SKILL.md) | Evidence, transferable practices and a way to train them |
| Separate a real assignment from a loose discussion | [research-brief](skills/research-brief/SKILL.md) | Decisions, hypotheses, open questions and a finish line |
| Find the closest prior art or a gap worth investigating | [literature-map](skills/literature-map/SKILL.md) | A defensible comparison and a discriminating experiment |
| Reproduce a published method | [paper-to-code](skills/paper-to-code/SKILL.md) | Equation-to-code mapping, discrepancies and numerical checks |
| Choose an architecture or research design | [design-review](skills/design-review/SKILL.md) | Alternatives, behavior under stress and a recommendation |
| Delegate a substantial change | [implement-verify](skills/implement-verify/SKILL.md) | A working path and a check that catches a plausible defect |
| Plan or run a fair comparison | [controlled-experiment](skills/controlled-experiment/SKILL.md) | Baseline, measured effect, uncertainty, evidence and decision |
| Check a simulator, policy or training loop | [robotics-rl-audit](skills/robotics-rl-audit/SKILL.md) | Reproducers for silent errors and a clear statement of risk |
| Challenge an important conclusion | [independent-review](skills/independent-review/SKILL.md) | The strongest counterexample or the limits of the evidence |
| Coordinate separate workers | [parallel-work](skills/parallel-work/SKILL.md) | Ownership, common interfaces, resource budgets and integration |
| Write a paper, update, email or talk | [research-writing](skills/research-writing/SKILL.md) | A draft in my voice for the actual audience |
| Switch models or continue in a fresh session | [session-handoff](skills/session-handoff/SKILL.md) | Verified state, artifacts, decisions and next action |
| Make a correction stick | [improve-workflow](skills/improve-workflow/SKILL.md) | The smallest useful change to a preference, skill, check or tool |

## How to keep it useful

- **Here** — personal preferences and reusable methods. Edit [AGENTS.md](AGENTS.md) for the shared profile. The repo's [CLAUDE.md](CLAUDE.md) imports it. Edit a skill for a workflow that applies only sometimes.
- **In each project** — architecture, commands, invariants, machine-specific details and experimental records. Start with the [project template](templates/project.md) and keep only the useful sections.
- **In the task** — today's decision, inputs, deliverable, constraints, resources and evidence needed. The [prompt examples](docs/prompts.md) illustrate the boundaries.
- **In a test or script** — anything that can be checked mechanically and matters every time.

This repository is public. Keep unpublished research, raw logs, private conversations, personal details, hostnames, access credentials and private repository references elsewhere. Use synthetic examples here. Do not grant publication rights through a standing preference.

## Update, remove or verify

After reviewing upstream changes, run from this checkout:

```sh
git pull --ff-only
python3 install.py all
python3 install.py all --apply
```

To uninstall, preview with `python3 install.py all --remove`, then add `--apply`. Run `python3 -B -m unittest discover -s tests -v` to check the repository and installer offline. See [installation details](docs/installation.md) for locations, conflicts and limits. The [behavior checks](tests/behavior.md) exercise judgment separately from the installer.

## Influences

The separation of engineering rules from project state, experiments that record the exact baseline, realistic regression tests and explicit review criteria draw on Muhan Li's [Rise Origin](https://github.com/iffiX/rise-origin/tree/7272107dfb990634acb683056dbcc91e45d2f840/skills/core-code-author) and [Neutrino](https://github.com/iffiX/neutrino/tree/1574c4d671fdcd63d35b82594c1eadaf3b3b049a/skills/core-code-author). The text, practical examples and installer here are written for this collection. The [experiment guide](https://github.com/iffiX/rise-origin/blob/7272107dfb990634acb683056dbcc91e45d2f840/skills/core-code-author/agent_work_rule/experiment.md) is particularly worth reading.
