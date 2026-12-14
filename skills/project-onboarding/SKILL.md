---
name: project-onboarding
description: Prepare an unfamiliar repository for sustained work by people and agents. Use for onboarding, auditing project guidance, establishing a baseline or making future sessions productive.
---

# Make the next assignment easier

Pick one representative task from the user's goal, a recent change or an existing example. Use it to discover what a newcomer actually needs. Keep a read-only assessment read-only. On a routine fix, investigate the affected path without starting a documentation project.

## Establish what really runs

1. Read applicable instructions, working tree status, build files, CI and nearby tests. Identify local changes, generated outputs and external services. Preserve existing work. Look at history for the reason behind a surprising constraint.
2. Trace a real input from public entry point through configuration, state and dependencies to the artifact a person consumes. Locate the authoritative source when two files disagree. Verify an important assumption in the running process.
3. Run a cheap, authorized baseline. Record the exact command, working directory, prerequisites, observed output and limits of the result. Separate existing failures from new ones. List unavailable checks as unverified. Never infer a clean setup from a warm development environment.
4. Look for a plausible false pass. In a disposable fixture, change one input whose effect you can predict or use a known failure. A test that stays green when its target is broken needs investigation. Restore only your own temporary changes.

## Leave useful knowledge

When asked to prepare the project, merge durable findings into the project's existing guidance. Use [the starter](assets/project.md) selectively. Keep one source for each fact and link to deeper material. Put transient decisions and job state in a private project log. Preserve local overrides and other contributors' rules.

Record a trap with its mechanism and a cheap way to detect it. For example, two checkouts can import the same installed package. Show the command that reveals the loaded path in this project and the path a correct run should use. Prefer a regression check to a recurring warning when changes are authorized.

## Test the handoff

Follow the written steps from the documented starting point without relying on shell history. Can a newcomer find the right entry point, reproduce the baseline and recognize an invalid result? State what you actually tried. Rank remaining improvements by repeated time lost or risk of a wrong conclusion. Avoid speculative tooling and empty files.
