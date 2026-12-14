---
name: improve-workflow
description: Review a completed session or repeated correction and propose a durable improvement to instructions, a skill, a test or tooling. Use when asked to learn from corrections, capture a recurring failure or improve future agent behavior.
---

# Learn from actual interventions

Identify where the user had to intervene and what information was missing at the point of failure. Preserve the original intent and the correction. Ask whether a competent agent with the same evidence could have avoided the mistake.

## Turn one correction into a test

Use the [private correction record](assets/correction.md) when a correction is consequential or repeated. Keep the original request and correction in an approved private location or give the user a pasteable note. Skip recording incidental edits. Identify the earliest observable cue a future agent could use.

Write two short synthetic cases before editing guidance. One should reproduce the error. The other should reward the behavior an overbroad rule would suppress. For example, “How do I get as good as the authors of these tools?” calls for transferable practices. “Match the export format in this example” gives an actual specification. A rule that always generalizes examples fails the second case.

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

## Check whether it helped

Replay both cases in fresh contexts with the previous and revised guidance when available. Compare the actual output, corrections needed and wasted work. A text match only establishes that the rule exists. If you cannot run a comparison, label it pending. Keep a private record of the revision and outcome. Revisit repeated misses, merge overlapping lessons and retire instructions made obsolete by reliable checks.
