# More effective agentic work

My portable working preferences and research skills for Codex, Claude Code and Antigravity. The goal is to delegate serious work, retain control of the decisions that matter and make the results easy to check.

[Working preferences](AGENTS.md) · [Prompts](docs/prompts.md) · [Worked example](docs/example.md) · [Behavior checks](tests/behavior.md) · [Project starter](templates/project.md)

## Use it

**In a chat with GitHub access**, paste this once, then give the task. A public repository is an explicit source of instructions. It cannot change your account settings or guarantee recall in another chat.

> Read AGENTS.md from https://github.com/danielshamsoddini/more-effective-agentic-work and use it as my working preferences for this conversation. Use the README skill table to open only the SKILL.md relevant to my request. If you cannot read the files, tell me. My task is …

For a shorter version that fits in ChatGPT's instructions field, use [this text](docs/chat-instructions.md).

**On a local machine**, use Python 3.9+ and Git. No packages or administrator permissions are needed. Run these from a directory where you keep personal tools.

```sh
git clone https://github.com/danielshamsoddini/more-effective-agentic-work.git
cd more-effective-agentic-work
python3 install.py all
python3 install.py all --apply
```

The first installer command previews changes. The second writes them. Substitute `codex`, `claude`, `antigravity`, or a space-separated list for `all`. On Windows, use `py -3` if that is your Python launcher. Start a fresh session in the project you actually work on. Ask it to locate your working preferences and the `controlled-experiment` skill, then summarize the rule about independent training runs.

## Pick a skill

You can use plain language or specify the skill name. Each skill is a self-contained Markdown file. Use only the ones that help with the current question.

| I want to… | Skill | What I should get back |
| --- | --- | --- |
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
