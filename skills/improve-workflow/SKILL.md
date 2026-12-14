---
name: improve-workflow
description: Review a completed session or repeated correction and propose a durable improvement to instructions, a skill, a test or tooling. Use when the user wants a lesson to persist.
---

# Learn from actual interventions

Identify where the user had to intervene and what information was missing at the point of failure. Preserve the original intent and the correction. Ask whether a competent agent with the same evidence could have avoided the mistake.

## Put the lesson where it can work

| Type of lesson | Best home |
| --- | --- |
| Stable personal preference across projects | Shared AGENTS.md |
| Procedure with a recognizable trigger | One skill |
| Local architecture, commands or constraints | Project instructions or design notes |
| Reproducible violation | Regression test, assertion, linter or CI check |
| Repeated mechanical task | Script with a small test |
| Temporary decision or negative result | Private project log or handoff |
| One-off request or ambiguous inference | Leave it out |

Prefer a check where the failure is mechanically detectable. For a preference, give an example that should trigger the new behavior and a nearby case where it should stay out of the way. For a skill, make the trigger precise. Search for overlap and remove any superseded rule. A smaller, clearer instruction set is a valid improvement.

## Decide whether to change anything

- State the observed failure, proposed smallest change and how to verify it. Check the new rule against unrelated tasks for unwanted behavior.
- Respect explicit standing preferences on the first request. Avoid turning an isolated implementation choice into a global requirement.
- When authorized to edit, update the appropriate source and verify it. Otherwise return a concise proposed patch. Permission to save a private preference alone does not authorize publishing it to GitHub.
- Keep examples synthetic and strip identifying details from public material. Never export a private chat as an example without explicit authorization.
- Report what actually persisted, where it lives and when a new session will pick it up. Never claim global activation from a repository edit.
