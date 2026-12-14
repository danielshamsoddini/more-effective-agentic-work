---
name: independent-review
description: Stress-test an important result, code change or argument before relying on it. Use when an independent assessment or skeptical second pass would change a decision.
---

# Review independently

Identify the claim and what would count as a counterexample. When possible, inspect the requirements, diff, methods or raw evidence before the author's interpretation. If you have already seen the conclusion, do not claim blindness. Stay within review scope.

1. Reconstruct the strongest plausible argument for the work. State what the evidence would need to show.
2. Look for the most consequential way it could be wrong. Trace at least one path from a real input to the claimed result. Check behavior at boundaries, not only the path the author demonstrated.
3. Attempt a cheap disproof. Recompute a key number from raw data, predict a special case independently, run a minimal counterexample, compare to a simpler baseline or inspect excluded runs. Don't duplicate the author's implementation to generate expected answers.
4. Look for changed assumptions, hidden selection, unequal comparisons, negative results, missing failure paths, unintended effects on callers and conclusions stronger than the evidence. For performance, verify equivalent outputs and work.
5. Rank findings by their effect on correctness, conclusions or the next decision. Check competing explanations before asserting a cause.

## Report

Start with what can be trusted and what cannot. For each material issue, give location, evidence, impact and smallest remedy or discriminating test. Label unresolved risks separately. If no substantive issue survives scrutiny, say so and state the remaining coverage limits. Do not fill a quota of criticisms.

If several reviewers participate, preserve their independent predictions before reconciliation. Resolve disagreements through evidence. Agreement by itself adds little when everyone relied on the same artifact or assumption.
