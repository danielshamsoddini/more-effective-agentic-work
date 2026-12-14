---
name: parallel-work
description: Decompose an authorized multi-agent task into independent assignments, bound shared resources and integrate the outputs. Use when coordinating workers or planning parallel investigations.
---

# Coordinate independent work

Parallelize only where it helps. Determine what depends on what, which decisions are shared and who owns integration. Respect the user's authorization and the host's capabilities. A request for a plan alone does not authorize starting workers. Use sequential passes when delegation is unavailable or the shared state dominates.

## Choose a pattern

- **Independent proposals.** Give each investigator the same evidence and criteria. Withhold proposed answers until each has committed to a prediction. Compare assumptions, then test the disagreement most likely to change the decision.
- **Disjoint implementation.** Agree on interfaces, units, failure behavior and a minimal example. Assign one owner per interface or shared file. Split by independently testable result.
- **Competing experiments.** Freeze common setup, evaluation and resource accounting first. Use separate output paths, run IDs and mutable caches. Keep negative results.
- **Independent review.** Give a fresh reviewer the original requirement, artifacts and tests. Ask for a counterexample and the smallest practical check.

## Worker brief

```text
Own this deliverable:
Inputs and base revision:
Allowed writes and shared interfaces:
Constraints and resource allocation:
Acceptance evidence:
Stop or escalate if:
Return artifacts, unresolved assumptions and exact checks:
```

Use isolated worktrees for concurrent changes where appropriate. Check shared accelerators, disk, ports, temporary paths, compiled artifacts and job queues. Two isolated source trees can still load the same binary or compete for the same GPU. Allocate one overall resource budget across workers.

## Integrate

The coordinator checks the work against the original objective, inspects interactions and reruns the real end-to-end check on the integrated state. Verify claims that would materially change a decision. Preserve incompatible alternatives separately until the comparison is resolved. Report one integrated result, remaining uncertainty and any work still running.
