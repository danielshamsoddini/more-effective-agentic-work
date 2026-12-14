# Project instructions

Copy useful parts into the target project's instructions. Replace placeholders with observed facts. Omit anything that is redundant with the code, belongs in private notes or changes every run.

## Purpose and boundaries

Optional project default: auto / research / startup. Pick one. In startup projects, record the current priority (near-term revenue, durable company or both), audience, distribution assumptions, time and cash limits, and permitted resources. In research projects, record the claim, comparator and evaluation protocol. A task-specific request can change the mode.

- What this project does and which component owns what.
- Stable constraints and deliberate exclusions. Identify hidden dependencies and known traps.
- Authoritative config and how command-line overrides, environment and defaults combine.

## Work from a clean checkout

| Task | Verified command | What a pass establishes | Resources and side effects |
| --- | --- | --- | --- |
| Setup | … | … | … |
| Fast check | … | … | … |
| Integration | … | … | … |
| Reproduce baseline | … | … | … |

## Facts easy to get wrong

- Entry point and data flow, including sources of truth and generated files.
- Relevant units, shapes, coordinate frames, clocks, randomness and reset behavior.
- Which interfaces must remain stable and which artifacts must be rebuilt.
- Which changes require which checks. Include a known failing case if useful.

## Authority and budget

- Which local checks are disposable, which workloads are shared, and what requires a separate decision.
- Approved resource limits, where results belong and how to identify a completed run.

## Deeper references

Link only when relevant. Keep experiment-specific decisions and unfinished work in the project's own run log or handoff. Include paths to design notes, benchmark protocol, evidence and recent results where they help a new contributor.

## One trap worth remembering

- Symptom and the misleading conclusion someone might draw.
- Evidence that exposed it, including the cheapest check and expected output.
- Where the permanent protection lives. Link a test if one exists.
- When to revisit this advice, such as a changed build system or data format.
